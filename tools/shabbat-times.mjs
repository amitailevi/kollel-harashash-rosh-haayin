// Shabbat and holiday times table for the page. usage: node gen.mjs FROM TO > shabbat.json
import {Zmanim,GeoLocation,HDate,HebrewCalendar,flags} from '@hebcal/core';
import fs from 'fs';
const [F,TO]=process.argv.slice(2);
// same places and minutes before sunset as in the leaflet
const C=[['ראש העין',32.0956,34.9568,30],['חולון',32.0158,34.7874,20],['תל אביב',32.0853,34.7818,20],['ירושלים',31.778,35.2354,40],['חיפה',32.794,34.9896,30],['באר שבע',31.253,34.7915,20]];
const hm=(x,up)=>new Date((up?Math.ceil:Math.floor)(+x/60000)*60000).toLocaleTimeString('en-GB',{timeZone:'Asia/Jerusalem',hour:'2-digit',minute:'2-digit'});
const Z=(la,lo,d)=>new Zmanim(new GeoLocation('x',la,lo,0,'Asia/Jerusalem'),d,false);
const p=n=>String(n).padStart(2,'0'), iso=d=>`${d.getFullYear()}-${p(d.getMonth()+1)}-${p(d.getDate())}`;
const chag=d=>HebrewCalendar.getHolidaysOnDate(new HDate(d),true)?.filter(e=>(e.getFlags?.()??e.mask??0)&flags.CHAG)||[];
const holy=d=>d.getDay()==6||chag(d).length>0;
const add=(d,n)=>new Date(d.getFullYear(),d.getMonth(),d.getDate()+n);
const strip=s=>s.replace(/[\u0591-\u05c7]/g,m=>m=='\u05be'?'־':'');
const out=[];
for(let d=new Date(F+'T12:00');iso(d)<=TO;d=add(d,1)){
 if(holy(d)||!holy(add(d,1)))continue;
 let last=add(d,1);while(holy(add(last,1)))last=add(last,1);
 const names=[];
 for(let x=add(d,1);x<=last;x=add(x,1)){
  const h=chag(x).map(e=>strip(e.renderBrief('he')));
  if(h.length)names.push(...h);
  else {const e=HebrewCalendar.calendar({start:x,end:x,il:true,sedrot:true,noHolidays:true})[0];names.push(e?strip(e.renderBrief('he')):'שבת חול המועד')}
 }
 out.push({e:iso(d),x:iso(last),n:[...new Set(names)],h:strip(new HDate(add(d,1)).renderGematriya(true)),
  t:C.map(([n,la,lo,m])=>[n,hm(+Z(la,lo,d).sunset()-m*60000,0),hm(Z(la,lo,last).tzeit(8.5),1)])});
}
console.log('['+out.map(o=>JSON.stringify(o)).join(',\n')+']');
