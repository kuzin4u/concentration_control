#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Звуковой слой ролика 3 по таблице звука сценария. Синтез, 48 кГц, стерео."""
import numpy as np, wave, struct

SR = 48000
TOTAL = 140.1
N = int(TOTAL * SR)
t = np.arange(N) / SR
rng = np.random.default_rng(20261216)

L = np.zeros(N); R = np.zeros(N)

def idx(a, b):
    return slice(int(a * SR), int(b * SR))

def band_noise(n, lo, hi, seed=None):
    """Шум, ограниченный полосой, через маску в спектре."""
    g = np.random.default_rng(seed) if seed is not None else rng
    x = g.standard_normal(n)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    m = np.zeros_like(f)
    band = (f >= lo) & (f <= hi)
    m[band] = 1.0
    # мягкие склоны, чтобы не звенело
    edge = (f > hi) & (f < hi * 2)
    m[edge] = np.linspace(1, 0, edge.sum()) if edge.sum() else m[edge]
    return np.fft.irfft(X * m, n)

def add(dst_l, dst_r, sl, sig, pan=0.0):
    n = min(len(sig), dst_l[sl].shape[0])
    gl, gr = np.sqrt((1 - pan) / 2) * 1.414, np.sqrt((1 + pan) / 2) * 1.414
    dst_l[sl][:n] += sig[:n] * gl
    dst_r[sl][:n] += sig[:n] * gr

def decay(n, tau):
    return np.exp(-np.arange(n) / (tau * SR))

# ── 1. Машинный гул и тиканье счётчика: 0.0–5.0, обрыв без фейда ────────
s = idx(0.0, 5.0); n = s.stop - s.start
tl = np.arange(n) / SR
hum = band_noise(n, 40, 220, 11) * 0.35
hum += np.sin(2 * np.pi * 55 * tl) * 0.10
hum += np.sin(2 * np.pi * 110.3 * tl) * 0.04
hum *= np.clip(tl / 0.6, 0, 1)                      # мягкий вход
add(L, R, s, hum * 0.55, -0.15)
add(L, R, s, np.roll(hum, 311) * 0.55, 0.15)

for k in np.arange(0.35, 5.0, 0.5):                 # щелчки счётчика
    st = int(k * SR); ln = int(0.05 * SR)
    cl = band_noise(ln, 900, 6000, int(k * 100)) * decay(ln, 0.012)
    cl += np.sin(2 * np.pi * 1850 * np.arange(ln) / SR) * decay(ln, 0.006) * 0.25
    add(L, R, slice(st, st + ln), cl * 0.22, 0.25)

# ── 2. Тишина 5.0–8.5 — ничего не пишем ────────────────────────────────

# ── 3. Техно-пульс 110 BPM: 8.5–46.0, с нарастанием после 34.0 ─────────
BEAT = 60.0 / 110.0
s = idx(8.5, 46.0); n = s.stop - s.start
tl = np.arange(n) / SR
drone = (np.sin(2 * np.pi * 41.2 * tl) * 0.10 +
         np.sin(2 * np.pi * 82.4 * tl) * 0.05 +
         band_noise(n, 60, 400, 12) * 0.12)
grow = np.clip((tl - (34.0 - 8.5)) / 11.0, 0, 1)    # подъём к сцене «цена»
drone *= (0.55 + 0.75 * grow)
drone *= np.clip(tl / 0.4, 0, 1)
add(L, R, s, drone * 0.5, -0.1)
add(L, R, s, np.roll(drone, 523) * 0.5, 0.1)

beats = np.arange(8.5, 45.9, BEAT)
for i, k in enumerate(beats):
    st = int(k * SR); ln = int(0.45 * SR)
    ta = np.arange(ln) / SR
    f = 42 + 55 * np.exp(-ta / 0.035)               # сведение частоты вниз
    kick = np.sin(2 * np.pi * np.cumsum(f) / SR) * decay(ln, 0.085)
    lvl = 0.45 + 0.45 * np.clip((k - 34.0) / 11.0, 0, 1)
    add(L, R, slice(st, st + ln), kick * 0.5 * lvl, 0.0)
    if i % 2 == 1:                                   # контрход
        st2 = int((k + BEAT / 2) * SR); ln2 = int(0.07 * SR)
        hat = band_noise(ln2, 4000, 11000, 200 + i) * decay(ln2, 0.016)
        add(L, R, slice(st2, st2 + ln2), hat * 0.14 * lvl, 0.3 if i % 4 else -0.3)

