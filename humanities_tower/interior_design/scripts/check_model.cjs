// Node.js 18+。局所家具の境界と代表計算を確認する。建築・避難・動線の完全な検証ではない。
const assert=require('node:assert/strict');const fs=require('node:fs');const path=require('node:path');
const root=path.resolve(__dirname,'..');const {cases}=JSON.parse(fs.readFileSync(path.join(root,'cases/models.json'),'utf8'));
assert.deepEqual(cases.map(c=>c.id),['A','B','C','D','E','F','G']);
for(const c of cases){for(const [n,x,y,w,h] of c.items){assert(w>0&&h>0&&x>=0&&y>=0&&x+w<=c.focus[0]+1e-8&&y+h<=c.focus[1]+1e-8,c.id+' '+n);}}
assert.equal(Math.round((5-3-1.45)*100),55);assert.equal(Math.round((5-2.45-1.45)*100),110);assert.equal(Math.round((3.6-1.55-1.4)*100),65);assert.equal(Math.round((3.6-1.10-1.4)*100),110);assert.equal(20*3,60);assert.equal(20*2,40);assert.equal(8*15,120);assert.equal(6*10,60);
console.log('7 cases; local bounds and arithmetic OK');

const model=JSON.parse(fs.readFileSync(path.join(root,'cases/models.json'),'utf8'));
const overlap=(a,b)=>Math.max(0,Math.min(a[1]+a[3],b[1]+b[3])-Math.max(a[1],b[1]))*Math.max(0,Math.min(a[2]+a[4],b[2]+b[4])-Math.max(a[2],b[2]));
for(const c of cases){for(let i=0;i<c.items.length;i++)for(let j=i+1;j<c.items.length;j++)assert(overlap(c.items[i],c.items[j])<1e-8,c.id+' physical overlap');}
const D=cases[3],t=D.items.find(a=>a[0]==='食卓'),mat=D.items.find(a=>a[0]==='遊び場'),d=model.comparisons.D;
const occupied=x=>d.chairOffsets.reduce((s,o)=>s+overlap(['椅子域',x+o,t[2]+t[4],d.chairWidth,d.useDepth],mat),0);
assert.equal(Math.round(occupied(t[1])*10000),1800);assert.equal(Math.round(occupied(d.tableAfterX)*10000),3400);
assert.equal(Math.round(cases[0].items.find(a=>a[0]==='机')[3]*cases[0].items.find(a=>a[0]==='机')[4]*100),66);
const storage=model.comparisons.A.storage;assert(cases[0].items.every(a=>overlap(a,storage)<1e-8));assert(storage[1]+storage[3]<=cases[0].focus[0]&&storage[2]+storage[4]<=cases[0].focus[1]);
console.log('overlap and comparison calculations OK');
