"""Tekningar til næmingabókina, sum á skerminum verða gjørdar við at trýsta:
fjallið (heilt og skorið í helvt), hæddarmátið við kjarnunum, klippisíðan og
steinarnir, sum Jarðfríða lesur. Tølini eru tey somu sum í gongdir/tunnil/index.html.
"""
COLS = {'grønt': '#5F7A5B', 'grátt': '#7A8086', 'svart': '#2E3236', 'reytt': '#A4533A'}
EXAMPLE = {
    'B1': [('grønt', .5), ('grátt', 1.5), ('reytt', .5), ('grátt', 2), ('svart', 1.5)],
    'B2': [('grønt', .5), ('grátt', 3), ('reytt', .5), ('grátt', 3), ('svart', 2)],
    'B3': [('grønt', .5), ('grátt', 1), ('reytt', .5), ('grátt', 3), ('svart', 2)],
}
MX = {'B1': 150, 'B2': 320, 'B3': 490}
MB, MS = 300, 25
SURF = [(40, 0), (150, 6), (320, 9), (490, 7), (600, 0)]
BOUNDS = [[1.5, 2, 2], [3.5, 5, 5], [4, 5.5, 5.5], [5.5, 8.5, 6.5]]
BFILL = ['svart', 'grátt', 'reytt', 'grátt']
M_CM = 50                                   # 1 cm í modellinum = 50 m
HAEDD = {'B1': 300, 'B2': 450, 'B3': 350}   # hæddin, har hvør boring byrjar
MONO = 'font-family="IBM Plex Mono, monospace"'


def _lin(pts, x):
    if x <= pts[0][0]:
        return pts[0][1]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return pts[-1][1]


def _surf(x): return _lin(SURF, x)
def _skin(x): return _surf(x) - .5
def _bound(k, x): return _lin([(MX['B1'], BOUNDS[k][0]), (MX['B2'], BOUNDS[k][1]), (MX['B3'], BOUNDS[k][2])], x)
def _Y(h): return MB - h * MS


def _band(lo, hi):
    xs = list(range(40, 601, 4))
    top = [f'{x},{_Y(max(0, hi(x))):.1f}' for x in xs]
    bot = [f'{x},{_Y(max(0, lo(x))):.1f}' for x in reversed(xs)]
    return ' '.join(top + bot)


def fjall_svg(tunnil=None, breidd='100%'):
    """Fjallið hjá Jarðfríðu skorið í helvt. tunnil = hædd í cm, um tunnilin skal vísast."""
    ut = [f'<svg viewBox="0 0 640 330" style="display:block;width:{breidd};height:auto" role="img" aria-label="Fjallið hjá Jarðfríðu skorið í helvt">',
          '<rect x="0" y="0" width="640" height="330" fill="#E3F0EB"/>',
          f'<line x1="10" y1="{MB}" x2="630" y2="{MB}" stroke="#1E2326" stroke-width="2"/>']
    for k, c in enumerate(BFILL):
        lo = (lambda x, k=k: min(_bound(k - 1, x), _skin(x))) if k else (lambda x: 0)
        hi = lambda x, k=k: min(_bound(k, x), _skin(x))
        ut.append(f'<polygon points="{_band(lo, hi)}" fill="{COLS[c]}" stroke="rgba(0,0,0,.2)" stroke-width=".6"/>')
    ut.append(f'<polygon points="{_band(lambda x: max(0, _skin(x)), _surf)}" fill="{COLS["grønt"]}"/>')
    ut.append('<polyline points="' + ' '.join(f'{x},{_Y(h)}' for x, h in SURF) + '" fill="none" stroke="#1E2326" stroke-width="2"/>')
    for b, x in MX.items():
        top = _Y(_surf(x))
        ut.append(f'<line x1="{x}" y1="{top}" x2="{x}" y2="{MB}" stroke="#1E2326" stroke-width="5" opacity=".55"/>')
        ut.append(f'<line x1="{x}" y1="{top}" x2="{x}" y2="{top - 30}" stroke="#1E2326" stroke-width="2"/>')
        ut.append(f'<rect x="{x}" y="{top - 30}" width="30" height="18" rx="3" fill="#F2C230" stroke="#1E2326" stroke-width="1.5"/>')
        ut.append(f'<text x="{x + 15}" y="{top - 17}" text-anchor="middle" {MONO} font-size="11" font-weight="600" fill="#2A2100">{b}</text>')
        ut.append(f'<text x="{x + 15}" y="{top - 35}" text-anchor="middle" {MONO} font-size="11" font-weight="600" fill="#1E2326">{HAEDD[b]} m</text>')
    if tunnil is not None:
        xs = [x for x in range(44, 597, 4) if _surf(x) > tunnil]
        ty = _Y(tunnil)
        ut.append(f'<line x1="{xs[0]}" y1="{ty}" x2="{xs[-1]}" y2="{ty}" stroke="#F2C230" stroke-width="12" stroke-linecap="round" opacity=".9"/>')
        ut.append(f'<line x1="{xs[0]}" y1="{ty}" x2="{xs[-1]}" y2="{ty}" stroke="#1E2326" stroke-width="2" stroke-dasharray="8 6"/>')
        ut.append(f'<text x="{xs[0] - 6}" y="{ty + 5}" text-anchor="end" font-family="Fraunces, Georgia, serif" font-weight="800" font-size="16" fill="#1E2326">tunnil</text>')
    ut.append('</svg>')
    return ''.join(ut)


# ---------- hæddarmátið og kjarnarnir (sama mát á báðum: 1 m = .56 eindir) ----------
PXM = .56
BX = {'B1': 130, 'B2': 240, 'B3': 350}
BW = 56
BREIDD_MM = 150          # 472 eindir = 150 mm, bæði á hæddarmátinum og á klippisíðuni


