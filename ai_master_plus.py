path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

# 1. إضافة كاشف النغمة الحية وزر مقارنة A/B في شاشة LCD
lcd_add = """    <div class="clk" id="clk">00:00</div>
  </div>
  <div style="display:flex;justify-content:space-between;align-items:center;margin-top:4px;font-size:11px">
    <span style="color:var(--main)">🎵 النغمة الحية: <b id="noteTxt">--</b></span>
    <button id="abBtn" onclick="toggleAB()" style="background:#1e2430;color:var(--main);border:1px solid var(--main);border-radius:6px;padding:3px 8px;font-size:10px;font-weight:bold">🔄 مقارنة A/B (المهندس يعمل)</button>
  </div>"""
html = html.replace('    <div class="clk" id="clk">00:00</div>\n  </div>', lcd_add)

# 2. إضافة اختيار المقام الموسيقي ومعالج الوضوح AI Clarity في قسم الهندسة
maqam_add = """    <div class="row"><span>اختر جو الاستديو</span>"""
maqam_new = """    <div class="row"><span>🎼 المقام الموسيقي (AI Scale)</span>
      <select id="maqam" onchange="document.getElementById('stTxt').textContent='🎼 تم ضبط رنين الاستديو على مقام: '+this.options[this.selectedIndex].text">
        <option value="bayati">مقام بياتي (طربي شجي)</option>
        <option value="rast">مقام راست (فخامة عربية)</option>
        <option value="hijaz">مقام حجاز (روحاني عميق)</option>
        <option value="nahawand">مقام نهاوند (رومانسي حالم)</option>
        <option value="ajam">مقام عجم (مبهج وقوي)</option>
      </select>
    </div>
    <div class="row"><span>اختر جو الاستديو</span>"""
html = html.replace(maqam_add, maqam_new)

clarity_add = """    <div class="row"><span style="color:#00e676">🎧 توزيع ثلاثي الأبعاد (3D Stereo Wide)</span><input type="range" id="wide" min="0" max="1" step="0.05" value="0.5" oninput="updFx()"><b id="vWid">50%</b></div>
    <div class="row"><span style="color:#ff80ab">✨ وضوح وفخامة AI (Air Clarity)</span><input type="range" id="clarity" min="0" max="12" step="1" value="5" oninput="updFx()"><b id="vClr">+5dB</b></div>"""
html = html.replace('<div class="row"><span style="color:#00e676">🎧 توزيع ثلاثي الأبعاد (3D Stereo Wide)</span><input type="range" id="wide" min="0" max="1" step="0.05" value="0.5" oninput="updFx()"><b id="vWid">50%</b></div>', clarity_add)

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("AI_UI_ADDED")
