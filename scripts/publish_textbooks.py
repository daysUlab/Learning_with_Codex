"""教科書の独立ビルドと共通Pages組立。標準ライブラリとghのみ使用。"""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.request import Request, urlopen
from urllib.error import HTTPError

BOOKS = {
    "qft": ("physics_tower/12_quantum_field_theory", "qft-book.yml",
            (("qft-book", "", "qft.pdf"),)),
    "logic": ("logic_tower/06_logic_and_analysis", "build_logic_book.yml",
              (("logic-book", "logic", "logic.pdf"),)),
    "cosmic": ("physics_tower/astrophysics_and_cosmology/volume_1", "astrophysics-book.yml",
               (("cosmic-romance-book", "cosmic", "cosmic-romance.pdf"),)),
    "cosmic_physics": ("physics_tower/astrophysics_and_cosmology/volume_2", "cosmic-physics-book.yml",
                       (("cosmic-physics-book", "cosmic-physics", "cosmic-physics.pdf"),)),
    "neutrino": ("physics_tower/neutrino_and_matter_origin", "neutrino-matter-book.yml",
                  (("neutrino-matter-book", "neutrino", "neutrino-matter.pdf"),)),
    "decision": ("math_tower/everyday_decision_optimization", "everyday-decision-book.yml",
                 (("everyday-decision-book", "decision", "everyday-decision.pdf"),)),
    "database": ("db_tower/05_database_theory", "database-theory-book.yml",
                 (("database-theory-book", "database-theory", "database-theory.pdf"),)),
    "culture": ("humanities_tower/cultural_literacy_and_aesthetics", "cultural-literacy-book.yml",
                 (("cultural-literacy-book", "culture", "cultural-literacy.pdf"),)),
    "conversation": ("humanities_tower/conversation_and_small_talk", "conversation-book.yml",
                     (("conversation-book", "conversation", "conversation-and-small-talk.pdf"),)),
    "lean_formal": ("logic_tower/07_lean_and_formal_mathematics", "lean-formal-mathematics-book.yml",
                    (("lean-formal-mathematics-book", "lean-formal-mathematics", "lean-formal-mathematics.pdf"),)),
    "manufacturing": ("industry_tower/manufacturing", "manufacturing-book.yml",
                    (("manufacturing-book", "manufacturing", "manufacturing.pdf"),)),
    "atg": ("math_tower/81_arithmetic_tensor_geometry", "atg-book.yml",
            (("atg-book", "atg", "arithmetic-tensor-geometry.pdf"),)),
}
# 切替前に全5冊の公開・版確認まで成功したrun。期限切れなら通常ビルドへ。
SEED_RUN = "46251738352"
SEED_SHA = "15340d3a2f074d1b345616120ae27360fb60a800"
RESERVED = ("qft", "logic", "cosmic", "cosmic-physics", "neutrino", "decision", "database-theory", "culture", "conversation", "lean-formal-mathematics",
            "manufacturing", "atg", "textbook-version.txt", "textbook-versions.json")

SCHEMA = 2
MANAGEMENT_FILES = {'README.md', 'SPEC.md', 'PROGRESS.md', 'REVIEW.md', 'DESIGN.md', 'PLAN.md', 'PUBLICATION.md'}

def command(*args, capture=False):
    return subprocess.run(args, check=True, text=True,
                          stdout=subprocess.PIPE if capture else None).stdout

def candidate_trigger_block(folder, workflow):
    return (
        "  pull_request:\n"
        "    types: [opened, reopened, ready_for_review, synchronize]\n"
        "    branches: [main]\n"
        "    paths:\n"
        f"      - '{folder}/**'\n"
        f"      - '.github/workflows/{workflow}'\n"
    )

