import os

str_path = "/data/data/com.termux/files/home/tasabih/android/app/src/main/res/values/strings.xml"
with open(str_path, "w", encoding="utf-8") as f:
    f.write('''<?xml version='1.0' encoding='utf-8'?>
<resources>
    <string name="app_name">استديو تسابيح</string>
    <string name="title_activity_main">استديو تسابيح</string>
    <string name="package_name">com.tasabih.studio</string>
    <string name="custom_url_scheme">com.tasabih.studio</string>
</resources>''')

man_path = "/data/data/com.termux/files/home/tasabih/android/app/src/main/AndroidManifest.xml"
with open(man_path, "r", encoding="utf-8") as f:
    man = f.read()

perms = '''    <uses-permission android:name="android.permission.RECORD_AUDIO" />
    <uses-permission android:name="android.permission.MODIFY_AUDIO_SETTINGS" />
    <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" />'''

if "RECORD_AUDIO" not in man:
    man = man.replace("<uses-permission android:name=\"android.permission.INTERNET\" />", "<uses-permission android:name=\"android.permission.INTERNET\" />\n" + perms)
    with open(man_path, "w", encoding="utf-8") as f:
        f.write(man)
print("ANDROID_UPDATED")
