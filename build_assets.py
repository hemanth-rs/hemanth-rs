#!/usr/bin/env python3
"""Regenerates every animated asset in ./assets and README.md. Usage: python3 build.py [output_dir]"""
import os, sys
from xml.sax.saxutils import escape as E

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
A = os.path.join(ROOT, 'assets')
os.makedirs(A, exist_ok=True)
G, C, B, T, M, BG, PN = '#00ff9c', '#22d3ee', '#3b82f6', '#e6edf3', '#7d8b99', '#05080a', '#0b1215'
FONT = 'ui-monospace,SFMono-Regular,Menlo,Consolas,monospace'
GRAD = (f'<linearGradient id="rg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{G}"/>'
        f'<stop offset="1" stop-color="{C}"/></linearGradient>')
GLOW = ('<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')


def save(name, w, h, label, body, css='', defs=''):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
         f'aria-label="{E(label)}"><title>{E(label)}</title><defs>{GRAD}{GLOW}{defs}</defs>'
         f'<style>text{{font-family:{FONT}}}{css}</style>{body}</svg>')
    open(os.path.join(A, name), 'w', encoding='utf-8').write(s)


def typed(lines, Tt, x0, y0, uid):
    """Per-character typing (SMIL, discrete steps) with a moving cursor. Returns defs, body, final y."""
    defs, body, y = '', '', y0
    for i, (segs, fs, st, du, wt, fin, glow) in enumerate(lines):
        nxt = lines[i + 1][1] if i + 1 < len(lines) else fs
        n = sum(len(t) for t, _ in segs)
        cw = fs * 0.61
        W = n * cw
        kts = ['0'] + ['%.5f' % ((st + du * k / n) / Tt) for k in range(1, n + 1)] + ['1']
        ws = ['0'] + ['%.1f' % (cw * k) for k in range(1, n + 1)] + ['%.1f' % W]
        KT, wv = ';'.join(kts), ';'.join(ws)
        xv = ';'.join('%.1f' % (x0 + float(w)) for w in ws)
        k = f'{uid}{i}'
        defs += (f'<clipPath id="c{k}"><rect x="{x0}" y="{y - fs}" width="0" height="{int(fs * 1.5)}">'
                 f'<animate attributeName="width" dur="{Tt}s" repeatCount="indefinite" calcMode="discrete" '
                 f'keyTimes="{KT}" values="{wv}"/></rect></clipPath>')
        tsp = ''.join(f'<tspan fill="{c}">{E(t)}</tspan>' for t, c in segs)
        gl = ' filter="url(#glow)"' if glow else ''
        body += (f'<g clip-path="url(#c{k})"><text x="{x0}" y="{y}" font-size="{fs}" font-weight="{wt}" '
                 f'textLength="{W:.1f}" lengthAdjust="spacing" style="white-space:pre"{gl}>{tsp}</text></g>')
        s, e = st / Tt, (st + du) / Tt
        blink = ('<animate attributeName="opacity" values="1;0" dur="1.06s" calcMode="discrete" '
                 'repeatCount="indefinite"/>') if fin else ''
        body += (f'<g opacity="0"><animate attributeName="opacity" dur="{Tt}s" repeatCount="indefinite" '
                 f'calcMode="discrete" keyTimes="0;{s:.5f};{e:.5f};1" values="0;1;{1 if fin else 0};{1 if fin else 0}"/>'
                 f'<rect x="{x0}" y="{y - fs * 0.82:.1f}" width="{fs * 0.5:.1f}" height="{fs:.1f}" fill="{G}">'
                 f'<animate attributeName="x" dur="{Tt}s" repeatCount="indefinite" calcMode="discrete" '
                 f'keyTimes="{KT}" values="{xv}"/>{blink}</rect></g>')
        y += int(fs * 1.6 + max(0, nxt - fs))
    fade = (f'<animate attributeName="opacity" dur="{Tt}s" repeatCount="indefinite" '
            f'keyTimes="0;.015;.94;.97;1" values="0;1;1;0;0"/>')
    return defs, f'<g opacity="0">{fade}{body}</g>', y


