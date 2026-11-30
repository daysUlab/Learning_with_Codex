"""後編の図版参照検査とPDF目視レビュー用成果物の生成。"""
import csv
import re
import subprocess
import tempfile
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree
from PIL import Image, ImageDraw, ImageOps

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "_book"
OUT = ROOT / "_figure_review"
OUT.mkdir(exist_ok=True)
PDF = BOOK / "cosmic-physics.pdf"
REF = re.compile(r"\]\((\.\./figures/[^)]+)\)\s*\{#(fig-[\w-]+)")
CAPTION = re.compile(r"^\s*(?:図|Figure)\s*(\d+)\s*[:：]", re.M)

class ChapterHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.images = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "img" and attrs.get("src"):
            self.images.append(attrs["src"])

failures = []
rows = []
seen = Counter()
expected_captions = Counter()
sequence = {}
for chapter in sorted((ROOT / "chapters").glob("*.qmd")):
    refs = REF.findall(chapter.read_text(encoding="utf-8"))
    chapter_number = int(chapter.name.split("_", 1)[0])
    for i, (_, label) in enumerate(refs, 1):
        number = len(sequence) + 1
        sequence[number] = (chapter_number, i, label)
        expected_captions[number] += 1
    htmls = list(BOOK.rglob(chapter.stem + ".html"))
    if len(htmls) != 1:
        failures.append(f"{chapter.name}: expected one chapter HTML, found {len(htmls)}")
        continue
    html = htmls[0]
    parser = ChapterHTML()
    parser.feed(html.read_text(encoding="utf-8"))
    rendered = {}
    for src in parser.images:
        url = urlsplit(src)
        if not url.scheme and not url.netloc:
            p = (html.parent / unquote(url.path)).resolve()
            rendered.setdefault(p.name, []).append(p)
    for ref, label in refs:
        seen[label] += 1
        original = (chapter.parent / ref).resolve()
        issues = []
        if label not in parser.ids:
            issues.append("HTML figure ID missing")
        candidates = rendered.get(original.name, [])
        if not candidates:
            issues.append("HTML img reference missing")
        for p in [original, *candidates]:
            try:
                if not p.is_file():
                    raise ValueError("file missing")
                if p.suffix.lower() == ".svg":
                    ElementTree.parse(p)
                    if b"Official image unavailable in this build" in p.read_bytes():
                        raise ValueError("unavailable placeholder")
                else:
                    with Image.open(p) as image:
                        image.verify()
                    with Image.open(p) as image:
                        image.load()
            except Exception as exc:
                issues.append(f"{p.name}: {exc}")
        if issues:
            failures.append(f"{chapter.name} {label}: " + "; ".join(issues))
        rows.append([chapter.name, label, original.name, "external" if "external" in original.parts else "original", "FAIL" if issues else "PASS", "; ".join(issues)])
for label, count in seen.items():
    if count != 1:
        failures.append(f"{label}: duplicate source ID ({count})")
if not rows:
    failures.append("No source figure references detected")
with (OUT / "html_figures.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["chapter", "figure_id", "asset", "type", "status", "detail"])
    w.writerows(rows)

# PDFの図番号の完全性を必須検査する。文字抽出できない場合も原因を調査する。
pdftext = subprocess.check_output(["pdftotext", "-layout", str(PDF), "-"], text=True)
pages = pdftext.split("\f")
if pages and not pages[-1].strip():
    pages.pop()
actual_captions = Counter()
with (OUT / "pdf_caption_pages.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["pdf_page", "volume_figure", "chapter", "chapter_figure", "figure_id"])
    for n, page in enumerate(pages, 1):
        for match in CAPTION.finditer(page):
            number = int(match[1])
            w.writerow([n, number, *sequence.get(number, (None, None, None))])
            actual_captions[number] += 1
caption_issues = []
for number, count in sorted((expected_captions - actual_captions).items()):
    caption_issues.append(f"PDF caption missing: {number} ({count})")
for number, count in sorted((actual_captions - expected_captions).items()):
    caption_issues.append(f"PDF caption duplicate/unexpected: {number} ({count})")
failures.extend(caption_issues)
matched_captions = sum((actual_captions & expected_captions).values())
(OUT / "pdfimages.txt").write_bytes(subprocess.check_output(["pdfimages", "-list", str(PDF)]))
# 全PDFページを低解像度でレンダリングし、20ページごとの一覧にする。
# 図の正しさ・文字の判読性を自動判定したとは扱わない。
with tempfile.TemporaryDirectory() as tmp:
    prefix = Path(tmp) / "page"
    subprocess.run(["pdftoppm", "-r", "55", "-jpeg", str(PDF), str(prefix)], check=True)
    files = sorted(Path(tmp).glob("page-*.jpg"), key=lambda p: int(p.stem.split("-")[-1]))
    if len(files) != len(pages):
        failures.append(f"PDF page count mismatch: text={len(pages)}, render={len(files)}")
    if not files:
        failures.append("PDF rendered zero pages")
    for offset in range(0, len(files), 20):
        group = files[offset:offset + 20]
        sheet = Image.new("RGB", (5 * 340, 4 * 500), "white")
        draw = ImageDraw.Draw(sheet)
        for i, p in enumerate(group):
            with Image.open(p) as image:
                thumb = ImageOps.contain(image.convert("RGB"), (320, 465))
            x, y = (i % 5) * 340, (i // 5) * 500
            sheet.paste(thumb, (x + (340 - thumb.width) // 2, y + 25))
            draw.text((x + 8, y + 5), f"PDF page {offset + i + 1}", fill="black")
        sheet.save(OUT / f"pages_{offset+1:03d}_{offset+len(group):03d}.jpg", quality=82)
    # 過去に欠落した4図のキャプション候補ページを高解像度保存。
    targets = {(29, 4), (42, 5), (48, 3), (54, 4), (56, 5), (57, 3)}
    for n, page in enumerate(pages, 1):
        if any(sequence.get(int(m[1]), (None, None, None))[:2] in targets for m in CAPTION.finditer(page)):
            subprocess.run(["pdftoppm", "-f", str(n), "-l", str(n), "-r", "150", "-png", "-singlefile", str(PDF), str(OUT / f"priority_page_{n:03d}")], check=True)

counts = Counter(row[3] for row in rows)
summary = f"HTML figure references: {len(rows)} (external={counts['external']}, original={counts['original']})\nPDF captions: {matched_captions}/{sum(expected_captions.values())}\nPDF rendered pages: {len(files)}\nFailures: {len(failures)}\n" + "\n".join(failures) + "\nPDF visual review: NOT PERFORMED\n"
summary += "PDF caption numbering failures: " + str(len(caption_issues)) + "\n" + "\n".join(caption_issues) + "\n"
(OUT / "summary.txt").write_text(summary, encoding="utf-8")
print(summary)
if failures:
    raise SystemExit(1)
