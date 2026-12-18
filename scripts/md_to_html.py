# -*- coding: utf-8 -*-
"""Превращает документ проекта из markdown в самодостаточную HTML-страницу.

    python scripts/md_to_html.py ROLIK-4-EPITSENTR.md

Поддерживает подмножество, которым написаны документы проекта: заголовки,
абзацы, списки, таблицы, цитаты, горизонтальные линии, жирный шрифт, код
и ссылки. Ничего внешнего не грузит — страницу можно открыть офлайн.
"""
import io, os, re, sys, html, datetime

CSS = """
:root{--cold:#7FB4CC;--warm:#F2C879;--bg:#0E1419;--panel:#151D24;--line:#223039;--text:#D7E1E8;--dim:#8A9BA8}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font:16.5px/1.7 "Segoe UI",system-ui,sans-serif;padding:48px 24px}
.wrap{max-width:860px;margin:0 auto}
h1{font-size:34px;line-height:1.2;margin:0 0 28px;color:#fff}
h2{font-size:23px;margin:52px 0 14px;color:#fff;border-bottom:1px solid var(--line);padding-bottom:9px}
h3{font-size:18px;margin:34px 0 10px;color:var(--cold)}
p{margin:0 0 14px}
ul,ol{margin:0 0 16px;padding-left:24px}
li{margin:0 0 6px}
strong{color:#fff;font-weight:600}
code{font:14px "Cascadia Mono",Consolas,monospace;color:var(--warm);background:#1A232A;padding:1.5px 6px;border-radius:4px}
a{color:var(--cold)}
hr{border:none;border-top:1px solid var(--line);margin:40px 0}
table{width:100%;border-collapse:collapse;margin:0 0 20px;font-size:15px}
th{text-align:left;color:var(--dim);font-weight:500;padding:9px 11px;border-bottom:1px solid var(--line);font-size:13.5px}
td{padding:10px 11px;border-bottom:1px solid #1B252C;vertical-align:top}
tr:last-child td{border-bottom:none}
blockquote{margin:20px 0;padding:14px 18px;background:var(--panel);border-left:3px solid var(--warm);border-radius:0 8px 8px 0;color:var(--dim)}
blockquote p:last-child{margin:0}
footer{margin-top:56px;padding-top:18px;border-top:1px solid var(--line);color:var(--dim);font-size:13px}
"""

def inline(t):
    t = html.escape(t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    return t

def convert(md):
    out, i, lines = [], 0, md.split("\n")
    while i < len(lines):
        ln = lines[i].rstrip()
        s = ln.strip()
        if not s:
            i += 1; continue
        if re.match(r"^---+$", s):
            out.append("<hr>"); i += 1; continue
        m = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m:
            lvl = len(m.group(1))
            out.append("<h%d>%s</h%d>" % (lvl, inline(m.group(2)), lvl)); i += 1; continue
        # таблица: строка с | и следующая из дефисов
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s\-:|]+\|$", lines[i+1].strip()):
            cells = lambda r: [c.strip() for c in r.strip().strip("|").split("|")]
            out.append("<table><tr>" + "".join("<th>%s</th>" % inline(c) for c in cells(s)) + "</tr>")
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                out.append("<tr>" + "".join("<td>%s</td>" % inline(c) for c in cells(lines[i])) + "</tr>")
                i += 1
            out.append("</table>"); continue
        if s.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip()); i += 1
            out.append("<blockquote><p>%s</p></blockquote>" % inline(" ".join(buf))); continue
        m = re.match(r"^(\d+)\.\s+(.*)$", s)
        if m:
            start, buf = m.group(1), []
            while i < len(lines) and re.match(r"^\s*\d+\.\s+", lines[i]):
                buf.append(re.sub(r"^\s*\d+\.\s+", "", lines[i].strip())); i += 1
            out.append('<ol start="%s">%s</ol>' % (start, "".join("<li>%s</li>" % inline(x) for x in buf)))
            continue
        if re.match(r"^[-*]\s+", s):
            buf = []
            while i < len(lines) and re.match(r"^\s*[-*]\s+", lines[i]) and not re.match(r"^---+$", lines[i].strip()):
                buf.append(re.sub(r"^\s*[-*]\s+", "", lines[i].strip())); i += 1
            out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % inline(x) for x in buf))
            continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,4}\s|[-*]\s|\d+\.\s|>|\||---+$)", lines[i].strip()):
            buf.append(lines[i].strip()); i += 1
        if buf:
            # в документах проекта абзац — одна длинная строка,
            # поэтому перенос строки значимый и сохраняется
            out.append("<p>%s</p>" % "<br>".join(inline(x) for x in buf))
    return "\n".join(out)

def main():
    if len(sys.argv) < 2:
        print("укажите файл: python scripts/md_to_html.py <файл.md>"); return 1
    src = sys.argv[1]
    md = io.open(src, encoding="utf-8").read()
    m = re.search(r"^#\s+(.*)$", md, re.M)
    title = m.group(1).strip() if m else os.path.splitext(os.path.basename(src))[0]
    body = convert(md)
    doc = """<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title><style>%s</style></head><body><div class="wrap">
%s
<footer>Собрано из <code>%s</code> · %s · проект «Управление организмом посредством концентрации»</footer>
</div></body></html>""" % (html.escape(title), CSS, body,
                           html.escape(os.path.basename(src)),
                           datetime.date.today().strftime("%d.%m.%Y"))
    dst = os.path.splitext(src)[0] + ".html"
    io.open(dst, "w", encoding="utf-8", newline="\n").write(doc)
    print("%s → %s (%.1f КБ)" % (src, dst, len(doc.encode("utf-8")) / 1024))
    return 0

sys.exit(main())
