#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ролик 3 «Триллион против концентрации» — сборка под полную озвучку (2:18)."""
import os, shutil, subprocess, sys

SRC = r"C:/Users/1/Videos/Captures/Downloads/mental"
WORK = r"C:/Users/1/AppData/Local/Temp/claude/s/932457638063/scratchpad/r3b"
OUT = SRC + "/TRILLION-PROTIV-KONTSENTRATSII-1080x1920.mp4"
TOTAL = 137.7

os.makedirs(WORK + "/seg", exist_ok=True)
os.makedirs(WORK + "/t", exist_ok=True)
shutil.copy(r"C:/Windows/Fonts/segoeuib.ttf", WORK + "/font.ttf")

def run(a, **kw):
    r = subprocess.run(a, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", **kw)
    if r.returncode:
        print("FAILED:", " ".join(a[:8])); print(r.stderr[-2500:]); sys.exit(1)
    return r

SEG = [
    # 0. открыв — 0.0
    ("T0A-kriokorridor", 3.2), ("T0B-schetchik-vverh", 2.0),
    ("01A-i2v-geroinya", 3.3),
    # 1. три дороги — 8.5
    ("T1A-reprogramming", 2.8), ("T1B-senolitiki", 2.6),
    ("T1C-crispr", 2.8), ("T1D-bioprint", 2.8), ("T1E-xeno", 2.4),
    ("T1F-connectome", 2.8), ("T1G-dvoynik-morganie", 3.5),
    ("T1H-kiborg", 2.8), ("T1I-krionika", 3.0),
    # 2. цена — 34.0
    ("T2A-schetchik-blur", 4.0), ("T2B-tolpa-podem", 4.0),
    ("T2C-tolpa-pole", 4.0),
    # 3. отказ — 46.0
    ("T3A-otezd-otkaz", 4.5), ("BLACK", 2.0), ("T3C-geroinya-teplo", 5.0),
    # 4.0 переворот — 57.5
    ("01B-i2v-k-serdtsu", 5.0), ("01C-i2v-oblet", 5.0),
    # 4.1 мозг — 67.5
    ("02B-mozg-naezd", 3.2), ("02D-mozg-struktury", 5.0),
    # 4.2 вагус — 75.7
    ("T1-perehod-kora-nerv", 3.0), ("03B-vagus-serdtse", 3.0),
    ("T4A-acetilholin", 3.0),
    # 4.3 гормоны — 84.7
    ("T4B-gormony", 3.5), ("04C-pochki", 3.5),
    # 4.4 клетка — 91.7
    ("T3-perehod-sosud-kletka", 3.0), ("05A-kletki-prolet", 5.0),
    ("05B-dnk-fokus", 5.0),
    # 5. метод и усилители — 104.7
    ("06A-praktika-obshchiy-v2", 5.0), ("06D-ritm-dyhaniya-v2", 4.0),
    ("07A-vdoh", 2.0), ("07B-vydoh", 2.0), ("06C-bez-usiliya", 3.5),
    ("06B-praktika-ruki-v2", 4.0),
    # 6. финал — 125.2
    ("T6A-split-final-v2", 5.0), ("08A-final-otezd", 4.0),
    ("08B-otkryvaet-glaza", 3.5),
]
VF = ("scale=1080:1920:force_original_aspect_ratio=increase,"
      "crop=1080:1920,fps=24,setsar=1,format=yuv420p")

print("— нарезаю сегменты")
for i, (src, dur) in enumerate(SEG):
    out = f"{WORK}/seg/{i:02d}.mp4"
    if src == "BLACK":
        run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
             "-i", f"color=c=black:s=1080x1920:r=24:d={dur}",
             "-c:v", "libx264", "-crf", "16", "-preset", "fast",
             "-pix_fmt", "yuv420p", out])
    else:
        run(["ffmpeg", "-y", "-v", "error", "-i", f"{SRC}/{src}.mp4",
             "-t", str(dur), "-an", "-vf", VF,
             "-c:v", "libx264", "-crf", "16", "-preset", "fast", out])
with open(WORK + "/concat.txt", "w", encoding="utf-8", newline="\n") as f:
    for i in range(len(SEG)):
        f.write(f"file 'seg/{i:02d}.mp4'\n")
print("— склеиваю")
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
     "-i", "concat.txt", "-c", "copy", "cut.mp4"], cwd=WORK)

