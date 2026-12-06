// 公的集計の代理曲線。個別復旧・飲料水不足・避難安全の推定には使用しない。
function verifyRecovery(d,e){
 const points=[[0,95491],[7,59334],[30,40890],[64,17250],[92,6680]],peak=points[0][1],obs=points.map(([day,count])=>({day,count,remaining:count/peak}));
 const eq=(a,b,tol=1e-10)=>{if(!Number.isFinite(a)||!Number.isFinite(b)||Math.abs(a-b)>tol)throw Error(`${a} != ${b}, tol=${tol}`)};
 for(let i=0;i<obs.length;i++)for(let key of Object.keys(obs[i]))eq(obs[i][key],d.obs[i][key]);
 const [a,b]=obs.slice(1,3),x1=Math.log(a.day),x2=Math.log(b.day),y1=Math.log(-Math.log(a.remaining)),y2=Math.log(-Math.log(b.remaining)),k=(y2-y1)/(x2-x1),scale=Math.exp(x1-y1/k);
 const h1=-Math.log(a.remaining)/a.day,h2=(Math.log(a.remaining)-Math.log(b.remaining))/(b.day-a.day),sigma=.45*Math.SQRT2;
 eq(k,d.fit.shape);eq(scale,d.fit.scale_days);eq(scale*Math.log(2)**(1/k),d.fit.median_days);eq(h1,e.hazard_before_day7);eq(h2,e.hazard_after_day7);eq(7+(Math.log(2)-7*h1)/h2,e.median_days);
 function simpson(f,a,b,n=1024){if(b<=a)return 0;let h=(b-a)/n,total=f(a)+f(b);for(let i=1;i<n;i++)total+=(i%2?4:2)*f(a+i*h);return h*total/3}
 // Independent normal CDF by integration, not the original rational approximation.
 function tail(z){if(z===0)return .5;let area=simpson(t=>Math.exp(-t*t/2)/Math.sqrt(2*Math.PI),0,Math.abs(z),1024);return z>0?Math.max(0,.5-area):Math.min(1,.5+area)}
 const lognorm=(t,m)=>t<=0?1:tail(Math.log(t/m)/sigma),weibull=t=>Math.exp(-Math.pow(t/scale,k)),piece=t=>Math.exp(-h1*Math.min(t,7)-h2*Math.max(0,t-7));
 const models={old_4d:t=>lognorm(t,4),old_8d:t=>lognorm(t,8),weibull};
 function integral(model,B,U){if(U<=B)return 0;if(model==="weibull")return simpson(weibull,B,U,8192);
  if(model==="piece"){const part=(a,b,rate,base,origin)=>b>a?base*(Math.exp(-rate*(a-origin))-Math.exp(-rate*(b-origin)))/rate:0;return part(B,Math.min(U,7),h1,1,0)+part(Math.max(B,7),U,h2,Math.exp(-7*h1),7)}
  const m=model==="old_4d"?4:8;const F=t=>t*lognorm(t,m)+m*Math.exp(sigma*sigma/2)*(1-tail((Math.log(t/m)-sigma*sigma)/sigma));return F(U)-F(B)
 }
 let maxPrediction=0,maxIntegral=0,maxBounds=0,checks=0;
 for(let row of d.predictions)for(let [key,fn]of Object.entries(models)){let v=fn(row.day);maxPrediction=Math.max(maxPrediction,Math.abs(v-row[key]));eq(v,row[key],1e-7);checks++}
 for(let row of e.rows){eq(piece(row.day),row.piecewise_exponential);checks++}
 for(let row of d.scenarios){let U=Math.min(row.horizon_days,row.alternate_supply_day??Infinity),B=row.stock_days,p=U>B?models[row.model](B):0,I=integral(row.model,B,U);eq(p,row.shortage_rate,1e-7);maxIntegral=Math.max(maxIntegral,Math.abs(I-row.mean_shortage_days));eq(I,row.mean_shortage_days,.001);checks+=2}
 for(let row of e.scenarios){let U=Math.min(row.horizon_days,row.alternate_supply_day??Infinity);let I=integral("piece",row.stock_days,U);eq(I,row.mean_shortage_days,.001);maxIntegral=Math.max(maxIntegral,Math.abs(I-row.mean_shortage_days));eq(U>row.stock_days?piece(row.stock_days):0,row.shortage_rate);checks+=2}
 for(let row of d.bounds){let low=0,high=0,lin=0;for(let i=1;i<obs.length;i++){let p=obs[i-1],q=obs[i],l=Math.max(row.stock_days,p.day);if(l>=q.day)continue;let length=q.day-l,sl=p.remaining+(q.remaining-p.remaining)*(l-p.day)/(q.day-p.day);low+=length*q.remaining;high+=length*p.remaining;lin+=length*(sl+q.remaining)/2}
 eq(low,row.lower);eq(high,row.upper);eq(lin,row.linear_proxy_days,.001);maxBounds=Math.max(maxBounds,Math.abs(lin-row.linear_proxy_days));checks+=3}
 const rate=-(a.day*Math.log(a.remaining)+b.day*Math.log(b.remaining))/(a.day**2+b.day**2),expo=t=>Math.exp(-rate*t);
 const comparisons=Object.fromEntries(Object.entries({...models,piece,exponential_two_points:expo}).map(([name,f])=>[name,{day64:f(64),day92:f(92),mae_pp:50*(Math.abs(f(64)-obs[3].remaining)+Math.abs(f(92)-obs[4].remaining))}]));
 for(let key of Object.keys(d.fit.mae))eq(comparisons[key].mae_pp/100,d.fit.mae[key],1e-7);
 eq(comparisons.piece.mae_pp/100,e.mae);
 return {checks:checks+4,scenario_rows:d.scenarios.length+e.scenarios.length,maxPrediction,maxIntegral,maxBounds,comparisons,rate,warning:"Aggregate proxy; source page images not verified; post-hoc exploratory models, not external validation."};
}
console.log(JSON.stringify(verifyRecovery(require('./phase6_reference.json'),require('./phase6_compare_reference.json')),null,2));
