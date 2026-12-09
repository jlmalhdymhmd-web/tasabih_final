path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

# 1. استدعاء ملف الخادم المدمج
html = html.replace("<script>", '<script src="dsp_server.js"></script>\n<script>', 1)

# 2. حفظ ملف الصوت الخام واللحن للاستخدام في الماستر النهائي
html = html.replace("let actx, micStream, recorder, chunks=[], recUrl=null, isRec=false, sec=0, timerIv;",
                    "let actx, micStream, recorder, chunks=[], rawVoiceBlob=null, rawBgFile=null, recUrl=null, isRec=false, sec=0, timerIv;")

html = html.replace("function loadBg(inp){ if(inp.files[0]){ bgAudio.src=URL.createObjectURL(inp.files[0]);",
                    "function loadBg(inp){ if(inp.files[0]){ rawBgFile=inp.files[0]; bgAudio.src=URL.createObjectURL(inp.files[0]);")

html = html.replace("recUrl=URL.createObjectURL(new Blob(chunks,{type:'audio/webm'}));",
                    "rawVoiceBlob=new Blob(chunks,{type:'audio/webm'}); recUrl=URL.createObjectURL(rawVoiceBlob);")

# 3. ترقية دالة التصدير لتمر عبر خادم المعالجة الصوتية وتدمج المؤثرات واللحن
old_export = """function exportMix(){
  if(!recUrl){ alert('سجل صوتك أولاً!'); return; }
  document.getElementById('dlBox').innerHTML='<a href="'+recUrl+'" download="Tasabih_Studio_Pro.webm" class="btn" style="display:block;text-decoration:none">📥 تنزيل الملف الصوتي إلى الهاتف</a>';
}"""

new_export = """async function exportMix(){
  if(!rawVoiceBlob){ alert('سجل صوتك أولاً!'); return; }
  const box = document.getElementById('dlBox');
  box.innerHTML = '<div style="color:var(--main);font-size:12px">⚙️ خادم المعالجة الصوتية يدمج صوتك بالمؤثرات واللحن (48kHz WAV)...</div>';
  try {
    const g = id => parseFloat(document.getElementById(id).value);
    const params = { vcVol:g('vcVol'), bgVol:g('bgVol'), spd:g('spd'), rev:g('rev'), eq1:g('eq1'), eq2:g('eq2'), eq3:g('eq3'), eq4:g('eq4'), comp:g('comp') };
    const wavBlob = await window.TasabihServer.renderMasterWAV(rawVoiceBlob, rawBgFile, params);
    const masterUrl = URL.createObjectURL(wavBlob);
    box.innerHTML = '<a href="'+masterUrl+'" download="Tasabih_Master_48kHz.wav" class="btn" style="display:block;text-decoration:none">📥 تحميل الماستر النهائي (WAV 48kHz)</a>';
  } catch(e) {
    box.innerHTML = '<a href="'+recUrl+'" download="Tasabih_Vocal.webm" class="btn" style="display:block;text-decoration:none">📥 تحميل التسجيل الصوتي</a>';
  }
}"""

html = html.replace(old_export, new_export)

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("SERVER_LINKED")