BODY, HUGE, FINAL = "body", "huge", "final"
TITLES = [
    ("Чтобы не умереть,\nчеловечество собрало\nтриллион долларов", 0.8, 5.0, BODY),
    ("И прошло мимо\nконцентрации внимания",                       5.2, 8.3, BODY),
    ("Перепрограммировать клетку",                                 8.6, 11.2, BODY),
    ("Убрать зомби-клетки",                                       11.4, 13.8, BODY),
    ("Переписать геном",                                          14.0, 16.6, BODY),
    ("Напечатать орган",                                          16.8, 19.4, BODY),
    ("Взять у животного",                                         19.6, 21.8, BODY),
    ("Скопировать коннектом",                                     22.0, 24.6, BODY),
    ("Собрать двойника",                                          24.8, 28.1, BODY),
    ("Заменить деталь",                                           28.3, 30.9, BODY),
    ("Подождать в холоде",                                        31.1, 33.9, BODY),
    ("Рынок долголетия —\nтриллионы долларов",                    34.3, 39.5, BODY),
    ("Потому что это лекарство\nнужно каждому",                   39.8, 45.8, BODY),
    ("А концентрация внимания\nна внутренних органах\nвходит в эту концепцию?", 46.4, 50.3, BODY),
    ("НЕТ",                                                       50.5, 52.5, HUGE),
    ("Её нельзя запатентовать,\nмасштабировать и продать",        52.8, 57.2, BODY),
    ("Но в списке того,\nчто работает уже сегодня,\nона первая",  57.9, 62.5, BODY),
    ("Хронический стресс\nускоряет старение.\nВыключает его концентрация", 62.8, 67.2, BODY),
    ("Кора тормозит тревогу.\nСирена выключается",                68.4, 75.4, BODY),
    ("Вагус снимает спазм сосудов\nи тушит воспаление",           76.6, 84.4, BODY),
    ("Кортизол вниз.\nВосстановление вверх",                      85.3, 91.4, BODY),
    ("Меньше окислительного стресса,\nтише воспалительные гены",  92.2, 98.0, BODY),
    ("Про теломеры наука\nпока говорит осторожно",                98.3, 104.4, BODY),
    ("МЕТОД: спокойное внимание\nв глубину органа, 5–10 минут.\nНичего не визуализировать", 105.6, 111.5, BODY),
    ("Усилитель: вдох 4–5 сек,\nвыдох 6–7",                      111.8, 116.0, BODY),
    ("Усилитель: вдох, довдох,\nдолгий выдох — 3–5 раз",         116.3, 120.0, BODY),
    ("И снова — только внимание.\nБез усилия. Регулярность\nважнее длительности", 120.3, 125.0, BODY),
    ("Бессмертия пока нет ни у кого",                            125.8, 130.0, BODY),
    ("Концентрация есть у каждого",                              130.5, 134.0, BODY),
    ("УПРАВЛЯЙ ВНИМАНИЕМ —\nЭТО ПОКА ЕДИНСТВЕННОЕ,\nЧТО РАБОТАЕТ", 134.3, 137.6, FINAL),
]
PRICES = [("$4 000 000 000 000", 272), ("0 ₽", 812)]

fl = []
for i, (text, t0, t1, st) in enumerate(TITLES):
    tf = f"t/{i:02d}.txt"
    with open(f"{WORK}/{tf}", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    if st == HUGE:
        o = "fontsize=230:fontcolor=white:x=(w-text_w)/2:y=(h-text_h)/2"
    elif st == FINAL:
        o = ("fontsize=52:fontcolor=white:line_spacing=12:text_align=C:"
             "x=(w-text_w)/2:y=1470-text_h")
    else:
        o = ("fontsize=56:fontcolor=white:line_spacing=12:text_align=C:"
             "x=(w-text_w)/2:y=1510-text_h")
    fl.append(f"drawtext=fontfile=font.ttf:textfile={tf}:{o}:"
              f"shadowcolor=black@0.85:shadowx=2:shadowy=3:"
              f"alpha='min(1,min((t-{t0})/0.25,({t1}-t)/0.25))':"
              f"enable='between(t,{t0},{t1})'")
for j, (text, cx) in enumerate(PRICES):
    tf = f"t/p{j}.txt"
    with open(f"{WORK}/{tf}", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    fl.append(f"drawtext=fontfile=font.ttf:textfile={tf}:fontsize=44:"
              f"fontcolor=white:x={cx}-text_w/2:y=1600:"
              f"shadowcolor=black@0.85:shadowx=2:shadowy=3:"
              f"alpha='min(1,min((t-125.8)/0.25,(130.0-t)/0.25))':"
              f"enable='between(t,125.8,130.0)'")
with open(WORK + "/titles.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(",".join(fl))

print("— накладываю титры")
run(["ffmpeg", "-y", "-v", "error", "-i", "cut.mp4", "-/filter:v", "titles.txt",
     "-c:v", "libx264", "-crf", "17", "-preset", "fast",
     "-pix_fmt", "yuv420p", "titled.mp4"], cwd=WORK)

print("— свожу звук")
VO = [("VO-R3-01-industriya", 400), ("VO-R3-02-chetyre-storony", 8800),
      ("VO-R3-03-tsena", 34300), ("VO-R3-04-otkaz", 46400),
      ("VO-R3-05-perevorot", 57800), ("VO-R3-06-mozg", 68400),
      ("VO-R3-07-vagus", 76600), ("VO-R3-08-gormony", 85300),
      ("VO-R3-09-kletka", 92200), ("VO-R3-10-protokoly", 105600),
      ("VO-R3-11-final", 125800)]
args = ["ffmpeg", "-y", "-v", "error", "-i", WORK + "/titled.mp4"]
for n, _ in VO:
    args += ["-i", f"{SRC}/{n}.mp3"]
ch = [f"[{k}:a]adelay={ms}|{ms},volume=1.6[a{k}]"
      for k, (_, ms) in enumerate(VO, start=1)]
ch.append("".join(f"[a{k}]" for k in range(1, len(VO) + 1)) +
          f"amix=inputs={len(VO)}:normalize=0:dropout_transition=0,"
          "alimiter=limit=0.95,aresample=48000,apad[aout]")
args += ["-filter_complex", ";".join(ch), "-map", "0:v", "-map", "[aout]",
         "-t", str(TOTAL), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
         "-movflags", "+faststart", OUT]
run(args)

print("— лёгкая версия")
run(["ffmpeg", "-y", "-v", "error", "-i", OUT, "-vf", "scale=720:1280",
     "-c:v", "libx264", "-crf", "26", "-preset", "veryfast",
     "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
     SRC + "/TRILLION-PROTIV-KONTSENTRATSII-light.mp4"])
print("ГОТОВО:", subprocess.run(
    ["ffprobe", "-v", "error", "-show_entries", "format=duration,size",
     "-of", "csv=p=0", OUT], capture_output=True, text=True).stdout.strip())
