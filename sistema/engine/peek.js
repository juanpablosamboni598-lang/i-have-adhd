// Uso: node peek.js video.json prefijo t1 t2 ... -> capturas sueltas
const { chromium } = require('playwright'); const fs=require('fs'),path=require('path');
const [, , j, out, ...ts]=process.argv; const v=JSON.parse(fs.readFileSync(j));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(__dirname,v.player),{waitUntil:'networkidle'});await p.evaluate(v=>window.setup(v),v);await p.evaluate(()=>document.fonts.ready);
for(const t of ts){await p.evaluate(t=>window.renderAt(t),+t);await p.evaluate(()=>window.waitVideos?window.waitVideos():null);await p.screenshot({path:`${out}_${t}.png`})}await b.close()})();
