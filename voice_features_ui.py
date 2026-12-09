path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

# 1. إضافة شريط تمرير الصوت (Seek Bar) وأزرار وضع Voice في الميكسر
seek_html = """  <div style="margin-top:5px;display:flex;align-items:center;gap:6px;font-size:10px;color:#aaa">
    <span>PEAK dB</span>
    <div style="flex:1;height:6px;background:#111;border-radius:3px;overflow:hidden"><div id="vuBar" style="width:0%;height:100%;background:linear-gradient(90deg,#00e676,#ffd54f,#ff1744);transition:0.05s"></div></div>
    <span id="dbVal">-∞ dB</span>
  </div>
  <input type="range" id="seekBar" min="0" max="100" value="0" oninput="seekTo(this.value)" style="width:100%;margin-top:6px;height:4px">
</div>"""
html = html.replace('  <div style="margin-top:5px;display:flex;align-items:center;gap:6px;font-size:10px;color:#aaa">\n    <span>PEAK dB</span>\n    <div style="flex:1;height:6px;background:#111;border-radius:3px;overflow:hidden"><div id="vuBar" style="width:0%;height:100%;background:linear-gradient(90deg,#00e676,#ffd54f,#ff1744);transition:0.05s"></div></div>\n    <span id="dbVal">-∞ dB</span>\n  </div>\n</div>', seek_html)

# 2. إضافة أزرار ميزات مسجل الصوت (إيقاف مؤقت، علامة، وتخطي الصمت) في قسم الميكسر
voice_card = """  <div class="card">
    <div style="color:var(--main);font-weight:bold;font-size:12px;margin-bottom:6px">🎙️ أدوات مسجل الصوت الاحترافي (Voice Mode)</div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:6px">
      <button class="btn btn-dark" id="pauseBtn" onclick="togglePauseRec()">⏸️ إيقاف مؤقت</button>
      <button class="btn btn-dark" onclick="addMarker()">🚩 وضع علامة زمنية</button>
    </div>
    <div class="row"><span style="color:#00e676">🤫 تخطي الصمت تلقائياً (Auto-Voice)</span><input type="checkbox" id="autoVoice" style="width:20px;height:20px;accent-color:var(--main)"></div>
    <div id="markersBox" style="display:flex;flex-wrap:wrap;gap:4px;margin-top:4px"></div>
    <div id="recList" style="margin-top:8px;max-height:110px;overflow-y:auto"></div>
  </div>
  <div class="card">
    <div style="color:var(--main);font-weight:bold;font-size:12px;margin-bottom:6px">🎵 مسار اللحن والموسيقى (Track 1)</div>"""

html = html.replace('  <div class="card">\n    <div style="color:var(--main);font-weight:bold;font-size:12px;margin-bottom:6px">🎵 مسار اللحن والموسيقى (Track 1)</div>', voice_card)

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("VOICE_UI_ADDED")
