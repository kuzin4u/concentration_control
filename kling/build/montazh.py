# -*- coding: utf-8 -*-
"""Сборка выпуска 4 «Эпицентр». Запускать из папки kling/build."""
import io, os, subprocess, sys

SH = os.environ.get("SH", "../shoty")  # исходные шоты
VO = "../vo"             # блоки озвучки
W, H, FPS = 1080, 1920, 24

# сцена: (список шотов, множитель скорости, стоп-кадр в конце, секунд)
SCENES = [
    (["S01"], 0.75, 0.0),   # 0 боль в органе
    (["S02"], 0.75, 0.0),   # 1 внимание на орган целиком
    (["S03", "S04"], 1.0, 0.0),   # 2 сужаем фокус
    (["S05t", "S06s"], 1.0, 0.0), # 3 эпицентр: наезд обрезан до целой головы
    (["S07", "S08"], 1.0, 2.5),   # 4 выдох и задержка: хвост замирает
    (["S09"], 1.0, 0.0),    # 5 дыхание восстанавливаем
    (["S10", "S11", "S12"], 0.72, 0.0),  # 6 следующий цикл
    (["S13"], 0.65, 1.8),   # 7 финал, воздух в конце
]

# титры: (текст, начало от начала сцены, длительность)
TITLES = [
    [("БОЛЬ В ОРГАНЕ", 0.8, 4.0)],
    [("КОНЦЕНТРАЦИЯ\nНА ОРГАНЕ ЦЕЛИКОМ", 0.8, 5.0)],
    [("СУЖАЕМ ФОКУС", 0.8, 4.5)],
    [("ЭПИЦЕНТР —\nГДЕ ПЛОТНЕЕ ВСЕГО", 0.8, 5.5)],
    [("ДОЛГИЙ ВЫДОХ", 0.6, 3.6),
     ("ЗАДЕРЖКА ДЫХАНИЯ", 4.6, 3.4),
     ("КОНЦЕНТРАЦИЯ МАКСИМАЛЬНАЯ", 8.4, 3.6)],
    [("ДЫХАНИЕ ВОССТАНАВЛИВАЕМ", 0.5, 4.0)],
    [("СЛЕДУЮЩИЙ ЦИКЛ", 0.8, 3.4),
     ("МАКСИМАЛЬНАЯ КОНЦЕНТРАЦИЯ", 4.6, 3.6),
     ("РАБОТАЕМ С ТОЧКОЙ", 8.6, 3.4),
     ("РАССЛАБЛЯЕМ И ОБРАТНО", 12.4, 3.4),
     ("РАССЛАБЛЯЕМ ОКРУЖАЮЩИЕ\nМЫШЦЫ И ОБЛАСТИ,\nПЕРЕХОДЯ К ЭПИЦЕНТРУ", 16.2, 5.0)],
    [("КОНЦЕНТРАЦИЯ — МЕТОД", 0.6, 3.2),
     ("ДОЛГИЙ ВЫДОХ И ЗАДЕРЖКА —\nУСИЛИТЕЛЬ", 4.0, 4.4)],
]

def run(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode:
        print("ОШИБКА:", cmd[:160]); print(r.stderr[-1500:]); sys.exit(1)

def dur(p):
    return float(subprocess.run(
        ["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p],
        capture_output=True, text=True).stdout.strip())

def main():
    os.makedirs("seg", exist_ok=True)
    # Инстаграм на странице поста режет 9:16 почти до квадрата и срезает
    # макушку. Поэтому картинку уменьшаем и опускаем в безопасную зону,
    # а поля закрываем размытым увеличенным кадром, а не чёрным.
    SC, TY = 0.85, 370
    cw, ch = int(W*SC)//2*2, int(H*SC)//2*2
    VF = (f"split[bg][fg];"
          f"[bg]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
          f"gblur=sigma=42,eq=brightness=-0.24:saturation=0.65[b];"
          f"[fg]scale={cw}:{ch}:force_original_aspect_ratio=increase,crop={cw}:{ch}[f];"
          f"[b][f]overlay=(W-w)/2:{TY},fps={FPS},setsar=1,format=yuv420p")
    starts, t, parts = [], 0.0, []

    for i, (shots, speed, freeze) in enumerate(SCENES):
        starts.append(t)
        for j, s in enumerate(shots):
            src = f"{SH}/{s}.mp4"
            out = f"seg/{i:02d}{j}.mp4"
            run(f'ffmpeg -v error -y -i "{src}" -an -vf "{VF},setpts={1/speed:.4f}*PTS" '
                f'-c:v libx264 -crf 17 -preset medium -r {FPS} "{out}"')
            parts.append(out); t += dur(out)
        if freeze > 0:
            last = parts[-1]
            run(f'ffmpeg -v error -y -sseof -0.1 -i "{last}" -frames:v 1 seg/f{i:02d}.png')
            out = f"seg/{i:02d}z.mp4"
            run(f'ffmpeg -v error -y -loop 1 -i seg/f{i:02d}.png -t {freeze} '
                f'-vf "{VF}" -c:v libx264 -crf 17 -preset medium -r {FPS} "{out}"')
            parts.append(out); t += freeze

    io.open("spisok.txt","w",encoding="utf-8",newline="\n").write(
        "".join(f"file '{p}'\n" for p in parts))
    run('ffmpeg -v error -y -f concat -safe 0 -i spisok.txt -c copy sklejka.mp4')

    # титры
    fl = []
    for i, group in enumerate(TITLES):
        for k, (txt, off, length) in enumerate(group):
            tf = f"seg/t{i:02d}{k}.txt"
            io.open(tf,"w",encoding="utf-8",newline="\n").write(txt)
            a, b = starts[i] + off, starts[i] + off + length
            L = max(len(x) for x in txt.split("\n"))
            fs = 56 if L <= 20 else (50 if L <= 24 else 44)
            fl.append(
                f"drawtext=fontfile=font.ttf:textfile={tf}:fontsize={fs}:fontcolor=white:"
                f"line_spacing=12:text_align=C:x=(w-text_w)/2:y=1452-text_h:"
                f"shadowcolor=black@0.85:shadowx=2:shadowy=3:"
                f"alpha='if(lt(t,{a}),0,if(lt(t,{a+0.25}),(t-{a})/0.25,"
                f"if(lt(t,{b-0.25}),1,if(lt(t,{b}),({b}-t)/0.25,0))))':"
                f"enable='between(t,{a},{b})'")
    io.open("titry.txt","w",encoding="utf-8",newline="\n").write(",".join(fl))
    run('ffmpeg -v error -y -i sklejka.mp4 -/filter:v titry.txt '
        '-c:v libx264 -crf 17 -preset medium -an kartinka.mp4')

    print("длительность:", round(dur("kartinka.mp4"), 2), "с")
    print("старты сцен:", [round(x,2) for x in starts])

main()
