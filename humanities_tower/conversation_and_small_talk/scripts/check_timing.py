"""掲載表の時間差とSVGの横座標を独立計算。"""
from decimal import Decimal as D
from pathlib import Path
import xml.etree.ElementTree as ET
rows=[("859.203","860.728"),("860.330","860.722"),("860.958","861.880"),("862.322","864.244")]
rows=[(D(a),D(b)) for a,b in rows]
a,b=rows[:2]
assert min(a[1],b[1])-max(a[0],b[0]) == D("0.392")
assert rows[2][0]-a[1] == D("0.230")
root=ET.parse(Path(__file__).resolve().parents[1]/"figures/turn_timing.svg").getroot()
rects=[e for e in root.iter("{http://www.w3.org/2000/svg}rect") if "x" in e.attrib]
actual=sorted((D(e.get("x")),D(e.get("width"))) for e in rects)
expected=sorted((D(150)+(a-D(859))*80,(b-a)*80) for a,b in rows)
assert actual==expected,(actual,expected)
print("発話時間差と図の4区間の検算成功")
