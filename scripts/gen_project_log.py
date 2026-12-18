# -*- coding: utf-8 -*-
import io, os, subprocess, html, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # корень репозитория, в любой из копий
os.chdir(ROOT)
files = subprocess.run(["git","-c","core.quotepath=false","ls-files"], capture_output=True, text=True, encoding="utf-8").stdout.split("\n")
files = [f for f in files if f.strip()]

DESC = {
 ".gitignore": ("служебный", "Исключает медиа (1,8 ГБ), шрифты и рабочие папки сборок"),
 "CLAUDE.md": ("правила", "Правила проекта для Claude: иерархия метода, модальность достоверности, нормы файлов, грабли GPTunnel и ffmpeg"),
 "README.md": ("обзор", "Титульная страница: о проекте, структура, таблица выпусков, оговорка"),
 "PROJECT-LOG.html": ("журнал", "Этот файл: перечень всех файлов и хронология действий"),
 "docs/METHOD.md": ("метод", "Четырёхуровневый каскад, протоколы-усилители, противопоказания, граница утверждений"),
 "docs/STYLE-BIBLE.md": ("стиль", "Две линии стиля с суффиксами промптов, единство героини, титры, безопасные зоны"),
 "docs/PRODUCTION.md": ("конвейер", "Девять этапов от сценария до мастера, с командами и фактическими цифрами"),
 "docs/PUBLISHING.md": ("публикация", "Instagram: аккаунт, формат файла, обрезка плитки, метка ИИ, что Claude не может"),
 "docs/ROADMAP.md": ("план", "Три линии серии и восемь выпусков с темами"),
 "docs/LESSONS.md": ("грабли", "Накопительный файл решённых проблем: GPTunnel, ffmpeg, монтаж, Instagram"),
 "config/project.json": ("конфиг", "Паспорт проекта: принцип, таблица утверждений, пути, именование, публикация"),
 "config/episodes.json": ("конфиг", "Реестр восьми выпусков: статус, хронометраж, стоимость, документы"),
 "config/pipeline.json": ("конфиг", "Модели и цены, параметры рендера, уровни сведения, нормы мастеринга"),
 "config/style.json": ("конфиг", "Палитры, промпт-суффиксы, титры, безопасные зоны, правила обложки"),
 "scripts/README.md": ("код", "Описание трёх скриптов и точек их настройки"),
 "scripts/build_episode.py": ("код", "Полная сборка выпуска: сегменты, склейка, титры, сведение, мастер и лёгкая версия"),
 "scripts/make_bed.py": ("код", "Синтез шумового слоя по тайм-кодам сценария"),
 "scripts/make_music.py": ("код", "Синтез музыки: пады, щипки, колокол, суббас, разбивка по актам"),
 "README-ROLIK-1.md": ("выпуск 1", "Производственный журнал первого ролика «Тело как единая система»"),
 "MONTAZH-v3.md": ("выпуск 1", "Ранняя версия монтажного листа"),
 "MONTAZH-v4-MASTER.md": ("выпуск 1", "Финальный монтажный лист первого ролика"),
 "VIDEO_PROMPTS_18.md": ("выпуск 1", "Промпты восемнадцати шотов"),
 "VIDEO_PROMPTS_18 — копия.md": ("выпуск 1", "Дубликат промптов — кандидат на удаление"),
 "PROMPTY-ROLIK-4.md": ("выпуск 4", "Промпты: шесть эталонных кадров и тринадцать шотов движения, с порядком запуска"),
 "PROMPTY-ROLIK-4.html": ("выпуск 4", "Те же промпты страницей для чтения"),
 "ROLIK-4-EPITSENTR.html": ("выпуск 4", "Тот же сценарий страницей для чтения, собран конвертером"),
 "scripts/md_to_html.py": ("код", "Конвертер документов проекта из markdown в самодостаточную HTML-страницу"),
 "ROLIK-4-EPITSENTR.md": ("выпуск 4", "Сценарий «Эпицентр»: сведение фокуса в точку, протокол из шести шагов, три парадокса, смета"),
 "ROLIK-2-DAO.md": ("выпуск 2", "Сценарий «ДАО», требует пересмотра под иерархию метода"),
 "_arhiv-lotos/MONTAZH-v2-kaskad.md": ("архив", "Отменённая версия монтажа"),
 "_arhiv-lotos/MONTAZH-v3-do-ozvuchki.md": ("архив", "Монтаж до записи озвучки"),
 "build.sh": ("код", "Старый скрипт сборки первого ролика"),
 "ИТОГ/ROLIK-3-TRILLION-PROTIV-KONTSENTRATSII.md": ("выпуск 3", "Сценарий: драматургия, достоверность, стиль, семь сцен, промпты, смета"),
 "ИТОГ/MONTAZH-ROLIK-3.md": ("выпуск 3", "Монтажный лист 2:20: 39 шотов, титры, озвучка, звуковой слой, музыка"),
 "ИТОГ/README-ROLIK-3.md": ("выпуск 3", "Производственный журнал третьего ролика и итоговая смета"),
 "ИТОГ/PODPIS-INSTAGRAM.txt": ("выпуск 3", "Готовый текст подписи для публикации, 994 знака"),
 "ИТОГ/TRILLION-PROTIV-KONTSENTRATSII-light.mp4": ("материал", "Лёгкая версия 720×1280. Мастер 1080×1920 весит 126 МБ и лежит в релизе ep3"),
 "ИТОГ/MUZYKA-R3.mp3": ("материал", "Музыкальная дорожка выпуска, ля минор, 2:20"),
 "ИТОГ/OBLOZHKA-R3.jpg": ("материал", "Обложка публикации: сплит-кадр с надписью в нижней трети"),
 "ИТОГ/OBLOZHKA-R3-chistaya.jpg": ("материал", "Тот же кадр без надписей"),
 "ИТОГ/OBLOZHKA-R3-geroinya.jpg": ("материал", "Запасной вариант: героиня в криозале"),
 "ИТОГ/OBLOZHKA-R3-propisnye.jpg": ("материал", "Запасной вариант: надпись прописными"),
 "ИТОГ/OBLOZHKA-R3-proba-plitki.jpg": ("материал", "Проверка обрезки: что из обложки видно в плитке профиля"),
}
GROUPS = [
 ("Основание проекта", ["CLAUDE.md","README.md","PROJECT-LOG.html",".gitignore"]),
 ("Документация", [f for f in files if f.startswith("docs/")]),
 ("Конфигурация", [f for f in files if f.startswith("config/")]),
 ("Код", [f for f in files if f.startswith("scripts/")] + ["build.sh"]),
 ("Выпуск 3 — Триллион против концентрации", [f for f in files if f.startswith("ИТОГ/")]),
 ("Выпуски 1, 2 и 4", ["ROLIK-4-EPITSENTR.md","ROLIK-4-EPITSENTR.html","PROMPTY-ROLIK-4.md","PROMPTY-ROLIK-4.html","README-ROLIK-1.md","MONTAZH-v3.md","MONTAZH-v4-MASTER.md","VIDEO_PROMPTS_18.md","VIDEO_PROMPTS_18 — копия.md","ROLIK-2-DAO.md"]),
 ("Архив", [f for f in files if f.startswith("_arhiv")]),
]

