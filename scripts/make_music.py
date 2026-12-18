#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Фоновая музыка ролика 3. Ля минор, 110 BPM в первом акте. 48 кГц, стерео."""
import numpy as np, wave

SR = 48000
TOTAL = 140.1
N = int(TOTAL * SR)
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(7)

def hz(m):                       # MIDI -> Гц
    return 440.0 * 2 ** ((m - 69) / 12.0)

NOTE = {"A1":33,"C2":36,"D2":38,"E2":40,"F2":41,"G2":43,
        "A2":45,"B2":47,"C3":48,"D3":50,"E3":52,"F3":53,"G3":55,
        "A3":57,"B3":59,"C4":60,"D4":62,"E4":64,"F4":65,"G4":67,
        "A4":69,"B4":71,"C5":72,"D5":74,"E5":76}

CHORD = {                        # трезвучия в ля миноре
    "Am": ("A3","C4","E4"), "F": ("F3","A3","C4"), "C": ("C4","E4","G4"),
    "G":  ("G3","B3","D4"), "Dm": ("D4","F4","A4"), "Em": ("E3","G3","B3"),
}
ROOT = {"Am":"A1","F":"F2","C":"C2","G":"G2","Dm":"D2","Em":"E2"}

def place(t0, sig, pan=0.0, gain=1.0):
    st = int(t0 * SR)
    if st >= N: return
    n = min(len(sig), N - st)
    gl = np.sqrt((1 - pan) / 2) * 1.414 * gain
    gr = np.sqrt((1 + pan) / 2) * 1.414 * gain
    L[st:st + n] += sig[:n] * gl
    R[st:st + n] += sig[:n] * gr

def adsr(n, a, d, s, r):
    e = np.ones(n)
    na, nd, nr = int(a * SR), int(d * SR), int(r * SR)
    na, nd, nr = min(na, n), min(nd, n), min(nr, n)
    if na: e[:na] = np.linspace(0, 1, na) ** 1.6
    if nd: e[na:na + nd] = np.linspace(1, s, min(nd, n - na))
    e[na + nd:n - nr] = s
    if nr: e[n - nr:] = np.linspace(e[n - nr - 1] if n - nr > 0 else s, 0, nr) ** 1.4
    return e

def pad(note, dur, det=0.0018):
    """Тёплый пад: две расстроенные группы обертонов."""
    n = int(dur * SR); t = np.arange(n) / SR
    f = hz(NOTE[note]); out = np.zeros(n)
    for k, a in ((1, 1.0), (2, 0.42), (3, 0.20), (4, 0.11), (5, 0.06), (6, 0.03)):
        drift = 1 + 0.0009 * np.sin(2 * np.pi * (0.07 + 0.013 * k) * t)
        out += np.sin(2 * np.pi * f * k * t * drift) * a
        out += np.sin(2 * np.pi * f * k * (1 + det) * t) * a * 0.75
    out /= 3.4
    return out * adsr(n, 1.3, 0.8, 0.72, min(1.8, dur * 0.4))

def pluck(note, dur, bright=1.0):
    """Холодный щипок для первого акта."""
    n = int(dur * SR); t = np.arange(n) / SR
    f = hz(NOTE[note]); out = np.zeros(n)
    for k, a, tau in ((1, 1.0, 0.45), (2, 0.5, 0.22), (3, 0.26, 0.14),
                      (4, 0.13, 0.09), (6, 0.06 * bright, 0.05)):
        out += np.sin(2 * np.pi * f * k * t) * a * np.exp(-t / tau)
    return out / 2.0

