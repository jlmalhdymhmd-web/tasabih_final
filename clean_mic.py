path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

# تفعيل عزل الضوضاء المدمج في هاردوير الهاتف + جودة تسجيل استديو 48kHz
old_mic = "micStream=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:false,noiseSuppression:false,autoGainControl:false}});"
new_mic = "micStream=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:true,autoGainControl:true,sampleRate:48000,channelCount:1}});"

html = html.replace(old_mic, new_mic)

# تحسين معدل البت في التسجيل (128kbps Opus) لصفاء تام بدون ضغط مشوه
html = html.replace("recorder=new MediaRecorder(micStream);",
                    "recorder=new MediaRecorder(micStream, {audioBitsPerSecond: 128000});")

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("CLEAN_MIC_READY")
