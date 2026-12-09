path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

lay_js = """
function toggleLayoutMode(){
  document.body.classList.toggle('voice-ui');
  const isV = document.body.classList.contains('voice-ui');
  document.getElementById('layBtn').textContent = isV ? '🎛️ وضع الاستديو الكامل' : '🎙️ وضع تصميم Voice';
}
"""

html = html.replace("function sw(i,el){", lay_js + "\nfunction sw(i,el){")

# جعل لون الموجة الصوتية في تصميم Voice أحمر/ذهبي أنيق مثل مسجل الصوت الأصلي
old_col = "const col=getComputedStyle(document.documentElement).getPropertyValue('--main').trim()||'#d4af37';"
new_col = "const col=document.body.classList.contains('voice-ui')?'#ff3b30':(getComputedStyle(document.documentElement).getPropertyValue('--main').trim()||'#d4af37');"
html = html.replace(old_col, new_col)

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("VOICE_UI_JS_DONE")
