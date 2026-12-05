"""全PDFページの縮小一覧。目視確認用であり自動合格ではない。"""
from pathlib import Path
from PIL import Image, ImageDraw
root=Path(__file__).resolve().parents[1]/"quality"
pages=sorted(root.glob("page-*.png"))
assert pages
for start in range(0,len(pages),24):
    sheet=Image.new("RGB",(6*160,4*250),"white")
    draw=ImageDraw.Draw(sheet)
    for i,path in enumerate(pages[start:start+24]):
        with Image.open(path) as im:
            im.thumbnail((150,225))
            x=(i%6)*160+(160-im.width)//2
            y=(i//6)*250+18
            sheet.paste(im,(x,y))
        draw.text(((i%6)*160+5,(i//6)*250+3),str(start+i+1),fill="black")
    sheet.save(root/f"overview-{start+1:04d}.png")
print(f"Contact sheets: {len(pages)} pages")
