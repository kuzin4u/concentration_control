#!/bin/sh
export PATH="/c/Users/1/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.1-full_build/bin:$PATH"
# Сборка ролика «Внимание внутрь» по MONTAZH-v3.md
# Запуск:  sh build.sh
# Требует: ffmpeg в PATH
set -e
cd "$(dirname "$0")"
OUT="VNIMANIE-VNUTR-1080x1920.mp4"
W=1080; H=1920; FPS=24
F="C:/Windows/Fonts/segoeui.ttf"
FB="C:/Windows/Fonts/segoeuib.ttf"

# шот:длительность, в порядке монтажа
SHOTS="
01A-i2v-geroinya.mp4:5.0
01B-i2v-k-serdtsu.mp4:4.5
01C-i2v-oblet.mp4:4.0
06A-praktika-obshchiy-v2.mp4:4.5
06C-bez-usiliya.mp4:4.5
06B-praktika-ruki.mp4:4.5
06D-ritm-dyhaniya-v2.mp4:4.5
07A-vdoh.mp4:4.5
07B-vydoh.mp4:5.0
02B-mozg-naezd.mp4:4.0
02A-mozg-oblet.mp4:3.5
T1-perehod-kora-nerv.mp4:3.5
03A-vagus-spusk.mp4:3.5
03B-vagus-serdtse.mp4:3.5
03C-vagus-zhkt.mp4:4.0
T2-perehod-nerv-sosud.mp4:3.0
04A-organy-naezd.mp4:3.5
04B-organy-panorama.mp4:3.0
T3-perehod-sosud-kletka.mp4:3.0
05A-kletki-prolet.mp4:3.0
05B-dnk-fokus.mp4:3.0
02C-mozg-otezd.mp4:3.5
08A-final-otezd.mp4:8.0
"

rm -rf _build && mkdir -p _build

# 1. нарезка и нормализация каждого шота
i=0
for s in $SHOTS; do
  file=${s%%:*}; dur=${s##*:}
  i=$((i+1))
  n=$(printf "%02d" $i)
  ffmpeg -y -v error -i "$file" -t "$dur" \
    -vf "scale=$W:$H:force_original_aspect_ratio=increase,crop=$W:$H,fps=$FPS,format=yuv420p" \
    -an -c:v libx264 -preset medium -crf 16 "_build/s$n.mp4"
  echo "cut $n  $file  $dur sec"
done

# 2. склейка видеоряда
: > _build/list.txt
for f in _build/s*.mp4; do echo "file '$(basename "$f")'" >> _build/list.txt; done
ffmpeg -y -v error -f concat -safe 0 -i _build/list.txt -c copy _build/video.mp4

# 3. дорожка диктора: пять файлов со своими стартами, общая длина 93 сек
ffmpeg -y -v error \
  -i VO-1-zavyazka.mp3 -i VO-2-vhod.mp3 -i VO-3-stupeni-1-2.mp3 \
  -i VO-4-stupeni-3-4.mp3 -i VO-5-final.mp3 \
  -filter_complex "\
[0:a]adelay=700|700[a0];\
[1:a]adelay=14000|14000[a1];\
[2:a]adelay=41800|41800[a2];\
[3:a]adelay=63800|63800[a3];\
[4:a]adelay=82000|82000[a4];\
[a0][a1][a2][a3][a4]amix=inputs=5:normalize=0,apad,atrim=0:93[out]" \
  -map "[out]" -c:a aac -b:a 192k _build/voice.m4a

# 4. титры + сведение
ffmpeg -y -v error -i _build/video.mp4 -i _build/voice.m4a \
  -filter_complex "\
[0:v]\
drawtext=fontfile='$F':text='без усилия':fontcolor=white@0.92:fontsize=58:x=(w-tw)/2:y=h*0.80:enable='between(t,22.5,26.5)',\
drawtext=fontfile='$F':text='вдох 4 · выдох 6':fontcolor=white@0.92:fontsize=58:x=(w-tw)/2:y=h*0.80:enable='between(t,36,40)',\
drawtext=fontfile='$F':text='Ступень 1 — кора':fontcolor=white@0.92:fontsize=52:x=(w-tw)/2:y=h*0.84:enable='between(t,41,45)',\
drawtext=fontfile='$F':text='Ступень 2 — блуждающий нерв':fontcolor=white@0.92:fontsize=48:x=(w-tw)/2:y=h*0.84:enable='between(t,52,55.5)',\
drawtext=fontfile='$F':text='Ступень 3 — органы и гормоны':fontcolor=white@0.92:fontsize=48:x=(w-tw)/2:y=h*0.84:enable='between(t,66,69.5)',\
drawtext=fontfile='$F':text='Ступень 4 — клетка':fontcolor=white@0.92:fontsize=52:x=(w-tw)/2:y=h*0.84:enable='between(t,75.5,78.5)',\
drawtext=fontfile='$FB':text='ВНИМАНИЕ ВНУТРЬ':fontcolor=white:fontsize=76:x=(w-tw)/2:y=h*0.46:alpha='min(1,max(0,(t-87)/1.2))':enable='between(t,87,93)'\
[v]" \
  -map "[v]" -map 1:a -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -movflags +faststart -t 93 "$OUT"

echo
echo "готово: $OUT"
