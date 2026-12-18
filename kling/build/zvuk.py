# -*- coding: utf-8 -*-
"""Шумовой слой и музыка выпуска 4 «Эпицентр». 82 секунды, ля минор."""
import numpy as np, wave

SR, TOTAL = 48000, 82.0
N = int(SR * TOTAL)
t = np.arange(N) / SR

def env(a, b, atk=0.4, rel=0.6):
    """Огибающая на отрезке [a,b] с мягкими краями."""
    e = np.zeros(N)
    i0, i1 = int(a * SR), int(b * SR)
    if i1 <= i0: return e
    e[i0:i1] = 1.0
    na, nr = int(atk * SR), int(rel * SR)
    if na: e[i0:i0+na] = np.linspace(0, 1, na)
    if nr and i1 - nr > i0: e[i1-nr:i1] = np.linspace(1, 0, nr)
    return e

def tone(f, a, b, amp=0.1, atk=0.6, rel=1.2, det=0.0):
    s = np.sin(2*np.pi*f*t)
    if det: s = 0.5*s + 0.5*np.sin(2*np.pi*(f*(1+det))*t)
    return s * env(a, b, atk, rel) * amp

def noise_band(lo, hi, a, b, amp=0.05, atk=0.5, rel=1.0):
    n = np.random.default_rng(4).standard_normal(N)
    sp = np.fft.rfft(n)
    fr = np.fft.rfftfreq(N, 1/SR)
    sp[(fr < lo) | (fr > hi)] = 0
    y = np.fft.irfft(sp, N)
    y /= (np.max(np.abs(y)) + 1e-9)
    return y * env(a, b, atk, rel) * amp

def save(name, L, R):
    m = max(np.max(np.abs(L)), np.max(np.abs(R)), 1e-9)
    if m > 0.98: L, R = L*0.98/m, R*0.98/m
    d = np.empty(N*2); d[0::2], d[1::2] = L, R
    with wave.open(name, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((d*32767).astype("<i2").tobytes())
    print(name, "записан")

# ---------- шумовой слой ----------
bed = np.zeros(N)
# сцена 0: неприятный тонкий гул боли
bed += tone(96, 0.0, 7.5, 0.055, 0.3, 1.5, det=0.004)
bed += tone(2100, 0.0, 7.0, 0.012, 0.2, 2.0)
bed += noise_band(300, 1400, 0.0, 7.2, 0.020)
# сцены 1-3: гул уходит, остаётся тёплое основание
bed += tone(55, 7.0, 34.5, 0.045, 1.2, 1.5)
bed += tone(110, 13.8, 34.5, 0.028, 1.5, 1.5)
# сужение: полоса шума сужается ступенями
for i, (lo, hi, a, b) in enumerate([(200,3000,13.8,17.0),(300,1800,17.0,20.5),
                                    (400,1100,20.5,24.1),(500,800,24.1,30.0)]):
    bed += noise_band(lo, hi, a, b, 0.014, 0.3, 0.5)
# сцена 4: выдох, затем ПОЛНАЯ тишина на задержке 45.0-47.3
bed += noise_band(200, 900, 34.8, 44.6, 0.022, 0.8, 1.6)
bed += tone(55, 34.5, 44.8, 0.035, 0.8, 1.4)
# сцена 5-6: дыхание и циклы
bed += tone(55, 47.6, 74.0, 0.040, 1.0, 1.5)
for k in range(4):   # четыре цикла дыхания по 5.4 с
    a = 52.5 + k*5.4
    bed += noise_band(250, 1200, a, a+2.2, 0.018, 0.6, 0.8)      # вдох
    bed += noise_band(180, 800, a+2.4, a+5.2, 0.020, 0.5, 1.2)   # выдох
# финал: низкий удар и затухание
bed += tone(41, 74.0, 82.0, 0.050, 0.15, 5.5)

# ---------- музыка, ля минор ----------
mus = np.zeros(N)
NOTE = {"A2":110.00,"C3":130.81,"E3":164.81,"A3":220.00,"C4":261.63,
        "E4":329.63,"F3":174.61,"G3":196.00,"D4":293.66,"F4":349.23}
def pad(names, a, b, amp=0.035):
    y = np.zeros(N)
    for i, nm in enumerate(names):
        y += tone(NOTE[nm], a, b, amp*(1.0 - 0.12*i), 1.6, 2.2, det=0.0025)
    return y
def pluck(nm, at, amp=0.05, dec=1.8):
    i0 = int(at*SR); n = int(dec*SR)
    if i0+n > N: n = N-i0
    y = np.zeros(N)
    e = np.exp(-np.linspace(0, 6, n))
    y[i0:i0+n] = np.sin(2*np.pi*NOTE[nm]*np.arange(n)/SR) * e * amp
    return y

mus += pad(["A2","E3","C4"], 7.2, 24.1)          # вход, минор
mus += pad(["A2","E3","A3"], 24.1, 34.5, 0.030)  # эпицентр: тише и чище
mus += pad(["F3","C4","A3"], 34.5, 44.8)         # выдох
                                                  # 44.8-47.6 тишина: задержка
mus += pad(["C3","G3","E4"], 47.6, 62.0)         # возвращение дыхания
mus += pad(["F3","C4","F4"], 62.0, 74.0)         # работа с точкой
mus += pad(["A2","E3","A3","C4"], 74.0, 82.0, 0.042)  # финальный аккорд
for at, nm in [(14.0,"E4"),(18.4,"C4"),(26.0,"A3"),(53.2,"E4"),
               (58.6,"C4"),(64.0,"F4"),(69.4,"C4"),(74.4,"A3")]:
    mus += pluck(nm, at)

# общий фейд хвоста
fade = np.ones(N); st = int(79.6*SR)
fade[st:] = np.linspace(1, 0, N-st)
bed *= fade; mus *= fade

save("bed.wav", bed*0.98, np.roll(bed, 240)*0.98)
save("music.wav", mus, np.roll(mus, 380))
print("длительность:", TOTAL, "с")
