"""教科書の独立ビルドと共通Pages組立。標準ライブラリとghのみ使用。"""
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import zipfile

BOOKS = {
    "qft": ("physics_tower/12_quantum_field_theory", "qft-book.yml",
            (("qft-book", "", "qft.pdf"),)),
    "logic": ("logic_tower/06_logic_and_analysis", "build_logic_book.yml",
              (("logic-book", "logic", "logic.pdf"),)),
    "cosmic": ("physics_tower/astrophysics_and_cosmology", "astrophysics-book.yml",
               (("cosmic-romance-book", "cosmic", "cosmic-romance.pdf"),
                ("cosmic-physics-book", "cosmic-physics", "cosmic-physics.pdf"))),
    "neutrino": ("physics_tower/neutrino_and_matter_origin", "neutrino-matter-book.yml",
                  (("neutrino-matter-book", "neutrino", "neutrino-matter.pdf"),)),
}
# 切替前に全5冊の公開・版確認まで成功したrun。期限切れなら通常ビルドへ。
SEED_RUN = "46251738352"
SEED_SHA = "15340d3a2f074d1b345616120ae27360fb60a800"
RESERVED = ("logic", "cosmic", "cosmic-physics", "neutrino",
            "textbook-version.txt", "textbook-versions.json")
ASSET = re.compile(r"bundle-([0-9a-f]{64})\.zip\Z")
SCHEMA = 1

def command(*args, capture=False):
    return subprocess.run(args, check=True, text=True,
                          stdout=subprocess.PIPE if capture else None).stdout

def fingerprint(book, sha):
    folder, workflow, _ = BOOKS[book]
    paths = (folder, ".github/workflows/" + workflow)
    value = command("git", "ls-tree", sha, "--", *paths, capture=True)
    if len(value.splitlines()) != len(paths):
        raise ValueError(f"入力パス不足: {book} {sha}")
    return hashlib.sha256(f"textbook-bundle-v{SCHEMA}\n{value}".encode()).hexdigest()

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

def tag(book):
    return "textbook-bundle-"+book

def assets(book):
    release = api("releases/tags/"+tag(book), missing_ok=True)
    if release is None:
        return []
    # ページネーションする。Release埋め込みのassets件数に依存しない。
    found = []
    for page in range(1, 1001):
        batch = api(f"releases/{release['id']}/assets?per_page=100&page={page}")
        found.extend(a for a in batch if ASSET.fullmatch(a["name"]) and a["state"]=="uploaded")
        if len(batch)<100:
            break
    else:
        raise RuntimeError("Release assetのページ上限")
    return sorted(found, key=lambda a:(a["created_at"],a["id"]), reverse=True)

def seed_books():
    run = api("actions/runs/"+SEED_RUN, missing_ok=True)
    if not run:
        return set()
    if (run["head_sha"]!=SEED_SHA or run["head_branch"]!="main" or
            run["event"]!="push" or run["conclusion"]!="success" or
            run["path"].split("@")[0]!=".github/workflows/build_qft_book.yml"):
        raise ValueError("初回再利用元の実行情報が一致しない")
    items = api(f"actions/runs/{SEED_RUN}/artifacts?per_page=100")["artifacts"]
    names = {a["name"] for a in items if not a["expired"]}
    return {b for b,(_,_,parts) in BOOKS.items()
            if all(name in names for name,_,_ in parts)}

def choose(key, names, seed_hash=None, seed_available=False, force=False):
    exact = f"bundle-{key}.zip"
    if not force and exact in names:
        return "snapshot"
    if not force and seed_available and seed_hash==key:
        return "seed"
    return "build"

# 全体CI失敗でも、main上の個別ビルド成功とartifactの存在を確認して再利用する。
RECOVERY_RUN = "46254819143"
JOB_NAMES = {"qft":"build / build", "logic":"logic / build",
             "cosmic":"cosmic / render", "neutrino":"neutrino / build"}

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
            if JOB_NAMES[b] in names and all(n in present for n,_,_ in parts)}

