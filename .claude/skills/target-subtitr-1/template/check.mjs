import { chromium } from 'playwright';
import fs from 'fs';
const B=JSON.parse(fs.readFileSync('blocks.json'));
const F=fs.existsSync('face.json')?JSON.parse(fs.readFileSync('face.json')):{},G=fs.existsSync('glasses.json')?JSON.parse(fs.readFileSync('glasses.json')):{};
const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+process.cwd()+'/overlay.html'); await pg.evaluate(([s,f,g])=>{setBlocks(s);setFace(f,g)},[B,F,G]);
await pg.evaluate(()=>Promise.all(['66px MS','100px LB','104px OB'].map(f=>document.fonts.load(f))));
let bad=0;
for(const blk of B){
  let ts=[...blk.lines.flat().map(x=>x.t+0.3), blk.e-0.2, ...[0.05,0.15,0.3,0.5,0.7,0.9,1.2].map(d=>blk.s+d)];
  if(blk.items) ts.push(...blk.items.map(x=>x.t+0.4), ...blk.back.map(x=>x.t+0.5));
  ts=ts.filter(t=>t<blk.e&&t>=blk.s);
  const special=blk.kind==='list'||blk.kind==='final';
  for(const t of ts) for(const layer of ['front','back']){
    await pg.evaluate(([t,l])=>showL(t,l),[t,layer]);
    const r=await pg.evaluate(()=>{let L=1e9,R=-1e9,T=1e9,B=-1e9;document.querySelectorAll('.ln span, .fx, .pill, .bk').forEach(e=>{if(+getComputedStyle(e).opacity<0.05)return;const q=e.getBoundingClientRect();L=Math.min(L,q.left);R=Math.max(R,q.right);T=Math.min(T,q.top);B=Math.max(B,q.bottom)});return [L,R,T,B]});
    if(r[0]>1e8) continue;
    const yb=special?1560:690;
    if(r[0]<80||r[1]>1000||r[2]<220||r[3]>yb){bad++;console.log('BAD',layer,t.toFixed(2),r.map(Math.round));}
  }
}
console.log('blocks',B.length,'bad',bad);
for(const t of process.argv.slice(2).map(Number)) for(const l of ['front','back']){await pg.evaluate(([t,l])=>showL(t,l),[t,l]);await pg.screenshot({path:`frames/chk_${l}_${t.toFixed(2)}.png`,omitBackground:true});}
await b.close();
