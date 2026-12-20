import { chromium } from 'playwright';
import fs from 'fs';
const [a,bnd]=process.argv.slice(2).map(Number); const fps=30;
const B=JSON.parse(fs.readFileSync('blocks.json'));
const br=await chromium.launch(); const pg=await br.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+process.cwd()+'/overlay.html'); await pg.evaluate(s=>setBlocks(s),B);
await pg.evaluate(()=>Promise.all(['50px ON','italic 86px RCI','50px ON'].map(f=>document.fonts.load(f))));
fs.mkdirSync('media/ovf',{recursive:true}); let last=null;
for(let f=Math.round(a*fps);f<Math.round(bnd*fps);f++){
  await pg.evaluate(t=>show(t),f/fps);
  const html=await pg.evaluate(()=>document.getElementById('root').innerHTML);
  const p=`media/ovf/${String(f).padStart(5,'0')}.png`;
  if(html===last&&f>0)fs.copyFileSync(`media/ovf/${String(f-1).padStart(5,'0')}.png`,p);
  else await pg.screenshot({path:p,omitBackground:true});
  last=html;
}
await br.close();
