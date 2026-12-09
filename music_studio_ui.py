path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

# تحديث بطاقة اللحن والموسيقى لتشمل استيراد ملفات الهاتف + إنشاء موسيقى AI + عزل الفنان
old_track = """  <div class="card">
    <div style="color:var(--main);font-weight:bold;font-size:12px;margin-bottom:6px">🎵 مسار اللحن والموسيقى (Track 1)</div>
    <input type="file" id="bgFile" accept="audio/*" style="display:none" onchange="loadBg(this)">
    <button class="btn btn-dark" onclick="document.getElementById('bgFile').click()">📂 استيراد لحن / موسيقى (MP3 / WAV)</button>"""

new_track = """  <div class="card">
    <div style="color:var(--main);font-weight:bold;font-size:12px;margin-bottom:6px">🎼 استوديو الموسيقى وعزل صوت الفنان</div>
    <input type="file" id="bgFile" accept="audio/*,.mp3,.wav,.m4a,.aac,.ogg" style="display:none" onchange="loadBg(this)">
    <button class="btn" onclick="document.getElementById('bgFile').click()">📱 استيراد أغنية أو موسيقى من ملفات هاتفي</button>
    <div id="songName" style="color:#00e676;font-size:11px;margin-top:4px;text-align:center">لم يتم اختيار ملف موسيقي بعد</div>
    <div style="margin-top:8px;padding-top:8px;border-top:1px solid #262b36">
      <div style="font-size:11px;color:#ffd54f;margin-bottom:4px">🎹 أو أنشئ لحناً وموسيقى كاملة بالذكاء الاصطناعي:</div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:6px">
        <select id="aiMusicStyle" style="width:100%">
          <option value="bayati">لحن بياتي طربي</option>
          <option value="hijaz">لحن حجاز روحاني</option>
          <option value="nahawand">لحن نهاوند رومانسي</option>
          <option value="pop">موسيقى بوب عالمية</option>
        </select>
        <button class="btn btn-dark" style="margin-top:0" onclick="generateAIMusic()">✨ إنشاء موسيقى الآن</button>
      </div>
    </div>"""

html = html.replace(old_track, new_track)

# تحديث دالة تحميل الملف من الهاتف وإضافة دالة توليد الموسيقى بالذكاء الاصطناعي
old_load = "function loadBg(inp){ if(inp.files[0]){ rawBgFile=inp.files[0]; bgAudio.src=URL.createObjectURL(inp.files[0]); document.getElementById('stTxt').textContent='تم تحميل اللحن بنجاح'; } }"
new_load = """function loadBg(inp){
  if(inp.files[0]){
    rawBgFile=inp.files[0]; bgAudio.src=URL.createObjectURL(inp.files[0]);
    document.getElementById('songName').textContent='🎵 الملف: '+inp.files[0].name;
    document.getElementById('stTxt').textContent='تم تحميل الأغنية • ارفع شريط عزل صوت المغني للغناء عليها';
  }
}
async function generateAIMusic(){
  document.getElementById('stTxt').textContent='🎹 الذكاء الاصطناعي يؤلف المقطوعة الموسيقية...';
  const st=document.getElementById('aiMusicStyle').value;
  const wavBlob=await window.TasabihServer.composeTrack(st, 105, 30);
  rawBgFile=wavBlob;
  bgAudio.src=URL.createObjectURL(wavBlob);
  document.getElementById('songName').textContent='✨ موسيقى مؤلفة بالذكاء الاصطناعي ('+st+')';
  document.getElementById('stTxt').textContent='✅ تم إنشاء الموسيقى! اضغط تسجيل للغناء عليها';
  bgAudio.play();
}"""
html = html.replace(old_load, new_load)

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("MUSIC_STUDIO_READY")
