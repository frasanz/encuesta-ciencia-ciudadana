#!/usr/bin/env python3
"""Genera las páginas HTML que acompañan a la encuesta a partir de docs/paginas_v6.md.
Uso: python3 tools/paginas.py   (desde la raíz del repositorio)"""
import re, html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = [('para-que', 'Para qué'), ('privacidad', 'Privacidad'), ('datos', 'Datos abiertos'), ('metodologia', 'Metodología'),
         ('preguntas', 'Preguntas frecuentes'), ('difundir', 'Difundir'), ('aviso-legal', 'Aviso legal'), ('resultados', 'Resultados')]
LINKS = {'Metodología y bibliografía': 'metodologia.html', 'Privacidad': 'privacidad.html', 'Ayúdanos a difundirla': 'difundir.html',
         'Responder la encuesta': './', 'Datos abiertos': 'datos.html'}
DESC = {'para-que': 'Qué quiere saber la encuesta, para quién es, qué puede decir y qué no.', 'privacidad': 'Qué datos se recogen, para qué, cuánto tiempo y cuáles son tus derechos.',
        'datos': 'Qué se publicará en abierto, con qué licencia y cómo se anonimiza.', 'metodologia': 'Diseño de la encuesta, limitaciones y bibliografía.',
        'preguntas': 'Respuestas rápidas sobre la encuesta.', 'difundir': 'Textos y consejos para difundir la encuesta.', 'aviso-legal': 'Titular del sitio y condiciones.',
        'resultados': 'Dónde y cuándo se publicarán los resultados.'}

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*\[PENDIENTE: ?(.+?)\]\*\*', r'<span class="todo">Pendiente: \1</span>', t)
    t = re.sub(r'\*\*\[(.+?)\]\*\*', lambda m: f'<a class="cta" href="{LINKS[m.group(1)]}">{m.group(1)}</a>' if m.group(1) in LINKS else f'<span class="todo">{m.group(1)}</span>', t)
    t = re.sub(r'`(.+?)`', r'<code>\1</code>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', t)
    t = re.sub(r'\[(.+?)\]', lambda m: f'<a href="{LINKS[m.group(1)]}">{m.group(1)}</a>' if m.group(1) in LINKS else m.group(0), t)
    t = re.sub(r'(?<!["=>])(https?://[^\s<]+?)(?=[.,;)]?(\s|$|<))', r'<a href="\1" rel="noopener">\1</a>', t)
    t = re.sub(r'(?<![\w.@/:])([\w.+-]+@[\w-]+(?:\.[\w-]+)+)', r'<a href="mailto:\1">\1</a>', t)
    t = re.sub(r'\(www\.aepd\.es\)', '(<a href="https://www.aepd.es" rel="noopener">www.aepd.es</a>)', t)
    return t

def body(lines):
    out, i, n = [], 0, len(lines)
    while i < n:
        l = lines[i]
        if not l.strip(): i += 1; continue
        if l.startswith('### '): out.append(f'<h2>{inline(l[4:])}</h2>'); i += 1; continue
        if l.startswith('|'):
            rows = []
            while i < n and lines[i].startswith('|'):
                if not re.match(r'^\|[-| ]+\|$', lines[i]): rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')])
                i += 1
            head = rows[0] if any(rows[0]) else None
            t = '<div class="tw"><table>' + (f"<thead><tr>{''.join(f'<th>{inline(c)}</th>' for c in head)}</tr></thead>" if head else '')
            t += '<tbody>' + ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows[1:]) + '</tbody></table></div>'
            out.append(t); continue
        if l.startswith('>'):
            paras, cur = [], []
            while i < n and lines[i].startswith('>'):
                x = lines[i][1:].strip()
                if x: cur.append(x)
                elif cur: paras.append(cur); cur = []
                i += 1
            if cur: paras.append(cur)
            out.append('<blockquote>' + ''.join(f"<p>{'<br>'.join(inline(x) for x in p)}</p>" for p in paras) + '</blockquote>'); continue
        m = re.match(r'^(- |\d+\. )', l)
        if m:
            tag = 'ul' if l.startswith('- ') else 'ol'; items = []
            while i < n and re.match(r'^(- |\d+\. )', lines[i]): items.append(re.sub(r'^(- |\d+\. )', '', lines[i])); i += 1
            out.append(f'<{tag}>' + ''.join(f'<li>{inline(x)}</li>' for x in items) + f'</{tag}>'); continue
        para = []
        while i < n and lines[i].strip() and not re.match(r'^(### |\||>|- |\d+\. )', lines[i]): para.append(lines[i]); i += 1
        cls = ' class="qa"' if para[0].startswith('**¿') or (para[0].startswith('**') and para[0].endswith('**') and len(para) > 1) else ''
        out.append(f"<p{cls}>{'<br>'.join(inline(x) for x in para)}</p>")
    return '\n'.join(out)

def nav(cur):
    """Pie común: el mismo que el de la encuesta (index.html)."""
    cur_attr = ' aria-current="page"'
    return '<nav class="sf" aria-label="Más información">' + ''.join(f'<a href="{f}.html"{cur_attr if f == cur else ""}>{t}</a>' for f, t in PAGES) + '</nav>'

def main():
    src = (ROOT / 'docs' / 'paginas_v6.md').read_text()
    parts = re.split(r'\n---\n', src)
    secs = [p.strip() for p in parts if re.match(r'^## \d+\. ', p.strip())]
    assert len(secs) == len(PAGES), len(secs)
    for (f, short), sec in zip(PAGES, secs):
        lines = sec.split('\n'); title = re.sub(r'^## \d+\. ', '', lines[0])
        page = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{DESC[f]}">
<title>{title} · El estado de la ciencia ciudadana en el mundo</title>
<link rel="stylesheet" href="vendor/figtree.css">
<link rel="stylesheet" href="paginas.css">
</head>
<body>
<!-- Generado con tools/paginas.py a partir de docs/paginas_v6.md: no editar a mano -->
<header class="top"><a class="home" href="./">El estado de la ciencia ciudadana en el mundo</a><a class="go" href="./">Responder la encuesta</a></header>
<main>
<p class="kick">{short}</p>
<h1>{title}</h1>
{body(lines[1:])}
</main>
{nav(f)}
</body>
</html>
'''
        (ROOT / f'{f}.html').write_text(page); print(f'{f}.html', len(page))

main()
