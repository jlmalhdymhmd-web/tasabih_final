path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

ab_js = """
let isBypass=false;
function toggleAB(){
  initAudio();
  isBypass = !isBypass;
  const b = document.getElementById('abBtn');
  if(isBypass){
    b.textContent='🔇 A/B: صوت خام (بدون هندسة)'; b.style.color='#ff5252';
    if(f1){ f1.gain.value=0; f2.gain.value=0; f3.gain.value=0; f4.gain.value=0; dlyG.gain.value=0; }
  }else{
    b.textContent='🔄 مقارنة A/B (المهندس يعمل)'; b.style.color='var(--main)';
    updFx();
  }
}
const notes=['C (دو)','C#','D (ري)','D#','E (مي)','F (فا)','F#','G (صول)','G#','A (لا)','A#','B (سي)'];
"""

html = html.replace("function sw(i,el){", ab_js + "\nfunction sw(i,el){")

old_clr = "if(document.getElementById('vWid')) document.getElementById('vWid').textContent=Math.round(g('wide')*100)+'%';"
new_clr = old_clr + """
  if(document.getElementById('vClr')){
    const cl=g('clarity');
    document.getElementById('vClr').textContent='+'+cl+'dB';
    if(f4 && !isBypass) f4.gain.value = g('eq4') + (cl * 0.5);
  }"""
html = html.replace(old_clr, new_clr)

# تحديث كاشف النوتة الموسيقية الحي أثناء التشغيل
old_db = "if(db) db.textContent=pct>0?('-'+Math.max(0,Math.round(36-(pct*0.36)))+' dB'):'-∞ dB';"
new_db = old_db + """
    const nt=document.getElementById('noteTxt');
    if(nt && pct>8){
      let maxI=0; for(let i=1;i<data.length;i++) if(data[i]>data[maxI]) maxI=i;
      nt.textContent=notes[maxI % 12];
    }else if(nt){ nt.textContent='--'; }"""
html = html.replace(old_db, new_db)

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("AI_LOGIC_READY")
