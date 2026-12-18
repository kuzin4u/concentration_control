# -*- coding: utf-8 -*-
"""Музыка выпуска 4 по брифингу автора. Ля минор, 83,42 с."""
import numpy as np, wave

SR, TOTAL = 48000, 83.42
N = int(SR * TOTAL); t = np.arange(N) / SR
rng = np.random.default_rng(11)

NOTE = {"A1":55.0,"E2":82.41,"A2":110.0,"C3":130.81,"E3":164.81,"G3":196.0,
        "A3":220.0,"B3":246.94,"C4":261.63,"D4":293.66,"E4":329.63,
        "F4":349.23,"G4":392.0,"A4":440.0,"C5":523.25,"E5":659.26}

def seg(a, b, atk, rel):
    """Огибающая отрезка со скруглёнными краями."""
    e = np.zeros(N); i0, i1 = int(a*SR), int(min(b, TOTAL)*SR)
    if i1 <= i0: return e
    e[i0:i1] = 1.0
    na, nr = int(atk*SR), int(rel*SR)
    if na: e[i0:i0+na] *= np.sin(np.linspace(0, np.pi/2, na))**2
    if nr and i1-nr > i0: e[i1-nr:i1] *= np.cos(np.linspace(0, np.pi/2, nr))**2
    return e

def pad(names, a, b, amp, atk=2.2, rel=3.0, move=0.09):
    """Тёплый пад: расстроенные голоса, медленное дыхание тембра."""
    y = np.zeros(N); env = seg(a, b, atk, rel)
    lfo = 1 + 0.004*np.sin(2*np.pi*move*t)
    for k, nm in enumerate(names):
        f = NOTE[nm]
        v = (np.sin(2*np.pi*f*t*lfo)
             + 0.55*np.sin(2*np.pi*f*1.0032*t)
             + 0.30*np.sin(2*np.pi*f*0.9971*t)
             + 0.18*np.sin(2*np.pi*2*f*t)*(0.5+0.5*np.sin(2*np.pi*0.06*t)))
        y += v * (1.0 - 0.13*k)
    return y * env * amp / max(len(names), 1)

def strings(names, a, b, amp, atk=3.0, rel=3.5):
    """Струнные: лёгкое вибрато и шершавость смычка."""
    y = np.zeros(N); env = seg(a, b, atk, rel)
    vib = 1 + 0.0035*np.sin(2*np.pi*5.2*t + 0.7)
    for k, nm in enumerate(names):
        f = NOTE[nm]*vib
        ph = 2*np.pi*f*t
        y += (np.sin(ph) + 0.33*np.sin(2*ph) + 0.16*np.sin(3*ph)
              + 0.07*np.sin(5*ph)) * (1.0 - 0.18*k)
    return y * env * amp / max(len(names), 1)

def piano(nm, at, amp=0.10, dec=3.2):
    """Нота рояля: негармоничные обертоны, быстрая атака."""
    i0 = int(at*SR); n = min(int(dec*SR), N-i0)
    if n <= 0: return np.zeros(N)
    y = np.zeros(N); tt = np.arange(n)/SR; f = NOTE[nm]
    s = np.zeros(n)
    for h, (g, d) in enumerate([(1.0,1.0),(0.45,1.7),(0.22,2.6),(0.11,3.6),(0.05,5.0)], 1):
        s += g*np.sin(2*np.pi*f*h*(1+0.0004*h*h)*tt)*np.exp(-tt*d)
    atk = np.minimum(tt/0.006, 1.0)
    y[i0:i0+n] = s*atk*np.exp(-tt*0.55)*amp
    return y

def lowpulse(a, b, amp, period=4.6):
    """Органичные низкие набухания."""
    env = seg(a, b, 1.5, 2.0)
    swell = 0.5 + 0.5*np.sin(2*np.pi*t/period - np.pi/2)
    return np.sin(2*np.pi*41.2*t)*swell**2*env*amp

def heartbeat(a, b, amp, bpm=52):
    """Очень тихий двойной удар."""
    y = np.zeros(N); step = 60.0/bpm
    k = 0
    while a + k*step < b:
        for off, g in ((0.0, 1.0), (0.21, 0.55)):
            i0 = int((a + k*step + off)*SR); n = min(int(0.22*SR), N-i0)
            if n > 0:
                tt = np.arange(n)/SR
                y[i0:i0+n] += np.sin(2*np.pi*58*tt)*np.exp(-tt*17)*g
        k += 1
    return y*seg(a, b, 2.0, 2.5)*amp

def neural(a, b, amp, density=2.1):
    """Нейронные искры: короткие светлые щелчки по краям стерео."""
    yL = np.zeros(N); yR = np.zeros(N)
    cnt = int((b-a)*density)
    for _ in range(cnt):
        at = a + rng.random()*(b-a)
        i0 = int(at*SR); n = min(int(0.30*SR), N-i0)
        if n <= 0: continue
        tt = np.arange(n)/SR
        f = rng.uniform(1800, 4200)
        s = np.sin(2*np.pi*f*tt)*np.exp(-tt*22)*rng.uniform(0.4, 1.0)
        p = rng.random()
        yL[i0:i0+n] += s*(1-p); yR[i0:i0+n] += s*p
    e = seg(a, b, 1.0, 1.5)
    return yL*e*amp, yR*e*amp

