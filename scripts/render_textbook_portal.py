"""公開カタログを静的HTMLへ変換し、配置済み全教科書のリンクを検査する。"""
import argparse
import html
import json
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
COLORS={"indigo","teal","navy","blue","violet"}

def esc(value):
    return html.escape(str(value),quote=True)

def render(site, catalog_path=ROOT/"textbook_portal/catalog.json"):
    site=Path(site)
    books=json.loads(Path(catalog_path).read_text(encoding="utf-8"))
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

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("site",type=Path)
    render(parser.parse_args().site)
