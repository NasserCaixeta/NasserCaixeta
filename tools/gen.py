"""Gera os SVGs do README do perfil no visual cyberpunk (cyberpsicose).

Uso:
    python tools/gen.py                           # usa assets/contrib-cache.json
    GITHUB_TOKEN=... python tools/gen.py --fetch  # busca as contribuições do último ano
Requer: pip install fonttools brotli
Edite o dicionário PERFIL abaixo e rode de novo.
"""
USER = 'NasserCaixeta'

PERFIL = {
    'pills': [
        ('portfolio', 'Portfólio', 'https://nassercaixeta.dev', True),
        ('linkedin', 'LinkedIn', 'https://www.linkedin.com/in/nasser-caixeta', False),
        ('email', 'E-mail', 'mailto:nassercaixeta.profissional@gmail.com', False),
    ],
    # destaques do portfólio (CV-Nasser, branch feat/cyberpunk-redesign)
    'kpis': [
        ('kpi-llm', 'IA APLICADA', 'LLMs', 'Gemini, DeepSeek e Ollama', 'chatbots, agentes e visão computacional'),
        ('kpi-rag', 'RESPOSTAS COM FONTE', 'RAG', 'busca vetorial com citação', 'legislação tributária e checagem de fatos'),
        ('kpi-async', 'AUTOMAÇÃO', 'ASYNC', 'filas e workers', 'Celery, Redis Streams e padrão outbox'),
        ('kpi-fullstack', 'FULL STACK', 'API→UI', 'do dado bruto ao produto', 'FastAPI, Node.js, React e TypeScript'),
    ],
    'headline': 'Engenheiro de IA · Full Stack',
    'about': 'Engenheiro de IA e desenvolvedor full stack, com forte atuação em Python para APIs, automações e soluções com IA: chatbots, extração de dados de documentos e imagens com LLMs e fluxos assíncronos com Celery e Redis. Do dado bruto ao produto no ar.',
    'ficha': [
        ('CLASSE', 'Engenheiro de IA · Full Stack'),
        ('FOCO', 'LLMs aplicados · automação · extração de dados'),
        ('RESIDÊNCIA', 'Residência em IA · Instituto Eldorado / UnB'),
        ('FORMAÇÃO', 'Ciência da Computação · UniCEUB'),
        ('BASE', 'Brasília, DF · inglês avançado'),
    ],
    'projetos': [
        ('socio-digital', 'RESIDÊNCIA EM IA · ONLINE', 'Sócio Digital', 'Copiloto fiscal com IA para MEIs e pequenos negócios: RAG sobre a legislação tributária com citação da norma, tarefas e simulação de MEI e Simples.',
         'arquitetura de soluções · cálculo determinístico + LLM · LGPD', 'Python · FastAPI · RAG · Ollama · Gemini · DeepSeek · Docker', 'Ao vivo', 'https://sociodigital-official.github.io/SocioDigital/', 'yellow', True),
        ('checa-ai', 'RESIDÊNCIA EM IA · WHATSAPP', 'checa-ai', 'Bot de WhatsApp que checa fake news: o usuário encaminha a notícia e recebe uma avaliação com evidências e fontes.',
         'arquitetura hexagonal · outbox · Redis Streams', 'Python · FastAPI · PostgreSQL · Redis · Gemini · Qdrant · Docker', 'Portfólio', 'https://nassercaixeta.dev', 'green', False),
        ('calocount', 'IA + SAÚDE', 'CaloCount', 'Controle de calorias com registro de refeições, acompanhamento diário e análise de alimentos por imagem com IA.',
         'alimentos reconhecidos por foto com Gemini', 'React · Node.js · TypeScript · PostgreSQL · FastAPI · Gemini', 'Repo', 'https://github.com/NasserCaixeta/Calocount-Backend', 'pink', False),
        ('camelbox', 'SAAS FINANCEIRO', 'Camelbox Finanças', 'API de SaaS financeiro que lê extratos e faturas em PDF, extrai e categoriza as transações com IA e alimenta dashboards.',
         'PDF → transações com IA · JWT · sem duplicidade', 'Python · FastAPI · SQLAlchemy · PostgreSQL · Gemini · JWT', 'Repo', 'https://github.com/NasserCaixeta/PI4-Backend', 'cyan', False),
        ('zapofertas', 'AUTOMAÇÃO', 'ZapOfertas', 'Motor que descobre, valida, pontua e publica ofertas de tecnologia no WhatsApp e no Telegram, com worker, agendador e backup.',
         '465 testes · 73 commits · CI', 'Python · FastAPI · Celery · PostgreSQL · Redis · Docker', 'Repo', 'https://github.com/NasserCaixeta/zapofertas', 'green', False),
        ('queuelab', 'TESTE DE CARGA', 'QueueLab', 'Simulação reproduzível de pico com 10.000 usuários virtuais: reservas transacionais, lotes no Celery e painel React ao vivo.',
         'carga simulada · 39 testes', 'FastAPI · PostgreSQL · Redis · Celery · React · Docker', 'Repo', 'https://github.com/NasserCaixeta/QueueLab', 'violet', False),
    ],
    'mais': [],
    'trajetoria': [
        ('Assurance IT', 'Software Engineer Pleno · projeto IBM para a Vivo', 'Soluções com Python, LLMs e agentes de IA para o setor de telecomunicações.', 'out 2026 – atual'),
        ('Instituto Eldorado', 'Residente em Inteligência Artificial', 'Modelos de ML e sistemas com LLMs para demandas reais de empresas parceiras.', 'set 2026 – atual'),
        ('bna.dev', 'Software Engineer', 'Análise automática de tickets técnicos com LLMs, interface interna em React e correções em produção.', 'dez 2025 – mai 2026'),
        ('ITware Soluções em TI', 'Desenvolvedor de Software · antes estagiário', 'Automações em Python, JavaScript e SQL, pipelines de dados e dashboards para áreas internas.', 'mar 2024 – nov 2025'),
        ('BRK Eventos', 'Desenvolvedor Full Stack · contrato', 'Sistema de estoque para eventos construído do zero, da modelagem de dados à interface.', 'nov 2023 – jan 2024'),
        ('FAUS Menswear', 'Estagiário de Desenvolvimento · e-commerce', 'Interfaces e melhorias de frontend com JavaScript, Node.js, HTML e CSS.', 'fev – nov 2022'),
        ('UniCEUB', 'Bacharelado em Ciência da Computação', 'Centro Universitário de Brasília.', '2021 – 2026'),
    ],
    'stack': [
        ('IA E DADOS', 'Python · LLMs · Gemini · RAG · Ollama · Qdrant · Jupyter'),
        ('FERRAMENTAS IA', 'Claude Code · Codex · MCP'),
        ('BACKEND', 'FastAPI · Node.js · Flask · Redis · Celery · Docker'),
        ('BANCOS', 'PostgreSQL · SQL · MongoDB'),
        ('CLOUD', 'AWS · Azure'),
        ('INTERFACE', 'React · Next.js · TypeScript · Tailwind · Figma'),
    ],
    'cta': ('Vamos construir algo inteligente?', 'Aberto a vagas e projetos de engenharia de IA e desenvolvimento full stack.'),
}




