#!/usr/bin/env python3
"""Genera las páginas HTML que acompañan a la encuesta: en español (raíz) a partir de docs/paginas_v6.md
y en inglés (en/) a partir de docs/paginas_v6.en.md.
Uso: python3 tools/paginas.py   (desde la raíz del repositorio)"""
import re, html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SLUGS = ['para-que', 'privacidad', 'datos', 'metodologia', 'preguntas', 'difundir', 'aviso-legal', 'resultados']
# Un bloque por idioma. Las páginas inglesas usan los mismos nombres de archivo, dentro de en/.
L = {
 'es': dict(src='paginas_v6.md', out='', base='', home='./', other=('en', 'English'),
    site='El estado de la ciencia ciudadana en el mundo', go='Responder la encuesta', more='Más información', todo='PENDIENTE', todo_out='Pendiente',
    short=['Para qué', 'Privacidad', 'Datos abiertos', 'Metodología', 'Preguntas frecuentes', 'Difundir', 'Aviso legal', 'Resultados'],
    links={'Metodología y bibliografía': 'metodologia.html', 'Privacidad': 'privacidad.html', 'Ayúdanos a difundirla': 'difundir.html',
           'Responder la encuesta': './', 'Datos abiertos': 'datos.html'},
    desc=['Qué quiere saber la encuesta, para quién es, qué puede decir y qué no.', 'Qué datos se recogen, para qué, cuánto tiempo y cuáles son tus derechos.',
          'Qué se publicará en abierto, con qué licencia y cómo se anonimiza.', 'Diseño de la encuesta, limitaciones y bibliografía.',
          'Respuestas rápidas sobre la encuesta.', 'Textos y consejos para difundir la encuesta.', 'Titular del sitio y condiciones.',
          'Dónde y cuándo se publicarán los resultados.']),
 'en': dict(src='paginas_v6.en.md', out='en', base='../', home='../?lang=en', other=('es', 'Español'),
    site='The State of Citizen Science Worldwide', go='Take the survey', more='More information', todo='PENDING', todo_out='Pending',
    short=['Why', 'Privacy', 'Open data', 'Methodology', 'FAQ', 'Spread the word', 'Legal notice', 'Results'],
    links={'Methodology and references': 'metodologia.html', 'Privacy': 'privacidad.html', 'Help us spread the word': 'difundir.html',
           'Take the survey': '../?lang=en', 'Open data': 'datos.html'},
    desc=['What the survey wants to find out, who it is for, what it can say and what it cannot.', 'What data are collected, what for, for how long, and what your rights are.',
          'What will be published openly, under which licence and how it is anonymised.', 'Survey design, limitations and references.',
          'Quick answers about the survey.', 'Texts and tips for spreading the word about the survey.', 'Site owner and terms.',
          'Where and when the results will be published.']),
}
C = L['es']; LINKS = C['links']

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*\[' + C['todo'] + r': ?(.+?)\]\*\*', r'<span class="todo">' + C['todo_out'] + r': \1</span>', t)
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
        cls = ' class="qa"' if para[0].startswith('**') and para[0].endswith('**') and len(para) > 1 else ''
        out.append(f"<p{cls}>{'<br>'.join(inline(x) for x in para)}</p>")
    return '\n'.join(out)

def nav(cur):
    """Pie común: el mismo que el de la encuesta (index.html)."""
    cur_attr = ' aria-current="page"'
    return f'<nav class="sf" aria-label="{C["more"]}">' + ''.join(f'<a href="{f}.html"{cur_attr if f == cur else ""}>{t}</a>' for f, t in zip(SLUGS, C['short'])) + '</nav>'

def build(lang):
    global C, LINKS
    C = L[lang]; LINKS = C['links']
    src = (ROOT / 'docs' / C['src']).read_text()
    parts = re.split(r'\n---\n', src)
    secs = [p.strip() for p in parts if re.match(r'^## \d+\. ', p.strip())]
    assert len(secs) == len(SLUGS), len(secs)
    out = ROOT / C['out']; out.mkdir(exist_ok=True)
    ol, on = C['other']
    for f, short, desc, sec in zip(SLUGS, C['short'], C['desc'], secs):
        lines = sec.split('\n'); title = re.sub(r'^## \d+\. ', '', lines[0])
        alt = f'{L[ol]["out"]}/{f}.html' if lang == 'es' else f'../{f}.html'
        page = f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{desc}">
<title>{title} · {C['site']}</title>
<link rel="alternate" hreflang="{ol}" href="{alt}">
<link rel="stylesheet" href="{C['base']}vendor/figtree.css">
<link rel="stylesheet" href="{C['base']}paginas.css">
</head>
<body>
<!-- Generado con tools/paginas.py a partir de docs/{C['src']}: no editar a mano -->
<header class="top"><a class="home" href="{C['home']}">{C['site']}</a><span class="tr"><a class="lang" href="{alt}" lang="{ol}" hreflang="{ol}">{on}</a><a class="go" href="{C['home']}">{C['go']}</a></span></header>
<main>
<p class="kick">{short}</p>
<h1>{title}</h1>
{body(lines[1:])}
</main>
{nav(f)}
</body>
</html>
'''
        (out / f'{f}.html').write_text(page); print(f'{C["out"] + "/" if C["out"] else ""}{f}.html', len(page))

for lang in L: build(lang)
