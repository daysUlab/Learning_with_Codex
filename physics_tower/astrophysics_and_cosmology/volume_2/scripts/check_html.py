"""後編HTMLの内部参照・ブラウザ表示の検査（目視とは別）。"""
import argparse
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "_book"
OUT = ROOT / "_figure_review"
OUT.mkdir(exist_ok=True)
PAGES = ["index.html", *[str(Path(p).with_suffix(".html")) for p in re.findall(
    r"^\s*- (chapters/[^\s]+\.qmd|(?:roadmap|glossary|formula_index|references)\.qmd)\s*$", (ROOT / "_quarto.yml").read_text(encoding="utf-8"), re.M)]]

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.refs = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "a" and a.get("name"):
            self.ids.add(a["name"])
        attr = {"a":"href", "img":"src", "link":"href", "script":"src"}.get(tag)
        if attr and a.get(attr):
            self.refs.append((tag, a[attr]))

def static_check():
    parsed = {}
    failures, external = [], set()
    for name in PAGES:
        p = BOOK / name
        if not p.is_file():
            failures.append(f"missing page: {name}")
            continue
        parser = Page()
        parser.feed(p.read_text(encoding="utf-8"))
        parsed[p.resolve()] = parser
    checked = 0
    for p, page in parsed.items():
        for tag, ref in page.refs:
            u = urlsplit(ref)
            if u.scheme or u.netloc:
                if u.scheme in ("http", "https") or u.netloc:
                    external.add(ref)
                continue
            if not u.path:
                target = p
            elif u.path.startswith("/"):
                target = (BOOK / unquote(u.path.lstrip("/"))).resolve()
            else:
                target = (p.parent / unquote(u.path)).resolve()
            if target.is_dir():
                target = target / "index.html"
            checked += 1
            if not target.is_relative_to(BOOK.resolve()) or not target.is_file():
                failures.append(f"{p.relative_to(BOOK)}: missing local {tag} {ref}")
            elif u.fragment and target.suffix == ".html":
                if target not in parsed:
                    extra = Page()
                    extra.feed(target.read_text(encoding="utf-8"))
                    ids = extra.ids
                else:
                    ids = parsed[target].ids
                if unquote(u.fragment) not in ids:
                    failures.append(f"{p.relative_to(BOOK)}: missing fragment {ref}")
    report = {"pages":len(parsed), "local_references":checked,
              "external_links":sorted(external), "failures":failures,
              "external_link_reachability":"NOT CHECKED"}
    (OUT / "html_links.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"HTML pages: {len(parsed)}; local references: {checked}; failures: {len(failures)}")
    for failure in failures:
        print(failure)
    if failures or len(parsed) != len(PAGES):
        raise SystemExit(1)

def browser_check():
    from functools import partial
    from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
    from threading import Thread
    from playwright.sync_api import sync_playwright
    class QuietHandler(SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(BOOK)))
    Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}/"
    results, errors = [], []
    sample = {"index.html", "roadmap.html", "glossary.html", "formula_index.html", *[p for p in PAGES if re.search(r"chapters/(29|36|42|48|54|57)_", p)]}
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(channel="chrome", headless=True, args=["--no-sandbox"])
            for width, height in [(390,844),(820,1180),(1280,900)]:
                context = browser.new_context(viewport={"width":width,"height":height})
                # 外部サービスの可用性を内部HTMLの診断に混ぜない。
                context.route("**/*", lambda route: route.continue_() if route.request.url.startswith((base, "data:", "blob:")) else route.abort())
                page = context.new_page()
                for name in PAGES:
                    js_errors = []
                    handler = lambda exc: js_errors.append(str(exc))
                    page.on("pageerror", handler)
                    try:
                        response = page.goto(base + name, wait_until="domcontentloaded", timeout=30000)
                        page.evaluate("""async () => {
                            const images = [...document.querySelectorAll('main img')];
                            images.forEach(i => i.loading = 'eager');
                            await Promise.race([Promise.allSettled(images.map(i => i.decode())), new Promise(r => setTimeout(r, 15000))]);
                        }""")
                        metrics = page.evaluate("""() => ({
                            viewport: innerWidth,
                            pageWidth: document.documentElement.scrollWidth,
                            images: document.querySelectorAll('main img').length,
                            mathContainers: document.querySelectorAll('main mjx-container').length,
                            brokenImages: [...document.querySelectorAll('main img')].filter(i => !i.complete || !i.naturalWidth).map(i => i.getAttribute('src')),
                            overflow: [...document.querySelectorAll('main img, main table, main pre, main mjx-container')].filter(e => e.getBoundingClientRect().right > innerWidth + 2).map(e => ({tag:e.tagName, id:e.id, src:e.getAttribute('src')}))
                        })""")
                        results.append({"page":name, "width":width, "http":response.status if response else None, "metrics":metrics, "js_errors":js_errors})
                        if name in sample or metrics["brokenImages"] or metrics["pageWidth"] > width + 2:
                            page.screenshot(path=str(OUT / f"html-{width}-{Path(name).stem}.png"))
                        if name in sample and width in (390,1280):
                            for i, figure in enumerate(page.locator("main figure").all()):
                                if "11_" in name and any(x in figure.inner_text() for x in ("図 11.10", "図 11.11", "図11.10", "図11.11")):
                                    figure.screenshot(path=str(OUT / f"html-{width}-11-figure-{i+1:02d}.png"))
                    except Exception as exc:
                        errors.append({"page":name, "width":width, "error":str(exc)})
                    finally:
                        page.remove_listener("pageerror", handler)
                context.close()
            browser.close()
    except Exception as exc:
        errors.append({"error":str(exc)})
    finally:
        server.shutdown()
        (OUT / "html_browser.json").write_text(json.dumps({"results":results,"errors":errors,"visual_review":"NOT PERFORMED","external_requests":"BLOCKED FOR LOCAL DIAGNOSTICS", "mathjax_note":"CDN blocked; math typesetting not validated"}, ensure_ascii=False, indent=2), encoding="utf-8")
    bad = [r for r in results if r["http"] != 200 or r["metrics"]["brokenImages"]]
    overflow = [r for r in results if r["metrics"]["pageWidth"] > r["width"] + 2 or r["metrics"]["overflow"]]
    print(f"Browser pages: {len(results)}/{3*len(PAGES)}; failed load/image: {len(bad)}; overflow candidates: {len(overflow)}; exceptions: {len(errors)}")
    if bad or errors or len(results) != 3*len(PAGES):
        raise SystemExit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--browser", action="store_true")
    args = parser.parse_args()
    static_check()
    if args.browser:
        browser_check()