def verified_artifact_sources(sha, keys):
    # 直近main実行と既知の復旧元を調べる。PR生成物は採用しない。
    runs=api("actions/workflows/build_qft_book.yml/runs?branch=main&status=completed&per_page=20")["workflow_runs"]
    seen=set()
    candidates={b:[] for b in BOOKS}
    for run in runs+[api("actions/runs/"+r,missing_ok=True) for r in (RECOVERY_RUN,SEED_RUN)]:
        if not run or str(run["id"]) in seen:
            continue
        seen.add(str(run["id"]))
        if not trusted_run(run,sha):
            continue
        for b in successful_books(run["id"]):
            source=run["head_sha"]
            key=fingerprint(b,source)
            if not candidates[b] or (key==keys[b] and not any(c["key"]==key for c in candidates[b])):
                candidates[b].append(dict(run=str(run["id"]),sha=source,key=key))
        if all(any(c["key"]==keys[b] for c in candidates[b]) for b in BOOKS):
            break
    return candidates

def make_plan(sha, force=False):
    keys={b:fingerprint(b,sha) for b in BOOKS}
    candidates=verified_artifact_sources(sha,keys)
    plan={}
    for b,key in keys.items():
        names=[a["name"] for a in assets(b)]
        match=next((c for c in candidates[b] if c["key"]==key),None)
        mode=choose(key,names,match["key"] if match else None,bool(match),force)
        if mode=="seed":
            mode="artifact"
        plan[b]=dict(key=key,mode=mode,fallback=names,artifact=match,
                     fallback_artifact=candidates[b][0] if candidates[b] else None)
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

def pack(book, directory, archive, source, key):
    validate_site(book,directory)
    manifest = dict(schema=SCHEMA,book=book,source_sha=source,fingerprint=key)
    with zipfile.ZipFile(archive,"w",zipfile.ZIP_DEFLATED,allowZip64=True) as z:
        z.writestr("manifest.json",json.dumps(manifest,sort_keys=True))
        for p in sorted(Path(directory).rglob("*")):
            if p.is_file():
                z.write(p,"site/"+p.relative_to(directory).as_posix())
    return manifest

def unpack(book, archive, dest, key):
    with zipfile.ZipFile(archive) as z:
        names = set()
        for item in z.infolist():
            p = PurePosixPath(item.filename)
            if (p.is_absolute() or ".." in p.parts or "\\" in item.filename
                    or item.filename in names or stat.S_ISLNK(item.external_attr >> 16)
                    or not (item.filename=="manifest.json" or item.filename.startswith("site/"))):
                raise ValueError(f"不正なZIPエントリ: {item.filename}")
            names.add(item.filename)
        if z.testzip() is not None:
            raise ValueError("ZIP CRC不一致")
        manifest = json.loads(z.read("manifest.json"))
        if (manifest.get("schema")!=SCHEMA or manifest.get("book")!=book
                or manifest.get("fingerprint")!=key
                or not re.fullmatch(r"[0-9a-f]{40}",manifest.get("source_sha",""))
                or fingerprint(book,manifest["source_sha"])!=key):
            raise ValueError("生成物の出典・入力ハッシュ不一致")
        dest.mkdir(parents=True,exist_ok=False)
        for item in z.infolist():
            if item.filename.startswith("site/"):
                z.extract(item,dest)
    directory = dest/"site"
    validate_site(book,directory)
    return directory,manifest

def download_run(book, run, directory):
    directory.mkdir(parents=True,exist_ok=False)
    for artifact,sub,_ in BOOKS[book][2]:
        target = directory/sub
        target.mkdir(parents=True,exist_ok=True)
        command("gh","run","download",str(run),"--name",artifact,"--dir",str(target))
    validate_site(book,directory)

def fetch_snapshot(book, name, temp):
    work = Path(temp)/("download-"+book)
    work.mkdir()
    command("gh","release","download",tag(book),"--pattern",name,"--dir",str(work))
    return unpack(book,work/name,Path(temp)/("unpack-"+book),ASSET.fullmatch(name)[1])