# ---------------------------------------------------------------- hero
def hero():
    W, H = 1000, 470
    P = lambda t: [('$ ', G), (t, T)]
    lines = [
        (P('whoami'), 20, 0.6, 0.9, '400', False, False),
        ([('Hemanth R.S.', T)], 36, 1.7, 1.0, '700', False, True),
        (P('role'), 20, 3.0, 0.7, '400', False, False),
        ([('Computer Science Engineering Student', C)], 22, 3.8, 2.0, '400', False, False),
        (P('focus'), 20, 6.2, 0.7, '400', False, False),
        ([('AI/ML | Data Science | Software Engineering | Open Source', C)], 20, 7.0, 2.6, '400', False, False),
        (P('mission'), 20, 10.0, 0.8, '400', False, False),
        ([('Build -> Learn -> Ship -> Improve', G)], 22, 10.9, 2.2, '700', False, False),
        ([('$ ', G)], 20, 13.6, 0.3, '400', True, False),
    ]
    d, b, _ = typed(lines, 18, 44, 98, 'h')
    defs = (d + '<clipPath id="win"><rect width="1000" height="470" rx="16"/></clipPath>'
            '<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" '
            'stroke="#fff" stroke-opacity=".035"/></pattern>'
            f'<radialGradient id="gl"><stop offset="0" stop-color="{G}" stop-opacity=".16"/><stop offset="1" stop-color="{G}" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="gl2"><stop offset="0" stop-color="{C}" stop-opacity=".14"/><stop offset="1" stop-color="{C}" stop-opacity="0"/></radialGradient>')
    body = (f'<g clip-path="url(#win)"><rect width="1000" height="470" fill="{BG}"/><rect width="1000" height="470" fill="url(#grid)"/>'
            f'<ellipse cx="200" cy="120" rx="320" ry="170" fill="url(#gl)"><animate attributeName="cx" values="200;700;200" dur="20s" repeatCount="indefinite"/></ellipse>'
            f'<ellipse cx="820" cy="360" rx="300" ry="150" fill="url(#gl2)"><animate attributeName="cx" values="820;320;820" dur="24s" repeatCount="indefinite"/></ellipse>'
            f'<rect width="1000" height="40" fill="#0a1114"/><line x1="0" y1="40" x2="1000" y2="40" stroke="{G}" stroke-opacity=".2"/>'
            '<circle cx="24" cy="20" r="6" fill="#2b3a40"/><circle cx="44" cy="20" r="6" fill="#2b3a40"/><circle cx="64" cy="20" r="6" fill="#2b3a40"/>'
            f'<text x="92" y="25" font-size="13" fill="{M}">hemanth-rs - zsh</text>'
            f'<text x="976" y="25" font-size="13" fill="{M}" text-anchor="end">Bengaluru, India</text>'
            f'{b}<rect y="442" width="1000" height="28" fill="#04140d"/><line x1="0" y1="442" x2="1000" y2="442" stroke="{G}" stroke-opacity=".25"/>'
            f'<text x="20" y="461" font-size="12" fill="{G}">hemanth-rs</text>'
            f'<text x="980" y="461" font-size="12" fill="{M}" text-anchor="end">github.com/hemanth-rs</text></g>'
            f'<rect x=".5" y=".5" width="999" height="469" rx="16" fill="none" stroke="{G}" stroke-opacity=".35"/>')
    save('hero.svg', W, H, 'Hemanth R.S. terminal introduction', body, '', defs)


# ---------------------------------------------------------------- marquee
def pill(x, name, mono, col):
    w = 14 + 24 + 10 + len(name) * 8.8 + 18
    return w, (f'<g transform="translate({x:.1f},0)"><rect width="{w:.1f}" height="46" rx="12" fill="#0d171b" stroke="{col}" stroke-opacity=".4"/>'
               f'<rect x="11" y="11" width="24" height="24" rx="7" fill="{col}"/>'
               f'<text x="23" y="27.5" font-size="11" font-weight="700" text-anchor="middle" fill="#04110c">{E(mono)}</text>'
               f'<text x="45" y="28.5" font-size="15" fill="{T}">{E(name)}</text></g>')


