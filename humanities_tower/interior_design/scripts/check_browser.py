"""Chromium静的表示診断。"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parents[1]
book=root/'_book'
quality=root/'quality'
quality.mkdir(exist_ok=True)
pages=[book/'index.html',*sorted((book/'chapters').glob('*.html'))]
records=[]
with sync_playwright() as p:
    browser=p.chromium.launch()
    for f in pages:
        for width in (390,820,1280):
            page=browser.new_page(viewport={'width':width,'height':900})
            page.goto(f.as_uri(),wait_until='load')
            result=page.evaluate("""() => ({bodyWidth:document.documentElement.scrollWidth, viewport:innerWidth, brokenImages:[...document.images].filter(x=>!x.complete||!x.naturalWidth).map(x=>x.src)})""")
            records.append({'page':f.stem,'width':width,**result})
            page.screenshot(path=str(quality/f'{f.stem}-{width}.png'),full_page=True)
            page.close()
    browser.close()
(quality/'browser.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf8')
assert all(not r['brokenImages'] and r['bodyWidth']<=r['viewport']+2 for r in records),records
print(f'{len(records)} viewport checks OK')