def info(f):
    p = os.path.join(ROOT, f)
    size = os.path.getsize(p) if os.path.exists(p) else 0
    try:
        lines = sum(1 for _ in io.open(p, encoding="utf-8", errors="ignore"))
    except Exception:
        lines = 0
    return size, lines

ACTIONS = [
 ("16.12.2026", "Выпуск 1 смонтирован", "Восемь эталонных кадров, восемнадцать шотов, 1:06 хронометража. 464 ₽."),
 ("16.12.2026", "Сценарий выпуска 3", "Написан под рабочим названием «Триллион против выдоха». Автор поправил иерархию: метод — концентрация, дыхание лишь усилитель. Сценарий переписан целиком под новым названием, добавлен раздел с тремя запретами, переписаны финал, сцена практики и промпт финального сплита."),
 ("16.12.2026", "Генерация материала", "Шестнадцать эталонных кадров Seedream 5 Pro и двадцать шотов Grom H3 Ultra. Финальный сплит переснят: первая версия уравняла освещение и смысловой перепад холод-тепло пропал. 608 ₽."),
 ("16–17.12.2026", "Озвучка", "Одиннадцать блоков голосом National Geographic. На четвёртом пришёл LOW_BALANCE при ненулевом лимите ключа; после пополнения восемь оставшихся повторены с новыми request_id. 63 ₽."),
 ("17.12.2026", "Пересборка под звук", "Озвучка дала 2:12 чистой речи против 94 секунд картинки. Таймлайн пересобран с 1:34 до 2:18, добавлены шесть шотов из материала первого ролика."),
 ("17.12.2026", "Звуковой слой", "Музыкальных моделей в GPTunnel нет, генерация эффектами стоила бы 380 ₽ за склейку. Слой синтезирован: гул, счётчик, техно-пульс 110 BPM, комнатный тон, тёплый дрон, пульс сердца, дыхание, низкий удар."),
 ("17.12.2026", "Музыка", "Написана в ля миноре — под дроны шумового слоя на 55, 110 и 220 Гц. Четыре акта по драматургии, тишина на точках перелома, дыхание пада в ритме названного протокола."),
 ("17.12.2026", "Сведение и мастеринг", "Голос управляет громкостью фоновых слоёв через боковую компрессию. −15,1 LUFS, истинный пик −1,4 дБ. До пересведения пики упирались в лимитер по всему ролику."),
 ("17.12.2026", "Папка ИТОГ", "Созданная по букве просьбы папка «.ИТОГ» оказалась лишней: «ИТОГ» уже существовала с первым роликом. Всё перенесено, папка с точкой удалена."),
 ("17.12.2026", "Публикация", "Ролик ушёл на личный аккаунт автора вместо vita_levita_matere — Instagram подставил последний активный профиль. Перевыложен на правильный аккаунт."),
 ("17–18.12.2026", "Обложка", "Четыре версии. По скриншоту плитки измерено, как Instagram режет обложку: показывает около 720 px ширины и полосу от y≈1100. Итоговая — сплит-кадр с текстом в нижней трети."),
 ("18.12.2026", "Финал удлинён", "Последнее слово договаривалось за 0,14 секунды до конца файла. Хвост продлён до 2:20: шот держится дольше, затемнение, аккорд досказывается. После фразы 2,6 секунды воздуха."),
 ("18.12.2026", "Сценарий четвёртого выпуска", "«Эпицентр»: концентрация сводится в точку, метод применяется к поиску эпицентра боли. Протокол из шести шагов в двух тактах — сжатие и отпускание — записан в метод проекта. Впервые в практике появляется задержка дыхания, поэтому сцена с противопоказаниями обязательна."),
 ("18.12.2026", "Перенос на диск D", "На системном диске оставалось 12 ГБ из 223. Создан клон репозитория в D:\\concentration_control, туда перенесены 224 тяжёлых файла — 1,69 ГБ исходников и мастеров. На C осталась лёгкая копия на 62 МБ. Сборка выпусков делается на D."),
 ("18.12.2026", "Репозиторий проекта", "Заложена структура: правила, документация, конфигурация, код, журнал. Git инициализирован в рабочей папке, медиа исключено. Репозиторий kuzin4u/concentration_control."),
]