def row(items, y, dur, rev):
    def build(off):
        x, out = off, ''
        for j, (n, m) in enumerate(items):
            w, s = pill(x, n, m, [G, C, B][j % 3])
            out += s
            x += w + 16
        return out, x - off
    s1, L = build(0)
    s2, _ = build(L)
    fr, to = ('-%.1f 0' % L, '0 0') if rev else ('0 0', '-%.1f 0' % L)
    return (f'<g transform="translate(0,{y})"><g><animateTransform attributeName="transform" type="translate" from="{fr}" to="{to}" '
            f'dur="{dur}s" repeatCount="indefinite"/>{s1}{s2}</g></g>')


def marquee():
    r1 = [('Python', 'Py'), ('C', 'C'), ('Java', 'Jv'), ('JavaScript', 'JS'), ('TypeScript', 'TS'), ('HTML', 'H5'),
          ('CSS', 'C3'), ('React', 'Re'), ('Node.js', 'No'), ('FastAPI', 'Fa')]
    r2 = [('PostgreSQL', 'Pg'), ('MySQL', 'My'), ('Git', 'Gt'), ('GitHub', 'Gh'), ('VS Code', 'VS'), ('Playwright', 'Pw'),
          ('Scikit-learn', 'Sk'), ('Streamlit', 'St'), ('Google ADK', 'AD')]
    defs = ('<linearGradient id="fg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000"/><stop offset=".07" stop-color="#fff"/>'
            '<stop offset=".93" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>'
            '<mask id="fm"><rect width="1000" height="150" fill="url(#fg)"/></mask>')
    body = (f'<rect width="1000" height="150" rx="14" fill="{BG}"/><g mask="url(#fm)">{row(r1, 14, 40, False)}{row(r2, 84, 46, True)}</g>'
            f'<rect x=".5" y=".5" width="999" height="149" rx="14" fill="none" stroke="{G}" stroke-opacity=".2"/>')
    save('marquee.svg', 1000, 150, 'Technology stack marquee', body, '', defs)


# ---------------------------------------------------------------- project cards
def card(file, fn, title, desc, chips, motif, css=''):
    d = ''.join(f'<text x="28" y="{112 + 22 * i}" font-size="13.5" fill="#b8c4cf">{E(l)}</text>' for i, l in enumerate(desc))
    cx, ch = 28, ''
    for c in chips:
        w = len(c) * 7.4 + 20
        ch += (f'<g transform="translate({cx:.1f},196)"><rect width="{w:.1f}" height="26" rx="13" fill="{C}" fill-opacity=".08" '
               f'stroke="{C}" stroke-opacity=".4"/><text x="{w / 2:.1f}" y="17.5" font-size="12" text-anchor="middle" fill="{C}">{E(c)}</text></g>')
        cx += w + 8
    body = (f'<rect x="1" y="1" width="478" height="248" rx="16" fill="{PN}" stroke="{C}" stroke-opacity=".18"/>'
            f'<rect x="1" y="1" width="478" height="248" rx="16" fill="none" stroke="url(#rg)" stroke-width="2" pathLength="1000" '
            f'stroke-dasharray="90 910" filter="url(#glow)" class="run"/>'
            f'<text x="28" y="44" font-size="12" fill="{M}">{E(fn)}</text>'
            f'<text x="28" y="82" font-size="24" font-weight="700" fill="{G}" filter="url(#glow)">{E(title)}</text>{d}{ch}{motif}')
    save(file, 480, 250, f'{title} project card',
         body, '.run{animation:run 7s linear infinite}@keyframes run{to{stroke-dashoffset:-1000}}' + css)