# ================================================================== visual cyberpunk (o seu design)
import base64, os, random, sys, json, textwrap, urllib.request
from datetime import date
from xml.sax.saxutils import escape
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'tools')
OUT = os.path.join(ROOT, 'assets', 'cp')
os.makedirs(OUT, exist_ok=True)


def b64(path):
    return base64.b64encode(open(path, 'rb').read()).decode()


ORB, STM = os.path.join(SRC, 'fonts', 'orb.woff2'), os.path.join(SRC, 'fonts', 'stm.woff2')
FONTS = (
    "@font-face{font-family:'Orb';font-weight:900;src:url(data:font/woff2;base64,%s) format('woff2')}"
    "@font-face{font-family:'Stm';src:url(data:font/woff2;base64,%s) format('woff2')}"
    ".o{font-family:'Orb','Arial Black',Impact,sans-serif;font-weight:900}"
    ".m{font-family:'Stm','Courier New',monospace}"
) % (b64(ORB), b64(STM))
_MET = {}
for k, p in (('o', ORB), ('m', STM)):
    t = TTFont(p)
    _MET[k] = (t.getBestCmap(), t['hmtx'], t['head'].unitsPerEm)


def tw(text, f, size, ls=0.0):
    cmap, hmtx, upm = _MET[f]
    return sum(((hmtx[cmap[ord(c)]][0] if ord(c) in cmap else upm * .6) * size / upm + ls) for c in text)


def wrap(text, f, size, maxw, maxl=99):
    lines, cur = [], ''
    for wd in text.split():
        t = (cur + ' ' + wd).strip()
        if tw(t, f, size) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    if len(lines) > maxl:
        lines = lines[:maxl]
        while tw(lines[-1] + '…', f, size) > maxw:
            lines[-1] = lines[-1].rsplit(' ', 1)[0]
        lines[-1] += '…'
    return lines


def fit(text, f, size, maxw):
    while tw(text, f, size) > maxw and size > 8:
        size -= .5
    return size


YEL, CYA, PNK, RED, GRN, VIO, CHR = '#FCEE0A', '#00F0FF', '#FF2A6D', '#FF003C', '#39FF14', '#B026FF', '#BFF7FF'
TXT, DIM, BG, BG2 = '#E6EDF3', '#8B949E', '#0A0014', '#1A0631'
COLS = {'cyan': CYA, 'pink': PNK, 'yellow': YEL, 'green': GRN, 'violet': VIO, 'chrome': CHR, 'red': RED}


def chamfer(w, h, c=18, inset=1):
    i = inset
    return f'M{i + c},{i} H{w - i} V{h - i - c} L{w - i - c},{h - i} H{i} V{i + c} Z'


def defs(extra=''):
    return ('<defs>'
            '<pattern id="sl" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="2" fill="#000" fill-opacity=".28"/></pattern>'
            f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG}"/><stop offset=".55" stop-color="{BG2}"/><stop offset="1" stop-color="{BG}"/></linearGradient>'
            '<linearGradient id="sw" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".09"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            + extra + '</defs>')


