"""公開候補の全HTMLページを3幅で検査。外部MathJax/CDNは別に記録する。"""
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
import json
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[1]
book=root/'_book'
output=root/'quality'
output.mkdir(exist_ok=True)
pages=sorted(book.rglob('*.html'))
assert len(pages)>=53, len(pages)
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
                # MathJaxの非同期描画完了後に計測する。外部CDN失敗は隠さない。
                if page.locator('.math').count():
                    page.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise",timeout=30000)
                    page.evaluate("Promise.race([MathJax.startup.promise,new Promise((_,reject)=>setTimeout(()=>reject(Error('MathJax timeout')),30000))])")
                page.evaluate("Promise.race([document.fonts.ready,new Promise(resolve=>setTimeout(resolve,5000))])")
                row=page.evaluate("""()=>({viewport:innerWidth,scroll:document.documentElement.scrollWidth,broken:Array.from(document.images).filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src),math:document.querySelectorAll('.math').length,rendered_math:document.querySelectorAll('mjx-container').length,overflow_elements:Array.from(document.querySelectorAll('main.content *')).filter(e=>e.getBoundingClientRect().right>innerWidth+1 && !e.closest('.math, mjx-container, table, pre')).slice(0,15).map(e=>({tag:e.tagName,cls:String(e.className),right:Math.round(e.getBoundingClientRect().right)}))})""")
                row.update(width=width,file=file.relative_to(book).as_posix(),failed_requests=failed)
                # 横にはみ出す要素を種類で除外せず、スクロール容器の有無も記録。
                row['wide_elements']=page.evaluate("""()=>Array.from(document.querySelectorAll('main.content *')).filter(e=>e.getBoundingClientRect().right>innerWidth+1).slice(0,20).map(e=>({tag:e.tagName,cls:String(e.className),right:Math.round(e.getBoundingClientRect().right),scrollParent:!!e.closest('.math, mjx-container, table, pre, .sourceCode')}))""")
                results.append(row)
                if file.stem in ('index','02_methods_of_proof','13_lambda_reduction','23_dependent_pairs','30_induction_practice','35_algebraic_structures','36_limits_and_continuity','45_research_frontier_2026','47_tiny_proof_checker','appendix','glossary','formula_index'):
                    page.screenshot(path=str(output/f'{width}_{file.stem}.png'),timeout=15000,animations='disabled',full_page=(width==390 and file.stem in ('13_lambda_reduction','36_limits_and_continuity')))
                page.remove_listener('requestfailed',callback)
        browser.close()
finally:
    server.shutdown()
(output/'browser.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
assert len(results)==len(pages)*3
bad=[r for r in results if r['scroll']>r['viewport']+1 or r['broken'] or (r['math']>0 and r['rendered_math']==0) or any(u.startswith(base) for u in r['failed_requests'])]
print('表示診断:',len(results),'件、横はみ出し/画像/内部取得エラー候補:',len(bad),bad[:10])
assert not bad