def reverb(x, rt=2.6, mix=0.33):
    """Простор: свёртка с затухающим шумом."""
    n = int(rt*SR)
    ir = rng.standard_normal(n)*np.exp(-np.arange(n)/(rt*SR/5.0))
    ir[:int(0.012*SR)] = 0
    ir /= np.sqrt(np.sum(ir**2))
    L = 1 << int(np.ceil(np.log2(N+n)))
    wet = np.fft.irfft(np.fft.rfft(x, L)*np.fft.rfft(ir, L))[:N]
    return (1-mix)*x + mix*wet*0.9

def golos_mesto(x):
    """Вырез под мужской голос: мягкая яма 300-3000 Гц."""
    sp = np.fft.rfft(x); fr = np.fft.rfftfreq(N, 1/SR)
    dip = 1 - 0.42*np.exp(-((np.log(np.maximum(fr,1))-np.log(950))**2)/(2*0.72**2))
    return np.fft.irfft(sp*dip, N)

# ---------- дуга по сценам ----------
m = np.zeros(N)
# 0.0-7.0  загадочное вступление
m += pad(["A2","E3"], 0.0, 8.5, 0.085, atk=3.0, rel=2.5)
m += lowpulse(0.0, 8.5, 0.030, 5.4)
# 6.8-13.7  появляется движение и глубина
m += pad(["A2","E3","C4"], 6.6, 14.6, 0.090)
m += lowpulse(6.6, 24.0, 0.034, 4.6)
m += piano("E4", 7.6); m += piano("C4", 10.9, 0.085)
# 13.7-24.0  развитие, ощущение открытия
m += pad(["A2","E3","A3"], 13.4, 24.6, 0.088)
m += strings(["C4","E4"], 15.0, 24.6, 0.052)
for at, nm in [(14.4,"E4"),(17.2,"G4"),(20.0,"E4"),(22.4,"A4")]:
    m += piano(nm, at, 0.095)
# 24.0-34.3  эпицентр: тише, чище, одна нота
m += pad(["A2","E3"], 23.8, 35.0, 0.070, atk=2.5)
m += piano("A4", 25.2, 0.085, 4.0); m += piano("E5", 30.4, 0.062, 4.2)
# 34.3-44.8  долгий выдох
m += pad(["F4","C4","A3"], 34.1, 44.8, 0.082, atk=2.0, rel=2.6)
m += strings(["A3","C4"], 35.6, 44.8, 0.048)
# 44.8-47.6  ТИШИНА на задержке дыхания
# 47.6-62.0  дыхание вернулось
m += pad(["C3","G3","E4"], 47.6, 62.6, 0.088, atk=2.6)
m += heartbeat(48.4, 62.0, 0.040)
m += lowpulse(47.6, 74.0, 0.032, 5.0)
for at, nm in [(49.0,"E4"),(53.6,"C4"),(58.2,"G4")]:
    m += piano(nm, at, 0.090)
# 62.0-73.7  работа с точкой, смягчение
m += pad(["F4","C4","F4"], 61.8, 74.2, 0.082)
m += strings(["C4","F4","A4"], 63.4, 74.2, 0.055)
m += piano("C5", 64.6, 0.070); m += piano("A4", 69.6, 0.075)
# 73.7-83.4  подъём и финальный аккорд
m += pad(["A2","E3","A3","C4"], 73.5, 83.42, 0.100, atk=1.6, rel=4.2)
m += strings(["E4","A4","C5"], 74.2, 83.42, 0.070, atk=2.0, rel=4.0)
m += piano("A4", 74.6, 0.105, 5.0); m += piano("E5", 76.4, 0.075, 5.0)

nL, nR = neural(8.0, 44.6, 0.016, 1.6)
nL2, nR2 = neural(47.8, 73.6, 0.014, 1.4)

L = reverb(m) + nL + nL2
R = reverb(np.roll(m, 420)) + nR + nR2
L, R = golos_mesto(L), golos_mesto(R)

fade = np.ones(N); st = int(80.6*SR); fade[st:] = np.cos(np.linspace(0, np.pi/2, N-st))**2
L *= fade; R *= fade
# тишина на задержке — поверх всего, с мягкими краями
hold = np.ones(N)
h0, h1 = int(44.9*SR), int(47.5*SR)
hold[h0:h1] = 0
hold[h0-int(0.5*SR):h0] = np.cos(np.linspace(0, np.pi/2, int(0.5*SR)))**2
hold[h1:h1+int(0.7*SR)] = np.sin(np.linspace(0, np.pi/2, int(0.7*SR)))**2
L *= hold; R *= hold

pk = max(np.max(np.abs(L)), np.max(np.abs(R)), 1e-9)
L, R = L*0.85/pk, R*0.85/pk
d = np.empty(N*2); d[0::2], d[1::2] = L, R
with wave.open("music2.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((d*32767).astype("<i2").tobytes())
print("music2.wav записан,", round(TOTAL,2), "с")
