"""Monta o README.md a partir do PERFIL em tools/gen.py (mesma ordem do formato de portfólio)."""
import ast, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, 'tools', 'gen.py')).read()
PERFIL = ast.literal_eval(src[src.index('PERFIL = {') + 9: src.index('\n}\n', src.index('PERFIL = {')) + 2])

def img(name, alt, attr='width="100%"'):
    return f'<img src="assets/cp/{name}.svg" {attr} alt="{alt}">'

def block(*lines):
    return '<p align="center">\n' + '\n'.join(lines) + '\n</p>'

def pills():
    return block(*[f'<a href="{u}">{img("pill-" + k, l, "height=\"40\"")}</a>' for k, l, u, _ in PERFIL['pills']])

def cards(items, w):
    return block(*[f'<a href="{p[7]}">{img("project-" + p[0], p[2] + ": " + p[3], f"width=\"{w}\"")}</a>' for p in items])

P = PERFIL['projetos']
md = [
    block('<img src="assets/banner-cyberpsicose.gif" width="100%" alt="Nasser Caixeta: netrunner full stack numa cidade neon, à beira da cyberpsicose">'), '',
    pills(), '',
    block(*[img(fn, f'{v or "Contribuições"} {lab}', 'width="24%"') for fn, _, v, lab, _ in PERFIL['kpis']]), '',
    block(img('secao-perfil', '// 01 :: Sobre'), img('perfil', PERFIL['headline'] + '. ' + PERFIL['about'])), '',
    block(img('secao-projetos', '// 02 :: Projetos')), '',
    cards(P[:4], '49%'), '',
    cards(P[4:], '49%'), '',
    block(img('secao-trajetoria', '// 03 :: Experiência'), img('timeline', 'Experiência: ' + '; '.join(f'{a} ({d})' for a, _, _, d in PERFIL['trajetoria']))), '',
    block(img('secao-stack', '// 04 :: Stack'), img('stack', 'Stack: ' + '; '.join(f'{a}: {b}' for a, b in PERFIL['stack']))), '',
    block(img('secao-status', '// 05 :: Status neural')), '',
    block('<img src="assets/monitor-cyberpsicose.gif" width="100%" alt="Monitor de cyberpsicose: o sujeito se degradando até virar cyberpsycho">'), '',
    block(img('secao-contato', '// 06 :: Contato'), img('canal', ' '.join(PERFIL['cta']))), '',
    pills(), '',
    block(img('contrib', 'Contribuições do último ano sendo destruídas, commit por commit, por um choque vermelho de cyberpsicose')),
]
open(os.path.join(ROOT, 'README.md'), 'w').write('\n'.join(md) + '\n')
print('README.md ok')
