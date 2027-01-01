// draws road.png and text.png, the two hand-drawn parts of the finished map
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2304,height:4096}});await p.goto('file://'+__dirname+'/map.html');await p.evaluate(()=>document.fonts.ready);
for(const [k,o] of [['road','text'],['text','road']]){await p.evaluate(([k,o])=>{document.getElementById(k).style.display='';document.getElementById(o).style.display='none'},[k,o]);await p.screenshot({path:__dirname+'/'+k+'.png',omitBackground:true})}await b.close()})()
