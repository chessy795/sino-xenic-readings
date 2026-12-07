"""Build paper/Pang_sino_xenic_preprint_v1.0.pdf from paper/draft.md (small Markdown subset -> HTML -> headless Edge).
Run: python -I -X utf8 code/build_pdf.py"""
import os, re, html, subprocess, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / 'paper'
SRC, OUT_HTML, OUT_PDF = P / 'draft.md', P / 'Pang_sino_xenic_preprint_v1.0.html', P / 'Pang_sino_xenic_preprint_v1.0.pdf'
EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
CSS = """@page{size:A4;margin:20mm 19mm 20mm 19mm}
body{font-family:"Times New Roman",Cambria,"Noto Serif CJK TC","Microsoft JhengHei",serif;font-size:10.6pt;line-height:1.42;color:#111}
.top{font:8.5pt Arial,sans-serif;color:#666;border-bottom:.5pt solid #999;padding-bottom:4pt;margin-bottom:16pt;display:flex;justify-content:space-between}
h1{font-size:17pt;text-align:center;line-height:1.25;margin:0 24pt 10pt}
.auth{text-align:center;font-size:10.5pt;margin:0 0 3pt}
h2{font-size:12pt;margin:16pt 0 6pt;break-after:avoid}h3{font-size:11pt;font-style:italic;font-weight:normal;margin:10pt 0 4pt;break-after:avoid}
p{text-align:justify;margin:0 0 7pt;hyphens:auto}
.abstract{margin:8pt 24pt 14pt;font-size:10pt}
table{border-collapse:collapse;width:100%;font-size:8.6pt;margin:3pt 0 11pt;border-top:1pt solid #000;border-bottom:1pt solid #000;break-inside:avoid}
th{border-bottom:.6pt solid #000;text-align:left;padding:3pt 4pt;vertical-align:bottom}td{padding:2pt 4pt;vertical-align:top}
ul,ol{margin:0 0 8pt 16pt;padding:0}li{margin-bottom:3pt}
figure{margin:8pt 0 12pt;break-inside:avoid;text-align:center}figure img{max-width:100%;max-height:205mm}
figcaption{font-size:9pt;text-align:left;margin-top:4pt}
.ref{padding-left:18pt;text-indent:-18pt;font-size:9.4pt;margin-bottom:3pt;text-align:left}
a{color:#114;text-decoration:none}code{font-size:9pt}"""


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', t)
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2">\1</a>', t)
    t = re.sub(r'(?<!href=")(https?://[^\s<)]+)', r'<a href="\1">\1</a>', t)
    return t


def convert(md):
    lines = md.split('\n'); out = []; i = 0; in_refs = False; in_abs = False
    while i < len(lines):
        ln = lines[i]
        if not ln.strip(): i += 1; continue
        m = re.match(r'^(#{1,3}) (.*)', ln)
        if m:
            lvl, txt = len(m.group(1)), m.group(2)
            if in_abs: out.append('</div>'); in_abs = False
            if lvl == 1 and not out: out.append(f'<h1>{inline(txt)}</h1>')
            else:
                lvl = max(lvl, 2)
                out.append(f'<h{lvl}>{inline(txt)}</h{lvl}>')
            in_refs = txt.strip().lower() == 'references'
            if txt.strip().lower() == 'abstract': out.append('<div class="abstract">'); in_abs = True
            i += 1; continue
        m = re.match(r'^!\[(.*)\]\((.*)\)\s*$', ln)
        if m:
            out.append(f'<figure><img src="{m.group(2)}"><figcaption>{inline(m.group(1))}</figcaption></figure>'); i += 1; continue
        if ln.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'): rows.append(lines[i]); i += 1
            cells = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows]
            body = [r for k, r in enumerate(cells) if k != 1 or not all(re.fullmatch(r':?-+:?', c) for c in r)]
            h = '<tr>' + ''.join(f'<th>{inline(c)}</th>' for c in body[0]) + '</tr>'
            b = ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in body[1:])
            out.append(f'<table>{h}{b}</table>'); continue
        if re.match(r'^\s*([-*]|\d+\.) ', ln):
            ordered = bool(re.match(r'^\s*\d+\.', ln)); tag = 'ol' if ordered else 'ul'; items = []
            while i < len(lines) and (re.match(r'^\s*([-*]|\d+\.) ', lines[i]) or (lines[i].startswith('   ') and lines[i].strip())):
                if re.match(r'^\s*([-*]|\d+\.) ', lines[i]): items.append(re.sub(r'^\s*([-*]|\d+\.) ', '', lines[i]))
                else: items[-1] += '<br><br>' + lines[i].strip()
                i += 1
            out.append(f'<{tag}>' + ''.join(f'<li>{inline(x) if "<br>" not in x else "<br><br>".join(inline(y) for y in x.split("<br><br>"))}</li>' for x in items) + f'</{tag}>'); continue
        para = [ln]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r'^(#|\||!\[|\s*([-*]|\d+\.) )', lines[i]): para.append(lines[i]); i += 1
        txt = ' '.join(p.strip() for p in para)
        if len(out) <= 2 and ('ORCID' in txt or 'Correspondence' in txt): out.append(f'<p class="auth">{inline(txt)}</p>')
        else: out.append(f'<p class="ref">{inline(txt)}</p>' if in_refs else f'<p>{inline(txt)}</p>')
    if in_abs: out.append('</div>')
    return '\n'.join(out)


MD = SRC.read_text(encoding='utf8')
TITLE = html.escape(re.search(r'^# (.+)$', MD, re.M).group(1))
body = convert(MD)
doc = f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{TITLE}</title><meta name="author" content="Peter Pang"><style>{CSS}</style></head><body><div class="top"><span>Preprint v1.0 · not peer reviewed</span><span>December 2026</span></div>{body}</body></html>'
OUT_HTML.write_text(doc, encoding='utf8')
subprocess.run([EDGE, '--headless', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={OUT_PDF}', OUT_HTML.as_uri()], check=True, timeout=180,
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print('PDF:', OUT_PDF, OUT_PDF.stat().st_size // 1024, 'KB')
