path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

# 1. إضافة شريط قياس مستوى الصوت الحي (Peak Meter) تحت الشاشة
meter_html = """  <canvas id="wv"></canvas>
  <div style="margin-top:5px;display:flex;align-items:center;gap:6px;font-size:10px;color:#aaa">
    <span>PEAK dB</span>
    <div style="flex:1;height:6px;background:#111;border-radius:3px;overflow:hidden"><div id="vuBar" style="width:0%;height:100%;background:linear-gradient(90deg,#00e676,#ffd54f,#ff1744);transition:0.05s"></div></div>
    <span id="dbVal">-∞ dB</span>
  </div>
</div>"""
html = html.replace('  <canvas id="wv"></canvas>\n</div>', meter_html)

# 2. إضافة المترونوم والسماع المباشر في الميكسر
metro_html = """    <div class="row"><span>توزيع السماعات (Pan)</span><input type="range" id="pan" min="-1" max="1" step="0.1" value="0" oninput="updFx()"><b id="vPan">وسط</b></div>
    <div style="margin-top:8px;display:grid;grid-template-columns:1fr 1fr;gap:6px">
      <button class="btn btn-dark" id="metBtn" onclick="toggleMetro()">⏱️ المترونوم (110 BPM)</button>
      <button class="btn btn-dark" id="monBtn" onclick="toggleMonitor()">🎧 سماع مباشر (Monitor)</button>
    </div>"""
html = html.replace('<div class="row"><span>توزيع السماعات (Pan)</span><input type="range" id="pan" min="-1" max="1" step="0.1" value="0" oninput="updFx()"><b id="vPan">وسط</b></div>', metro_html)

# 3. إضافة Limiter وحفظ الإعدادات في قسم المظهر والحفظ
lim_html = """    <div class="row"><span>ضغط وتوازن الصوت (Comp)</span><input type="range" id="comp" min="-40" max="-5" step="1" value="-22" oninput="updFx()"><b id="vcmp">-22dB</b></div>
    <div class="row"><span style="color:#ff5252">🛡️ محدد الذروة (Studio Limiter)</span><input type="range" id="lim" min="-12" max="0" step="0.5" value="-1" oninput="updFx()"><b id="vLim">-1.0dB</b></div>"""
html = html.replace('<div class="row"><span>ضغط وتوازن الصوت (Comp)</span><input type="range" id="comp" min="-40" max="-5" step="1" value="-22" oninput="updFx()"><b id="vcmp">-22dB</b></div>', lim_html)

save_cfg = """    <button class="btn" onclick="exportMix()">⬇️ حفظ وتصدير التسجيل الصوتي</button>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:6px">
      <button class="btn btn-dark" onclick="saveMyPreset()">💾 حفظ وزنيتي الخاصة</button>
      <button class="btn btn-dark" onclick="loadMyPreset()">📂 استرجاع وزنيتي</button>
    </div>"""
html = html.replace('<button class="btn" onclick="exportMix()">⬇️ حفظ وتصدير التسجيل الصوتي</button>', save_cfg)

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("UI_DETAILS_ADDED")
