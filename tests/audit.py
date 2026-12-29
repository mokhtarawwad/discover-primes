"""Empirical audit of the four pages against the project goals (see PROJECT.md).

    pip install playwright && playwright install chromium
    python -m http.server -d docs 8000 &   python tests/audit.py http://localhost:8000
"""
import re, sys, time, os
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8000'
PAGES = ['index.html', 'kids.html', 'spiral.html', 'lesson.html']
ARABIC = re.compile(r'[\u0600-\u06FF][\u0600-\u06FF\s،]*')
FACTS = {'index.html': ['50,847,534', '8,169', '2,736', '2,734', '2,697', '999,999,937', '246'],
         'kids.html': ['41,024,320', '25']}
rows = []
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'])
    for page in PAGES:
        for lang in ('en', 'ar'):
            for w in (360, 820):
                ctx = b.new_context(viewport={'width': w, 'height': 800})
                g = ctx.new_page(); errs = []
                g.on('pageerror', lambda e: errs.append(str(e)))
                g.goto(BASE + '/' + page); g.evaluate(f"localStorage.clear();localStorage.setItem('lang','{lang}')")
                t = time.time(); g.reload(); g.wait_for_load_state('load'); load = time.time() - t; g.wait_for_timeout(700)
                over = g.evaluate('document.documentElement.scrollWidth - innerWidth')
                small = g.evaluate("[...document.querySelectorAll('button,input,select')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height&&Math.min(r.width,r.height)<32}).length")
                ctrls = g.evaluate("document.querySelectorAll('button,input,select,canvas').length")
                text = g.inner_text('body')
                left = sorted({a.strip() for a in ARABIC.findall(text) if a.strip() not in ('', 'العربية')}) if lang == 'en' else []
                facts = [f for f in FACTS.get(page, []) if f not in text] if lang == 'en' and w == 820 else []
                rows.append((page, lang, w, round(load, 2), over, small, ctrls, len(left), facts, errs[:2]))
                ctx.close()
    b.close()
out = ['| page | lang | width | load s | overflow px | controls < 32px | controls | Arabic left in EN | facts missing | JS errors |', '|---|---|---:|---:|---:|---:|---:|---:|---|---|']
for r in rows: out.append('| ' + ' | '.join(str(x) if not isinstance(x, list) else (', '.join(x) or '—') for x in r) + ' |')
os.makedirs('results', exist_ok=True); open('results/audit.md', 'w').write('# Page audit\n\n' + '\n'.join(out) + '\n'); print('\n'.join(out))
