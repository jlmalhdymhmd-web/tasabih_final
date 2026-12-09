// TASABIH STUDIO PRO - Built-in Offline DSP Server
window.TasabihServer = {
  // توليد صدى استديو حقيقي (Impulse Response)
  createReverbBuffer(ctx, duration = 2.2, decay = 2.5) {
    const rate = ctx.sampleRate;
    const len = rate * duration;
    const impulse = ctx.createBuffer(2, len, rate);
    for (let ch = 0; ch < 2; ch++) {
      const data = impulse.getChannelData(ch);
      for (let i = 0; i < len; i++) {
        data[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, decay);
      }
    }
    return impulse;
  },

  // دمج الصوت والمؤثرات واللحن وتصدير ملف WAV احترافي
  async renderMasterWAV(voiceBlob, bgFile, params) {
    const tmpCtx = new (window.AudioContext || window.webkitAudioContext)();
    const vBuf = await tmpCtx.decodeAudioData(await voiceBlob.arrayBuffer());
    let bBuf = null;
    if (bgFile) {
      bBuf = await tmpCtx.decodeAudioData(await bgFile.arrayBuffer());
    }
    const sampleRate = 48000;
    const totalLen = Math.max(vBuf.length, bBuf ? Math.min(bBuf.length, vBuf.length + sampleRate * 2) : 0);
    const offCtx = new OfflineAudioContext(2, totalLen, sampleRate);

    // مسار الصوت البشري + سلسلة الهندسة الصوتية
    const vSrc = offCtx.createBufferSource();
    vSrc.buffer = vBuf;
    const vGain = offCtx.createGain();
    vGain.gain.value = params.vcVol;

    const eq1 = offCtx.createBiquadFilter(); eq1.type = 'lowshelf'; eq1.frequency.value = 120; eq1.gain.value = params.eq1;
    const eq2 = offCtx.createBiquadFilter(); eq2.type = 'peaking'; eq2.frequency.value = 800; eq2.gain.value = params.eq2;
    const eq3 = offCtx.createBiquadFilter(); eq3.type = 'peaking'; eq3.frequency.value = 3500; eq3.gain.value = params.eq3;
    const eq4 = offCtx.createBiquadFilter(); eq4.type = 'highshelf'; eq4.frequency.value = 10000; eq4.gain.value = params.eq4;

    const comp = offCtx.createDynamicsCompressor();
    comp.threshold.value = params.comp;
    comp.ratio.value = 4;

    // صدى الاستديو الحقيقي (Convolver Reverb)
    const conv = offCtx.createConvolver();
    conv.buffer = this.createReverbBuffer(offCtx, 2.0, 2.5);
    const wetGain = offCtx.createGain();
    wetGain.gain.value = params.rev * 0.6;

    vSrc.connect(vGain); vGain.connect(eq1); eq1.connect(eq2); eq2.connect(eq3); eq3.connect(eq4); eq4.connect(comp);
    comp.connect(offCtx.destination);
    comp.connect(conv); conv.connect(wetGain); wetGain.connect(offCtx.destination);
    vSrc.start(0);

    // مسار اللحن الخلفي إن وجد
    if (bBuf) {
      const bSrc = offCtx.createBufferSource();
      bSrc.buffer = bBuf;
      bSrc.playbackRate.value = params.spd;
      const bGain = offCtx.createGain();
      bGain.gain.value = params.bgVol;
      bSrc.connect(bGain); bGain.connect(offCtx.destination);
      bSrc.start(0);
    }

    const rendered = await offCtx.startRendering();
    return this.bufferToWav(rendered);
  },

  bufferToWav(abuffer) {
    const numCh = abuffer.numberOfChannels, len = abuffer.length * numCh * 2 + 44;
    const buf = new ArrayBuffer(len), view = new DataView(buf);
    let pos = 0;
    const set16 = d => { view.setUint16(pos, d, true); pos += 2; };
    const set32 = d => { view.setUint32(pos, d, true); pos += 4; };
    set32(0x46464952); set32(len - 8); set32(0x45564157); set32(0x20746d66);
    set32(16); set16(1); set16(numCh); set32(abuffer.sampleRate);
    set32(abuffer.sampleRate * 2 * numCh); set16(numCh * 2); set16(16);
    set32(0x61746164); set32(len - pos - 4);
    const chs = [];
    for (let i = 0; i < numCh; i++) chs.push(abuffer.getChannelData(i));
    let offset = 0;
    while (pos < len) {
      for (let i = 0; i < numCh; i++) {
        let s = Math.max(-1, Math.min(1, chs[i][offset]));
        s = (s < 0 ? s * 32768 : s * 32767) | 0;
        view.setInt16(pos, s, true); pos += 2;
      }
      offset++;
    }
    return new Blob([buf], { type: 'audio/wav' });
  }
};