css = """
:root{--cold:#7FB4CC;--warm:#F2C879;--bg:#0E1419;--panel:#151D24;--line:#223039;--text:#D7E1E8;--dim:#8A9BA8}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.65 "Segoe UI",system-ui,sans-serif;padding:48px 24px}
.wrap{max-width:1000px;margin:0 auto}
h1{font-size:34px;line-height:1.2;margin:0 0 6px;color:#fff}
h1 span{color:var(--warm)}
.sub{color:var(--dim);margin:0 0 40px}
h2{font-size:22px;margin:48px 0 14px;color:#fff;border-bottom:1px solid var(--line);padding-bottom:8px}
h3{font-size:16px;margin:28px 0 10px;color:var(--cold);font-weight:600;letter-spacing:.3px}
table{width:100%;border-collapse:collapse;margin:0 0 8px;font-size:14.5px}
th{text-align:left;color:var(--dim);font-weight:500;padding:8px 10px;border-bottom:1px solid var(--line);font-size:13px}
td{padding:9px 10px;border-bottom:1px solid #1B252C;vertical-align:top}
tr:last-child td{border-bottom:none}
code{font:13.5px "Cascadia Mono",Consolas,monospace;color:var(--warm);background:#1A232A;padding:1px 6px;border-radius:4px}
.num{color:var(--dim);white-space:nowrap;text-align:right;font-variant-numeric:tabular-nums}
.tag{display:inline-block;font-size:11.5px;padding:2px 8px;border-radius:10px;background:#1C2A33;color:var(--cold);white-space:nowrap}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin:22px 0 8px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:16px}
.card b{display:block;font-size:26px;color:var(--warm);font-weight:600;line-height:1.1}
.card span{color:var(--dim);font-size:13px}
.ev{display:grid;grid-template-columns:120px 1fr;gap:16px;padding:14px 0;border-bottom:1px solid #1B252C}
.ev:last-child{border-bottom:none}
.ev .d{color:var(--cold);font-size:13.5px;padding-top:2px}
.ev .t{font-weight:600;color:#fff;margin-bottom:3px}
.ev .x{color:var(--dim);font-size:14.5px}
.note{background:var(--panel);border-left:3px solid var(--warm);border-radius:0 8px 8px 0;padding:14px 18px;margin:20px 0;color:var(--dim);font-size:14.5px}
footer{margin-top:56px;padding-top:18px;border-top:1px solid var(--line);color:var(--dim);font-size:13px}
"""

