// Sensitivity: different dwell/refill rates by floor. Node.js 18+
function simulate(){
const N=12000, cap=600, lag=30, step=2, move=25, speed=.8;
const dist=Array.from({length:60},(_,j)=>j<15||j>=55?120:j<30||j>=45?70:20);
const scenarios=[
["低階だけ高回転",[[.012,.005,.002],[.022,.01,.004],[.045,.02,.007]],[900,7200,7200],1],
["低階だけ極端な高回転",[[.012,.005,.002],[.022,.01,.004],[.045,.02,.007]],[300,7200,7200],1],
["低階高回転・競争弱い",[[.012,.005,.002],[.022,.01,.004],[.045,.02,.007]],[900,7200,7200],[.1,1,1]]];
const policies=["空車低階・即","空車高階・即","2Fから各1周","2Fから各2周","2Fから各半周","空車低階・70m","表示適応"];
function random(seed){return ()=>{seed=(seed+0x6D2B79F5)|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296}}
const groups={};
function add(k,t,d,f){(groups[k]??=[]).push([t,d,f])}
for(let si=0;si<scenarios.length;si++){
 const [label,p,dwell,competition]=scenarios[si];
 const rates=dist.flatMap(()=>[]); // slot-specific CTMC
 const q=Array.from({length:180},(_,i)=>p[Math.floor(i/60)][dist[i%60]===120?0:dist[i%60]===70?1:2]);
 const a=q.map((_,i)=>1/dwell[Math.floor(i/60)]),b=q.map((x,i)=>a[i]*(1-x)/x*(Array.isArray(competition)?competition[Math.floor(i/60)]:competition)),eq=b.map((x,i)=>a[i]/(a[i]+x));
 const decay=b.map((x,i)=>Array.from({length:cap+lag+1},(_,t)=>Math.exp(-(a[i]+x)*t)));
 for(let run=0;run<N;run++){
  const seed=(Math.imul(si+1,10000019)+run*17)|0, r=random(seed);
  const initial=Uint8Array.from(q,x=>r()<x?1:0), sign=[0,1,2].map(f=>initial.subarray(f*60,f*60+60).some(Boolean));
  const pattern=sign.map(x=>x?"空":"満").join("");
  for(let pi=0;pi<policies.length;pi++){
   const pol=policies[pi], rand=random(seed^0x54af1234), state=initial.slice(), last=new Int16Array(180).fill(-lag);
   let t=0,f=0,park=-1; const open=[0,1,2].filter(x=>sign[x]), closed=[0,1,2].filter(x=>!sign[x]);
   let order=pi===1?[...open.reverse(),...closed]:pi===2||pi===3||pi===4?[0,1,2]:[...open,...closed];
   const budget=pi===3?120:pi===4?30:60;
   let visits=0;
   while(t<cap&&park<0){
    const next=order[visits%3];t+=Math.abs(next-f)*move; f=next;
    // start at ramp every visit, and scan cyclically, no reservation of skipped slots
    const limit=budget;
    for(let j=0;j<limit&&t+step<=cap;j++){
     t+=step;const i=f*60+j%60,dt=t-last[i],z=eq[i]+(state[i]-eq[i])*decay[i][dt];
     state[i]=rand()<z?1:0;last[i]=t;
     const near=(pi===5||pi===6&&open.length===3)&&visits<3&&j<45;
     if(state[i]&&(!near||dist[i%60]<=70)){park=i;break}
    }
    visits++;
   }
   const success=park>=0, total=success?t+f*move+2*dist[park%60]/speed:cap+300;
   add(label+"|"+pol,total,success?dist[park%60]:-1,success?f:-1);
   add(label+"|"+pattern+"|"+pol,total,success?dist[park%60]:-1,success?f:-1);
  }
 }
}
const output={};
for(const [k,v] of Object.entries(groups)){
 const times=v.map(x=>x[0]).sort((a,b)=>a-b),n=v.length,ok=v.filter(x=>x[1]>=0);
 output[k]={n,mean:+(times.reduce((a,b)=>a+b,0)/n/60).toFixed(3),p95:+(times[Math.ceil(n*.95)-1]/60).toFixed(3),success:+(ok.length/n*100).toFixed(2),walk:ok.length?+(ok.reduce((a,b)=>a+b[1],0)/ok.length).toFixed(1):null};
}
return output;
}

console.log(JSON.stringify(simulate(),null,2));
