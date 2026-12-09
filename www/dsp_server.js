// TASABIH STUDIO PRO - World-Class AI Vocal & Mastering DSP Server
window.TasabihServer = {
  createReverbBuffer(ctx, duration = 2.4, decay = 2.4) {
    const rate = ctx.sampleRate, len = rate * duration;
    const impulse = ctx.createBuffer(2, len, rate);
    for (let ch = 0; ch < 2; ch++) {
      const data = impulse.getChannelData(ch);
      for (let i = 0; i < len; i++) data[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, decay);
    }
    return impulse;
  },

  // منحنى الدفء الصوتي بالذكاء الاصطناعي (AI Tube Harmonic Exciter)
  makeWarmthCurve(amount) {
    const k = amount * 60, n = 44100, curve = new Float32Array(n);
    for (let i = 0; i < n; i++) {
      const x = (i * 2) / n - 1;
      curve[i] = ((3 + k) * x * 20 * (Math.PI / 180)) / (Math.PI + k * Math.abs(x));
    }
    return curve;
  },

  isolateInstrumental(ctx, buffer, cutAmount) {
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
  },

  denoiseBuffer(buffer, threshold) {
    if (threshold <= 0) return buffer;
    for (let ch = 0; ch < buffer.numberOfChannels; ch++) {
      const d = buffer.getChannelData(ch);
      for (let i = 0; i < d.length; i++) if (Math.abs(d[i]) < threshold) d[i] *= 0.06;
    }
    return buffer;
  },

  async renderMasterWAV(voiceBlob, bgFile, params) {
    const tmpCtx = new (window.AudioContext || window.webkitAudioContext)();
    let vBuf = await tmpCtx.decodeAudioData(await voiceBlob.arrayBuffer());
    vBuf = this.denoiseBuffer(vBuf, params.denoise * 0.04);

    let bBuf = null;
    if (bgFile) {
      bBuf = await tmpCtx.decodeAudioData(await bgFile.arrayBuffer());
      bBuf = this.isolateInstrumental(tmpCtx, bBuf, params.vCut);
    }

    const sampleRate = 48000;
    const totalLen = Math.max(vBuf.length, bBuf ? Math.min(bBuf.length, vBuf.length + sampleRate * 2) : 0);
    const offCtx = new OfflineAudioContext(2, totalLen, sampleRate);

    // المسار الرئيسي لصوتك + تعديل النبرة (Pitch/Formant)
    const vSrc = offCtx.createBufferSource();
    vSrc.buffer = vBuf;
    vSrc.playbackRate.value = params.pitch || 1.0;

    const vGain = offCtx.createGain(); vGain.gain.value = params.vcVol;
    const hpf = offCtx.createBiquadFilter(); hpf.type = 'highpass'; hpf.frequency.value = 85;
    const eq1 = offCtx.createBiquadFilter(); eq1.type = 'lowshelf'; eq1.frequency.value = 130; eq1.gain.value = params.eq1;
    const eq2 = offCtx.createBiquadFilter(); eq2.type = 'peaking'; eq2.frequency.value = 850; eq2.gain.value = params.eq2;
    const eq3 = offCtx.createBiquadFilter(); eq3.type = 'peaking'; eq3.frequency.value = 3400; eq3.gain.value = params.eq3;
    const eq4 = offCtx.createBiquadFilter(); eq4.type = 'highshelf'; eq4.frequency.value = 9500; eq4.gain.value = params.eq4;

    // معالج الدفء الحنجري بالذكاء الاصطناعي
    const shaper = offCtx.createWaveShaper();
    shaper.curve = this.makeWarmthCurve(params.warmth || 0.3);

    const comp = offCtx.createDynamicsCompressor();
    comp.threshold.value = params.comp; comp.ratio.value = 4.5;

    // صدى الاستديو العالمي + الكورال المزدوج (AI Double Track)
    const conv = offCtx.createConvolver();
    conv.buffer = this.createReverbBuffer(offCtx, 2.3, 2.3);
    const wetGain = offCtx.createGain(); wetGain.gain.value = params.rev * 0.65;

    const chorusDly = offCtx.createDelay(); chorusDly.delayTime.value = 0.028;
    const chorusGain = offCtx.createGain(); chorusGain.gain.value = params.chorus || 0.25;

    vSrc.connect(vGain); vGain.connect(hpf); hpf.connect(eq1); eq1.connect(eq2);
    eq2.connect(eq3); eq3.connect(eq4); eq4.connect(shaper); shaper.connect(comp);
    comp.connect(offCtx.destination);
    comp.connect(conv); conv.connect(wetGain); wetGain.connect(offCtx.destination);
    comp.connect(chorusDly); chorusDly.connect(chorusGain); chorusGain.connect(offCtx.destination);
    vSrc.start(0);

    if (bBuf) {
      const bSrc = offCtx.createBufferSource(); bSrc.buffer = bBuf;
      bSrc.playbackRate.value = params.spd;
      const bGain = offCtx.createGain(); bGain.gain.value = params.bgVol;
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

// إضافة مولّد الموسيقى والألحان الكاملة (AI Music Composer)
window.TasabihServer.composeTrack = async function(style, bpm = 105, durationSec = 25) {
  const sr = 44100, len = sr * durationSec;
  const off = new OfflineAudioContext(2, len, sr);
  const scales = {
    bayati: [293.66, 320.24, 349.23, 392.00, 440.00, 466.16, 523.25],
    hijaz:  [293.66, 311.13, 369.99, 392.00, 440.00, 466.16, 554.37],
    nahawand:[261.63, 293.66, 311.13, 349.23, 392.00, 415.30, 493.88],
    pop:    [261.63, 293.66, 329.63, 392.00, 440.00, 523.25, 587.33]
  };
  const sc = scales[style] || scales.bayati;
  const stepTime = 60 / bpm / 2;
  const totalSteps = Math.floor(durationSec / stepTime);

  for (let i = 0; i < totalSteps; i++) {
    const t = i * stepTime;
    // 1. إيقاع الطبلة والباص
    if (i % 4 === 0 || (style !== 'pop' && i % 4 === 3)) {
      const k = off.createOscillator(), kg = off.createGain();
      k.frequency.setValueAtTime(110, t); k.frequency.exponentialRampToValueAtTime(40, t + 0.14);
      kg.gain.setValueAtTime(0.45, t); kg.gain.exponentialRampToValueAtTime(0.001, t + 0.16);
      k.connect(kg); kg.connect(off.destination); k.start(t); k.stop(t + 0.17);
    }
    // 2. كوردات البيانو / العود التلقائية
    if (i % 8 === 0) {
      const root = sc[(i / 8) % 4 | 0];
      [root, root * 1.25, root * 1.5].forEach(freq => {
        const pad = off.createOscillator(), pg = off.createGain();
        pad.type = 'triangle'; pad.frequency.setValueAtTime(freq, t);
        pg.gain.setValueAtTime(0.08, t); pg.gain.exponentialRampToValueAtTime(0.001, t + stepTime * 7.5);
        pad.connect(pg); pg.connect(off.destination); pad.start(t); pad.stop(t + stepTime * 7.8);
      });
    }
    // 3. لحن موسيقي هادئ
    if (i % 2 === 0 && Math.random() > 0.35) {
      const note = sc[Math.floor(Math.random() * sc.length)];
      const mel = off.createOscillator(), mg = off.createGain();
      mel.type = 'sine'; mel.frequency.setValueAtTime(note, t);
      mg.gain.setValueAtTime(0.11, t); mg.gain.exponentialRampToValueAtTime(0.001, t + stepTime * 1.8);
      mel.connect(mg); mg.connect(off.destination); mel.start(t); mel.stop(t + stepTime * 1.9);
    }
  }
  const rendered = await off.startRendering();
  return this.bufferToWav(rendered);
};
