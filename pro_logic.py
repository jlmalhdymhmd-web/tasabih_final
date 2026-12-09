path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

pro_js = """
let metOn=false, metIv=null, monOn=false, monStream=null, monSrc=null;
function toggleMetro(){
  initAudio();
  const b=document.getElementById('metBtn');
  if(!metOn){
    metOn=true; b.style.borderColor='var(--main)'; b.textContent='⏹️ إيقاف المترونوم';
    metIv=setInterval(()=>{
      const o=actx.createOscillator(), gn=actx.createGain();
      o.frequency.value=880; gn.gain.setValueAtTime(0.25,actx.currentTime);
      gn.gain.exponentialRampToValueAtTime(0.001,actx.currentTime+0.06);
      o.connect(gn); gn.connect(actx.destination); o.start(); o.stop(actx.currentTime+0.07);
    }, 545);
  }else{ metOn=false; clearInterval(metIv); b.style.borderColor='#3a4252'; b.textContent='⏱️ المترونوم (110 BPM)'; }
}

async function toggleMonitor(){
  initAudio();
  const b=document.getElementById('monBtn');
  if(!monOn){
    try{
      monStream=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true}});
      monSrc=actx.createMediaStreamSource(monStream);
      monSrc.connect(f1); monOn=true; b.style.borderColor='var(--main)'; b.textContent='🎧 السماع المباشر: يعمل';
    }catch(e){ alert('استخدم سماعات الرأس واسمح بالميكروفون'); }
  }else{
    if(monStream) monStream.getTracks().forEach(t=>t.stop());
    monOn=false; b.style.borderColor='#3a4252'; b.textContent='🎧 سماع مباشر (Monitor)';
  }
}

function saveMyPreset(){
  const ids=['rev','dly','deess','denoise','pitch','warmth','chorus','wide','eq1','eq2','eq3','eq4','comp','lim'];
  const cfg={}; ids.forEach(id=>{ if(document.getElementById(id)) cfg[id]=document.getElementById(id).value; });
  localStorage.setItem('ts_my_preset', JSON.stringify(cfg));
  alert('تم حفظ وزنيتك الهندسية بنجاح!');
}

function loadMyPreset(){
  const raw=localStorage.getItem('ts_my_preset');
  if(!raw){ alert('لا توجد وزنية محفوظة بعد'); return; }
  const cfg=JSON.parse(raw);
  Object.keys(cfg).forEach(id=>{ if(document.getElementById(id)) document.getElementById(id).value=cfg[id]; });
  updFx(); alert('تم استرجاع وزنيتك الهندسية!');
}
"""

html = html.replace("function sw(i,el){", pro_js + "\nfunction sw(i,el){")
html = html.replace("document.getElementById('vcmp').textContent=g('comp')+'dB';",
                    "document.getElementById('vcmp').textContent=g('comp')+'dB'; if(document.getElementById('vLim')) document.getElementById('vLim').textContent=g('lim')+'dB';")

# تحديث عداد Peak dB مع رسم الموجات
old_loop = "for(let i=0;i<data.length;i++){ const h=(data[i]/255)*c.height; ctx.fillStyle=col; ctx.fillRect(i*w,c.height-h,w-2,h); }"
new_loop = old_loop + """
    const avg=data.reduce((a,b)=>a+b,0)/data.length;
    const pct=Math.min(100, Math.round((avg/180)*100));
    const vu=document.getElementById('vuBar'), db=document.getElementById('dbVal');
    if(vu) vu.style.width=pct+'%';
    if(db) db.textContent=pct>0?('-'+Math.max(0,Math.round(36-(pct*0.36)))+' dB'):'-∞ dB';"""
html = html.replace(old_loop, new_loop)

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("PRO_LOGIC_READY")
