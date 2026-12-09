path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

# 1. إضافة شريط عزل صوت المغني في قسم الميكسر
old_bg = '<div class="row"><span>سرعة اللحن (Tempo)</span><input type="range" id="spd" min="0.8" max="1.2" step="0.05" value="1" oninput="updFx()"><b id="vSpd">1.0x</b></div>'
new_bg = old_bg + '\n    <div class="row"><span style="color:#00e676">✂️ عزل صوت المغني (إبقاء اللحن)</span><input type="range" id="vCut" min="0" max="1" step="0.05" value="0.85" oninput="updFx()"><b id="vCutTxt">85%</b></div>'
html = html.replace(old_bg, new_bg)

# 2. إضافة مزيل التشويش وقوالب أصوات الفنانين في قسم الهندسة
old_preset = """      <select id="preset" onchange="applyPreset(this.value)">
        <option value="studio">استديو احترافي (Studio Vocal)</option>
        <option value="mosque">صدى مسجد روحاني (Mosque)</option>
        <option value="hall">قاعة حفلات (Concert Hall)</option>
        <option value="radio">إذاعة وبودكاست (Radio Warm)</option>
      </select>"""

new_preset = """      <select id="preset" onchange="applyPreset(this.value)">
        <option value="studio">استديو احترافي (Studio Vocal)</option>
        <option value="tarab">طرب أصيل (أم كلثوم / عبد الحليم)</option>
        <option value="romantic">رومانسي دافئ (عمرو دياب / تامر)</option>
        <option value="khaleeji">فخامة خليجية (محمد عبده / المهندس)</option>
        <option value="autotune">بوب وراب حديث (Auto-Tune Crisp)</option>
        <option value="mosque">صدى مسجد روحاني (Mosque)</option>
      </select>"""
html = html.replace(old_preset, new_preset)

old_deess = '<div class="row"><span>تصفية حرف السين (De-Esser)</span><input type="range" id="deess" min="-15" max="0" step="1" value="-5" oninput="updFx()"><b id="vDe">-5dB</b></div>'
new_deess = old_deess + '\n    <div class="row"><span style="color:#00e5ff">🔇 إزالة التشويش والضوضاء (Denoiser)</span><input type="range" id="denoise" min="0" max="1" step="0.05" value="0.6" oninput="updFx()"><b id="vDen">60%</b></div>'
html = html.replace(old_deess, new_deess)

# 3. تحديث دوال الجافاسكربت لتشغيل عزل الصوت الحي وقوالب الفنانين
old_apply = """function applyPreset(v){
  const p={studio:[0.3,0.12,3,2,4,3,-22],mosque:[0.75,0.35,4,3,2,2,-24],hall:[0.6,0.25,2,1,3,4,-20],radio:[0.1,0.05,5,3,4,2,-28]}[v];
  ['rev','dly','eq1','eq2','eq3','eq4','comp'].forEach((id,idx)=>document.getElementById(id).value=p[idx]);
  updFx();
}"""

new_apply = """function applyPreset(v){
  const p={
    studio:[0.3,0.12,3,2,4,3,-22],
    tarab:[0.65,0.28,5,4,3,2,-24],
    romantic:[0.38,0.16,4,3,5,4,-26],
    khaleeji:[0.58,0.24,6,3,4,3,-23],
    autotune:[0.25,0.18,2,-2,7,6,-30],
    mosque:[0.78,0.35,4,3,2,2,-24]
  }[v];
  ['rev','dly','eq1','eq2','eq3','eq4','comp'].forEach((id,idx)=>document.getElementById(id).value=p[idx]);
  updFx();
}"""
html = html.replace(old_apply, new_apply)

# ربط عزل الصوت الحي في التشغيل المباشر وتمرير المعاملات للخادم
html = html.replace("document.getElementById('vSpd').textContent=g('spd').toFixed(2)+'x';",
                    "document.getElementById('vSpd').textContent=g('spd').toFixed(2)+'x'; document.getElementById('vCutTxt').textContent=Math.round(g('vCut')*100)+'%'; document.getElementById('vDen').textContent=Math.round(g('denoise')*100)+'%';")

html = html.replace("const params = { vcVol:g('vcVol'), bgVol:g('bgVol'), spd:g('spd'), rev:g('rev'), eq1:g('eq1'), eq2:g('eq2'), eq3:g('eq3'), eq4:g('eq4'), comp:g('comp') };",
                    "const params = { vcVol:g('vcVol'), bgVol:g('bgVol'), spd:g('spd'), rev:g('rev'), eq1:g('eq1'), eq2:g('eq2'), eq3:g('eq3'), eq4:g('eq4'), comp:g('comp'), vCut:g('vCut'), denoise:g('denoise') };")

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("ARTIST_FX_ADDED")
