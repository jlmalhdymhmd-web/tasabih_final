man_path = "/data/data/com.termux/files/home/tasabih/android/app/src/main/AndroidManifest.xml"
with open(man_path, "r", encoding="utf-8") as f:
    txt = f.read()

# إزالة أي تكرار للأذونات إن وجد
lines = []
seen = set()
for line in txt.splitlines():
    s = line.strip()
    if s.startswith("<uses-permission") and s in seen:
        continue
    seen.add(s)
    lines.append(line)

with open(man_path, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("MANIFEST_CLEAN")
