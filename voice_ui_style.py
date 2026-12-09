path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

voice_css = """
/* تصميم مسجل الصوت الأصلي (Voice Recorder Layout) */
body.voice-ui{background:#000000;padding:14px 14px 115px}
body.voice-ui .lcd{background:#000;border:none;box-shadow:none;text-align:center;padding:15px 5px}
body.voice-ui .lcd-top{flex-direction:column;gap:8px}
body.voice-ui .clk{font-size:48px;font-weight:300;letter-spacing:2px;color:#fff;margin:10px 0}
body.voice-ui canvas{height:110px;background:#0a0a0a;border-radius:14px;border:1px solid #1f1f1f;margin:12px 0}
body.voice-ui .card{background:#121212;border:1px solid #222;border-radius:16px}
body.voice-ui .tabs{background:#121212;padding:4px;border-radius:12px}
body.voice-ui .tab{border:none;border-radius:10px;background:transparent}
body.voice-ui .tab.active{background:#ff3b30;color:#fff}
body.voice-ui .deck{background:#000;border-top:1px solid #1c1c1c;padding:14px 20px;display:flex;justify-content:space-around;align-items:center}
body.voice-ui .rec{width:66px;height:66px;border-radius:50%;background:#ff3b30;border:4px solid #fff;font-size:11px;padding:0;display:flex;align-items:center;justify-content:center;box-shadow:0 0 20px rgba(255,59,48,0.5)}
body.voice-ui .play, body.voice-ui .stop{width:48px;height:48px;border-radius:50%;padding:0;font-size:16px;display:flex;align-items:center;justify-content:center;background:#1c1c1e}
"""

html = html.replace("</style>", voice_css + "\n</style>")

# تفعيل تصميم Voice كتصميم افتراضي أنيق مع زر للتبديل السريع في الأعلى
html = html.replace("<body>", '<body class="voice-ui">')

toggle_layout_btn = """<div><div class="brand">استديو تسابيح PRO <button onclick="toggleLayoutMode()" id="layBtn" style="background:#222;color:var(--main);border:1px solid var(--main);border-radius:12px;padding:2px 8px;font-size:10px;margin-right:6px">🎛️ وضع الاستديو الكامل</button></div>"""
html = html.replace('<div><div class="brand">استديو تسابيح PRO</div>', toggle_layout_btn)

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("VOICE_UI_STYLE_DONE")
