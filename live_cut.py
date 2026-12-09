path = "/data/data/com.termux/files/home/tasabih/www/index.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

live_js = """
let bgNode=null, splitter=null, invGain=null, merger=null;
function setupLiveCut(){
  if(!actx || bgNode) return;
  try{
    bgNode = actx.createMediaElementSource(bgAudio);
    splitter = actx.createChannelSplitter(2);
    merger = actx.createChannelMerger(2);
    invGain = actx.createGain();
    invGain.gain.value = -0.85;
    bgNode.connect(splitter);
    splitter.connect(merger, 0, 0);
    splitter.connect(merger, 1, 1);
    splitter.connect(invGain, 1);
    invGain.connect(merger, 0, 0);
    splitter.connect(invGain, 0);
    invGain.connect(merger, 0, 1);
    merger.connect(actx.destination);
  }catch(e){}
}
"""

html = html.replace("function initAudio(){", live_js + "\nfunction initAudio(){")
html = html.replace("updFx(); drawWave();", "setupLiveCut(); updFx(); drawWave();")
html = html.replace("bgAudio.volume=g('bgVol');", "bgAudio.volume=g('bgVol'); if(invGain) invGain.gain.value = -g('vCut');")

with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("LIVE_CUT_READY")
