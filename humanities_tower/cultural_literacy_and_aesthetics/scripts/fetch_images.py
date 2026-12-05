"""The Met Open Accessの実画像を取得する。取得失敗はビルドを止める。"""
import hashlib
import io
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
def get(url):
    for attempt in range(3):
        try:
            with urlopen(Request(url, headers={"User-Agent":"LearningWithCodex/1.0 (educational textbook)"}), timeout=60) as r:
                return r.read()
        except Exception:
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)

def main():
    items = json.loads((ROOT/"research/figures.json").read_text())
    log = []
    for item in items:
        meta = json.loads(get(item["api"]))
        if meta.get("objectID") != item["id"] or meta.get("isPublicDomain") is not True:
            raise ValueError(f"ID or rights mismatch: {item['id']}")
        expected = item.get("expected_title")
        if expected and expected.casefold() not in meta.get("title","").casefold():
            raise ValueError(f"Title mismatch: {item['id']}: {meta.get('title')}")
        url = meta.get("primaryImage") or meta.get("primaryImageSmall")
        if not url or not url.startswith("https://"):
            raise ValueError(f"No image: {item['id']}")
        raw = get(url)
        image = Image.open(io.BytesIO(raw))
        image.load()
        if min(image.size) < 300:
            raise ValueError(f"Image too small: {item['id']}")
        image.thumbnail((2200,2200))
        path = ROOT/item["image_path"]
        path.parent.mkdir(parents=True,exist_ok=True)
        image.convert("RGB").save(path,quality=93)
        log.append({**item,"source_image_url":url,"source_sha256":hashlib.sha256(raw).hexdigest(),
                    "local_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
                    "official_title":meta.get("title"),"official_artist":meta.get("artistDisplayName"),
                    "credit_line":meta.get("creditLine"),"object_number":meta.get("accessionNumber"),
                    "retrieved_at":datetime.now(timezone.utc).isoformat(),"size":image.size})
    (ROOT/"research/retrieved.json").write_text(json.dumps(log,ensure_ascii=False,indent=2)+"\n")
    print(f"{len(log)} official images acquired")
if __name__ == "__main__":
    main()