def glitch_kf(name, inten, seed, amp=8):
    rnd = random.Random(seed)
    starts = sorted(rnd.sample(range(4, 96), 2 + int(inten * 9)))
    fr = ['0%{transform:translate(0,0)}']
    for s in starts:
        fr.append(f'{s}%{{transform:translate({(rnd.random() - .5) * 2 * amp * (.5 + inten):.1f}px,{(rnd.random() - .5) * 3 * inten:.1f}px)}}')
        fr.append(f'{s + 1}%{{transform:translate(0,0)}}')
    return f'@keyframes {name}{{{"".join(fr)}100%{{transform:translate(0,0)}}}}'


def ghost_kf(name, inten, seed):
    rnd = random.Random(seed)
    starts = sorted(rnd.sample(range(4, 96), 2 + int(inten * 9)))
    fr = ['0%{opacity:0}'] + [f'{s}%{{opacity:.85}}{s + 1}%{{opacity:0}}' for s in starts]
    return f'@keyframes {name}{{{"".join(fr)}100%{{opacity:0}}}}'


def glitch_title(x, y, text, size, col=YEL, anchor='start'):
    t = escape(text)
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    return ('<g class="gt">'
            f'<text class="o gc" x="{x + 3}" y="{y}" font-size="{size}" fill="{CYA}"{a}>{t}</text>'
            f'<text class="o gc" x="{x - 3}" y="{y}" font-size="{size}" fill="{PNK}"{a}>{t}</text>'
            f'<text class="o" x="{x}" y="{y}" font-size="{size}" fill="{col}"{a}>{t}</text></g>')


_BGIMG = {}


def city_layer(body, w, h, which):
    """Coloca a cidade neon atrás do primeiro painel chanfrado do SVG."""
    import re
    m = re.search(r'<path d="(M[^"]+)" fill="(url\(#bg\)|#05000C)"', body)
    if not m or h < 80 or not which:
        return body
    if which not in _BGIMG:
        _BGIMG[which] = b64(os.path.join(SRC, 'img', which + '.jpg'))
    op = '.80' if m.group(2) == '#05000C' else '.62'
    layer = (f'<clipPath id="pc"><path d="{m.group(1)}"/></clipPath>'
             f'<g clip-path="url(#pc)"><image class="pan" x="-40" y="0" width="{w + 80}" height="{h}" preserveAspectRatio="xMidYMid slice" '
             f'href="data:image/jpeg;base64,{_BGIMG[which]}"/></g>')
    fixed = body[:m.start()] + layer + body[m.start():m.end()] + f' fill-opacity="{op}"' + body[m.end():]
    return fixed


def svg(w, h, style, body, label, extra_defs='', city='city'):
    body = city_layer(body, w, h, city)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">'
            f'<title>{escape(label)}</title><style>{FONTS}{style}'
            '.blink{animation:bl 1.1s infinite steps(1)}@keyframes bl{50%{opacity:0}}'
            '.sweep{animation:sw 4s linear infinite}@keyframes sw{0%{transform:translateX(-400px)}100%{transform:translateX(' + str(w + 400) + 'px)}}'
            '@keyframes led{0%,100%{opacity:1}50%{opacity:.25}}'
            '.pan{animation:pan 14s ease-in-out infinite}@keyframes pan{0%,100%{transform:translateX(0)}50%{transform:translateX(-36px)}}'
            '@media (prefers-reduced-motion:reduce){*{animation:none!important}}'
            '</style>' + defs(extra_defs) + body
            + f'<rect class="sweep" x="0" y="0" width="300" height="{h}" fill="url(#sw)"/><rect x="0" y="0" width="{w}" height="{h}" fill="url(#sl)"/></svg>')


def T(x, y, s, f, size, fill, anchor='start', cls='', ls=0):
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    l = f' letter-spacing="{ls}"' if ls else ''
    return f'<text class="{f}{" " + cls if cls else ""}" x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}"{a}{l}>{escape(s)}</text>'


def save(name, content):
    open(os.path.join(OUT, name + '.svg'), 'w').write(content)


# ------------------------------------------------------------------ pílulas
def pill(label, primary, ext):
    txt = label.upper() + (' ↗' if ext else '')
    size, H = 19, 56
    W = int(tw(txt, 'm', size, 2) + 56)
    if primary:
        body = f'<path d="{chamfer(W, H, 14, 1.5)}" fill="{YEL}"/>' + T(W / 2, 35, txt, 'm', size, BG, 'middle', ls=2)
    else:
        body = (f'<path d="{chamfer(W, H, 14, 1.5)}" fill="url(#bg)" stroke="{CYA}" stroke-width="2"/>'
                f'<rect x="1.5" y="14" width="4" height="{H - 28}" fill="{CYA}"/>' + T(W / 2, 35, txt, 'm', size, CYA, 'middle', ls=2))
    return svg(W, H, '', body, label, city=None)