CANDIDATE_GUARD = "    if: github.event_name != 'pull_request' || (github.event.pull_request.draft == false && github.event.pull_request.head.repo.full_name == github.repository && startsWith(github.head_ref, 'work-') && !startsWith(github.head_ref, 'work-publication-'))\n"
CANDIDATE_CHECKOUT = "      - uses: actions/checkout@v4\n        with:\n          ref: ${{ github.event_name == 'pull_request' && github.event.pull_request.head.sha || github.sha }}\n      - name: 公開候補の原稿コミット確認\n        if: github.event_name == 'pull_request'\n        env:\n          CANDIDATE_SHA: ${{ github.event.pull_request.head.sha }}\n        run: |\n          set -euo pipefail\n          test \"$(git rev-parse HEAD)\" = \"$CANDIDATE_SHA\"\n          workflow=\"${GITHUB_WORKFLOW_REF#\"$GITHUB_REPOSITORY/\"}\"\n          workflow=\"${workflow%@*}\"\n          case \"$workflow\" in .github/workflows/*.yml) ;; *) exit 1;; esac\n          git fetch --no-tags --depth=1 origin \"$GITHUB_SHA\"\n          git diff --exit-code \"$CANDIDATE_SHA\" \"$GITHUB_SHA\" -- \"$workflow\"\n"
CANDIDATE_STEP = "公開候補の原稿コミット確認"

def canonical_workflow(content, folder, workflow):
    """起動・head確認だけの既知の追加を厳密に除外。ビルド手順変更は保持。"""
    trigger = candidate_trigger_block(folder, workflow)
    if all(content.count(block) == 1 for block in (trigger, CANDIDATE_GUARD, CANDIDATE_CHECKOUT)):
        return (content.replace(trigger, "", 1)
                .replace(CANDIDATE_GUARD, "", 1)
                .replace(CANDIDATE_CHECKOUT, "      - uses: actions/checkout@v4\n", 1))
    return content

def workflow_fingerprint_line(sha, path, folder, workflow, line):
    content = command("git", "show", f"{sha}:{path}", capture=True)
    normalized = canonical_workflow(content, folder, workflow)
    if normalized == content:
        return line
    data = normalized.encode("utf-8")
    blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\x00" + data).hexdigest()
    # git ls-treeのモード・パスはそのまま保持する。
    return re.sub(r"(?<= blob )[0-9a-f]{40}(?=\t)", blob, line, count=1)

def fingerprint(book, sha):
    folder, workflow, _ = BOOKS[book]
    workflow_path = ".github/workflows/" + workflow
    if book == "cosmic_physics" and not command("git", "ls-tree", sha, "--", workflow_path, capture=True).strip():
        # 移行前の二巻一括成果物を旧版保持に限り検証できるようにする。
        workflow_path = ".github/workflows/astrophysics-book.yml"
    source = command("git", "ls-tree", "-r", sha, "--", folder, capture=True)
    build = command("git", "ls-tree", sha, "--", workflow_path, capture=True)
    if not source.strip() or not build.strip():
        raise ValueError(f"入力パス不足: {book} {sha}")
    # 直接の管理文書だけを除外。原稿、図、設定、コードはすべて対象。
    excluded = {folder + "/" + name for name in MANAGEMENT_FILES}
    entries = [line for line in source.splitlines() if line.split("\t", 1)[-1] not in excluded]
    build = workflow_fingerprint_line(sha, workflow_path, folder, workflow, build)
    value = "\n".join(entries) + "\n" + build
    return hashlib.sha256(f"textbook-bundle-v{SCHEMA}\\n{value}".encode()).hexdigest()

def api(path, missing_ok=False):
    url = os.environ.get("GITHUB_API_URL", "https://api.github.com")
    req = Request(f"{url}/repos/{os.environ['GITHUB_REPOSITORY']}/{path}",
                  headers={"Authorization": "Bearer "+os.environ["GH_TOKEN"],
                           "Accept": "application/vnd.github+json"})
    try:
        with urlopen(req, timeout=45) as response:
            return json.load(response)
    except HTTPError as exc:
        if exc.code == 404 and missing_ok:
            return None
        raise

def choose(key, candidate, force=False):
    return "artifact" if not force and candidate and candidate["key"]==key else "build"

