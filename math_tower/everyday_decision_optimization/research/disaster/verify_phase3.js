// 架空の外出先資源モデル。現実の避難判断には使用しない。
// 同じ乱数規約、イベント時刻を直接求める別実装。
function verifyOutside(d,e){
 const H=d.horizon_h,N=d.n;
 function worlds(c){let s=d.seed>>>0;const u=()=>{s=(s+0x6D2B79F5)>>>0;let x=s;x=Math.imul(x^(x>>>15),x|1);x^=x+Math.imul(x^(x>>>7),x|61);return ((x^(x>>>14))>>>0)/2**32};const z=()=>Math.sqrt(-2*Math.log(Math.max(u(),1e-12)))*Math.cos(2*Math.PI*u());return Array.from({length:N},()=>{let q=z(),tm=m=>Math.max(1,Math.ceil(m*Math.exp(.4*q+.45*z())));return {site:Math.max(0,Math.floor(c.site*Math.exp(-.35*q+.35*z()))),local:tm(c.local),rail:tm(c.rail),walk:tm(c.walk),home:Math.max(72,tm(c.home)),factor:1+u()*.5}})}
 // Event times, not a per-hour simulation. No future gate is used to prioritize a route at departure.
 function solve(w,c,p,assist=false,cover=H){
  const cap=p.stock,threshold=p.threshold==="always"?Infinity:p.threshold;
  const initial=t=>Math.max(0,cap-Math.max(0,t-w.site));
  function candidate(start,local,stock,refill){
   const dist=c.d+(local?.5:0),routes=[{mode:"rail",gate:Math.max(w.home,w.rail),dur:Math.ceil(1+dist/20)}];
   if(!p.railOnly&&dist<=c.maxWalk)routes.push({mode:"walk",gate:Math.max(w.home,w.walk),dur:Math.ceil(dist/c.speed*w.factor)});
   return routes.flatMap(o=>{let t=Math.max(start,o.gate);if(stock(t)<o.dur&&refill!==null&&t<refill)t=refill;return t<H&&stock(t)>=o.dur?[{...o,t}]:[]}).sort((a,b)=>a.t-b.t||a.dur-b.dur||(a.mode==="rail"?-1:1))[0];
  }
  const first=candidate(0,false,initial,null);
  let transfer=p.local?Math.max(w.local,w.site+cap-threshold,0):Infinity;
  if(!assist&&initial(transfer)<1)transfer=Infinity;
  let chosen=first,local=false,travel=0,walk=0,short=0;
  if(transfer<H&&(!first||transfer<first.t)){
   local=true;short=Math.max(0,transfer-w.site-cap);
   const start=transfer+1,arrStock=Math.max(0,initial(transfer)-1);
   travel=1;walk=1;
   const stock=t=>t===start?arrStock:Math.max(0,cap-Math.max(0,t-start-cover));
   chosen=candidate(start,true,stock,start+1);
   short+=Math.max(0,(chosen?.t??H)-start-cover-cap);
  }else short=Math.max(0,(first?.t??H)-w.site-cap);
  const returned=!!chosen&&chosen.t+chosen.dur<=H;
  if(chosen){let duration=Math.min(chosen.dur,H-chosen.t);travel+=duration;if(chosen.mode==="walk")walk+=duration}
  return {n:1,shortage_rate:+(short>0),mean_shortage_h:short,return_96h:+(returned&&chosen.t+chosen.dur<=96),return_120h:+returned,restricted_mean_return_h:returned?chosen.t+chosen.dur:H,local_transfer_rate:+local,mean_travel_h:travel,mean_walk_h:walk,rail_return_rate:+(returned&&chosen.mode==="rail")};
 }
 let rows=0,values=0,maxDiff=0,errors=[],trial=0;
 function check(name,ws,c,p,expected,assist=false,cover=H,keys=Object.keys(expected).filter(k=>k==="n"||k.endsWith("_rate")||k.startsWith("mean_")||k.startsWith("return_")||k.startsWith("restricted_"))){
  let sums=Object.fromEntries(keys.map(k=>[k,0]));for(let w of ws){const z=solve(w,c,p,assist,cover);for(let k of keys)sums[k]+=z[k]}
  rows++;trial+=ws.length;for(let k of keys){values++;const actual=k==="n"?sums[k]:sums[k]/N,diff=Math.abs(actual-expected[k]);maxDiff=Math.max(maxDiff,diff);if(!Number.isFinite(diff)||diff>1e-9)errors.push({name,k,actual,expected:expected[k]})}
 }
 for(let [name,c]of Object.entries(d.configs)){let ws=worlds(c);for(let [id,p]of Object.entries(d.policies))check(name+"/"+id,ws,c,p,d.results[name][id])}
 for(let g of [6,12,24,48,72]){let c={...d.configs["駅10km"],local:g},ws=worlds(c);for(let row of d.sensitivity.filter(x=>x.local_median_h===g))check("sensitivity/"+g+"/"+row.stock_h,ws,c,{...d.policies.C,stock:row.stock_h},row)}
 for(let speed of [1,2,3,4]){let c={...d.configs["モール10km"],speed},ws=worlds(c);for(let row of d.mobility.filter(x=>x.speed===speed))check("mobility/"+speed+"/"+row.policy,ws,c,d.policies[row.policy],row)}
 const first={rows,values,trial,maxDiff};
 for(let name of new Set(e.results.map(x=>x.scenario))){let c=d.configs[name],ws=worlds(c);for(let row of e.results.filter(x=>x.scenario===name))check("extension/"+name+"/"+row.stock_h+"/"+row.assisted+"/"+row.facility_supply_h,ws,c,{...d.policies.C,stock:row.stock_h},row,row.assisted,row.facility_supply_h,["shortage_rate","mean_shortage_h","local_transfer_rate","return_120h"])}
 if(first.rows!==64||first.values!==640||rows!==112||values!==832)throw Error('coverage');
 return {phase3:first,total:{rows,values,trial,maxDiff},errors:errors.slice(0,20),errorCount:errors.length};
}
const fs=require('node:fs'),path=require('node:path');
const load=n=>JSON.parse(fs.readFileSync(path.join(__dirname,n),'utf8'));
const result=verifyOutside(load('phase3_reference.json'),load('phase3b_reference.json'));
console.log(JSON.stringify(result,null,2));
if(result.errorCount)process.exitCode=1;
