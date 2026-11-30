// 架空条件。実際の避難判断には使用しない。
function verifyCompound(d){
 const N=d.n_worlds,M=d.households_per_world,DT=d.step_h,H=d.horizon_h/DT;
 function rng(seed){let s=seed>>>0;return ()=>{s=(s+0x6D2B79F5)>>>0;let x=s;x=Math.imul(x^(x>>>15),x|1);x^=x+Math.imul(x^(x>>>7),x|61);return ((x^(x>>>14))>>>0)/2**32}}
 const normal=r=>Math.sqrt(-2*Math.log(Math.max(r(),1e-12)))*Math.cos(2*Math.PI*r());
 function worlds(c){let r=rng(d.seed);return Array.from({length:N},()=>{const z=normal(r),tm=m=>Math.max(0,Math.ceil(m*Math.exp(.35*z+.35*normal(r))));const facilities=c.cap.map(cap=>({cap,open:tm(c.open),supply:tm(c.supply),close:r()<c.close?2+Math.floor(r()*28):Infinity,gapStart:6+Math.floor(r()*20),gapLength:tm(c.gap)}));const refuge=tm(c.refugeSupport),pub=tm(c.publicSupport),plan=tm(c.plannedSupport);const hh=Array.from({length:M},()=>{const fire=r()<c.fire?Math.floor(r()*8):Infinity,after=r()<c.after?1+Math.floor(r()*28):Infinity;return {unsafe:Math.min(fire,after),restore:Math.max(...[c.water,c.food,c.toilet,c.power].map(tm)),pub:pub+Math.floor(r()*3),plan:plan+Math.floor(r()*3),pref:r()<.5?0:1}});return {facilities,refuge,hh}})}
 // Separate arrays, explicit allocation queues, incremental occupancy and integer aggregate counters.
 function solve(w,p){
  const pos=new Int8Array(M).fill(-2),stock=new Int16Array(M).fill(p.stock),lack=new Uint16Array(M),ref=new Uint16Array(M),shel=new Uint16Array(M),denied=new Uint8Array(M),occ=[0,0];
  const restored=w.hh.map(h=>Math.min(h.restore,h.pub,p.planned?h.plan:Infinity));
  let moves=0,forced=0,deniedSteps=0,peak=0,totalOcc=0;
  function move(i,j,urgent){if(pos[i]>=0)occ[pos[i]]--;if(pos[i]===-2)stock[i]=Math.min(stock[i],p.portable);pos[i]=j;if(j>=0)occ[j]++;moves++;forced+=+urgent}
  for(let t=0;t<H;t++){
   let open=w.facilities.map(f=>t>=f.open&&t<f.close),supply=w.facilities.map(f=>t>=f.supply&&!(t>=f.gapStart&&t<f.gapStart+f.gapLength));
   for(let i=0;i<M;i++){if((pos[i]===-2&&t>=w.hh[i].unsafe)||(pos[i]>=0&&t>=w.facilities[pos[i]].close))move(i,-1,true)}
   let urgent=[],voluntary=[];
   for(let k=0;k<M;k++){const i=(t+k)%M;if(pos[i]===-1)urgent.push(i);else if(pos[i]===-2&&t<restored[i]&&stock[i]<=p.threshold)voluntary.push(i)}
   function allocate(i,vol){let selected=-1,eligible=false,bestSupply=-1,bestFree=-1;
    for(let j=0;j<2;j++){if((!p.flex&&j!==w.hh[i].pref)||!open[j]||(vol&&!supply[j]))continue;eligible=true;let space=w.facilities[j].cap-occ[j];if(space<=0)continue;let s=+supply[j];if(s>bestSupply||(s===bestSupply&&space>bestFree)){selected=j;bestSupply=s;bestFree=space}}
    if(selected>=0)move(i,selected,false);else if(eligible){denied[i]=1;deniedSteps++}
   }
   for(let i of urgent)allocate(i,false);for(let i of voluntary)allocate(i,true);
   for(let j=0;j<2;j++)if(occ[j]>w.facilities[j].cap||(occ[j]&&!open[j]))throw Error("capacity");
   let occupied=occ[0]+occ[1];peak=Math.max(peak,occupied);totalOcc+=occupied;
   for(let i=0;i<M;i++){let j=pos[i],ok=j===-2?t>=restored[i]:j===-1?t>=w.refuge:supply[j];if(j===-1)ref[i]++;else if(j>=0)shel[i]++;else if(t>=w.hh[i].unsafe)throw Error("unsafe");if(!ok){if(stock[i])stock[i]--;else lack[i]++}}
  }
  const sum=a=>a.reduce((s,x)=>s+x,0),count=a=>a.reduce((s,x)=>s+(x>0),0);
  return {shortRate:count(lack)/M,shortH:sum(lack)*DT/M,refugeH:sum(ref)*DT/M,refugeRate:count(ref)/M,shelterH:sum(shel)*DT/M,moves:moves/M,forced:forced/M,deniedRate:sum(denied)/M,deniedSteps:deniedSteps/M,peakOcc:peak,meanOcc:totalOcc/H}
 }
 let rows=0,values=0,maxDiff=0,quakeTrials=0,waterTrials=0;
 function compare(a,b){rows++;for(let [k,x] of Object.entries(a)){values++;let z=Math.abs(x-b[k]);if(!Number.isFinite(z)||z>1e-9)throw Error(k+": "+x+" != "+b[k]);maxDiff=Math.max(maxDiff,z)}}
 function stats(ws,p){const results=ws.map(w=>solve(w,p)),mean=Object.fromEntries(Object.keys(results[0]).map(k=>[k,results.reduce((s,x)=>s+x[k],0)/N]));const sd=Math.sqrt(results.reduce((s,x)=>s+(x.shortRate-mean.shortRate)**2,0)/(N-1)/N);quakeTrials+=N*M;return {...mean,shortRate_mcse:sd,worlds:N,household_trajectories:N*M}}
 for(const [name,c]of Object.entries(d.configs)){let ws=worlds(c);for(const [id,p]of Object.entries(d.policies))compare(stats(ws,p),d.results[name][id])}
 for(let cap of [10,25,50])for(let support of [8,24,40]){let ws=worlds({...d.configs["複合"],cap:[cap,cap],plannedSupport:support});for(let x of d.sensitivity.filter(x=>x.capacity_total===cap*2&&x.planned_support_median_h===support*DT))compare(stats(ws,d.policies[x.policy]),x)}
 const quake={rows,values,trial:quakeTrials,maxDiff};
 // Water: measure union via endpoint partition rather than interval merge.
 for(let median of [7,14]){let r=rng(d.seed+17),W=20000;let ws=Array.from({length:W},()=>{let z=normal(r);return {duration:median*Math.exp(.65*z),power:median*.65*Math.exp(.45*z+.45*normal(r)),water:median*.8*Math.exp(.45*z+.45*normal(r))}});
 for(let x of [...d.water,...d.waterSensitivity].filter(x=>x.isolation_median_days===median)){let count=0,loss=0,lower=0,power=0;for(let w of ws){const intervals=[[x.water_stock_days,Math.min(w.duration,Math.max(w.water,w.power))],[x.stock_days,w.duration],[x.backup_power_days,Math.min(w.duration,w.power)]].filter(([a,b])=>b>a);let ends=intervals.flat().sort((a,b)=>a-b),len=0;for(let i=1;i<ends.length;i++){let mid=(ends[i]+ends[i-1])/2;if(intervals.some(([a,b])=>a<=mid&&mid<b))len+=ends[i]-ends[i-1]}count+=+(len>0);loss+=len;lower+=Math.max(0,...intervals.map(([a,b])=>b-a));power+=+(x.backup_power_days<Math.min(w.duration,w.power))}waterTrials+=W;compare({shortage_rate:count/W,mean_shortage_days:loss/W,mean_max_individual_shortage_days:lower/W,power_shortage_rate:power/W},x)}
 }
 return {quake,water:{rows:rows-quake.rows,values:values-quake.values,trial:waterTrials},total:{rows,values,quakeTrials,waterTrials,maxDiff}};
}
const d=require('./phase5_reference.json');console.log(JSON.stringify(verifyCompound(d),null,2));
