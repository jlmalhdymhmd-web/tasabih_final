path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

bl_js = """
let layer1Audio = new Audio();
function setBandLab(mode){
  const cfgs = {
    autopitch: {rev:0.32, dly:0.18, deess:-7, denoise:0.75, pitch:1.0, warmth:0.5, chorus:0.45, wide:0.7, eq1:2, eq2:-1, eq3:6, eq4:6, comp:-28},
    rap:       {rev:0.18, dly:0.12, deess:-8, denoise:0.8,  pitch:1.0, warmth:0.65, chorus:0.15, wide:0.5, eq1:5, eq2:1, eq3:7, eq4:5, comp:-32},
    acoustic:  {rev:0.48, dly:0.15, deess:-5, denoise:0.65, pitch:1.0, warmth:0.45, chorus:0.25, wide:0.6, eq1:3, eq2:3, eq3:4, eq4:3, comp:-22},
    stadium:   {rev:0.80, dly:0.35, deess:-6, denoise:0.7,  pitch:1.0, warmth:0.55, chorus:0.50, wide:0.9, eq1:4, eq2:2, eq3:5, eq4:5, comp:-26}
  }[mode];
  Object.keys(cfgs).forEach(k => { if(document.getElementById(k)) document.getElementById(k).value = cfgs[k]; });
  updFx();
  showToast('تم تفعيل سلسلة BandLab: ' + mode.toUpperCase());
}

function setBLMaster(m){
  const mc = {
    universal: {eq1:3, eq4:4, comp:-24, lim:-1},
    fire:      {eq1:7, eq4:3, comp:-30, lim:-0.5},
    clarity:   {eq1:1, eq4:8, comp:-26, lim:-1},
    tape:      {eq1:5, eq4:2, comp:-22, lim:-1.5}
  }[m];
  Object.keys(mc).forEach(k => { if(document.getElementById(k)) document.getElementById(k).value = mc[k]; });
  updFx();
  showToast('ماسترينج BandLab: ' + m.toUpperCase());
}

function lockLayer2(){
  if(!recUrl){ alert('سجل المسار الأول أولاً!'); return; }
  layer1Audio.src = recUrl;
  layer1Audio.volume = 0.85;
  showToast('تم تثبيت المسار 1! اضغط تسجيل الآن لإضافة الكورال');
  document.getElementById('stTxt').textContent = '🎙️ جاهز لتسجيل الطبقة الثانية (Overdub) فوق المسار 1';
}
"""

html = html.replace("function sw(i,el){", bl_js + "\nfunction sw(i,el){")

# تشغيل وإيقاف المسار الأول المثبت مع التسجيل والتشغيل (Multi-Track)
html = html.replace("if(bgAudio.src){ bgAudio.currentTime=0; bgAudio.play(); }",
                    "if(bgAudio.src){ bgAudio.currentTime=0; bgAudio.play(); } if(layer1Audio.src){ layer1Audio.currentTime=0; layer1Audio.play(); }")
html = html.replace("voiceAudio.pause(); bgAudio.pause();",
                    "voiceAudio.pause(); bgAudio.pause(); layer1Audio.pause();")

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("BANDLAB_LOGIC_DONE")