def cards():
    # Qualyx: record dot + test checks
    m = (f'<circle cx="362" cy="48" r="6" fill="{G}"><animate attributeName="r" values="5;8;5" dur="1.6s" repeatCount="indefinite"/>'
         f'<animate attributeName="opacity" values="1;.35;1" dur="1.6s" repeatCount="indefinite"/></circle>'
         f'<text x="376" y="52" font-size="11" fill="{M}">rec</text>')
    for i, y in enumerate((78, 100, 122)):
        m += (f'<path class="ck" style="animation-delay:{i * 0.8}s" d="M360 {y} l4 4 l9 -10" fill="none" stroke="{G}" stroke-width="2" stroke-linecap="round"/>'
              f'<rect x="382" y="{y - 5}" width="{[72, 56, 64][i]}" height="6" rx="3" fill="#1b2a30"/>')
    card('qualyx.svg', 'github.com/hemanth-rs/Qualyx', 'Qualyx',
         ['AI-powered QA platform. Records user', 'journeys, generates Playwright tests,', 'diagnoses failures and intelligently', 'repairs broken tests.'], ['Python', 'Playwright'], m,
         '.ck{stroke-dasharray:24;stroke-dashoffset:24;animation:ck 4.8s ease-in-out infinite}'
         '@keyframes ck{0%,8%{stroke-dashoffset:24}22%,82%{stroke-dashoffset:0}94%,100%{stroke-dashoffset:24}}')
    # ModelAutopsy: bars
    hs = [30, 52, 38, 64, 44]
    m = f'<line x1="354" y1="132" x2="456" y2="132" stroke="{M}" stroke-opacity=".5"/>'
    for i, h in enumerate(hs):
        m += (f'<rect class="bar" style="animation-delay:{i * 0.3}s" x="{362 + i * 18}" y="{132 - h}" width="11" height="{h}" rx="2" '
              f'fill="{C if i == 3 else G}" fill-opacity="{1 if i == 3 else .8}"/>')
    card('modelautopsy.svg', 'github.com/hemanth-rs/ModelAutopsy', 'ModelAutopsy',
         ['Machine learning model diagnosis and', 'explainability platform. Analyzes', 'predictions, errors and failure', 'patterns.'], ['FastAPI', 'React', 'TypeScript', 'Scikit-learn'], m,
         '.bar{transform-box:fill-box;transform-origin:bottom;animation:bar 2.8s ease-in-out infinite}'
         '@keyframes bar{0%,100%{transform:scaleY(.35)}50%{transform:scaleY(1)}}')
    # InfraLens: topology with moving packets
    nodes = [(370, 52), (420, 40), (446, 92), (398, 120), (352, 96)]
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 3)]
    m = ''.join(f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" stroke="{C}" stroke-opacity=".35"/>' for a, b in edges)
    for i, (x, y) in enumerate(nodes):
        m += f'<circle class="nd" style="animation-delay:{i * 0.4}s" cx="{x}" cy="{y}" r="5" fill="{PN}" stroke="{C}" stroke-width="2"/>'
    for i, (a, b) in enumerate([(0, 1), (2, 3), (4, 0), (1, 2)]):
        m += (f'<circle r="2.6" fill="{G}"><animateMotion dur="2.6s" begin="{i * 0.65}s" repeatCount="indefinite" '
              f'path="M{nodes[a][0]},{nodes[a][1]} L{nodes[b][0]},{nodes[b][1]}"/></circle>')
    card('infralens.svg', 'github.com/hemanth-rs/InfraLens', 'InfraLens',
         ['Infrastructure analysis and', 'observability platform focused on', 'service topology and system insights.'],
         ['Python'], m, '.nd{animation:nd 3s ease-in-out infinite}@keyframes nd{0%,100%{stroke:#22d3ee}50%{stroke:#00ff9c}}')
    # coffee barista: cup + steam
    m = (f'<path d="M362 94 h52 v16 a22 22 0 0 1 -22 22 h-8 a22 22 0 0 1 -22 -22 z" fill="none" stroke="{C}" stroke-width="2"/>'
         f'<path d="M414 100 h6 a8 8 0 0 1 0 16 h-8" fill="none" stroke="{C}" stroke-width="2"/><path d="M354 140 h68" stroke="{C}" stroke-width="2" stroke-linecap="round"/>')
    for i, x in enumerate((376, 388, 400)):
        m += f'<path class="st" style="animation-delay:{i * 0.6}s" d="M{x} 86 q-6 -9 0 -17 q6 -8 0 -16" fill="none" stroke="{G}" stroke-width="2" stroke-linecap="round"/>'
    card('coffee-barista-agent.svg', 'github.com/hemanth-rs/coffee-barista-agent', 'coffee-barista-agent',
         ['AI-powered coffee barista agent with', 'menu-grounded drink and pastry', 'recommendations.'],
         ['Google ADK', 'Streamlit'], m,
         '.st{stroke-dasharray:40;stroke-dashoffset:40;opacity:0;animation:st 3.2s ease-in-out infinite}'
         '@keyframes st{0%{stroke-dashoffset:40;opacity:0}30%{opacity:1}70%{stroke-dashoffset:0;opacity:.8}100%{stroke-dashoffset:-40;opacity:0}}')
    # DSA: tree traversal
    nd = [(400, 46), (372, 80), (428, 80), (358, 114), (386, 114), (414, 114), (442, 114)]
    ed = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)]
    m = ''.join(f'<line x1="{nd[a][0]}" y1="{nd[a][1]}" x2="{nd[b][0]}" y2="{nd[b][1]}" stroke="{C}" stroke-opacity=".35"/>' for a, b in ed)
    for i, (x, y) in enumerate(nd):
        m += f'<circle class="tn" style="animation-delay:{i}s" cx="{x}" cy="{y}" r="7" fill="{PN}" stroke="{C}" stroke-width="2"/>'
    card('dsa-algorithms-python.svg', 'github.com/hemanth-rs/dsa-algorithms-python', 'DSA Algorithms Python',
         ['Collection of Data Structures and', 'Algorithms implemented in Python.'], ['Python'], m,
         '.tn{animation:tn 7s linear infinite}@keyframes tn{0%,12%{fill:#00ff9c;stroke:#00ff9c}20%,100%{fill:#0b1215;stroke:#22d3ee}}')
    # 21X Code Arena
    m = (f'<text x="402" y="98" font-size="46" font-weight="700" text-anchor="middle" fill="{C}" filter="url(#glow)">&lt;/&gt;'
         f'<animate attributeName="opacity" values="1;.6;1" dur="3s" repeatCount="indefinite"/></text>'
         f'<rect x="378" y="112" width="48" height="4" fill="{G}"><animate attributeName="opacity" values="1;0" dur="1.06s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    card('21x-code-arena.svg', 'github.com/hemanth-rs/21x-code-arena', '21X Code Arena',
         ['Secure coding competition platform for participants, challenges, submissions, judging,', 'leaderboards and real-time event monitoring.'], ['React', 'TypeScript', 'Supabase'], m)


