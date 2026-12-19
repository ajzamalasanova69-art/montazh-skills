import { chromium } from 'playwright';
import fs from 'fs';
const [a,bnd]=process.argv.slice(2).map(Number); const fps=30;
const B=JSON.parse(fs.readFileSync('blocks.json'));
const F=fs.existsSync('face.json')?JSON.parse(fs.readFileSync('face.json')):{},G=fs.existsSync('glasses.json')?JSON.parse(fs.readFileSync('glasses.json')):{};
const br=await chromium.launch(); const pg=await br.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+process.cwd()+'/overlay.html'); await pg.evaluate(([s,f,g])=>{setBlocks(s);setFace(f,g)},[B,F,G]);
await pg.evaluate(()=>Promise.all(['66px MS','100px LB','104px OB'].map(f=>document.fonts.load(f))));
for(const [layer,dir] of [['front','media/ovf'],['back','media/ovb']]){
  fs.mkdirSync(dir,{recursive:true}); let last=null;
  for(let f=Math.round(a*fps);f<Math.round(bnd*fps);f++){
    await pg.evaluate(([t,l])=>showL(t,l),[f/fps,layer]);
    const html=await pg.evaluate(()=>document.getElementById('root').innerHTML);
    const p=`${dir}/${String(f).padStart(5,'0')}.png`;
    if(html===last){fs.copyFileSync(`${dir}/${String(f-1).padStart(5,'0')}.png`,p);}
    else await pg.screenshot({path:p,omitBackground:true});
    last=html;
  }
}
await br.close();