def bell(note, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    f = hz(NOTE[note])
    out = (np.sin(2 * np.pi * f * t) * np.exp(-t / 1.5) +
           np.sin(2 * np.pi * f * 2.76 * t) * 0.35 * np.exp(-t / 0.45) +
           np.sin(2 * np.pi * f * 5.4 * t) * 0.12 * np.exp(-t / 0.22))
    return out / 1.5

def sub(note, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    f = hz(NOTE[note])
    s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 2 * t)
    return s * adsr(n, 0.02, 0.25, 0.55, min(0.5, dur * 0.4)) / 1.25

# ─── АКТ 1: 8.5–45.6, холодный минор под техно-пульс 110 BPM ───────────
BPM = 110.0; BEAT = 60 / BPM; BAR = BEAT * 4
prog1 = ["Am","Am","F","G"] * 4 + ["Am"]
for i, ch in enumerate(prog1):
    t0 = 8.5 + i * BAR
    if t0 > 45.6: break
    grow = min(1.0, 0.45 + i / 14.0)                 # холод медленно густеет
    place(t0, sub(ROOT[ch], BAR * 0.95), 0.0, 0.50 * grow)
    place(t0 + BEAT * 2, sub(ROOT[ch], BEAT * 1.6), 0.0, 0.30 * grow)
    tones = CHORD[ch]
    for j in range(8):                               # арпеджио восьмыми
        nt = tones[(j + i) % 3]
        if j % 4 == 3: nt = tones[2]
        place(t0 + j * BEAT / 2, pluck(nt, 0.7, 1.0),
              -0.35 if j % 2 else 0.35, 0.16 * grow)
    if i >= 8:                                        # с середины — тонкий пад
        place(t0, pad(tones[1], BAR * 1.05), 0.0, 0.11 * (grow - 0.4))

# ─── АКТ 2: 45.6–52.5 тишина (обрыв и титр «НЕТ») ──────────────────────

# ─── АКТ 3: 52.5–104.7, тёплая тема тела ───────────────────────────────
prog3 = ["Am","F","C","G","Am","F","Dm","G","Am","F","C","G","Am"]
STEP = 4.0
for i, ch in enumerate(prog3):
    t0 = 52.5 + i * STEP
    if t0 > 104.7: break
    for nt in CHORD[ch]:
        place(t0, pad(nt, STEP + 1.6), (hash(nt) % 7 - 3) / 12.0, 0.26)
    place(t0, sub(ROOT[ch], STEP * 0.9), 0.0, 0.34)
MOTIF = [("E4",0),("A4",1.0),("C5",2.0),("B4",3.0)]   # мотив поверх темы
for base in (60.5, 76.5, 92.5):
    for nt, off in MOTIF:
        place(base + off, bell(nt, 2.6), 0.22, 0.13)

# ─── АКТ 4: 104.7–125.2, дышащий пад (вдох 4.5 / выдох 6.5) ────────────
for k, ch in ((104.9, "Am"), (115.9, "F")):
    for nt in CHORD[ch]:
        n = int(11.0 * SR); t = np.arange(n) / SR
        swell = np.sin(np.pi * np.clip(t / 11.0, 0, 1)) ** 1.3
        place(k, pad(nt, 11.0) * swell, (hash(nt) % 5 - 2) / 10.0, 0.21)
    place(k, sub(ROOT[ch], 10.5), 0.0, 0.22)
place(109.4, bell("A4", 3.0), -0.2, 0.10)
place(120.4, bell("E4", 3.0), 0.2, 0.10)

# ─── АКТ 5: 125.2–137.7, разрешение после низкого удара ────────────────
for t0, ch, d in ((125.2,"F",3.1), (128.3,"C",3.1), (131.4,"G",3.1), (134.5,"Am",5.6)):
    for nt in CHORD[ch]:
        place(t0, pad(nt, d + 1.8), (hash(nt) % 7 - 3) / 12.0, 0.30)
    place(t0, sub(ROOT[ch], d * 0.95), 0.0, 0.36)
place(125.3, bell("A4", 4.0), 0.0, 0.16)
place(134.6, bell("A4", 3.1), 0.0, 0.18)

# общий уход в тишину
fade = np.ones(N); st = int(137.9 * SR)
fade[st:] = np.linspace(1, 0, N - st) ** 1.3
L *= fade; R *= fade

mx = max(np.abs(L).max(), np.abs(R).max())
L *= 0.70 / mx; R *= 0.70 / mx
out = np.empty(N * 2); out[0::2] = L; out[1::2] = R
with wave.open("C:/Users/1/AppData/Local/Temp/claude/s/932457638063/scratchpad/music2.wav","wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(out,-1,1)*32767).astype("<i2").tobytes())
print("music.wav готов:", round(N/SR,2), "с")
