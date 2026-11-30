"""公開候補の23ページを3幅で検査。外部MathJax/CDNは別に記録する。"""
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
import json
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[1]
book=root/'_book'
output=root/'_quality'
output.mkdir(exist_ok=True)
pages=sorted(book.rglob('*.html'))
assert len(pages)==23
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(book)))
Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}'
results=[]
try:
    with sync_playwright() as p:
        browser=p.chromium.launch(args=['--no-sandbox'])
        page=browser.new_page()
        for width in (390,820,1280):
            page.set_viewport_size({'width':width,'height':900})
            for file in pages:
                failed=[]
                callback=lambda req:failed.append(req.url)
                page.on('requestfailed',callback)
                page.goto(base+'/'+file.relative_to(book).as_posix(),wait_until='domcontentloaded',timeout=30000)
                page.evaluate('Promise.all(Array.from(document.images).map(i=>i.decode().catch(()=>{})))')
                row=page.evaluate("""()=>({viewport:innerWidth,scroll:document.documentElement.scrollWidth,broken:Array.from(document.images).filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src),math:document.querySelectorAll('.math').length})""")
                row.update(width=width,file=file.relative_to(book).as_posix(),failed_requests=failed)
                results.append(row)
                if file.stem in ('index','06_monte_carlo','17_compound_disasters','formula_index'):
                    page.screenshot(path=str(output/f'{width}_{file.stem}.png'),timeout=15000,animations='disabled')
                page.remove_listener('requestfailed',callback)
        browser.close()
finally:
    server.shutdown()
(output/'browser.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
assert len(results)==69
bad=[r for r in results if r['scroll']>r['viewport']+1 or r['broken'] or any(u.startswith(base) for u in r['failed_requests'])]
print('表示診断:',len(results),'件、横はみ出し/画像/内部取得エラー候補:',len(bad),bad[:10])
assert not bad