# ---------------------------------------------------------------- headers, status, CTA, footer
def header(file, cmd):
    x = 8 + (2 + len(cmd)) * 13.4 + 16
    body = (f'<rect width="1000" height="54" rx="10" fill="{BG}"/>'
            f'<text x="18" y="35" font-size="22" font-weight="700"><tspan fill="{G}">$ </tspan><tspan fill="{T}">{E(cmd)}</tspan></text>'
            f'<line x1="{x + 10:.0f}" y1="28" x2="980" y2="28" stroke="{C}" stroke-opacity=".25"/>'
            f'<line x1="{x + 10:.0f}" y1="28" x2="980" y2="28" stroke="{G}" stroke-width="2" pathLength="1000" stroke-dasharray="70 930" filter="url(#glow)" class="sw"/>')
    save(file, 1000, 54, f'Section: {cmd}', body, '.sw{animation:sw 5s linear infinite}@keyframes sw{from{stroke-dashoffset:70}to{stroke-dashoffset:-930}}')


def status():
    def panel(x, title, items):
        s = (f'<rect x="{x}" y="4" width="488" height="212" rx="14" fill="{PN}" stroke="{G}" stroke-opacity=".25"/>'
             f'<text x="{x + 24}" y="38" font-size="14" fill="{C}">{E(title)}</text>'
             f'<line x1="{x + 24}" y1="52" x2="{x + 464}" y2="52" stroke="{C}" stroke-opacity=".2"/>')
        for i, t in enumerate(items):
            y = 86 + i * 30
            s += (f'<circle class="pl" style="animation-delay:{i * 0.4}s" cx="{x + 30}" cy="{y - 5}" r="3.5" fill="{G}"/>'
                  f'<text x="{x + 46}" y="{y}" font-size="15" fill="{T}">{E(t)}</text>')
        return s
    body = (panel(4, 'currently working on', ['Qualyx: AI-powered QA platform', 'AI and data-driven projects',
                                              'Improving software engineering skills', 'Looking for technical internship opportunities'])
            + panel(508, 'currently learning', ['Data Structures and Algorithms', 'Machine Learning', 'Data Analytics']))
    save('status.svg', 1000, 220, 'Currently working on and learning', body,
         '.pl{animation:pl 2.4s ease-in-out infinite}@keyframes pl{0%,100%{opacity:1}50%{opacity:.25}}')