rows_total = 0
body = []
seen = set()
for gname, gfiles in GROUPS:
    gf = [f for f in gfiles if f in files or f == "PROJECT-LOG.html"]
    gf = [f for f in gf if f not in seen]
    if not gf: continue
    for f in gf: seen.add(f)
    body.append('<h3>%s</h3><table><tr><th>Файл</th><th>Тип</th><th>Что внутри</th><th class="num">Строк</th><th class="num">Размер</th></tr>' % html.escape(gname))
    for f in gf:
        size, lines = info(f)
        tag, d = DESC.get(f, ("—", ""))
        rows_total += 1
        body.append('<tr><td><code>%s</code></td><td><span class="tag">%s</span></td><td>%s</td><td class="num">%s</td><td class="num">%.1f КБ</td></tr>'
                    % (html.escape(f), html.escape(tag), html.escape(d), lines or "—", size/1024))
    body.append("</table>")

ev = "".join('<div class="ev"><div class="d">%s</div><div><div class="t">%s</div><div class="x">%s</div></div></div>'
             % (html.escape(d), html.escape(t), html.escape(x)) for d,t,x in ACTIONS)

doc = """<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Журнал проекта — Управление организмом посредством концентрации</title>
<style>%s</style></head><body><div class="wrap">
<h1>Управление организмом<br><span>посредством концентрации</span></h1>
<p class="sub">Журнал проекта · собран %s · репозиторий <code>kuzin4u/concentration_control</code></p>

<div class="cards">
<div class="card"><b>%d</b><span>файлов в репозитории</span></div>
<div class="card"><b>2</b><span>площадки: D рабочая, C лёгкая</span></div>
<div class="card"><b>1135 ₽</b><span>потрачено на генерацию</span></div>
<div class="card"><b>ep3</b><span>мастер в релизе GitHub</span></div>
</div>

<div class="note">Исходники — эталонные кадры, шоты, блоки озвучки — в репозиторий не попадают: 1,8 ГБ исключены в <code>.gitignore</code>. Готовые материалы опубликованного выпуска лежат в git, мастер 1080×1920 весит 126 МБ и не помещается в лимит GitHub, поэтому публикуется релизом <code>ep3</code>. Первый выпуск нигде не издан и в публичный репозиторий не выкладывается.</div>

<h2>Файлы</h2>
%s

<h2>Хронология</h2>
%s

<h2>Открытые вопросы</h2>
<table><tr><th>Что</th><th>Состояние</th></tr>
<tr><td>Обложка опубликованного рилса</td><td>Веб-версия Instagram менять её не даёт. Либо смена с телефона, либо перевыкладывание.</td></tr>
<tr><td>Ошибочная публикация</td><td>Первый, ошибочный выпуск ролика. Решение об удалении за автором.</td></tr>
<tr><td>Сценарий выпуска 2 «ДАО»</td><td>Писался до фиксации иерархии метода, требует пересмотра.</td></tr>
<tr><td>Дубликат промптов</td><td><code>VIDEO_PROMPTS_18 — копия.md</code> — кандидат на удаление.</td></tr>
<tr><td>Хронометраж</td><td>2:20 против расчётных 1:32. Для полуторминутной версии резать речь, а не картинку.</td></tr>
</table>

<footer>Сгенерировано автоматически из состояния репозитория. Правки вносятся пересборкой, а не руками.</footer>
</div></body></html>""" % (css, datetime.date.today().strftime("%d.%m.%Y"), rows_total, "".join(body), ev)

io.open(os.path.join(ROOT,"PROJECT-LOG.html"), "w", encoding="utf-8", newline="\n").write(doc)
print("PROJECT-LOG.html:", rows_total, "файлов в таблице")