def save_snapshot(book, archive, sha):
    # mainの成功ビルドまたは検証済みseedのみ。PRからは呼ばない。
    release = api("releases/tags/"+tag(book),missing_ok=True)
    if release is None:
        command("gh","release","create",tag(book),"--target",sha,"--prerelease",
                "--latest=false","--title",f"教科書公開用生成物: {book}",
                "--notes","入力ハッシュ別の検証済みHTML/PDF。公開の再利用用。")
    names = {a["name"] for a in assets(book)}
    if archive.name not in names:
        command("gh","release","upload",tag(book),str(archive))
    # 既存assetを上書きしない。履歴の削除は別途判断。

def stage_snapshot(book, archive, bundles):
    # 公開後の独立ジョブに渡す。Release APIにはここで書き込まない。
    if bundles is not None:
        target=Path(bundles)/book
        target.mkdir(parents=True,exist_ok=True)
        shutil.copy2(archive,target/archive.name)

def assemble(plan, results, sha, run, publish, site, bundles=None):
    site = Path(site)
    site.mkdir(exist_ok=False)
    versions = {}
    # QFTがルートなので先に組み立てる。
    for book,item in plan.items():
        with tempfile.TemporaryDirectory(prefix="textbook-") as tmp:
            temp=Path(tmp)
            mode=item["mode"]
            key=item["key"]
            status="current"
            if mode=="snapshot":
                directory,manifest=fetch_snapshot(book,f"bundle-{key}.zip",temp)
            elif mode=="artifact" or results[book]=="success":
                selected=item["artifact"] if mode=="artifact" else dict(run=run,sha=sha,key=key)
                source=selected["sha"]
                if selected["key"]!=key:
                    raise ValueError("artifactの入力ハッシュ不一致")
                directory=temp/"generated"
                download_run(book,selected["run"],directory)
                archive=temp/f"bundle-{key}.zip"
                manifest=pack(book,directory,archive,source,key)
                if publish:
                    stage_snapshot(book,archive,bundles)
            else:
                if not publish:
                    raise RuntimeError(f"PRビルド失敗: {book}")
                status="fallback"
                if item["fallback"]:
                    directory,manifest=fetch_snapshot(book,item["fallback"][0],temp)
                elif item["fallback_artifact"]:
                    selected=item["fallback_artifact"]
                    directory=temp/"generated"
                    download_run(book,selected["run"],directory)
                    old_key=selected["key"]
                    archive=temp/f"bundle-{old_key}.zip"
                    manifest=pack(book,directory,archive,selected["sha"],old_key)
                    stage_snapshot(book,archive,bundles)
                else:
                    raise RuntimeError(f"旧版がないため公開中止: {book}")
            if status=="current" and manifest["fingerprint"]!=key:
                raise ValueError(f"要求版不一致: {book}")
            shutil.copytree(directory,site,dirs_exist_ok=True)
            versions[book]=dict(manifest,requested_fingerprint=key,status=status,mode=mode)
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
        versions=assemble(plan,results,sha,os.environ["GITHUB_RUN_ID"],publish,Path("site"),Path("publication-bundles"))
        with open(os.environ["GITHUB_OUTPUT"],"a") as out:
            print("partial="+str(any(v["status"]=="fallback" for v in versions.values())).lower(),file=out)
            print("bundles="+str(Path("publication-bundles").is_dir()).lower(),file=out)
        print(json.dumps(versions,indent=2))
    elif action=="save":
        if os.environ["GITHUB_REF"]!="refs/heads/main" or os.environ["GITHUB_EVENT_NAME"]=="pull_request":
            raise RuntimeError("main以外のRelease更新は禁止")
        for book in BOOKS:
            for archive in sorted((Path("publication-bundles")/book).glob("bundle-*.zip")):
                match=ASSET.fullmatch(archive.name)
                if not match:
                    raise ValueError("不正な保存ファイル名")
                with tempfile.TemporaryDirectory() as tmp:
                    _,manifest=unpack(book,archive,Path(tmp)/"verified",match[1])
                    save_snapshot(book,archive,manifest["source_sha"])
    else:
        raise ValueError(action)

if __name__=="__main__":
    main()
