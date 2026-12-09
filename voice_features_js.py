path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

v_js = """
let isPaused=false, recCount=0;
function togglePauseRec(){
  if(!isRec || !recorder) return;
  const b=document.getElementById('pauseBtn');
  if(!isPaused){
    recorder.pause(); isPaused=true; b.textContent='▶️ استئناف التسجيل'; b.style.borderColor='var(--main)';
    document.getElementById('stTxt').textContent='⏸️ التسجيل متوقف مؤقتاً...';
  }else{
    recorder.resume(); isPaused=false; b.textContent='⏸️ إيقاف مؤقت'; b.style.borderColor='#3a4252';
    document.getElementById('stTxt').textContent='🔴 جاري استكمال التسجيل...';
  }
}

function addMarker(){
  const t=document.getElementById('clk').textContent;
  const s=sec;
  const box=document.getElementById('markersBox');
  const btn=document.createElement('button');
  btn.textContent='🚩 '+t;
  btn.style.cssText='background:#1e2430;color:var(--main);border:1px solid var(--main);border-radius:5px;padding:3px 7px;font-size:10px';
  btn.onclick=()=>{ if(voiceAudio.src){ voiceAudio.currentTime=s; voiceAudio.play(); } };
  box.appendChild(btn);
}

function seekTo(val){
  if(voiceAudio.duration){ voiceAudio.currentTime=(val/100)*voiceAudio.duration; }
  if(bgAudio.duration){ bgAudio.currentTime=(val/100)*bgAudio.duration; }
}

voiceAudio.ontimeupdate=()=>{
  if(voiceAudio.duration) document.getElementById('seekBar').value=(voiceAudio.currentTime/voiceAudio.duration)*100;
};
"""

html = html.replace("function sw(i,el){", v_js + "\nfunction sw(i,el){")

# تحديث المؤقت ليدعم الإيقاف المؤقت وتخطي الصمت، وإضافة التسجيل للقائمة تلقائياً
old_timer = "timerIv=setInterval(()=>{ sec++; document.getElementById('clk').textContent=String(Math.floor(sec/60)).padStart(2,'0')+':'+String(sec%60).padStart(2,'0'); },1000);"
new_timer = """timerIv=setInterval(()=>{
        if(isPaused) return;
        sec++; document.getElementById('clk').textContent=String(Math.floor(sec/60)).padStart(2,'0')+':'+String(sec%60).padStart(2,'0');
      },1000);"""
html = html.replace(old_timer, new_timer)

old_stop_cb = "recorder.onstop=()=>{ rawVoiceBlob=new Blob(chunks,{type:'audio/webm'}); recUrl=URL.createObjectURL(rawVoiceBlob); voiceAudio.src=recUrl; document.getElementById('stTxt').textContent='تم الحفظ • اضغط تشغيل لسماع الهندسة'; };"
new_stop_cb = """recorder.onstop=()=>{
        rawVoiceBlob=new Blob(chunks,{type:'audio/webm'}); recUrl=URL.createObjectURL(rawVoiceBlob); voiceAudio.src=recUrl;
        recCount++;
        const item=document.createElement('div');
        item.style.cssText='display:flex;justify-content:space-between;align-items:center;background:#0d1017;padding:6px 8px;border-radius:6px;margin-top:4px;font-size:11px;border:1px solid #262b36';
        const u=recUrl, b=rawVoiceBlob;
        item.innerHTML='<span>🎤 تسجيل رقم '+recCount+' ('+document.getElementById('clk').textContent+')</span><button style="background:var(--main);color:#000;border:none;border-radius:4px;padding:3px 8px;font-weight:bold">تشغيل</button>';
        item.querySelector('button').onclick=()=>{ rawVoiceBlob=b; recUrl=u; voiceAudio.src=u; playAll(); };
        document.getElementById('recList').prepend(item);
        document.getElementById('stTxt').textContent='تم الحفظ • اضغط تشغيل لسماع الهندسة';
      };"""
html = html.replace(old_stop_cb, new_stop_cb)
html = html.replace("if(isRec&&recorder){ recorder.stop(); micStream.getTracks().forEach(t=>t.stop()); isRec=false; }",
                    "if(isRec&&recorder){ recorder.stop(); micStream.getTracks().forEach(t=>t.stop()); isRec=false; isPaused=false; document.getElementById('pauseBtn').textContent='⏸️ إيقاف مؤقت'; }")

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("VOICE_LOGIC_READY")