# ------------------------------------------------------------------ KPI
def kpi(i, tag, value, label, sub, col):
    W, H = 307, 176
    style = glitch_kf('g', .4, 300 + i, 5) + ghost_kf('gh', .4, 300 + i) + '.gt{animation:g 5s infinite}.gc{animation:gh 5s infinite;opacity:0}'
    body = [f'<path d="{chamfer(W, H, 16, 1.5)}" fill="url(#bg)" stroke="{col}" stroke-width="2"/>',
            f'<rect x="1.5" y="20" width="5" height="{H - 40}" fill="{col}"/>',
            T(24, 36, tag, 'm', 13, col, ls=1.5),
            f'<circle class="blink" cx="{W - 26}" cy="31" r="5" fill="{col}"/>',
            glitch_title(24, 86, value, fit(value, 'o', 40, W - 48), col),
            T(24, 114, label.upper(), 'm', 16, TXT, ls=1)]
    for j, ln in enumerate(wrap(sub, 'm', 13, W - 48, 2)):
        body.append(T(24, 138 + j * 18, ln, 'm', 13, DIM))
    return svg(W, H, style, ''.join(body), f'{value} {label}: {sub}')


# ------------------------------------------------------------------ cabeçalhos com a humanidade caindo
def header(num, title, hum, state, col, inten):
    W, H = 1280, 124
    dur = 5.5 - inten * 2.5
    style = (glitch_kf('g', inten, int(num) * 7, 10) + ghost_kf('gh', inten, int(num) * 7)
             + f'.gt{{animation:g {dur:.2f}s infinite}}.gc{{animation:gh {dur:.2f}s infinite;opacity:0}}')
    if inten >= .7:
        style += '.rf{animation:rf 2.6s infinite steps(1)}@keyframes rf{0%,100%{opacity:0}12%{opacity:.22}14%{opacity:0}56%{opacity:.14}58%{opacity:0}}'
    segs, x0 = 24, 806
    filled = round(hum / 100 * segs)
    bar = ''
    for i in range(segs):
        on = i < filled
        cls = ' class="blink"' if on and i == filled - 1 else ''
        bar += f'<rect{cls} x="{x0 + i * 13}" y="76" width="10" height="18" fill="{col if on else "#2A0B48"}"/>'
    if filled == 0:
        bar += f'<rect class="blink" x="{x0}" y="76" width="10" height="18" fill="{RED}"/>'
    body = (f'<path d="{chamfer(W, H, 22, 1.5)}" fill="url(#bg)" stroke="{col}" stroke-width="2"/>'
            f'<rect x="22" y="26" width="6" height="72" fill="{col}"/>'
            + T(46, 48, f'// {num} ::', 'm', 20, col) + glitch_title(46, 96, title, 40)
            + T(806, 44, f'SUJEITO #NC-77 · LEITURA {num}/06', 'm', 15, DIM)
            + T(806, 66, state, 'm', 17, col) + bar
            + T(1254, 44, 'HUMANIDADE', 'm', 15, DIM, 'end') + T(1254, 94, f'{hum}%', 'o', 34, col, 'end')
            + (f'<rect class="rf" x="0" y="0" width="{W}" height="{H}" fill="{RED}" opacity="0"/>' if inten >= .7 else ''))
    return svg(W, H, style, body, f'// {num} :: {title}, humanidade {hum}%', city='sky')


# ------------------------------------------------------------------ dossiê (perfil) com o retrato se degradando
def dossier(about, rows):
    """Bloco Sobre: ficha com os dados e o resumo (sem retrato)."""
    W = 1280
    ab = wrap(about, 'm', 20, 1150)
    H = 128 + len(rows) * 36 + 30 + len(ab) * 30 + 40
    style = glitch_kf('g', .2, 5, 6) + ghost_kf('gh', .2, 5) + '.gt{animation:g 6s infinite}.gc{animation:gh 6s infinite;opacity:0}'
    body = [f'<path d="{chamfer(W, H, 26, 1.5)}" fill="url(#bg)" stroke="{CYA}" stroke-width="2"/>',
            glitch_title(48, 74, 'NASSER CAIXETA', 34),
            T(W - 48, 74, 'FICHA #NC-77', 'm', 16, DIM, 'end', ls=2),
            f'<line x1="48" y1="94" x2="{W - 48}" y2="94" stroke="{PNK}" stroke-opacity=".6"/>']
    y = 134
    for lab, val in rows:
        body += [f'<rect x="48" y="{y - 14}" width="8" height="8" fill="{CYA}"/>', T(68, y - 4, lab, 'm', 18, CYA, ls=1), T(260, y - 4, val, 'm', 20, TXT)]
        y += 36
    y += 18
    body.append(f'<rect x="48" y="{y - 24}" width="4" height="{len(ab) * 30 + 6}" fill="{PNK}"/>')
    for j, ln in enumerate(ab):
        body.append(T(68, y + j * 30, ln, 'm', 20, YEL if j == 0 else TXT))
    xe = 68 + tw(ab[-1], 'm', 20) + 8
    body.append(f'<rect class="blink" x="{xe:.0f}" y="{y + (len(ab) - 1) * 30 - 17}" width="12" height="21" fill="{PNK}"/>')
    return svg(W, H, style, ''.join(body), 'Sobre: Nasser Caixeta. ' + about)


