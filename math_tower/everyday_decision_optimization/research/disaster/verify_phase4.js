// 架空モデル。現実の避難判断に使用しない。
function verifyFlood(d){
 const N=d.n,H=d.horizon_h;
 function rng(seed){let s=seed>>>0;return ()=>{s=(s+0x6D2B79F5)>>>0;let x=s;x=Math.imul(x^(x>>>15),x|1);x^=x+Math.imul(x^(x>>>7),x|61);return ((x^(x>>>14))>>>0)/2**32}}
 const norm=r=>Math.sqrt(-2*Math.log(Math.max(r(),1e-12)))*Math.cos(2*Math.PI*r());
 const clip=(x,a,b)=>Math.min(b,Math.max(a,x));
 function worlds(c,event){let r=rng(d.seed+(event?1:2));return Array.from({length:N},()=>{let z=norm(r),a=clip(Math.round(72+c.shift+8*z),24,100);let cut=[18,12].map(k=>clip(a-k+Math.round(5*norm(r)),8,H)),pred=cut.map(x=>clip(Math.round(x+c.forecastError*norm(r)),0,H));let early=r()<(event?c.earlyHit:c.earlyFalse)?clip(Math.round(24+4*norm(r)),4,40):Infinity,action=(event||r()<c.actionFalse)?clip(Math.round(48+4*norm(r)),24,65):Infinity,cancel=event?Infinity:clip(Math.round(60+5*norm(r)),45,H);let ready=clip(Math.ceil(12+c.delay+8*norm(r)),0,H),pre=clip(Math.ceil(2+c.delay*.25+3*norm(r)),0,H),prep=Math.max(1,Math.ceil(c.prep*Math.exp(.25*norm(r)))),dur=[4,5].map(k=>Math.max(1,Math.ceil(k*c.travel*Math.exp(.2*norm(r))))),shock=[Math.exp(.25*norm(r)),Math.exp(.25*norm(r))];return {cut,pred,early,action,cancel,ready,pre,prep,dur,shock}})}
 // Feasibility is non-increasing once all fixed prerequisites have been met.
 // Therefore no later hour can create a feasible route if none exists at first.
 function solve(w,p,m){let e=Math.min(w.early,w.action),t=Math.ceil(Math.max(p.departEarly?e:w.action,(p.prepareEarly?e:w.action)+w.prep,p.prearrange?Math.min(w.ready,w.pre):w.ready,0));if(t>=Math.min(H,w.cancel))return [0,0,0,0,0,0];let best=-1,v=Infinity;for(let i=0;i<(p.backup?2:1);i++){let l=Math.ceil(w.dur[i]*(1+Math.max(0,t-24)/48));if(t<w.cut[i]&&t+l+m<=w.pred[i]&&l<v){best=i;v=l}}if(best<0)return [0,0,0,0,0,0];let ok=t+Math.ceil(v*w.shock[best])<=Math.min(H,w.cut[best]);return [1,+ok,+!ok,+(best===1),+(t<w.action),t]}
 let rows=0,values=0,trial=0,maxDiff=0;
 function cmp(actual,ref){rows++;trial+=N;for(let [k,v] of Object.entries(actual)){values++;if(v===null){if(ref[k]!==null)throw Error(k);continue}let delta=Math.abs(v-ref[k]);if(!Number.isFinite(delta)||delta>1e-9)throw Error(k+" "+v+" "+ref[k]);maxDiff=Math.max(maxDiff,delta)}}
 function stats(ws,p,m){let s=[0,0,0,0,0,0];for(let w of ws)solve(w,p,m).forEach((x,i)=>s[i]+=x);return {n:N,departure_rate:s[0]/N,completion_rate:s[1]/N,no_departure_rate:1-s[0]/N,interrupted_rate:s[2]/N,backup_rate:s[3]/N,prior_action_rate:s[4]/N,mean_departure_h:s[0]?s[5]/s[0]:null}}
 for(let [name,c] of Object.entries(d.configs))for(let event of [true,false]){let ws=worlds(c,event);for(let [id,p] of Object.entries(d.policies))cmp(stats(ws,p,2),d.results[name][id][event?"serious":"no_inundation"])}
 for(let error of [2,6,14])for(let shift of [0,-12,-24]){let ws=worlds({...d.configs["基準"],forecastError:error,shift},true);for(let x of d.sensitivity.filter(z=>z.forecast_error_sd_h===error&&z.closure_shift_h===shift))cmp(stats(ws,d.policies[x.policy],x.buffer_h),x)}
 for(let median of [3,7,14]){let r=rng(d.seed+9),iso=Array.from({length:N},()=>median*Math.exp(.65*norm(r))).sort((a,b)=>a-b);for(let x of d.indoor.filter(z=>z.isolation_median_days===median)){let j=iso.findIndex(t=>t>x.stock_days);let tail=j<0?[]:iso.slice(j);cmp({resource_shortage_rate:tail.length/N,mean_shortage_days:tail.reduce((s,t)=>s+t-x.stock_days,0)/N},x)}}
 return {rows,values,trial,maxDiff};
}
const d=require('./phase4_reference.json');console.log(JSON.stringify(verifyFlood(d),null,2));
