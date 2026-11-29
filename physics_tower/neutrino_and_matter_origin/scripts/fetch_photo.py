from pathlib import Path
import base64
import urllib.request
import xml.etree.ElementTree as ET
root = Path(__file__).resolve().parents[1]
target = root / "figures/03_pmt_photo.svg"
url = "https://upload.wikimedia.org/wikipedia/commons/d/d9/Groeeser.Hamamatsu.Photomultiplier.jpg"
try:
    req = urllib.request.Request(url, headers={"User-Agent": "Learning-with-Codex educational textbook build/1.0 (https://github.com/daysUlab/Learning_with_Codex)"})
    with urllib.request.urlopen(req, timeout=25) as resp:
        data = resp.read(8000000)
    assert data[:3] == b"\xff\xd8\xff" and data[-2:] == b"\xff\xd9", "not a complete JPEG"
    encoded = base64.b64encode(data).decode()
    target.write_text('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="410" height="598" viewBox="0 0 410 598"><image width="410" height="598" xlink:href="data:image/jpeg;base64,'+encoded+'"/></svg>')
    ET.parse(target)
    print("PMT実写真取得成功")
except Exception as e:
    print(f"::warning::PMT写真取得不可。原本リンクと案内図を維持: {e}")
