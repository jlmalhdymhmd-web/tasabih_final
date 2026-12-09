path = "/data/data/com.termux/files/home/tasabih/www/dsp_server.js"
with open(path, "r", encoding="utf-8") as f:
    code = f.read()

old_iso = """  isolateInstrumental(ctx, buffer, cutAmount) {
    if (buffer.numberOfChannels < 2 || cutAmount <= 0) return buffer;
    const len = buffer.length, out = ctx.createBuffer(2, len, buffer.sampleRate);
    const L = buffer.getChannelData(0), R = buffer.getChannelData(1);
    const outL = out.getChannelData(0), outR = out.getChannelData(1);
    for (let i = 0; i < len; i++) {
      const mid = (L[i] + R[i]) * 0.5;
      outL[i] = L[i] - mid * cutAmount;
      outR[i] = R[i] - mid * cutAmount;
    }
    return out;
  },"""

new_iso = """  isolateInstrumental(ctx, buffer, cutAmount) {
    if (buffer.numberOfChannels < 2 || cutAmount <= 0) return buffer;
    const len = buffer.length, out = ctx.createBuffer(2, len, buffer.sampleRate);
    const L = buffer.getChannelData(0), R = buffer.getChannelData(1);
    const outL = out.getChannelData(0), outR = out.getChannelData(1);
    let lowL = 0, lowR = 0;
    for (let i = 0; i < len; i++) {
      lowL = lowL * 0.96 + L[i] * 0.04;
      lowR = lowR * 0.96 + R[i] * 0.04;
      const mid = ((L[i] - lowL) + (R[i] - lowR)) * 0.5;
      outL[i] = (L[i] - mid * cutAmount) + lowL * 0.35;
      outR[i] = (R[i] - mid * cutAmount) + lowR * 0.35;
    }
    return out;
  },"""

code = code.replace(old_iso, new_iso)
with open(path, "w", encoding="utf-8") as f:
    f.write(code)
print("PRO_VOCAL_REMOVER_UPDATED")