# ------------------------------------------------------------------ fichas de operação (projetos)
def card(i, p, W):
    fn, tag, name, desc, metric, stack, action, _, colk, online = p
    col = COLS[colk]
    big = W > 500
    H = 344 if big else 330
    s = (1.0 if big else .86)
    style = glitch_kf('g', .35, 100 + i, 6) + ghost_kf('gh', .35, 100 + i) + '.gt{animation:g 4.6s infinite}.gc{animation:gh 4.6s infinite;opacity:0}'
    style += f'@keyframes sig{{0%{{width:0}}70%{{width:{W - 56}px}}100%{{width:{W - 56}px}}}}.sig{{animation:sig 3.2s ease-out infinite}}'
    code = f'OP-{i + 1:02d}'
    body = [f'<path d="{chamfer(W, H, 20, 1.5)}" fill="url(#bg)" stroke="{col}" stroke-width="2"/>',
            f'<rect x="1.5" y="22" width="5" height="{H - 44}" fill="{col}"/>',
            T(28, 42, code, 'm', 17 * s, col)]
    ts = fit(tag, 'm', 14 * s, W - 130)
    cw = tw(tag, 'm', ts) + 22
    body.append(f'<rect x="{W - 24 - cw:.1f}" y="22" width="{cw:.1f}" height="28" fill="none" stroke="{col}"/>')
    body.append(T(W - 24 - cw / 2, 41, tag, 'm', ts, col, 'middle'))
    body.append(glitch_title(28, 94, name, fit(name, 'o', 32 * s, W - 56)))
    ds = 17 * s
    y = 128
    for ln in wrap(desc, 'm', ds, W - 56, 3):
        body.append(T(28, y, ln, 'm', ds, TXT))
        y += ds + 7
    body.append(T(28, H - 116, '> ' + metric, 'm', 16 * s, YEL))
    x, yy = 28, H - 98
    for t in stack.split(' · '):
        w = tw(t, 'm', 14 * s) + 18
        if x + w > W - 24:
            break
        body.append(f'<rect x="{x:.1f}" y="{yy}" width="{w:.1f}" height="26" fill="#05000C" stroke="#3A0B4A"/>')
        body.append(T(x + 9, yy + 18, t, 'm', 14 * s, CYA))
        x += w + 8
    by = H - 40
    body.append(f'<rect x="28" y="{by - 2}" width="{W - 56}" height="4" fill="#2A0B48"/><rect class="sig" x="28" y="{by - 2}" width="0" height="4" fill="{col}"/>')
    body.append(f'<circle class="blink" cx="36" cy="{by + 18}" r="5" fill="{GRN if online else col}"/>')
    body.append(T(48, by + 23, 'ONLINE' if online else 'EM CAMPO', 'm', 15 * s, DIM))
    body.append(T(W - 28, by + 23, '> ' + {'Ao vivo': 'AO_VIVO', 'Portfólio': 'VER_NO_PORTFÓLIO'}.get(action, 'ACESSAR_REPO'), 'm', 16 * s, PNK, 'end', 'blink'))
    return svg(W, H, style, ''.join(body), f'{name}: {desc} {metric}. {stack}')


# ------------------------------------------------------------------ trajetória
def timeline(items):
    W = 1280
    step = 92
    H = 90 + len(items) * step
    style = glitch_kf('g', .3, 9, 6) + ghost_kf('gh', .3, 9) + '.gt{animation:g 5s infinite}.gc{animation:gh 5s infinite;opacity:0}'
    style += '@keyframes fw{to{stroke-dashoffset:-60}}.fw{stroke-dasharray:6 14;animation:fw 1.2s linear infinite}'
    body = [f'<path d="{chamfer(W, H, 24, 1.5)}" fill="url(#bg)" stroke="{YEL}" stroke-width="2"/>',
            T(40, 50, 'LOG DE CARREIRA // EXPERIÊNCIA E FORMAÇÃO', 'm', 16, DIM, ls=1.5),
            f'<line class="fw" x1="262" y1="78" x2="262" y2="{H - 30}" stroke="{PNK}" stroke-width="2"/>']
    y = 104
    for i, (title, org, desc, when) in enumerate(items):
        body.append(T(236, y + 4, when, 'm', 15, CYA, 'end'))
        if i == 0:
            body.append(f'<circle class="blink" cx="262" cy="{y - 2}" r="14" fill="none" stroke="{YEL}" stroke-width="2"/>')
        body.append(f'<rect x="255" y="{y - 9}" width="14" height="14" fill="{YEL}" transform="rotate(45 262 {y - 2})"/>')
        body.append(glitch_title(294, y + 6, title.upper(), 24) if i == 0 else T(294, y + 6, title.upper(), 'o', 24, YEL))
        body.append(T(294, y + 32, org.upper(), 'm', 15, PNK, ls=1))
        body.append(T(294, y + 56, wrap(desc, 'm', 17, 940, 1)[0], 'm', 17, TXT))
        y += step
    return svg(W, H, style, ''.join(body), 'Trajetória: ' + '; '.join(f'{a} ({d})' for a, _, _, d in items))


