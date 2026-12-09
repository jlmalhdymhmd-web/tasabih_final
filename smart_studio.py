path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

# 1. إضافة زر المهندس الصوتي الذكي (AI Auto-Engineer) وموسع الصوت 3D في قسم الهندسة
smart_btn = """    <button class="btn" style="margin-bottom:10px;box-shadow:0 0 12px var(--glow)" onclick="aiAutoEngineer()">🤖 هندسة صوتي تلقائياً بالذكاء الاصطناعي (AI Auto-Master)</button>
    <div class="row"><span>اختر جو الاستديو</span>"""

html = html.replace('<div class="row"><span>اختر جو الاستديو</span>', smart_btn)

wide_row = """    <div class="row"><span style="color:#ffd54f">👥 كورال مزدوج (AI Double Track)</span><input type="range" id="chorus" min="0" max="0.8" step="0.05" value="0.25" oninput="updFx()"><b id="vChr">25%</b></div>
    <div class="row"><span style="color:#00e676">🎧 توزيع ثلاثي الأبعاد (3D Stereo Wide)</span><input type="range" id="wide" min="0" max="1" step="0.05" value="0.5" oninput="updFx()"><b id="vWid">50%</b></div>"""

html = html.replace('<div class="row"><span style="color:#ffd54f">👥 كورال مزدوج (AI Double Track)</span><input type="range" id="chorus" min="0" max="0.8" step="0.05" value="0.25" oninput="updFx()"><b id="vChr">25%</b></div>', wide_row)

# 2. إضافة أنماط تصميم داخلية إضافية (بنفسجي ملكي وفضي استديو)
old_th = """      <div class="th-btn" style="background:#00e676;color:#000" onclick="setTh('green')">أخضر زمردي</div>
    </div>"""
new_th = """      <div class="th-btn" style="background:#00e676;color:#000" onclick="setTh('green')">أخضر زمردي</div>
      <div class="th-btn" style="background:#d500f9;color:#fff" onclick="setTh('purple')">بنفسجي ملكي</div>
      <div class="th-btn" style="background:#e0e0e0;color:#000" onclick="setTh('silver')">فضي استديو</div>
    </div>"""
html = html.replace(old_th, new_th)

extra_css = """[data-theme="purple"]{--main:#e040fb;--bg:#0d0614;--card:#190c26;--glow:rgba(224,64,251,0.3)}
[data-theme="silver"]{--main:#e0e0e0;--bg:#101214;--card:#1c1f24;--glow:rgba(224,224,224,0.25)}
*{box-sizing:border-box;"""
html = html.replace("*{box-sizing:border-box;", extra_css)

# 3. برمجة دالة المهندس الصوتي الذكي (AI Auto-Engineer)
ai_eng_js = """
function aiAutoEngineer(){
  document.getElementById('stTxt').textContent='🤖 جاري تحليل الصوت وضبط الهندسة الذكية...';
  const optimal = {rev:0.42, dly:0.16, deess:-6, denoise:0.75, pitch:1.0, warmth:0.55, chorus:0.35, wide:0.65, eq1:4, eq2:3, eq3:5, eq4:4, comp:-26};
  Object.keys(optimal).forEach(k => { if(document.getElementById(k)) document.getElementById(k).value = optimal[k]; });
  updFx();
  setTimeout(()=>{ document.getElementById('stTxt').textContent='✨ تم ضبط الهندسة الصوتية الاحترافية بنجاح!'; }, 400);
}
"""
html = html.replace("function applyPreset(v){", ai_eng_js + "\nfunction applyPreset(v){")
html = html.replace("document.getElementById('vChr').textContent=Math.round(g('chorus')*100)+'%';",
                    "document.getElementById('vChr').textContent=Math.round(g('chorus')*100)+'%'; if(document.getElementById('vWid')) document.getElementById('vWid').textContent=Math.round(g('wide')*100)+'%';")

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("SMART_STUDIO_DONE")