def _by(m): return 20 + (450 - m) * PXM


def _kjarni(x, y, b):
    ut, yy = [], y
    for c, h in EXAMPLE[b]:
        hh = h * M_CM * PXM
        ut.append(f'<rect x="{x}" y="{yy:.1f}" width="{BW}" height="{hh:.1f}" fill="{COLS[c]}" stroke="rgba(0,0,0,.3)" stroke-width=".8"/>')
        yy += hh
    ut.append(f'<rect x="{x}" y="{y:.1f}" width="{BW}" height="{yy - y:.1f}" rx="3" fill="none" stroke="#1E2326" stroke-width="1.6"/>')
    return ''.join(ut)


def haeddarbord(vid_kjarnum=False):
    """Hæddarmát 0–450 m við trimum rúmum. vid_kjarnum=True vísir kjarnarnar í røttu hædd."""
    ut = [f'<svg viewBox="0 0 472 296" style="display:block;width:{BREIDD_MM}mm;height:auto;margin:2mm 0 3mm" role="img" aria-label="Hæddarmát við plássi til kjarnarnar úr B1, B2 og B3">']
    for m in range(0, 451, 50):
        strika = '' if m == 0 else ' stroke-dasharray="4 5"'
        ut.append(f'<line x1="70" y1="{_by(m):.1f}" x2="462" y2="{_by(m):.1f}" stroke="#8F877A" stroke-width="{1.4 if m % 100 == 0 else .8}"{strika}/>')
        if m % 100 == 0:
            ut.append(f'<text x="62" y="{_by(m) + 4:.1f}" text-anchor="end" {MONO} font-size="12" font-weight="600" fill="#585F65">{m} m</text>')
    for b, x in BX.items():
        if vid_kjarnum:
            ut.append(_kjarni(x, _by(HAEDD[b]), b))
        else:
            ut.append(f'<rect x="{x}" y="{_by(450):.1f}" width="{BW}" height="{_by(0) - _by(450):.1f}" fill="#fff" fill-opacity=".6" stroke="#8F877A" stroke-width="1" stroke-dasharray="2 4"/>')
        ut.append(f'<text x="{x + BW / 2}" y="{_by(0) + 17:.1f}" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="14" font-weight="700" fill="#1F2428">{b}</text>')
    ut.append('</svg>')
    return ''.join(ut)


def klippikjarnar():
    """Teir tríggir kjarnarnir at klippa út – í sama máti sum hæddarmátið."""
    ut = [f'<svg viewBox="0 0 472 310" style="display:block;width:{BREIDD_MM}mm;height:auto;margin:2mm 0 4mm" role="img" aria-label="Kjarnarnir úr B1, B2 og B3 at klippa út">']
    for b, x in {'B1': 70, 'B2': 208, 'B3': 346}.items():
        tot = sum(h for _, h in EXAMPLE[b]) * M_CM * PXM
        ut.append(f'<rect x="{x - 7}" y="13" width="{BW + 14}" height="{tot + 14:.1f}" fill="none" stroke="#585F65" stroke-width="1" stroke-dasharray="5 4"/>')
        ut.append(_kjarni(x, 20, b))
        ut.append(f'<text x="{x + BW / 2}" y="{20 + tot + 24:.1f}" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="15" font-weight="700" fill="#1F2428">{b}</text>')
    ut.append('</svg>')
    return ''.join(ut)


# ---------- steinarnir í »Frost, ísur ella vatn?« – soleiðis las Jarðfríða ----------
HEV = ' stroke="#F28C28" fill="none" stroke-linecap="round" stroke-linejoin="round"'


def lesnadur(skop):
    """[(nr, reyðgular strikur, tekstur)] – sama innihald sum á skerminum."""
    return [
        (1, f'<path d="M-21 -25 L-4 2 L45 -4 M-4 2 L-18 23"{HEV} stroke-width="3.5"/>',
         'Kantarnir eru hvassir, og flaturnar eru slættar. Tað eru brotflatur: har er steinurin brotnaður. Eg síggi ongar skøvur. Hvassir kantar vísa, at vatn ikki hevur rullað hann. Tað kann benda á, at frostið hevur brotið hann leysan, og at hann ikki er fluttur langt.'),
        (2, f'<path d="M-28 -3 L14 -17 M-24 5 L26 -9 M-14 11 L28 -1"{HEV} stroke-width="2.6"/>',
         'Kantarnir eru eitt sindur slitnir, men teir síggjast enn. Á einari slættari flatu eru skøvur, sum ganga í somu ætt. Tað kann benda á, at ísurin hevur drigið hann eftir undirlagnum. Frost kann spreingja ein stein leysan, men tað ger ikki skøvur.'),
        (3, f'<path d="{skop[5][1]}"{HEV} stroke-width="3" stroke-dasharray="7 6"/>',
         'Steinurin er rundur og slættur allan vegin. Eg síggi hvørki kantar ella skøvur. Tað kann benda á, at vatn hevur rullað hann leingi í á ella í fjøru. Men ein steinur kann eisini verða rundur av tæring, har hann liggur.'),
        (4, f'<path d="{skop[4][1]}"{HEV} stroke-width="3" stroke-dasharray="7 6"/><path d="M-18 -2 L6 -9 M-6 8 L16 2"{HEV} stroke-width="2.6"/>',
         'Hesin steinurin er rundur, men hann hevur eisini nakrar veikar skøvur. Kanska flutti ísurin hann fyrst, og vatnið rullaði hann aftaná. Sporini siga ikki, hvat kom fyrst.'),
    ]
