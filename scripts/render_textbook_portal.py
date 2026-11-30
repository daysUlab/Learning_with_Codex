"""公開カタログを静的HTMLへ変換し、配置済み全教科書のリンクを検査する。"""
import argparse
import html
from html.parser import HTMLParser
import posixpath
import json
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
COLORS={"indigo","teal","navy","blue","violet"}

def esc(value):
    return html.escape(str(value),quote=True)

class MainLocator(HTMLParser):
    """生成HTMLを再シリアライズせず、mainの開始位置だけを取得する。"""
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.position = None
        self.links = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "main" and self.position is None:
            line, col = self.getpos()
            self.position = (line, col, len(self.get_starttag_text()))
        if tag == "a" and attrs.get("data-textbook-portal") == "back":
            self.links.append(attrs.get("href"))

def add_portal_links(site, books):
    """各冊の全main付きページとQFT旧URLへ、相対URLの戻りリンクを追加。"""
    entries = {site / b["html"] / "index.html" for b in books}
    count = 0
    for page in sorted(site.rglob("*.html")):
        if page == site / "index.html":
            continue
        source = page.read_text(encoding="utf-8")
        parser = MainLocator()
        parser.feed(source)
        if parser.position is None:
            if page in entries:
                raise ValueError("教科書入口にmainがない: " + str(page))
            continue  # リダイレクトや補助HTMLには追加しない
        href = posixpath.relpath("index.html", page.relative_to(site).parent.as_posix())
        if (page.parent / href).resolve() != (site / "index.html").resolve():
            raise ValueError("教科書ライブラリへの相対リンク不正: " + str(page))
        if parser.links:
            if parser.links != [href]:
                raise ValueError("教科書ライブラリへのリンク重複・不正: " + str(page))
        else:
            line, col, length = parser.position
            offset = sum(len(x) for x in source.splitlines(keepends=True)[:line-1]) + col + length
            nav = (
                '\n<nav aria-label="教科書ライブラリ" style="margin:0 0 1rem;font-size:.9rem;">'
                f'<a data-textbook-portal="back" href="{esc(href)}">← 教科書ライブラリへ戻る</a>'
                '</nav>\n'
            )
            page.write_text(source[:offset] + nav + source[offset:], encoding="utf-8")
        count += 1
    if count < len(entries):
        raise ValueError("教科書ライブラリへのリンク追加対象不足")
    print(f"教科書ライブラリへの戻りリンク: {count}ページ")

def render(site, catalog_path=ROOT/"textbook_portal/catalog"):
    site=Path(site)
    catalog_path=Path(catalog_path)
    books=([json.loads(f.read_text(encoding="utf-8")) for f in sorted(catalog_path.glob("*.json"))]
           if catalog_path.is_dir() else json.loads(catalog_path.read_text(encoding="utf-8")))
    versions=json.loads((site/"textbook-versions.json").read_text(encoding="utf-8"))
    from publish_textbooks import BOOKS
    expected={(group,("qft" if group=="qft" else sub)+"/",
               ("qft" if group=="qft" else sub)+"/"+pdf)
              for group,(_,_,parts) in BOOKS.items() for _,sub,pdf in parts}
    actual={(b["group"],b["html"],b["pdf"]) for b in books}
    if actual!=expected or len(books)!=len(expected):
        raise ValueError("カタログと公開教科書の構成が一致しない")
    seen=set()
    for b in books:
        if not re.fullmatch(r"[a-z0-9-]+",b["id"]) or b["id"] in seen or b["color"] not in COLORS:
            raise ValueError("カタログID・配色不正")
        seen.add(b["id"])
        for path in (b["html"]+"index.html",b["pdf"]):
            if not (site/path).is_file() or not (site/path).stat().st_size:
                raise ValueError("カタログのリンク先がない: "+path)
    categories=list(dict.fromkeys(b["category"] for b in books))
    options='<option value="">すべての分野</option>'+''.join(
        f'<option value="{esc(c)}">{esc(c)}</option>' for c in categories)
    cards=[]
    for b in books:
        v=versions["books"][b["group"]]
        version=v["source_sha"][:12]
        state="旧版保持中" if v["status"]=="fallback" else b["status"]
        topics=''.join(f'<span class="topic">{esc(t)}</span>' for t in b["topics"])
        search=" ".join([b["title"],b["subtitle"],b["description"],b["category"],b["series"],b["level"],*b["topics"]])
        cards.append(f"""<article class="book" data-category="{esc(b['category'])}" data-search="{esc(search)}">
  <a class="cover {esc(b['color'])}" href="{esc(b['html'])}" aria-label="{esc(b['title'])}を読む">
    <span class="series">{esc(b['series'])}</span><span class="motif" aria-hidden="true">{esc(b['motif'])}</span>
    <span class="cover-foot">LEARNING WITH CODEX</span>
  </a>
  <div class="book-body">
    <div class="meta"><span>{esc(b['category'])}</span><span>{esc(state)}</span></div>
    <h2><a href="{esc(b['html'])}">{esc(b['title'])}</a></h2>
    <p class="subtitle">{esc(b['subtitle'])}</p>
    <p class="description">{esc(b['description'])}</p>
    <p class="level">{esc(b['level'])}</p>
    <div class="topics">{topics}</div>
    <div class="actions"><a class="read" href="{esc(b['html'])}">HTMLで読む</a><a class="pdf" href="{esc(b['pdf'])}">PDF</a></div>
    <p class="version">原稿版 <code>{esc(version)}</code></p>
  </div>
</article>""")
    template=(ROOT/"textbook_portal/index.template.html").read_text(encoding="utf-8")
    result=template.replace("{{COUNT}}",str(len(books))).replace("{{OPTIONS}}",options).replace("{{CARDS}}","\n".join(cards))
    # QFT旧indexだけは入口を置換する。旧章・PDFはassembleで保持する。
    (site/"index.html").write_text(result,encoding="utf-8")
    add_portal_links(site, books)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("site",type=Path)
    render(parser.parse_args().site)
