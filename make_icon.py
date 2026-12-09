import os
from PIL import Image, ImageDraw

size = 512
img = Image.new("RGBA", (size, size), (14, 16, 20, 255))
d = ImageDraw.Draw(img)

# إطار ذهبي دائري وخلفية فاخرة
d.ellipse([16, 16, 496, 496], fill=(24, 28, 36, 255), outline=(212, 175, 55, 255), width=14)
d.ellipse([36, 36, 476, 476], outline=(255, 215, 0, 120), width=4)

# شعر البنت الخلفي
d.pieslice([130, 100, 382, 410], 180, 360, fill=(35, 25, 20, 255))
d.rectangle([130, 240, 382, 420], fill=(35, 25, 20, 255))

# الوجه والرقبة
d.rectangle([226, 310, 286, 390], fill=(235, 190, 155, 255))
d.ellipse([175, 145, 337, 330], fill=(245, 205, 170, 255))

# غرة الشعر وملامح الوجه الهادئة
d.pieslice([170, 135, 342, 240], 180, 360, fill=(35, 25, 20, 255))
d.arc([205, 225, 235, 245], 0, 180, fill=(60, 40, 30, 255), width=4)
d.arc([277, 225, 307, 245], 0, 180, fill=(60, 40, 30, 255), width=4)
d.arc([236, 275, 276, 295], 15, 165, fill=(190, 95, 95, 255), width=4)

# طوق سماعة الرأس الذهبي
d.arc([135, 95, 377, 330], 180, 360, fill=(212, 175, 55, 255), width=18)
d.arc([142, 102, 370, 323], 180, 360, fill=(255, 230, 120, 255), width=6)

# وسائد السماعة الذهبية على الأذنين
d.rounded_rectangle([125, 195, 172, 295], radius=20, fill=(212, 175, 55, 255), outline=(255, 225, 100, 255), width=4)
d.rounded_rectangle([340, 195, 387, 295], radius=20, fill=(212, 175, 55, 255), outline=(255, 225, 100, 255), width=4)

# حفظ النسخة الرئيسية وتوزيعها على أندرويد
img.save("/data/data/com.termux/files/home/tasabih/www/icon.png")
res = "/data/data/com.termux/files/home/tasabih/android/app/src/main/res"
sizes = {"mipmap-mdpi": 48, "mipmap-hdpi": 72, "mipmap-xhdpi": 96, "mipmap-xxhdpi": 144, "mipmap-xxxhdpi": 192}
for folder, s in sizes.items():
    p = os.path.join(res, folder)
    os.makedirs(p, exist_ok=True)
    resized = img.resize((s, s), Image.LANCZOS)
    resized.save(os.path.join(p, "ic_launcher.png"))
    resized.save(os.path.join(p, "ic_launcher_round.png"))
print("ICON_DONE")
