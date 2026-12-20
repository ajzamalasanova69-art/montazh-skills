import { chromium } from 'playwright';
import fs from 'fs';
const B=JSON.parse(fs.readFileSync('blocks.json'));
const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+process.cwd()+'/overlay.html'); await pg.evaluate(s=>setBlocks(s),B);
await pg.evaluate(()=>Promise.all(['50px ON','italic 86px RCI','50px ON'].map(f=>document.fonts.load(f))));
let bad=0;
for(const blk of B){
  const ts=[...blk.words.map(x=>x.t+0.25), blk.e-0.1].filter(t=>t<blk.e&&t>=blk.s);
  for(const t of ts){
    await pg.evaluate(t=>show(t),t);
    const r=await pg.evaluate(()=>{let L=1e9,R=-1e9,T=1e9,B=-1e9;document.querySelectorAll('.w').forEach(e=>{if(+getComputedStyle(e).opacity<0.05)return;const q=e.getBoundingClientRect();L=Math.min(L,q.left);R=Math.max(R,q.right);T=Math.min(T,q.top);B=Math.max(B,q.bottom)});return [L,R,T,B]});
    if(r[0]>1e8)continue;
    if(r[0]<120||r[1]>960||r[2]<250||r[3]>(blk.kind==='card'?850:660)){bad++;console.log('BAD',t.toFixed(2),r.map(Math.round));}
  }
}
console.log('blocks',B.length,'bad',bad);
for(const t of process.argv.slice(2).map(Number)){await pg.evaluate(t=>show(t),t);await pg.screenshot({path:`frames/j_${t.toFixed(2)}.png`,omitBackground:true});}
await b.close();
