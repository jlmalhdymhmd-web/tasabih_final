path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

# 1. إضافة قوالب BandLab FX ووضعية الماسترينج في قسم الهندسة
bl_presets = """    <button class="btn" style="margin-bottom:10px;box-shadow:0 0 12px var(--glow)" onclick="aiAutoEngineer()">🤖 هندسة صوتي تلقائياً بالذكاء الاصطناعي (AI Auto-Master)</button>
    <div style="background:#0d1017;border:1px solid var(--main);border-radius:8px;padding:8px;margin-bottom:8px">
      <div style="color:var(--main);font-size:11px;font-weight:bold;margin-bottom:5px">🔥 سلاسل هندسة BandLab الجاهزة (FX Chains):</div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:5px">
        <button class="btn btn-dark" style="margin:0;padding:7px;font-size:10px" onclick="setBandLab('autopitch')">🎤 BandLab AutoPitch</button>
        <button class="btn btn-dark" style="margin:0;padding:7px;font-size:10px" onclick="setBandLab('rap')">⚡ BandLab Crisp Rap</button>
        <button class="btn btn-dark" style="margin:0;padding:7px;font-size:10px" onclick="setBandLab('acoustic')">🎻 BandLab Acoustic</button>
        <button class="btn btn-dark" style="margin:0;padding:7px;font-size:10px" onclick="setBandLab('stadium')">🏟️ BandLab Stadium</button>
      </div>
      <div class="row" style="margin-bottom:0"><span>🎚️ ماسترينج BandLab:</span>
        <select id="blMaster" onchange="setBLMaster(this.value)">
          <option value="universal">Universal (متوازن عالمي)</option>
          <option value="fire">Fire (قوة وباص عميق)</option>
          <option value="clarity">Clarity (وضوح الكلمات)</option>
          <option value="tape">Tape (دفء استديو كلاسيكي)</option>
        </select>
      </div>
    </div>"""

html = html.replace('<button class="btn" style="margin-bottom:10px;box-shadow:0 0 12px var(--glow)" onclick="aiAutoEngineer()">🤖 هندسة صوتي تلقائياً بالذكاء الاصطناعي (AI Auto-Master)</button>', bl_presets)

# 2. إضافة زر تسجيل طبقة صوتية ثانية (Track 2 Overdub) في الميكسر
overdub_btn = """    <div class="row"><span>تضخيم صوتك (Gain)</span><input type="range" id="vcVol" min="0.5" max="2.5" step="0.1" value="1.4" oninput="updFx()"><b id="vVc">140%</b></div>
    <button class="btn btn-dark" id="layer2Btn" onclick="lockLayer2()">➕ تثبيت التسجيل كـ (Track 1) وتسجيل كورال فوقه</button>"""
html = html.replace('<div class="row"><span>تضخيم صوتك (Gain)</span><input type="range" id="vcVol" min="0.5" max="2.5" step="0.1" value="1.4" oninput="updFx()"><b id="vVc">140%</b></div>', overdub_btn)

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("BANDLAB_UI_READY")
