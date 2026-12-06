"""二巻の登録・巻末参照・章番号・図IDを検査。外部サイト到達性は別。"""
import re
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
URL="https://daysulab.github.io/Learning_with_Codex/"
chapters={}
for vol,nums in ((1,range(1,27)),(2,range(27,58))):
    root=ROOT/f"volume_{vol}"
    cfg=(root/"_quarto.yml").read_text(encoding="utf-8")
    registered=re.findall(r"(?m)^\s*- (chapters/\d+_[^\s]+\.qmd)\s*$",cfg)
    assert [int(Path(p).name.split("_")[0]) for p in registered]==list(nums)
    assert len(re.findall(r"(?m)^\s*- part:",cfg))==7
    assert set(registered)=={str(p.relative_to(root)) for p in (root/"chapters").glob("*.qmd")}
    for p in registered:
        path=root/p
        n=int(path.name.split("_")[0])
        chapters[n]=path
    appendices=["roadmap.qmd","glossary.qmd","references.qmd"]+(["formula_index.qmd"] if vol==2 else [])
    for p in appendices:
        assert p in cfg and (root/p).is_file()
assert len(chapters)==57
ids=[]
refs=Counter()
for n,p in chapters.items():
    body=p.read_text(encoding="utf-8")
    for ref in re.findall(r"第\s*(\d{1,2})\s*章",body):
        assert int(ref) in chapters,(p,ref)
        refs[n]+=1
    ids.extend(re.findall(r"\{#(fig-[\w-]+)",body))
assert len(set(ids))==len(ids),"duplicate figure ID"
for vol in (1,2):
    root=ROOT/f"volume_{vol}"
    for p in root.glob("*.qmd"):
        for ref in re.findall(r"\]\(([^)\s]+)\)",p.read_text(encoding="utf-8")):
            if ref.startswith(URL):
                name=ref[len(URL):]
                m=re.fullmatch(r"(cosmic|cosmic-physics)/chapters/(\d+_[\w]+)\.html",name)
                assert m,(p,ref)
                target=ROOT/("volume_1" if m[1]=="cosmic" else "volume_2")/"chapters"/(m[2]+".qmd")
                assert target.is_file(),(p,ref)
            elif ref.endswith(".qmd"):
                assert (p.parent/ref).is_file(),(p,ref)
    roadmap=(root/"roadmap.qmd").read_text(encoding="utf-8")
    for n in chapters:
        assert f"[第{n}章" in roadmap,(vol,n)
index=(ROOT/"volume_2/formula_index.qmd").read_text(encoding="utf-8")
assert [int(n) for n in re.findall(r"(?m)^## 第(\d+)章",index)]==list(range(27,58))
print(f"全57章・各7部・図ID {len(ids)}点・章番号参照 {sum(refs.values())}件・巻末参照を検査")
