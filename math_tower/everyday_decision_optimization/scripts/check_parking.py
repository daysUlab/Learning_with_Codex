from pathlib import Path
import json
import subprocess
root=Path(__file__).resolve().parents[1]/'research'/'parking'
for name,n in [('simulation_v2',266),('sensitivity_v2',189)]:
    actual=json.loads(subprocess.check_output(['node',str(root/(name+'.js'))],text=True))
    expected=json.loads((root/(name+'.json')).read_text())
    assert len(expected)==n and actual.keys()==expected.keys(),name
    for key,value in expected.items():
        assert actual[key]==value,(name,key)
print('駐車実験672000戦略試行・全455集計一致')
