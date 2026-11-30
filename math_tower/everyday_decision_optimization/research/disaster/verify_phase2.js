// 架空の在宅資源モデル。現実の避難判断に使用しない。
// 固定乱数の生成規約は原研究と同じ。政策実行・集計は独立実装。
function verifyPhase2(d){
 const N=d.n,H=d.horizon_h;
 function worlds(cfg){let a=d.seed>>>0;const u=()=>{a=(a+0x6D2B79F5)>>>0;let x=a;x=Math.imul(x^(x>>>15),x|1);x^=x+Math.imul(x^(x>>>7),x|61);return ((x^(x>>>14))>>>0)/2**32};const z=()=>Math.sqrt(-2*Math.log(Math.max(u(),1e-12)))*Math.cos(2*Math.PI*u());return Array.from({length:N},()=>{const c=z(),dur=m=>Math.max(1,Math.ceil(m*Math.exp(.45*c+.45*z())));return {R:cfg.base.map(dur),G:dur(cfg.support),travel:1+Math.floor(3*u())}})}
 function run(w,p,slow=false){let t=H;if(slow){for(let i=0;i<H;i++){if(i>=w.G&&p.stocks.some((b,j)=>i>=b-p.reserve&&i<w.R[j])){t=i;break}}}else{const events=[w.G,...p.stocks.map(b=>Math.max(0,b-p.reserve))].sort((a,b)=>a-b);for(const i of events){if(i>=H)break;if(i>=w.G&&p.stocks.some((b,j)=>i>=b-p.reserve&&i<w.R[j])){t=i;break}}}const res=p.stocks.map((b,j)=>Math.max(0,Math.min(w.R[j],t)-b));let loss=0;if(slow){for(let i=0;i<t;i++)if(p.stocks.some((b,j)=>i>=b&&i<w.R[j]))loss++}else{const bounds=[...new Set([0,t,...p.stocks.filter(b=>b<t),...w.R.filter(b=>b<t)])].sort((a,b)=>a-b);for(let i=0;i<bounds.length-1;i++)if(p.stocks.some((b,j)=>bounds[i]>=b&&bounds[i]<w.R[j]))loss+=bounds[i+1]-bounds[i]}return [t<H?1:0,loss>0?1:0,loss,t<H?Math.max(0,H-t-w.travel):0,t<H?w.travel:0,t<H?t:0,...res]}
 let comparisons=0,scalar=0,maxDiff=0,slowChecks=0;
 function stats(ws,p){let total=Array(9).fill(0);for(let i=0;i<ws.length;i++){const x=run(ws[i],p);if(i<100){const y=run(ws[i],p,true);if(x.some((v,j)=>v!==y[j]))throw Error("step mismatch");slowChecks++}x.forEach((v,j)=>total[j]+=v)}return {n:N,move_rate:total[0]/N,shortage_rate:total[1]/N,mean_home_shortage_h:total[2]/N,mean_shelter_days:total[3]/N/24,mean_travel_h:total[4]/N,mean_departure_h_movers:total[0]?total[5]/total[0]:null,mean_resource_shortage_h:total.slice(6).map(v=>v/N)}}
 function compare(name,x,y){comparisons++;for(const k of Object.keys(x)){const a=[x[k]].flat(),b=[y[k]].flat();if(a.length!==b.length)throw Error(name+' shape '+k);for(let i=0;i<a.length;i++){scalar++;if(a[i]===null||b[i]===null){if(a[i]!==b[i])throw Error(name+" "+k);continue}const diff=Math.abs(a[i]-b[i]);maxDiff=Math.max(maxDiff,diff);if(!Number.isFinite(diff)||diff>1e-9)throw Error(name+" "+k+" "+diff)}}}
 for(const [name,c] of Object.entries(d.assumptions.configs)){const ws=worlds(c);for(const [pn,pol] of Object.entries(d.assumptions.policies))compare(name+"/"+pn,stats(ws,pol),d.results[name][pn])}
 for(const g of [24,72,168,240]){const ws=worlds({...d.assumptions.configs["広域"],support:g});for(const b of [24,72,168,336])compare("sensitivity/"+g+"/"+b,stats(ws,{stocks:[168,168,b],reserve:24}),d.sensitivity.find(x=>x.support_median_h===g&&x.toilet_stock_h===b))}
 const ws=worlds(d.assumptions.configs["支援遅延"]);for(const z of d.reserves)compare("reserve/"+z.reserve_h,stats(ws,{stocks:[168,168,168],reserve:z.reserve_h}),z);
 if(comparisons!==57||scalar!==570||slowChecks!==5700)throw Error('coverage');
 return {comparisons,scalar,maxDiff,slowChecks,strategyTrials:N*comparisons};
}
const fs=require('node:fs');
const path=require('node:path');
const d=JSON.parse(fs.readFileSync(path.join(__dirname,'phase2_reference.json'),'utf8'));
console.log(JSON.stringify(verifyPhase2(d),null,2));
