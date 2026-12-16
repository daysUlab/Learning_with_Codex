"""作業ブランチの変更範囲だけ、TeXなしで原稿と数値を検査する。"""
import os
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
BOOKS={
    "physics_tower/12_quantum_field_theory": ["scripts/check.py"],
    "logic_tower/06_logic_and_analysis": ["scripts/check.py"],
    "physics_tower/astrophysics_and_cosmology/volume_2": ["scripts/check.py"],
    "physics_tower/neutrino_and_matter_origin": ["scripts/leptogenesis.py --output figures", "scripts/check.py"],
    "math_tower/everyday_decision_optimization": ["scripts/check.py", "scripts/check_parking.py"],
    "db_tower/05_database_theory": ["scripts/generate_figures.py", "scripts/check.py"],
    "humanities_tower/cultural_literacy_and_aesthetics": ["scripts/check.py"],
    "humanities_tower/conversation_and_small_talk": ["scripts/check.py"],
    "logic_tower/07_lean_and_formal_mathematics": ["scripts/check.py"],
    "industry_tower/manufacturing": ["scripts/check.py"],
}
def run(*args,cwd=ROOT):
    subprocess.run(args,cwd=cwd,check=True)

def main():
    before=os.environ.get("BEFORE_SHA","")
    if not before or set(before)=={"0"} or subprocess.run(["git","merge-base","--is-ancestor",before,"HEAD"],cwd=ROOT).returncode:
        before=subprocess.check_output(["git","merge-base","origin/main","HEAD"],cwd=ROOT,text=True).strip()
    paths=subprocess.check_output(["git","diff","--name-only",before,"HEAD"],cwd=ROOT,text=True).splitlines()
    common=any(p in ("scripts/check_textbook_sources.py",".github/workflows/textbook-source-check.yml") for p in paths)
    for folder, commands in BOOKS.items():
        if not (common or any(p.startswith(folder+"/") for p in paths)):
            continue
        base=ROOT/folder
        if not base.is_dir():
            continue
        if (base/"requirements.txt").is_file():
            run(sys.executable,"-m","pip","install","-r","requirements.txt",cwd=base)
        for command in commands:
            run(sys.executable,*command.split(),cwd=base)
        if folder == "db_tower/05_database_theory":
            run("git","diff","--exit-code","--","figures/",cwd=base)
    if common or any(p.startswith("physics_tower/astrophysics_and_cosmology/") for p in paths):
        run(sys.executable,"physics_tower/astrophysics_and_cosmology/scripts/check_cross_volume.py")
    if common or any(p.startswith(("scripts/","textbook_portal/",".github/workflows/")) for p in paths):
        run(sys.executable,"scripts/test_publish_textbooks.py")
    print("対象原稿の軽量検査完了（HTML/PDF生成なし）")
if __name__=="__main__":
    main()
