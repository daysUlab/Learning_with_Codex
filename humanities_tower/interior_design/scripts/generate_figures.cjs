// Node.js 18+、依存なし。--check で保存済み図と再生成結果を照合。
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const figures=function figures(d){
 const esc=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
 const text=(x,y,s,size=16,anchor="start",fill="#263238")=>`<text x="${x}" y="${y}" font-size="${size}" text-anchor="${anchor}" fill="${fill}" font-family="Noto Sans CJK JP, sans-serif">${esc(s)}</text>`;
 const rect=(x,y,w,h,fill="#fff",stroke="#52616a",dash="")=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${fill}" stroke="${stroke}" stroke-width="1.5"${dash?' stroke-dasharray="5 4"':''}/>`;
 const line=(x1,y1,x2,y2,stroke="#52616a",dash="",sw=2)=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${stroke}" stroke-width="${sw}"${dash?' stroke-dasharray="5 4"':''}/>`;
 const colors={"台所":"#d8dfda","食卓":"#dec69e","ソファ":"#b1c6d3","TV":"#a4adb4","ベッド":"#ded3e7","机":"#e8d4b4","本棚":"#d2b18d","遊び場":"#e0ebcf","椅子":"#ead9bb","収納":"#d2b18d"};
 const svg=(w,h,s)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}"><rect width="100%" height="100%" fill="white"/>${s}</svg>\n`;
 const item=(a,ox,oy,k)=>{const [n,x,y,w,h]=a;return rect(ox+x*k,oy+y*k,w*k,h*k,colors[n]||"#ddd","#58636b",n==="遊び場")+ (n==="椅子"?"":text(ox+(x+w/2)*k,oy+(y+h/2)*k+4,n,Math.min(15,Math.max(9,w*k/Math.max(n.length,2))),"middle"));};
 const plan=(c,ox,oy,k,items=c.items)=>rect(ox,oy,c.focus[0]*k,c.focus[1]*k,"#f9f7f1","#35434b")+items.map(a=>item(a,ox,oy,k)).join("")+text(ox,oy+c.focus[1]*k+20,`${c.focus[0]} × ${c.focus[1]} m`,14);
 const out={};
 for(const [name,start,end] of [["01-cases.svg",0,4],["01-cases-2.svg",4,7]]){
 let s=text(20,28,`標準ケース ${d.cases[start].id}〜${d.cases[end-1].id}：主要空間`,21);
 d.cases.slice(start,end).forEach((c,i)=>{const ox=22+i%2*405,oy=70+Math.floor(i/2)*260,k=Math.min(355/c.focus[0],190/c.focus[1]);s+=text(ox,oy-13,`${c.id}　${c.type}・${c.room}`,17)+plan(c,ox,oy,k)+text(ox,oy+231,c.topic,15);});
 out[name]=svg(820,590,s);
 }
 const A=d.cases[0],D=d.cases[3],G=d.cases[6],dc=d.comparisons.D;
 let s=text(20,28,"A：観察から改善仮説へ",22);
 for(const [i,title,items] of [[0,"Before：仕事と食事を分ける",A.items],[1,"After候補：食卓を兼用",A.items.filter(a=>a[0]!=="机")]]){
 const ox=25+405*i,oy=70,k=62;s+=text(ox,57,title,17)+plan(A,ox,oy,k,items);
 if(i)s+=text(ox+3.15*k,oy+2.25*k,"机を撤去",14,"middle","#397366");
 else s+=text(ox+3.15*k,oy+1.85*k,"仕事",13,"middle");
 }s+=text(20,397,"机の外形0.66 m²分を解放。着席・作業の余裕と切替負担は別に測る。",14);out["01-observe.svg"]=svg(820,420,s);
 const tb=D.items.find(a=>a[0]==="食卓"),mat=D.items.find(a=>a[0]==="遊び場");
 s=text(20,28,"D：食卓を動かすと、別の活動にも影響する",22);
 for(const [i,x,title] of [[0,tb[1],"Before"],[1,dc.tableAfterX,"After候補：左へ55cm"]]){
 const ox=22+i*405,oy=74,k=72,items=D.items.map(a=>a[0]==="食卓"?[a[0],x,...a.slice(2)]:a);
 s+=text(ox,58,title,17)+plan(D,ox,oy,k,items);
 for(const off of dc.chairOffsets)for(const side of [-1,1]){
 const y=side<0?tb[2]-dc.useDepth:tb[2]+tb[4],xx=x+off;
 s+=rect(ox+xx*k,oy+y*k,dc.chairWidth*k,dc.useDepth*k,"none","#b65b3e",true);
 const cy=side<0?tb[2]-dc.chairDepth:tb[2]+tb[4];
 s+=item(["椅子",xx,cy,dc.chairWidth,dc.chairDepth],ox,oy,k);
 const ax=Math.max(xx,mat[1]),ay=Math.max(y,mat[2]),bx=Math.min(xx+dc.chairWidth,mat[1]+mat[3]),by=Math.min(y+dc.useDepth,mat[2]+mat[4]);
 if(bx>ax&&by>ay)s+=rect(ox+ax*k,oy+ay*k,(bx-ax)*k,(by-ay)*k,"#db8e78","#a74832",true);
 }
 const a=x+tb[3],b=D.focus[0],yy=oy+1.26*k;
 s+=line(ox+a*k,yy,ox+b*k,yy,"#9d3c28")+line(ox+a*k,yy-6,ox+a*k,yy+6,"#9d3c28")+line(ox+b*k,yy-6,ox+b*k,yy+6,"#9d3c28")+text(ox+(a+b)/2*k,yy-9,`${Math.round((b-a)*100)}cm`,15,"middle","#9d3c28");
 }
 s+=rect(22,382,24,15,"none","#b65b3e",true)+text(52,395,"椅子の使用域（仮定75cm）",14)+rect(410,382,24,15,"#db8e78","#a74832")+text(441,395,"遊び場との重なり",14);
 s+=text(22,422,"幅の改善だけでは配置の良否は決まらない。TV側・台所側も要確認。",14);out["02-clearance.svg"]=svg(820,445,s);
 s=text(20,28,"G：続き間を開ける／閉じる",22);
 const g=d.comparisons.G;
 for(const [i,title] of [[0,"Before：遊びを隣室に分離"],[1,"After候補：LDと一体運用"]]){
 const ox=28+i*405,oy=70,k=51,y=oy+G.focus[1]*k;
 s+=text(ox,57,title,17)+rect(ox,oy,G.focus[0]*k,G.focus[1]*k,"#f9f7f1")+rect(ox,y,g.adjacent[0]*k,g.adjacent[1]*k,"#f9f7f1");
 s+=line(ox,y,ox+g.opening[0]*k,y,"#35434b","",4)+line(ox+g.opening[1]*k,y,ox+g.adjacent[0]*k,y,"#35434b","",4);
 if(i){s+=line(ox+g.opening[0]*k,y,ox+g.opening[1]*k,y,"#f9f7f1","",5)+line(ox+2.1*k,y-24,ox+2.1*k,y+24,"#397366",true,3);}
 else s+=line(ox+g.opening[0]*k,y,ox+g.opening[1]*k,y,"#956d4c","",4);
 s+=text(ox+4*k,y+25,i?"開放":"閉鎖",15);
 s+=[...G.items,...g.items].map(a=>item(a,ox,oy,k)).join("");
 }
 s+=text(20,452,"開口幅1mの局所図。建具の引き込み・見守り範囲は未検証。",14);out["03-zones.svg"]=svg(820,475,s);
 s=text(20,28,"A：文具を使用場所の近くへ",22);
 for(const [i,title] of [[0,"Before：離れた本棚"],[1,"After候補：机横の小収納"]]){
 const ox=25+i*405,oy=70,k=65;
 s+=text(ox,57,title,17)+plan(A,ox,oy,k,i?[...A.items,d.comparisons.A.storage]:A.items);
 if(!i)s+=text(ox+.8*k,oy+3.35*k-5,"文具",14,"middle","#9d3c28");
 }s+=text(20,400,"机右側に収納を追加する。着席位置・配線・取り出しやすさは実測する。",14);out["04-storage.svg"]=svg(820,422,s);
 const ds=d.comparisons.display;s=text(20,28,"D：棚の正面図　同じ棚・同じ視点",22);
 for(const [i,title] of [[0,"Before：品を個別に並べる"],[1,"After候補：まとまりと余白"]]){
 const ox=20+i*405,oy=70;s+=text(ox,57,title,17)+rect(ox,oy,380,160,"#f5eee2","#826c55")+rect(ox,oy+138,380,22,"#b89b77");
 ds.items.forEach(([n,x,y,w,h,c],j)=>{const pos=i?ds.after[j]:x;if(pos===null)return;s+=rect(ox+pos,oy+y,w,h,c)+text(ox+pos+w/2,oy+y+h/2+5,n,14,"middle");});if(i)s+=text(ox+230,oy+127,"余白",14,"middle");
 }s+=text(20,260,"箱は下段（図外）へ。色は変更していない。見た目の好みは実際に比較する。",14);out["05-display.svg"]=svg(820,282,s);
 return out;
};
const root=path.resolve(__dirname,'..'),d=JSON.parse(fs.readFileSync(path.join(root,'cases/models.json'),'utf8'));fs.mkdirSync(path.join(root,'figures'),{recursive:true});for(const [name,svg] of Object.entries(figures(d))){const f=path.join(root,'figures',name);if(process.argv.includes('--check'))assert.equal(fs.readFileSync(f,'utf8'),svg,name+' is stale');else fs.writeFileSync(f,svg);}console.log('7 figures OK');