# 全体CI失敗でも、main上の個別ビルド成功とartifactの存在を確認して再利用する。
RECOVERY_RUN = "46254819143"
JOB_NAMES = {"qft":"build / build", "logic":"logic / build",
             "cosmic":"cosmic / render", "cosmic_physics":"cosmic_physics / render", "neutrino":"neutrino / build",
             "decision":"decision / build", "database":"database / build", "culture":"culture / build", "conversation":"conversation / build", "lean_formal":"lean_formal / build", "manufacturing":"manufacturing / build", "atg":"atg / build"}

def trusted_run(run, sha):
    source=run.get("head_sha","")
    return (run.get("status")=="completed" and run.get("head_branch")=="main"
            and run.get("event") in ("push","workflow_dispatch")
            and run.get("path","").split("@")[0]==".github/workflows/build_qft_book.yml"
            and re.fullmatch(r"[0-9a-f]{40}",source)
            and subprocess.run(["git","merge-base","--is-ancestor",source,sha],
                               stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode==0)

def successful_books(run_id):
    jobs=api(f"actions/runs/{run_id}/jobs?filter=latest&per_page=100")["jobs"]
    names={j["name"] for j in jobs if j["conclusion"]=="success"}
    items=api(f"actions/runs/{run_id}/artifacts?per_page=100")["artifacts"]
    present={a["name"] for a in items if not a["expired"]}
    return {b for b,(_,_,parts) in BOOKS.items()
            if (JOB_NAMES[b] in names or (b=="cosmic_physics" and "cosmic / render" in names))
            and all(n in present for n,_,_ in parts)}

def ancestor(source, sha):
    return bool(re.fullmatch(r"[0-9a-f]{40}", source or "") and
                subprocess.run(["git", "merge-base", "--is-ancestor", source, sha],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0)

def trusted_candidate(run, book, sha):
    """同一repoの公開候補。mainへ取り込まれた実コミットを要求。"""
    repo = os.environ.get("GITHUB_REPOSITORY")
    return bool(repo and run.get("status") == "completed"
                and run.get("conclusion") == "success"
                and run.get("event") in ("workflow_dispatch", "pull_request")
                and (run.get("event") != "pull_request" or any(
                    pr.get("base", {}).get("ref") == "main" and
                    pr.get("head", {}).get("ref") == run.get("head_branch")
                    for pr in run.get("pull_requests", [])))
                and run.get("head_branch", "").startswith("work-")
                and (run.get("head_repository") or {}).get("full_name") == repo
                and (run.get("repository") or {}).get("full_name") == repo
                and run.get("path", "").split("@")[0] == ".github/workflows/" + BOOKS[book][1]
                and ancestor(run.get("head_sha"), sha))

def candidate_artifact(run, book, sha, key):
    if not trusted_candidate(run, book, sha):
        return None
    source = run["head_sha"]
    if fingerprint(book, source) != key:
        return None
    jobs = api(f"actions/runs/{run['id']}/jobs?filter=latest&per_page=100")["jobs"]
    expected = "render" if book in ("cosmic", "cosmic_physics") else "build"
    successful = [j for j in jobs if j["name"] == expected and j["conclusion"] == "success"]
    if not successful:
        return None
    if run.get("event") == "pull_request" and not any(
            s.get("name") == CANDIDATE_STEP and s.get("conclusion") == "success"
            for j in successful for s in j.get("steps", [])):
        return None
    items = api(f"actions/runs/{run['id']}/artifacts?per_page=100")["artifacts"]
    present = {a["name"] for a in items if not a["expired"]}
    if not all(n in present for n, _, _ in BOOKS[book][2]):
        return None
    return dict(run=str(run["id"]), sha=source, key=key, origin="candidate")

def published_records():
    """公開manifestは探索のヒント。信頼判定はGitHub APIとGitで別途行う。"""
    if os.environ.get("GITHUB_REPOSITORY") != "daysUlab/Learning_with_Codex":
        return {}
    try:
        with urlopen("https://daysulab.github.io/Learning_with_Codex/textbook-versions.json", timeout=10) as response:
            books = json.load(response)["books"]
        return {b: v for b, v in books.items() if isinstance(v, dict)
                and str(v.get("artifact_run", "")).isdigit()}
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return {}

def published_candidate(run, book, sha, record):
    """一度公開された候補は、公開済み版の保持に再利用できる。"""
    if not record or record.get("status") not in ("current", "fallback"):
        return None
    if record.get("source_sha") != run.get("head_sha") or str(record.get("artifact_run")) != str(run.get("id")):
        return None
    if not trusted_candidate(run, book, sha):
        return None
    key = fingerprint(book, run["head_sha"])
    if record.get("fingerprint") != key:
        return None
    selected = candidate_artifact(run, book, sha, key)
    if selected:
        selected["origin"] = "published_candidate"
    return selected

def verified_artifact_sources(sha, keys):
    runs=api("actions/workflows/build_qft_book.yml/runs?branch=main&status=completed&per_page=100")["workflow_runs"]
    # 最新公開manifestを優先し、履歴も探索。候補版はfallbackに使わない。
    records=published_records()
    hints=[api("actions/runs/"+r,missing_ok=True) for r in dict.fromkeys(str(v["artifact_run"]) for v in records.values())]
    seen=set()
    candidates={b:[] for b in BOOKS}
    for run in hints:
        if run:
            for b in BOOKS:
                selected=published_candidate(run,b,sha,records.get(b))
                if selected:
                    candidates[b].append(selected)
    for run in hints+runs+[api("actions/runs/"+r,missing_ok=True) for r in (RECOVERY_RUN,SEED_RUN)]:
        if not run or str(run["id"]) in seen:
            continue
        seen.add(str(run["id"]))
        if not trusted_run(run,sha):
            continue
        for b in successful_books(run["id"]):
            source=run["head_sha"]
            try:
                key=fingerprint(b,source)
            except (ValueError, subprocess.CalledProcessError):
                continue
            if not candidates[b] or (key==keys[b] and not any(c["key"]==key for c in candidates[b])):
                candidates[b].append(dict(run=str(run["id"]),sha=source,key=key,origin="main"))
        if all(any(c["key"]==keys[b] for c in candidates[b]) for b in BOOKS):
            break
    # mainで一致する版がない教材だけ、成功したPR/手動候補を探索。
    for b in BOOKS:
        if any(c["key"]==keys[b] for c in candidates[b]):
            continue
        workflow=BOOKS[b][1]
        for event in ("pull_request", "workflow_dispatch"):
            listing=api(f"actions/workflows/{workflow}/runs?event={event}&status=success&per_page=100",missing_ok=True)
            for run in (listing or {}).get("workflow_runs", []):
                selected=candidate_artifact(run,b,sha,keys[b])
                if selected:
                    candidates[b].append(selected)
                    break
            if any(c["key"] == keys[b] for c in candidates[b]):
                break
    return candidates

def make_plan(sha, force=False):
    keys={b:fingerprint(b,sha) for b in BOOKS}
    candidates=verified_artifact_sources(sha,keys)
    plan={}
    for b,key in keys.items():
        match=next((c for c in candidates[b] if c["key"]==key),None)
        mode=choose(key,match,force)
        plan[b]=dict(key=key,mode=mode,artifact=match,
                     fallback_artifact=next((c for c in candidates[b] if c.get("origin") != "candidate"), None))
    return plan

def validate_site(book, directory):
    directory = Path(directory)
    if not directory.is_dir():
        raise ValueError(f"生成物なし: {book}")
    for _,sub,pdf in BOOKS[book][2]:
        base = directory/sub
        for f in (base/"index.html", base/pdf):
            if not f.is_file() or not f.stat().st_size:
                raise ValueError(f"生成物なし: {f}")
        with (base/pdf).open("rb") as f:
            if f.read(5)!=b"%PDF-":
                raise ValueError(f"PDF不正: {base/pdf}")
    for p in directory.rglob("*"):
        if p.is_symlink():
            raise ValueError(f"symlink不可: {p}")
    if book=="qft":
        for name in RESERVED:
            if (directory/name).exists():
                raise ValueError(f"QFTルート衝突: {name}")
    else:
        allowed = {sub for _,sub,_ in BOOKS[book][2]}
        if {p.name for p in directory.iterdir()}!=allowed:
            raise ValueError(f"想定外のルート: {book}")

def download_run(book, run, directory):
    directory.mkdir(parents=True,exist_ok=False)
    for artifact,sub,_ in BOOKS[book][2]:
        target = directory/sub
        target.mkdir(parents=True,exist_ok=True)
        command("gh","run","download",str(run),"--name",artifact,"--dir",str(target))
    validate_site(book,directory)

def assemble(plan, results, sha, run, publish, site):
    site = Path(site)
    site.mkdir(exist_ok=False)
    versions = {}
    # QFTの旧章/PDFリンクを残し、専用入口用のコピーも配置する。
    for book,item in plan.items():
        with tempfile.TemporaryDirectory(prefix="textbook-") as tmp:
            temp=Path(tmp)
            mode=item["mode"]
            key=item["key"]
            status="current"
            if mode=="artifact" or results[book]=="success":
                selected=item["artifact"] if mode=="artifact" else dict(run=run,sha=sha,key=key)
                if selected["key"]!=key:
                    raise ValueError("artifactの入力ハッシュ不一致")
            else:
                if not publish:
                    raise RuntimeError(f"PRビルド失敗: {book}")
                status="fallback"
                selected=item["fallback_artifact"]
                if not selected:
                    raise RuntimeError(f"旧版がないため公開中止: {book}")
            directory=temp/"generated"
            download_run(book,selected["run"],directory)
            if fingerprint(book,selected["sha"])!=selected["key"]:
                raise ValueError("生成物の出典ハッシュ不一致")
            manifest=dict(schema=SCHEMA,book=book,source_sha=selected["sha"],
                          fingerprint=selected["key"],artifact_run=selected["run"])
            if status=="current" and manifest["fingerprint"]!=key:
                raise ValueError(f"要求版不一致: {book}")
            shutil.copytree(directory,site,dirs_exist_ok=True)
            if book=="qft":
                shutil.copytree(directory,site/"qft")
            versions[book]=dict(manifest,requested_fingerprint=key,status=status,mode=mode,origin=selected.get("origin","main"))
    for _,_,parts in BOOKS.values():
        for _,sub,pdf in parts:
            for p in (site/sub/"index.html",site/sub/pdf):
                if not p.is_file() or not p.stat().st_size:
                    raise ValueError(f"統合生成物なし: {p}")
    (site/"textbook-version.txt").write_text(sha+"\n")
    (site/"textbook-versions.json").write_text(json.dumps(
        dict(requested_commit=sha,books=versions),ensure_ascii=False,indent=2)+"\n")
    return versions

def main():
    action=sys.argv[1]
    sha=os.environ["GITHUB_SHA"]
    if action=="plan":
        plan=make_plan(sha,os.environ.get("FORCE_REBUILD")=="true")
        Path("publication-plan.json").write_text(json.dumps(plan,indent=2))
        with open(os.environ["GITHUB_OUTPUT"],"a") as out:
            for b,item in plan.items():
                print(f"{b}={item['mode']}",file=out)
        print(json.dumps(plan,indent=2))
    elif action=="assemble":
        plan=json.loads(Path("publication-plan.json").read_text())
        results={b:os.environ[b.upper()+"_RESULT"] for b in BOOKS}
        publish=os.environ["GITHUB_REF"]=="refs/heads/main" and os.environ["GITHUB_EVENT_NAME"]!="pull_request"
        versions=assemble(plan,results,sha,os.environ["GITHUB_RUN_ID"],publish,Path("site"))
        with open(os.environ["GITHUB_OUTPUT"],"a") as out:
            print("partial="+str(any(v["status"]=="fallback" for v in versions.values())).lower(),file=out)
        print(json.dumps(versions,indent=2))
    else:
        raise ValueError(action)

if __name__=="__main__":
    main()