# нарастающий гул 34.0–46.0 поверх пульса
s = idx(34.0, 46.0); n = s.stop - s.start
tl = np.arange(n) / SR
rise = band_noise(n, 80, 2400, 13) * (tl / 12.0) ** 2 * 0.5
rise += np.sin(2 * np.pi * (70 + 40 * tl / 12.0) * tl) * (tl / 12.0) ** 2 * 0.12
add(L, R, s, rise * 0.45, -0.2)
add(L, R, s, np.roll(rise, 757) * 0.45, 0.2)

# ── 4. Обрыв на 46.0, комнатный тон, −18 дБ под титром «НЕТ» ───────────
s = idx(46.0, 52.5); n = s.stop - s.start
tl = np.arange(n) / SR
room = band_noise(n, 30, 900, 14) * 0.08
room *= np.where(tl < (50.5 - 46.0), 1.0, 10 ** (-18 / 20))
add(L, R, s, room, -0.1); add(L, R, s, np.roll(room, 211), 0.1)

# ── 5. Тёплый дрон тела: 52.5–137.7 ────────────────────────────────────
s = idx(52.5, 137.7); n = s.stop - s.start
tl = np.arange(n) / SR
warm = np.zeros(n)
for f0, a, lfo in ((55.0, 0.22, 0.037), (82.5, 0.13, 0.053),
                   (110.0, 0.09, 0.029), (164.8, 0.05, 0.041),
                   (220.0, 0.03, 0.023)):
    mod = 0.65 + 0.35 * np.sin(2 * np.pi * lfo * tl + f0)
    warm += np.sin(2 * np.pi * f0 * tl) * a * mod
warm += band_noise(n, 50, 600, 15) * 0.10
warm *= np.clip(tl / 1.5, 0, 1)                      # вход после обрыва
warm *= np.clip((TOTAL - 52.5 - tl) / 2.2, 0, 1)     # уход в тишину
add(L, R, s, warm * 0.42, -0.12)
add(L, R, s, np.roll(warm, 919) * 0.42, 0.12)

# ── 6. Пульс сердца под сценой блуждающего нерва: 75.7–84.7 ────────────
for k in np.arange(76.0, 84.7, 1.0):
    for off, amp, tau in ((0.0, 1.0, 0.085), (0.29, 0.62, 0.065)):
        st = int((k + off) * SR); ln = int(0.3 * SR)
        ta = np.arange(ln) / SR
        f = 38 + 26 * np.exp(-ta / 0.03)
        thump = np.sin(2 * np.pi * np.cumsum(f) / SR) * decay(ln, tau) * amp
        add(L, R, slice(st, st + ln), thump * 0.30, 0.0)

# ── 7. Дыхание под сценой метода: 104.7–125.2, ритм 4.5 / 6.5 ──────────
cyc = 11.0
for k in np.arange(104.9, 125.0, cyc):
    # вдох
    ln = int(4.5 * SR); st = int(k * SR)
    ta = np.linspace(0, 1, ln)
    br = band_noise(ln, 300, 2600, int(k * 7)) * np.sin(np.pi * ta) ** 2
    add(L, R, slice(st, st + ln), br * 0.085, -0.2)
    # выдох, длиннее и тише
    ln2 = int(6.5 * SR); st2 = int((k + 4.5) * SR)
    ta2 = np.linspace(0, 1, ln2)
    br2 = band_noise(ln2, 200, 1800, int(k * 7) + 1) * (np.sin(np.pi * ta2) ** 1.4)
    add(L, R, slice(st2, st2 + ln2), br2 * 0.065, 0.2)

# ── 8. Низкий удар на финальном сплите: 125.2 ──────────────────────────
st = int(125.2 * SR); ln = int(4.0 * SR)
ta = np.arange(ln) / SR
f = 34 + 30 * np.exp(-ta / 0.05)
hit = np.sin(2 * np.pi * np.cumsum(f) / SR) * decay(ln, 0.9)
hit += band_noise(ln, 40, 300, 16) * decay(ln, 0.25) * 0.4
add(L, R, slice(st, st + ln), hit * 0.5, 0.0)

# ── сведение ───────────────────────────────────────────────────────────
mx = max(np.abs(L).max(), np.abs(R).max())
L *= 0.72 / mx; R *= 0.72 / mx
out = np.empty(N * 2)
out[0::2] = L; out[1::2] = R
pcm = np.clip(out, -1, 1)
data = (pcm * 32767).astype("<i2").tobytes()
with wave.open(r"C:/Users/1/AppData/Local/Temp/claude/s/932457638063/scratchpad/bed2.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(data)
print("bed.wav готов:", round(N / SR, 2), "с")
