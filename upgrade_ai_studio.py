path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

# 1. إضافة أزرار الإيقاع الموسيقي المدمج في الميكسر
beat_box = """    <div class="row"><span style="color:#00e676">✂️ عزل صوت المغني (إبقاء اللحن)</span><input type="range" id="vCut" min="0" max="1" step="0.05" value="0.85" oninput="updFx()"><b id="vCutTxt">85%</b></div>
    <div style="margin-top:8px;display:grid;grid-template-columns:1fr 1fr;gap:6px">
      <button class="btn btn-dark" id="beatBtn" onclick="toggleBeat()">🥁 تشغيل إيقاع استديو مدمج</button>
      <select id="beatStyle" onchange="if(beatOn){toggleBeat();toggleBeat();}" style="width:100%">
        <option value="oriental">إيقاع مقسوم شرقي (110 BPM)</option>
        <option value="khaleeji">إيقاع خليجي طربي (100 BPM)</option>
        <option value="pop">إيقاع بوب عالمي (120 BPM)</option>
      </select>
    </div>"""

html = html.replace('<div class="row"><span style="color:#00e676">✂️ عزل صوت المغني (إبقاء اللحن)</span><input type="range" id="vCut" min="0" max="1" step="0.05" value="0.85" oninput="updFx()"><b id="vCutTxt">85%</b></div>', beat_box)

# 2. إضافة مؤثرات الذكاء الاصطناعي في تبويب الهندسة
ai_fx = """    <div class="row"><span style="color:#00e5ff">🔇 إزالة التشويش والضوضاء (Denoiser)</span><input type="range" id="denoise" min="0" max="1" step="0.05" value="0.6" oninput="updFx()"><b id="vDen">60%</b></div>
    <div class="row"><span style="color:#ffd54f">🤖 طبقة صوت الفنان (AI Pitch Tone)</span><input type="range" id="pitch" min="0.88" max="1.12" step="0.01" value="1.0" oninput="updFx()"><b id="vPit">طبيعي</b></div>
    <div class="row"><span style="color:#ffd54f">🔥 دفء الحنجرة (AI Tube Warmth)</span><input type="range" id="warmth" min="0" max="1" step="0.05" value="0.35" oninput="updFx()"><b id="vWrm">35%</b></div>
    <div class="row"><span style="color:#ffd54f">👥 كورال مزدوج (AI Double Track)</span><input type="range" id="chorus" min="0" max="0.8" step="0.05" value="0.25" oninput="updFx()"><b id="vChr">25%</b></div>"""

html = html.replace('<div class="row"><span style="color:#00e5ff">🔇 إزالة التشويش والضوضاء (Denoiser)</span><input type="range" id="denoise" min="0" max="1" step="0.05" value="0.6" oninput="updFx()"><b id="vDen">60%</b></div>', ai_fx)

# 3. تحديث الجافاسكربت لتشغيل الإيقاع المدمج ومؤثرات الذكاء الاصطناعي
ai_js = """
let beatOn=false, beatIv=null;
function toggleBeat(){
  initAudio();
  const btn=document.getElementById('beatBtn');
  if(!beatOn){
    beatOn=true; btn.textContent='⏹️ إيقاف الإيقاع المدمج'; btn.style.borderColor='var(--main)';
    const st=document.getElementById('beatStyle').value;
    const bpm=st==='pop'?120:(st==='khaleeji'?100:110);
    let step=0;
    beatIv=setInterval(()=>{
      const now=actx.currentTime;
      const osc=actx.createOscillator(), gn=actx.createGain();
      const isDum=(step%4===0)||(st==='oriental'&&step%4===3)||(st==='khaleeji'&&step%4===2);
      osc.type=isDum?'sine':'triangle';
      osc.frequency.setValueAtTime(isDum?115:320, now);
      osc.frequency.exponentialRampToValueAtTime(isDum?42:90, now+0.12);
      gn.gain.setValueAtTime(g('bgVol')*0.7, now);
      gn.gain.exponentialRampToValueAtTime(0.001, now+0.14);
      osc.connect(gn); gn.connect(actx.destination);
      osc.start(now); osc.stop(now+0.15);
      step++;
    }, (60/bpm/2)*1000);
  }else{
    beatOn=false; clearInterval(beatIv); btn.textContent='🥁 تشغيل إيقاع استديو مدمج'; btn.style.borderColor='#3a4252';
  }
}
function g(id){ return parseFloat(document.getElementById(id).value); }
"""

html = html.replace("function sw(i,el){", ai_js + "\nfunction sw(i,el){")

old_upd = "document.getElementById('vDen').textContent=Math.round(g('denoise')*100)+'%';"
new_upd = old_upd + """
  const pt=g('pitch');
  document.getElementById('vPit').textContent=pt===1?'طبيعي':(pt<1?'أعمق ('+pt+')':'أحدّ ('+pt+')');
  document.getElementById('vWrm').textContent=Math.round(g('warmth')*100)+'%';
  document.getElementById('vChr').textContent=Math.round(g('chorus')*100)+'%';
  voiceAudio.playbackRate=pt;"""
html = html.replace(old_upd, new_upd)

html = html.replace("vCut:g('vCut'), denoise:g('denoise') };",
                    "vCut:g('vCut'), denoise:g('denoise'), pitch:g('pitch'), warmth:g('warmth'), chorus:g('chorus') };")

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("WORLD_STUDIO_READY")
