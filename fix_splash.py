path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

# استبدال أيقونة الميكروفون بصورة البنت في شاشة البداية
html = html.replace(">🎙️</div>", '><img src="icon.png" style="width:100%;height:100%;border-radius:50%;object-fit:cover;"></div>')

# حقن كود تحريك العداد وإخفاء شاشة البداية بأمان
boot_js = """
<script>
(function(){
  let p = 0;
  const bar = document.getElementById('pBar');
  const txt = document.getElementById('pTxt');
  const sp = document.getElementById('splash');
  const iv = setInterval(() => {
    p += 20;
    if(bar) bar.style.width = p + '%';
    if(txt) txt.textContent = 'Initializing DSP Engine... ' + p + '%';
    if(p >= 100){
      clearInterval(iv);
      setTimeout(() => { if(sp) sp.style.display = 'none'; }, 250);
    }
  }, 120);
})();
</script>
</body>"""

if "Initializing DSP Engine... 100%" not in html:
    html = html.replace("</body>", boot_js)

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("SPLASH_FIXED")
