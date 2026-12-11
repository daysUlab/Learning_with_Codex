// Node.js 18+、追加依存なし。教材ディレクトリで実行。
const fs=require('node:fs');const path=require('node:path');
const makeFigures=function makeFigures(d){
 const e=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
 const txt=(x,y,s,size=17,anchor="start",fill="#243139")=>`<text x="${x}" y="${y}" font-size="${size}" text-anchor="${anchor}" fill="${fill}" font-family="sans-serif">${e(s)}</text>`;
 const rect=(x,y,w,h,fill="#fff",stroke="#54636a",dash="")=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${fill}" stroke="${stroke}" stroke-width="1.5" ${dash?'stroke-dasharray="5 4"':""}/>`;
 const line=(x1,y1,x2,y2,color="#476b72",dash="")=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${color}" stroke-width="2" ${dash?'stroke-dasharray="5 4"':""}/>`;
 const colors={"台所":"#d8dfda","食卓":"#d7b98a","ソファ":"#a9c1ce","TV":"#8a949a","ベッド":"#d9cbe3","机":"#e8d4b4","本棚":"#d2b18d","遊び場":"#e0ebcf","椅子":"#e8d4b4","収納":"#d2b18d"};
 const svg=(w,h,s)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}"><rect width="100%" height="100%" fill="white"/>${s}</svg>\n`;
 const plan=(c,ox,oy,k,items=c.items)=>{let s=rect(ox,oy,c.focus[0]*k,c.focus[1]*k,"#f9f7f1","#35434b"); for(const [n,x,y,w,h] of items){s+=rect(ox+x*k,oy+y*k,w*k,h*k,colors[n]||"#ddd","#58636b",n==="遊び場");if(n!=="椅子")s+=txt(ox+(x+w/2)*k,oy+(y+h/2)*k+4,n,Math.min(14,Math.max(8,w*k/Math.max(n.length,2))),"middle");}s+=txt(ox,oy+c.focus[1]*k+17,`${c.focus[0]} × ${c.focus[1]} m`,13);return s;};
 const out={};
 let s=txt(20,29,"A〜G：主要空間の初期配置（局所図）",22);
 d.cases.forEach((c,i)=>{let col=i%2,row=Math.floor(i/2),x=20+col*410,y=67+row*240,k=Math.min(340/c.focus[0],172/c.focus[1]);s+=txt(x,y-10,`${c.id}　${c.type}・${c.room}`,17)+plan(c,x,y,k)+txt(x,y+211,c.topic,14);});
 out["01-cases.svg"]=svg(840,1030,s);
 const D=d.cases[3],chairs=(x)=>[["椅子",x+.15,.40,.45,.45],["椅子",x+.85,.40,.45,.45],["椅子",x+.15,1.70,.45,.45],["椅子",x+.85,1.70,.45,.45]];
 const afterD=D.items.map(a=>a[0]==="食卓"?[a[0],2.45,...a.slice(2)]:a);
 s=txt(22,28,"D：食卓右側の局所的な空き幅",22);
 for(const [i,x,items,title] of [[0,3,D.items,"Before"],[1,2.45,afterD,"After：食卓を55cm左へ"]]){
 let ox=22+i*410,oy=77,k=72;
 s+=txt(ox,59,title,17)+plan(D,ox,oy,k,[...items,...chairs(x)]);
 let a=x+1.45,b=5,y=1.26;s+=line(ox+a*k,oy+y*k,ox+b*k,oy+y*k,"#b14d33")+line(ox+a*k,oy+y*k-7,ox+a*k,oy+y*k+7,"#b14d33")+line(ox+b*k,oy+y*k-7,ox+b*k,oy+y*k+7,"#b14d33")+txt(ox+(a+b)/2*k,oy+y*k-10,`${Math.round((b-a)*100)}cm`,14,"middle","#9d3c28");}
 s+=txt(22,390,"椅子は仮の収納位置。遊び場との干渉、実使用時の椅子、TV側の幅は別途確認。",13);
 out["02-clearance.svg"]=svg(840,408,s);
 const G={focus:[5,7],items:[]};const gItems=d.cases[6].items;
 s=txt(20,28,"G：続き間を使う目的を変える（局所比較）",21);
 for(const [i,title] of [[0,"Before：遊びを隣室に分離"],[1,"After：LDと隣室を一体運用"]]){
 let ox=28+i*405,oy=70,k=51;
 s+=txt(ox,57,title,16)+rect(ox,oy,5*k,3.4*k,"#f9f7f1")+rect(ox,oy+3.4*k,3.8*k,3.6*k,"#f9f7f1");
 for(const [n,x,y,w,h] of [...gItems,["遊び場",.75,4.35,1.4,1.1],["本棚",2.55,4.35,.9,.35]])s+=rect(ox+x*k,oy+y*k,w*k,h*k,colors[n]||"#ddd","#58636b",n==="遊び場")+txt(ox+(x+w/2)*k,oy+(y+h/2)*k+4,n,11,"middle");
 s+=line(ox+1.6*k,oy+3.4*k,ox+2.6*k,oy+3.4*k,i?"#4b8d80":"#7a6156",i?"dash":"")+txt(ox+3.95*k,oy+3.4*k+24,i?"開放":"閉鎖",14);
 if(i)s+=line(ox+1.9*k,oy+2.1*k,ox+1.9*k,oy+5.4*k,"#4b8d80","dash");
 }
 s+=txt(20,452,"家具は同じ。開口は1mの仮定。視線・音・見守りは現地で確認。",13);
 out["03-zones.svg"]=svg(840,470,s);
 s=txt(20,28,"A：文具を使用場所の近くへ",22);
 const A=d.cases[0];
 for(const [i,title,near] of [[0,"Before：離れた本棚",false],[1,"After：机横の小収納",true]]){
 let ox=25+i*405,oy=70,k=65;
 s+=txt(ox,57,title,17)+plan(A,ox,oy,k);
 const p=near?[2.55,2.65]:[.25,3.35];
 if(near)s+=rect(ox+p[0]*k,oy+p[1]*k,.65*k,.35*k,"#d2b18d")+txt(ox+(p[0]+.325)*k,oy+(p[1]+.175)*k+4,"文具",11,"middle");
 else s+=txt(ox+.8*k,oy+3.35*k-5,"文具",12,"middle","#9d3c28");
 }
 s+=txt(20,397,"小収納を追加する案。配線・椅子の動き・歩行経路の実測が必要。",13);
 out["04-storage.svg"]=svg(840,415,s);
 s=txt(20,28,"D：棚の正面図　同じ棚・同じ視点",22);
 const items=[["写真",40,66,54,70,"#8cafd0"],["本",114,62,42,74,"#a6a5c4"],["箱",176,91,52,45,"#a2c6b0"],["花",248,45,33,91,"#d9a09c"],["時計",302,79,43,57,"#c9a46b"]];
 for(const [i,title] of [[0,"Before：均等に散在"],[1,"After：まとまりと余白"]]){
 let ox=20+i*410,oy=70;s+=txt(ox,57,title,17)+rect(ox,oy,380,160,"#f5eee2","#826c55")+rect(ox,oy+138,380,22,"#b89b77");
 const pos=i?[35,106,null,158,292]:items.map(a=>a[1]);
 items.forEach(([n,x,y,w,h,c],j)=>{if(pos[j]===null)return;s+=rect(ox+pos[j],oy+y,w,h,c)+txt(ox+pos[j]+w/2,oy+y+h/2+5,n,13,"middle");});
 if(i)s+=txt(ox+210,oy+127,"余白",13,"middle","#58636b");
 }
 s+=txt(20,260,"箱を下段（図外）に移し、他の品は残す。配色の効果と物の数の効果は分離して試す。",13);
 out["05-display.svg"]=svg(840,280,s);
 return out;
};
const root=path.resolve(__dirname,'..');const data=JSON.parse(fs.readFileSync(path.join(root,'cases/models.json'),'utf8'));fs.mkdirSync(path.join(root,'figures'),{recursive:true});for(const [name,svg] of Object.entries(makeFigures(data)))fs.writeFileSync(path.join(root,'figures',name),svg);