def explorer():
    body = (f'<rect x="1" y="1" width="998" height="168" rx="16" fill="{PN}" stroke="{G}" stroke-opacity=".3"/>'
            f'<text x="40" y="62" font-size="28" font-weight="700" fill="{T}">Every public repository</text>'
            f'<text x="40" y="92" font-size="15" fill="{M}">3D interactive explorer: drag to rotate, search, filter by language.</text>'
            f'<text x="40" y="132" font-size="18" fill="{C}" text-decoration="underline">hemanth-rs.github.io</text>'
            f'<ellipse cx="800" cy="92" rx="130" ry="34" fill="none" stroke="{C}" stroke-opacity=".2"/><g>')
    for i in range(10):
        body += (f'<rect x="-11" y="-15" width="22" height="30" rx="5" fill="{G if i % 2 else C}" fill-opacity=".85">'
                 f'<animateMotion dur="12s" begin="-{i * 1.2}s" repeatCount="indefinite" path="M690,92 a110,28 0 1,0 220,0 a110,28 0 1,0 -220,0"/></rect>')
    body += '</g>'
    save('explorer.svg', 1000, 170, 'Open the 3D repository explorer', body)


def footer():
    lines = [([('$ ', G), ('echo "Build -> Learn -> Ship -> Improve"', T)], 18, 0.5, 2.6, '400', False, False),
             ([('Build -> Learn -> Ship -> Improve', C)], 18, 3.5, 1.8, '700', False, False),
             ([('$ ', G)], 18, 5.6, 0.3, '400', True, False)]
    d, b, _ = typed(lines, 12, 32, 48, 'f')
    save('footer.svg', 1000, 130, 'Build, Learn, Ship, Improve',
         f'<rect width="1000" height="130" rx="14" fill="{BG}"/><rect x=".5" y=".5" width="999" height="129" rx="14" fill="none" stroke="{G}" stroke-opacity=".25"/>{b}', '', d)


hero(); marquee(); cards(); status(); explorer(); footer()
for f, c in [('h-status.svg', 'cat status.md'), ('h-stack.svg', 'ls ./stack'), ('h-projects.svg', 'ls ./projects --featured'),
             ('h-telemetry.svg', 'git stats'), ('h-contact.svg', './contact.sh')]:
    header(f, c)

