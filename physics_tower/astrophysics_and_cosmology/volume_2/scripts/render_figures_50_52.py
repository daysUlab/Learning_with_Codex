"""第50〜52章の座標データから図版を再生成する。"""
import json
from render_figures_35_37 import root, make
if __name__=="__main__":
    for name,f in json.loads((root/"scripts/figures_50_52.json").read_text(encoding="utf-8")).items():
        (root/"figures"/name).write_text(make(f),encoding="utf-8")
