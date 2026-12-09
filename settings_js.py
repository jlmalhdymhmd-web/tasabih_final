path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

set_js = """
let wakeLock=null;
function showToast(msg){
  const n=document.getElementById('notifSet');
  if(n && !n.checked) return;
  const t=document.getElementById('toast');
  if(!t) return;
  t.textContent='🔔 '+msg;
  t.style.display='block';
  clearTimeout(window._tIv);
  window._tIv=setTimeout(()=>{ t.style.display='none'; }, 2500);
}
async function toggleWake(on){
  try{
    if(on && 'wakeLock' in navigator) wakeLock = await navigator.wakeLock.request('screen');
    else if(wakeLock){ await wakeLock.release(); wakeLock=null; }
  }catch(e){}
}
toggleWake(true);
"""

html = html.replace("function sw(i,el){", set_js + "\nfunction sw(i,el){")

# ربط الإشعارات بأحداث التسجيل والتصدير
html = html.replace("document.getElementById('stTxt').textContent='🔴 جاري التسجيل الحي الآن...';",
                    "document.getElementById('stTxt').textContent='🔴 جاري التسجيل الحي الآن...'; showToast('بدأ التسجيل الصوتي النقي');")
html = html.replace("document.getElementById('stTxt').textContent='تم الحفظ • اضغط تشغيل لسماع الهندسة';",
                    "document.getElementById('stTxt').textContent='تم الحفظ • اضغط تشغيل لسماع الهندسة'; showToast('تم حفظ التسجيل في القائمة بنجاح!');")
html = html.replace("document.getElementById('stTxt').textContent='✨ تم ضبط الهندسة الصوتية الاحترافية بنجاح!';",
                    "document.getElementById('stTxt').textContent='✨ تم ضبط الهندسة الصوتية الاحترافية بنجاح!'; showToast('تمت الهندسة الصوتية بالذكاء الاصطناعي!');")

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("SETTINGS_LOGIC_READY")