# ------------------------------------------------------------------ implantes (stack)
def implants(rows):
    W = 1280
    rowh = 84
    H = 40 + rowh * len(rows)
    cols = [CYA, YEL, VIO, PNK, GRN, CHR]
    style = '@keyframes fw{to{stroke-dashoffset:-60}}.fw{stroke-dasharray:6 14;animation:fw 1.2s linear infinite}'
    body = [f'<path d="{chamfer(W, H, 22, 1.5)}" fill="url(#bg)" stroke="{CYA}" stroke-width="2"/>']
    for r, (name, items) in enumerate(rows):
        col = cols[r % len(cols)]
        y = 26 + r * rowh
        body.append(f'<path d="M24,{y + 6} H232 L252,{y + 26} V{y + 66} H24 Z" fill="#05000C" stroke="{col}" stroke-width="1.5"/>')
        body.append(T(44, y + 48, name, 'o', fit(name, 'o', 22, 190), col))
        body.append(f'<line class="fw" x1="252" y1="{y + 40}" x2="{W - 30}" y2="{y + 40}" stroke="{col}" stroke-opacity=".55" stroke-width="2"/>')
        x = 284
        for i, chip in enumerate(items.split(' · ')):
            w = tw(chip, 'm', 17) + 46
            if x + w > W - 24:
                break
            body.append(f'<path d="M{x + 10},{y + 18} H{x + w} V{y + 52} L{x + w - 10},{y + 62} H{x} V{y + 28} Z" fill="#0A0014" stroke="{col}" stroke-width="1.5"/>')
            body.append(f'<circle cx="{x + 16}" cy="{y + 40}" r="4" fill="{col}" style="animation:led {1.4 + (i % 3) * .5:.1f}s infinite"/>')
            body.append(T(x + 28, y + 46, chip, 'm', 17, TXT))
            x += w + 12
    return svg(W, H, style, ''.join(body), 'Implantes instalados: ' + '; '.join(f'{a}: {b}' for a, b in rows))


