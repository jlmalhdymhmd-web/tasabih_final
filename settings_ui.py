path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

# 1. إضافة شريط إشعارات الاستديو الذكي في أعلى الشاشة
toast_html = """<div id="toast" style="position:fixed;top:12px;left:50%;transform:translateX(-50%);background:var(--main);color:#000;padding:8px 16px;border-radius:20px;font-size:12px;font-weight:bold;z-index:9999;display:none;box-shadow:0 4px 15px rgba(0,0,0,0.6)">🔔 إشعار الاستديو</div>"""
html = html.replace("<body>", "<body>\n" + toast_html)
html = html.replace('<body class="voice-ui">', '<body class="voice-ui">\n' + toast_html)

# 2. تحديث التبويبات لتكون 5 تبويبات واضحة تشمل الإعدادات العامة والمطور
old_tabs = """<div class="tabs">
  <div class="tab active" onclick="sw(0,this)">🎛️ الميكسر</div>
  <div class="tab" onclick="sw(1,this)">🎙️ الهندسة</div>
  <div class="tab" onclick="sw(2,this)">🎚️ EQ & ضغط</div>
  <div class="tab" onclick="sw(3,this)">🎨 المظهر والحفظ</div>
</div>"""

new_tabs = """<div class="tabs" style="grid-template-columns:repeat(5,1fr)">
  <div class="tab active" onclick="sw(0,this)">🎛️ الميكسر</div>
  <div class="tab" onclick="sw(1,this)">🎙️ الهندسة</div>
  <div class="tab" onclick="sw(2,this)">🎚️ EQ</div>
  <div class="tab" onclick="sw(3,this)">💾 التصدير</div>
  <div class="tab" onclick="sw(4,this)">⚙️ الإعدادات</div>
</div>"""
html = html.replace(old_tabs, new_tabs)

# 3. بناء قسم الإعدادات العامة (Voice Settings) والألوان والإشعارات وحقوق المطور جمال علم الهدى
sec4_html = """
<div class="sec" id="s4">
  <div class="card">
    <div style="color:var(--main);font-weight:bold;font-size:13px;margin-bottom:8px">⚙️ الإعدادات العامة (General Settings)</div>
    <div class="row"><span>جودة التسجيل (Sample Rate)</span>
      <select id="recQual" onchange="showToast('تم ضبط الجودة: '+this.value)">
        <option value="48kHz Studio">عالية جداً 48kHz (استديو)</option>
        <option value="44.1kHz CD">نقية 44.1kHz (CD Quality)</option>
        <option value="22kHz Voice">قياسية 22kHz (توفير مساحة)</option>
      </select>
    </div>
    <div class="row"><span>🔔 إشعارات التنبيه والاكتمال</span><input type="checkbox" id="notifSet" checked onchange="showToast(this.checked?'تم تفعيل الإشعارات':'تم إيقاف الإشعارات')" style="width:20px;height:20px;accent-color:var(--main)"></div>
    <div class="row"><span>📱 إبقاء الشاشة نشطة أثناء التسجيل</span><input type="checkbox" id="wakeSet" checked onchange="toggleWake(this.checked)" style="width:20px;height:20px;accent-color:var(--main)"></div>
    <div class="row"><span>💾 حفظ تلقائي في قائمة التسجيلات</span><input type="checkbox" id="autoSaveSet" checked style="width:20px;height:20px;accent-color:var(--main)"></div>
  </div>

  <div class="card">
    <div style="color:var(--main);font-weight:bold;font-size:13px;margin-bottom:6px">🎨 إعدادات الألوان وتصميم الواجهة</div>
    <button class="btn btn-dark" style="margin-bottom:8px" onclick="toggleLayoutMode()">🔄 تبديل شكل الواجهة (تصميم Voice / استديو كامل)</button>
    <div class="th-grid">
      <div class="th-btn" style="background:#d4af37;color:#000" onclick="setTh('gold');showToast('اللون الذهبي الملكي')">ذهبي ملكي</div>
      <div class="th-btn" style="background:#00e5ff;color:#000" onclick="setTh('blue');showToast('اللون الأزرق النيون')">أزرق نيون</div>
      <div class="th-btn" style="background:#ff3d57;color:#fff" onclick="setTh('red');showToast('اللون الأحمر الياقوتي')">أحمر ياقوتي</div>
      <div class="th-btn" style="background:#00e676;color:#000" onclick="setTh('green');showToast('اللون الأخضر الزمردي')">أخضر زمردي</div>
      <div class="th-btn" style="background:#d500f9;color:#fff" onclick="setTh('purple');showToast('اللون البنفسجي الملكي')">بنفسجي ملكي</div>
      <div class="th-btn" style="background:#e0e0e0;color:#000" onclick="setTh('silver');showToast('اللون الفضي الاستديو')">فضي استديو</div>
    </div>
  </div>

  <div class="card" style="border:1.5px solid var(--main);background:rgba(212,175,55,0.06);text-align:center">
    <img src="icon.png" style="width:65px;height:65px;border-radius:50%;border:2px solid var(--main);margin-bottom:6px">
    <div style="color:var(--main);font-weight:bold;font-size:14px">استديو تسابيح PRO</div>
    <div style="color:#fff;font-size:13px;font-weight:bold;margin-top:6px">المطور وصاحب المشروع: جمال علم الهدى</div>
    <div style="color:#ccc;font-size:11px;margin-top:3px">Developed & Owned by Jamal Al-Huda</div>
    <div style="color:#aaa;font-size:11px;margin-top:6px;padding-top:6px;border-top:1px solid #333">
      حقوق الملكية والنشر © 2026 استديو تسابيح<br>
      TASABIH STUDIO • جميع الحقوق محفوظة • الإصدار 3.0
    </div>
  </div>
</div>
"""

html = html.replace('<div class="deck">', sec4_html + '\n<div class="deck">')

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("SETTINGS_UI_ADDED")
