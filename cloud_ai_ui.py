path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

# 1. إضافة بطاقة الذكاء الاصطناعي السحابي بالإنترنت في تبويب الذكاء الاصطناعي
cloud_card = """  <div style="color:var(--main);font-weight:bold;font-size:13px;margin-bottom:8px">🤖 أدوات الذكاء الاصطناعي الصوتي والموسيقي</div>
  <div class="track" style="border-right-color:#00e5ff;background:#101822">
    <div class="t-head"><span>🌐 الذكاء الاصطناعي السحابي (Online Cloud AI)</span><span id="netBadge" style="color:#00e676;font-size:10px">● متصل</span></div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:6px">
      <button class="btn" style="background:#00b0ff;color:#000;font-size:11px" onclick="runCloudAI('master')">☁️ هندسة سحابية AI</button>
      <button class="btn" style="background:#7c4dff;color:#fff;font-size:11px" onclick="runCloudAI('artist')">🌐 تحويل صوت فنان AI</button>
    </div>
  </div>"""

html = html.replace('<div style="color:var(--main);font-weight:bold;font-size:13px;margin-bottom:8px">🤖 أدوات الذكاء الاصطناعي الصوتي والموسيقي</div>', cloud_card)

# 2. إضافة إعداد رابط خادم الذكاء الاصطناعي السحابي في قسم الإعدادات
api_box = """  <div class="track">
    <div style="color:var(--main);font-weight:bold;font-size:12px;margin-bottom:6px">🌐 ربط خادم الذكاء الاصطناعي السحابي (Cloud AI API)</div>
    <div style="font-size:10px;color:#aaa;margin-bottom:5px">اربط رابط سيرفر (HuggingFace / RVC / Demucs) أو استخدم السحابة المدمجة:</div>
    <input type="text" id="cloudUrl" placeholder="https://hf.space" style="width:100%;padding:8px;border-radius:6px;border:1px solid #384050;background:#0d0f12;color:#00e5ff;font-size:11px;direction:ltr">
    <button class="btn btn-dark" onclick="saveCloudUrl()">💾 حفظ رابط السيرفر السحابي</button>
  </div>
  <div class="track">
    <div style="color:var(--main);font-weight:bold;font-size:12px;margin-bottom:6px">🎨 تغيير لون الاستديو (BandLab Themes)</div>"""

html = html.replace('  <div class="track">\n    <div style="color:var(--main);font-weight:bold;font-size:12px;margin-bottom:6px">🎨 تغيير لون الاستديو (BandLab Themes)</div>', api_box)

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("CLOUD_AI_UI_ADDED")