# ------------------------------------------------------------------ rastro na rede (contribuições)
def contrib(weeks, total):
    """Choque de cyberpsicose: um raio vermelho pula de commit em commit, em ordem
    cronológica, e destrói cada um. No fim do loop o mapa reinicia com um glitch."""
    W, cell, gap = 1280, 18, 5
    ncol = len(weeks)
    gw = ncol * (cell + gap) - gap
    x0 = (W - gw) / 2
    y0 = 112
    H = y0 + 7 * (cell + gap) + 78
    counts = sorted(d['contributionCount'] for wk in weeks for d in wk['contributionDays'] if d['contributionCount'])
    th = [counts[int(len(counts) * q)] for q in (.25, .5, .75)] if counts else [1, 2, 3]
    lv = ['#1A0631', '#0B4A5C', '#0A7E96', '#00B8D4', CYA]
    D = 14.0            # duração do loop (s)
    END = 80.0          # % do loop em que o último commit é destruído
    rnd = random.Random(77)
    base, hits = [], []
    for c, wk in enumerate(weeks):
        x = x0 + c * (cell + gap)
        for d in wk['contributionDays']:
            r = (date.fromisoformat(d['date']).weekday() + 1) % 7
            y = y0 + r * (cell + gap)
            n = d['contributionCount']
            l = 0 if n == 0 else 1 if n <= th[0] else 2 if n <= th[1] else 3 if n <= th[2] else 4
            base.append(f'<rect x="{x:.1f}" y="{y}" width="{cell}" height="{cell}" fill="{lv[l]}"/>')
            if n:
                hits.append((d['date'], x, y))
    hits.sort()
    N = len(hits)
    css, over, arcs = [], [], []
    css.append('.rb{animation:rb %ss steps(1) infinite}@keyframes rb{0%%,90%%{opacity:0}90.5%%{opacity:.9}91.5%%{opacity:0}93%%{opacity:.6}94%%{opacity:0}100%%{opacity:0}}' % D)
    css.append('.sh{animation:sh %ss linear infinite}@keyframes sh{0%%,100%%{transform:translate(0,0)}' % D
               + ''.join(f'{p:.1f}%{{transform:translate({rnd.choice([-3, 3])}px,{rnd.choice([-2, 2])}px)}}{p + .4:.1f}%{{transform:translate(0,0)}}'
                         for p in sorted(rnd.sample(range(3, 79), 9))) + '}')
    css.append(f'.hp{{animation:hp {D}s linear infinite}}@keyframes hp{{0%{{width:{gw}px}}{END}%{{width:0px}}91%{{width:0px}}95%{{width:{gw}px}}100%{{width:{gw}px}}}}')
    px, py = x0 - 30, y0 + 3 * (cell + gap) + cell / 2
    for i, (_, x, y) in enumerate(hits):
        p = 2 + (END - 2) * i / max(N - 1, 1)
        cx, cy = x + cell / 2, y + cell / 2
        # célula destruída: flash branco, vermelho, depois queimada até o reboot
        css.append(f'.k{i}{{animation:k{i} {D}s linear infinite}}@keyframes k{i}{{0%,{p - .01:.2f}%{{opacity:0;fill:#fff}}'
                   f'{p:.2f}%{{opacity:1;fill:#fff}}{p + .6:.2f}%{{opacity:1;fill:{RED}}}{p + 2:.2f}%{{opacity:1;fill:#7A0018}}'
                   f'90%{{opacity:1;fill:#7A0018}}91%{{opacity:0}}100%{{opacity:0}}}}')
        over.append(f'<rect class="k{i}" x="{x:.1f}" y="{y}" width="{cell}" height="{cell}" opacity="0"/>')
        # rachadura em X na célula queimada
        over.append(f'<path class="k{i}" d="M{x + 3:.1f},{y + 3} L{x + cell - 3:.1f},{y + cell - 3} M{x + cell - 3:.1f},{y + 3} L{x + 3:.1f},{y + cell - 3}" '
                    f'stroke="{RED}" stroke-width="1.6" fill="none" opacity="0"/>')
        # estilhaços voando
        for j in range(3):
            dx, dy = rnd.uniform(-26, 26), rnd.uniform(-30, 8)
            css.append(f'.d{i}_{j}{{animation:d{i}_{j} {D}s linear infinite}}@keyframes d{i}_{j}{{0%,{p - .01:.2f}%{{opacity:0;transform:translate(0,0)}}'
                       f'{p:.2f}%{{opacity:1;transform:translate(0,0)}}{p + 3:.2f}%{{opacity:0;transform:translate({dx:.0f}px,{dy:.0f}px)}}100%{{opacity:0}}}}')
            over.append(f'<rect class="d{i}_{j}" x="{cx - 2:.1f}" y="{cy - 2:.1f}" width="4" height="4" fill="{YEL if j == 0 else RED}" opacity="0"/>')
        # raio irregular do alvo anterior até este
        pts = [(px, py)]
        steps = 4
        for k in range(1, steps):
            t = k / steps
            pts.append((px + (cx - px) * t + rnd.uniform(-9, 9), py + (cy - py) * t + rnd.uniform(-14, 14)))
        pts.append((cx, cy))
        dpath = 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in pts)
        css.append(f'.a{i}{{animation:a{i} {D}s linear infinite}}@keyframes a{i}{{0%,{max(p - .9, 0):.2f}%{{opacity:0}}{max(p - .8, 0):.2f}%{{opacity:1}}{p + .5:.2f}%{{opacity:1}}{p + .9:.2f}%{{opacity:0}}100%{{opacity:0}}}}')
        arcs.append(f'<g class="a{i}" opacity="0"><path d="{dpath}" stroke="{RED}" stroke-width="11" stroke-opacity=".35" fill="none" stroke-linejoin="bevel"/>'
                    f'<path d="{dpath}" stroke="#FF6A8A" stroke-width="3.4" fill="none" stroke-linejoin="bevel"/>'
                    f'<path d="{dpath}" stroke="#fff" stroke-width="1" fill="none" stroke-linejoin="bevel"/>'
                    f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="18" fill="{RED}" fill-opacity=".4"/></g>')
        px, py = cx, cy
    tot = f'{total:,}'.replace(',', '.')
    cap = H - 24
    bar_y = y0 - 28
    body = (f'<path d="{chamfer(W, H, 22, 1.5)}" fill="url(#bg)" stroke="{RED}" stroke-width="2"/>'
            + T(36, 46, 'SURTO DE CYBERPSICOSE // CONTRIBUIÇÕES DOS ÚLTIMOS 365 DIAS', 'm', 16, RED, ls=1.5)
            + T(W - 36, 48, tot, 'o', 26, YEL, 'end')
            + T(x0, bar_y - 8, 'INTEGRIDADE DOS COMMITS', 'm', 13, DIM, ls=1.5)
            + f'<rect x="{x0:.1f}" y="{bar_y}" width="{gw}" height="6" fill="#2A0B48"/>'
            + f'<rect class="hp" x="{x0:.1f}" y="{bar_y}" width="{gw}" height="6" fill="{CYA}"/>'
            + f'<g class="sh">' + ''.join(base) + ''.join(over) + '</g>'
            + ''.join(arcs)
            + f'<rect class="rb" x="0" y="0" width="{W}" height="{H}" fill="{CYA}" opacity="0"/>'
            + T(36, cap, f'> {tot} contribuições · {N} dias com commit · o surto consome um por um e o sistema reinicia', 'm', 15, PNK))
    return svg(W, H, ''.join(css), body, f'Mapa das {tot} contribuições do último ano sendo destruído, commit por commit, por um choque vermelho de cyberpsicose')


# ------------------------------------------------------------------ canal seguro (chamada final)
def terminal(title, sub, links):
    W, H = 1280, 330
    lines = [('> abrindo canal seguro com o sujeito #NC-77...', DIM)] + [(f'> {a:<10} :: {b}', CYA) for a, b in links] + [(f'> {sub}', YEL)]
    total = 10
    style = [glitch_kf('g', .5, 11, 8) + ghost_kf('gh', .5, 11) + '.gt{animation:g 4s infinite}.gc{animation:gh 4s infinite;opacity:0}']
    for i in range(len(lines)):
        on = .6 + i * .9
        style.append(f'.l{i}{{opacity:0;animation:v{i} {total}s infinite steps(1)}}@keyframes v{i}{{0%{{opacity:0}}{on / total * 100:.1f}%{{opacity:1}}96%{{opacity:1}}97%{{opacity:0}}}}')
    style.append(f'.stamp{{opacity:0;animation:stp {total}s infinite steps(1)}}@keyframes stp{{0%{{opacity:0}}66%{{opacity:1}}69%{{opacity:0}}71%{{opacity:1}}96%{{opacity:1}}97%{{opacity:0}}}}')
    body = [f'<path d="{chamfer(W, H, 22, 1.5)}" fill="#05000C" stroke="{PNK}" stroke-width="2"/>',
            f'<rect x="1.5" y="1.5" width="{W - 3}" height="34" fill="{BG2}"/>',
            f'<circle cx="30" cy="18" r="6" fill="{RED}"/><circle cx="50" cy="18" r="6" fill="{YEL}"/><circle cx="70" cy="18" r="6" fill="{GRN}"/>',
            T(94, 24, 'netrunner@nc-77: ~/canal-seguro', 'm', 15, DIM),
            glitch_title(34, 92, title.upper(), 34)]
    y = 136
    for i, (t, c) in enumerate(lines):
        body.append(T(34, y, t, 'm', 19, c, cls=f'l{i}'))
        y += 32
    body.append(f'<rect class="blink" x="34" y="{y - 18}" width="12" height="22" fill="{PNK}"/>')
    body.append(f'<g class="stamp" transform="rotate(-8 1060 200)"><rect x="895" y="160" width="330" height="70" fill="none" stroke="{RED}" stroke-width="4"/>'
                + T(1060, 208, 'CONEXÃO PERDIDA', 'o', 28, RED, 'middle') + '</g>')
    return svg(W, H, ''.join(style), ''.join(body), f'{title} {sub}')


# ------------------------------------------------------------------ gerar
SECTIONS = [
    ('01', 'SOBRE', 92, 'ESTÁVEL', CYA, .05, 'secao-perfil'),
    ('02', 'PROJETOS', 71, 'DISSOCIAÇÃO', CYA, .25, 'secao-projetos'),
    ('03', 'EXPERIÊNCIA', 48, 'PERDA DE EMPATIA', YEL, .45, 'secao-trajetoria'),
    ('04', 'STACK', 23, 'CRÍTICO', PNK, .7, 'secao-stack'),
    ('05', 'STATUS NEURAL', 7, 'CYBERPSYCHO', RED, .9, 'secao-status'),
    ('06', 'CONTATO', 0, 'CONEXÃO PERDIDA', RED, 1.0, 'secao-contato'),
]


def load_contrib(fetch):
    cache = os.path.join(ROOT, 'assets', 'contrib-cache.json')
    if fetch:
        q = json.dumps({'query': 'query{user(login:"%s"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}' % USER})
        req = urllib.request.Request('https://api.github.com/graphql', data=q.encode(),
                                     headers={'Authorization': 'bearer ' + os.environ['GITHUB_TOKEN'], 'Content-Type': 'application/json'})
        json.dump(json.load(urllib.request.urlopen(req)), open(cache, 'w'))
    cal = json.load(open(cache))['data']['user']['contributionsCollection']['contributionCalendar']
    return cal['weeks'], cal['totalContributions']


def main():
    for f in os.listdir(OUT):
        os.remove(os.path.join(OUT, f))
    weeks, total = load_contrib('--fetch' in sys.argv)
    for key, label, url, primary in PERFIL['pills']:
        save('pill-' + key, pill(label, primary, primary))
    kc = [YEL, CYA, PNK, VIO]
    for i, (fn, tag, val, label, sub) in enumerate(PERFIL['kpis']):
        save(fn, kpi(i, tag, val or f'{total:,}'.replace(',', '.'), label, sub, kc[i]))
    for num, title, hum, state, col, inten, fn in SECTIONS:
        save(fn, header(num, title, hum, state, col, inten))
    save('perfil', dossier(PERFIL['about'], PERFIL['ficha']))
    allp = PERFIL['projetos'] + PERFIL['mais']
    for i, p in enumerate(allp):
        save('project-' + p[0], card(i, p, 627))
    save('timeline', timeline(PERFIL['trajetoria']))
    save('stack', implants(PERFIL['stack']))
    save('contrib', contrib(weeks, total))
    save('canal', terminal(PERFIL['cta'][0], PERFIL['cta'][1],
                           [('linkedin', 'linkedin.com/in/nasser-caixeta'), ('portfólio', 'nassercaixeta.dev'), ('e-mail', 'nassercaixeta.profissional@gmail.com'), ('github', 'github.com/NasserCaixeta')]))
    print(len(os.listdir(OUT)), 'SVGs em', OUT)


if __name__ == '__main__':
    main()
