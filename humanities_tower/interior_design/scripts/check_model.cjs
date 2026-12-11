// Node.js 18+。局所家具の境界と代表計算を確認する。建築・避難・動線の完全な検証ではない。
const assert=require('node:assert/strict');const fs=require('node:fs');const path=require('node:path');
const root=path.resolve(__dirname,'..');const {cases}=JSON.parse(fs.readFileSync(path.join(root,'cases/models.json'),'utf8'));
assert.deepEqual(cases.map(c=>c.id),['A','B','C','D','E','F','G']);
for(const c of cases){for(const [n,x,y,w,h] of c.items){assert(w>0&&h>0&&x>=0&&y>=0&&x+w<=c.focus[0]+1e-8&&y+h<=c.focus[1]+1e-8,c.id+' '+n);}}
assert.equal(Math.round((5-3-1.45)*100),55);assert.equal(Math.round((5-2.45-1.45)*100),110);assert.equal(Math.round((3.6-1.55-1.4)*100),65);assert.equal(Math.round((3.6-1.10-1.4)*100),110);assert.equal(20*3,60);assert.equal(20*2,40);assert.equal(8*15,120);assert.equal(6*10,60);
console.log('7 cases; local bounds and arithmetic OK');