REPO = 'https://github.com/hemanth-rs'
README = f'''<div align="center">

<img src="assets/hero.svg" alt="Hemanth R.S. - Computer Science Engineering Student. AI/ML, Data Science, Software Engineering, Open Source." width="100%">

<img src="assets/marquee.svg" alt="Technology stack: Python, C, Java, JavaScript, TypeScript, HTML, CSS, React, Node.js, FastAPI, PostgreSQL, MySQL, Git, GitHub, VS Code, Playwright, Scikit-learn, Streamlit, Google ADK" width="100%">

<img src="assets/h-status.svg" alt="cat status.md" width="100%">
<img src="assets/status.svg" alt="Currently working on Qualyx, AI and data-driven projects. Currently learning DSA, Machine Learning, Data Analytics." width="100%">

<img src="assets/h-projects.svg" alt="ls ./projects --featured" width="100%">

<a href="{REPO}/Qualyx"><img src="assets/qualyx.svg" alt="Qualyx" width="49%"></a>
<a href="{REPO}/ModelAutopsy"><img src="assets/modelautopsy.svg" alt="ModelAutopsy" width="49%"></a>
<a href="{REPO}/InfraLens"><img src="assets/infralens.svg" alt="InfraLens" width="49%"></a>
<a href="{REPO}/coffee-barista-agent"><img src="assets/coffee-barista-agent.svg" alt="coffee-barista-agent" width="49%"></a>
<a href="{REPO}/dsa-algorithms-python"><img src="assets/dsa-algorithms-python.svg" alt="DSA Algorithms Python" width="49%"></a>
<a href="{REPO}/21x-code-arena"><img src="assets/21x-code-arena.svg" alt="21X Code Arena" width="49%"></a>

<a href="https://hemanth-rs.github.io"><img src="assets/explorer.svg" alt="Open the 3D repository explorer at hemanth-rs.github.io" width="100%"></a>

<img src="assets/h-telemetry.svg" alt="git stats" width="100%">

<img src="https://raw.githubusercontent.com/hemanth-rs/hemanth-rs/output/snake.svg" alt="Contribution snake" width="100%">

<img src="https://github-readme-stats.vercel.app/api?username=hemanth-rs&show_icons=true&hide_border=true&bg_color=05080a&title_color=00ff9c&icon_color=22d3ee&text_color=c9d1d9" alt="GitHub stats" width="49%">
<img src="https://github-readme-stats.vercel.app/api/top-langs/?username=hemanth-rs&layout=compact&hide_border=true&bg_color=05080a&title_color=00ff9c&text_color=c9d1d9" alt="Top languages" width="49%">

<img src="https://github-readme-activity-graph.vercel.app/graph?username=hemanth-rs&bg_color=05080a&color=00ff9c&line=22d3ee&point=ffffff&area=true&hide_border=true" alt="Contribution graph" width="100%">

<img src="assets/h-contact.svg" alt="./contact.sh" width="100%">

<a href="{REPO}"><img src="https://img.shields.io/badge/GitHub-hemanth--rs-05080a?style=for-the-badge&logo=github&logoColor=00ff9c" alt="GitHub"></a>
<a href="https://www.linkedin.com/in/hemanth-rs-090bb2331"><img src="https://img.shields.io/badge/LinkedIn-Hemanth_R.S.-05080a?style=for-the-badge&logo=linkedin&logoColor=22d3ee" alt="LinkedIn"></a>
<a href="mailto:hemanth.som07@gmail.com"><img src="https://img.shields.io/badge/Email-hemanth.som07@gmail.com-05080a?style=for-the-badge&logo=gmail&logoColor=00ff9c" alt="Email"></a>

<img src="assets/footer.svg" alt="Build, Learn, Ship, Improve" width="100%">

</div>
'''
open(os.path.join(ROOT, 'README.md'), 'w', encoding='utf-8').write(README)

wf = os.path.join(ROOT, '.github', 'workflows')
os.makedirs(wf, exist_ok=True)
open(os.path.join(wf, 'snake.yml'), 'w').write('''name: Generate contribution snake
on:
  schedule:
    - cron: "0 0 * * *"
  workflow_dispatch:
permissions:
  contents: write
jobs:
  generate:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: Platane/snk/svg-only@v3
        with:
          github_user_name: ${{ github.repository_owner }}
          outputs: |
            dist/snake.svg?palette=github-dark&color_snake=#00ff9c&color_dots=#0d1b1a,#0b4d3a,#0e8f62,#00cc7e,#00ff9c
      - uses: crazy-max/ghaction-github-pages@v3.1.0
        with:
          target_branch: output
          build_dir: dist
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
''')
