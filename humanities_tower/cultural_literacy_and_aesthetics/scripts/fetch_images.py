"""Commons優先・明示した旧Met例外のみ。権利不明や取得不可は停止。"""
import hashlib
import html
import io
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode, urlparse
from urllib.request import Request, urlopen
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
UA = "LearningWithCodex/1.0 (https://github.com/daysUlab/Learning_with_Codex; educational textbook)"
API = "https://commons.wikimedia.org/w/api.php"
def get(url):
    for attempt in range(3):
        try:
            with urlopen(Request(url, headers={"User-Agent":UA}), timeout=60) as r:
                return r.read()
        except Exception:
            if attempt == 2:
                raise
            time.sleep(3 ** attempt)

def plain(s):
    return html.unescape(re.sub(r"<[^>]+>", " ", str(s))).strip()

def commons(item):
    params={"action":"query","format":"json","formatversion":"2","redirects":"1",
            "titles":item["commons_file"],"prop":"imageinfo",
            "iiprop":"url|extmetadata|sha1|timestamp|mime|size","iiextmetadatalanguage":"en"}
    data=json.loads(get(API+"?"+urlencode(params)))
    pages=data.get("query",{}).get("pages",[])
    if len(pages)!=1 or pages[0].get("missing") or not pages[0].get("imageinfo"):
        raise ValueError("Commons file not found")
    page=pages[0]
    info=page["imageinfo"][0]
    meta=info.get("extmetadata",{})
    def val(k):
        return plain(meta.get(k,{}).get("value",""))
    license_name=val("LicenseShortName")
    license_code=val("License")
    norm=license_name.casefold()
    code=license_code.casefold()
    valid=norm in {"public domain","public domain mark","cc0","cc0 1.0","cc-zero"} or code in {"pd","pd-art","cc-zero","cc0"}
    if not valid or val("AttributionRequired").casefold()=="true" or val("Restrictions") or not license_name:
        raise ValueError(f"Unsupported/restricted license: {license_name} / {license_code} / {val('Restrictions')}")
    url=info.get("url","")
    if urlparse(url).scheme!="https" or urlparse(url).hostname!="upload.wikimedia.org":
        raise ValueError("Unexpected Commons image host")
    return url,{"canonical_file":page["title"],"canonical_page":info.get("descriptionurl"),
                "license_name":license_name,"license_code":license_code,"license_url":val("LicenseUrl"),
                "image_author":val("Artist"),"image_credit":val("Credit"),"image_description":val("ImageDescription"),
                "commons_sha1":info.get("sha1"),"image_timestamp":info.get("timestamp"),
                "attribution_required":val("AttributionRequired")}

def met_legacy(item):
    if item.get("source")!="met_legacy" or not item.get("migration"):
        raise ValueError("Unapproved legacy source")
    meta=json.loads(get(item["api"]))
    if meta.get("objectID")!=item["id"] or meta.get("isPublicDomain") is not True:
        raise ValueError("ID or rights mismatch")
    expected=item.get("expected_title")
    if expected and expected.casefold() not in meta.get("title","").casefold():
        raise ValueError("Title mismatch")
    url=meta.get("primaryImage") or meta.get("primaryImageSmall")
    if not url or not url.startswith("https://"):
        raise ValueError("No image")
    return url,{"license_name":"CC0","license_url":"https://creativecommons.org/publicdomain/zero/1.0/",
                "official_title":meta.get("title"),"official_artist":meta.get("artistDisplayName"),
                "credit_line":meta.get("creditLine"),"object_number":meta.get("accessionNumber")}

def main():
    items=json.loads((ROOT/"research/figures.json").read_text())
    log,errors=[],[]
    for item in items:
        try:
            source=item["source"]
            if source not in {"commons","met_legacy"}:
                raise ValueError("Unknown source")
            url,metadata=commons(item) if source=="commons" else met_legacy(item)
            raw=get(url)
            image=Image.open(io.BytesIO(raw))
            image.load()
            if min(image.size)<300:
                raise ValueError("Image too small")
            image.thumbnail((2200,2200))
            path=ROOT/item["image_path"]
            path.parent.mkdir(parents=True,exist_ok=True)
            image.convert("RGB").save(path,quality=93)
            log.append({**item,**metadata,"source_image_url":url,"source_sha256":hashlib.sha256(raw).hexdigest(),
                        "local_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
                        "retrieved_at":datetime.now(timezone.utc).isoformat(),"size":image.size})
            print(f"OK {item['slug']} {source} {metadata['license_name']}",flush=True)
        except Exception as exc:
            errors.append({"slug":item["slug"],"source":item["source"],"error":str(exc)})
            print(f"FAIL {item['slug']} {exc}",flush=True)
        if item["source"]=="commons":
            time.sleep(1)
    (ROOT/"research/retrieved.json").write_text(json.dumps(log,ensure_ascii=False,indent=2)+"\n")
    (ROOT/"research/retrieval_errors.json").write_text(json.dumps(errors,ensure_ascii=False,indent=2)+"\n")
    print(f"{len(log)}/{len(items)} images acquired; {len(errors)} errors",flush=True)
    if errors:
        raise SystemExit(1)
if __name__=="__main__":
    main()
