"""Byggir næmingabókina (naemingabok/index.html) og PDF'ina (pdf/naemingabok.pdf).
    python3 verktoy/naemingabok_myndir.py http://localhost:8790/jardfrida   # myndir fyrst
    python3 verktoy/bygg_naemingabok.py http://localhost:8790/jardfrida
"""
import json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import naemingabok_eyka as eyka
ROT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOK = os.path.join(ROT, 'naemingabok')
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8790/jardfrida').rstrip('/')
SPRITE = open(os.path.join(BOK, 'sprite.svg.txt'), encoding='utf-8').read()
ORD = json.load(open(os.path.join(BOK, 'ord.json'), encoding='utf-8'))
SKOP = json.load(open(os.path.join(BOK, 'skop.json'), encoding='utf-8'))

# ---------- byggiklossar ----------
def tala(hvor, tekst):
    navn = {'jf':'Jarðfríða', 'malli':'Malli'}[hvor]
    return f'<div class="tala tala-{hvor}"><svg aria-hidden="true"><use href="#{"jf" if hvor=="jf" else "malli"}"></use></svg><p><b>{navn}</b>{tekst}</p></div>'

def bolkur(slag, heiti, *innihald, cls=''):
    return f'<section class="bolkur {cls}"><span class="merki merki-{slag.lower().replace(" ","-").replace("ú","u").replace("ð","d")}">{slag}</span><h3>{heiti}</h3>{"".join(innihald)}</section>'

def p(t): return f'<p>{t}</p>'
def ol(items): return '<ol class="stig">' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'
def ul(items): return '<ul class="punkt">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def kross(items, cls=''): return f'<ul class="kross {cls}">' + ''.join(f'<li><i></i>{i}</li>' for i in items) + '</ul>'
def linjur(n, spurn=None):
    s = f'<p class="spurn">{spurn}</p>' if spurn else ''
    return s + '<div class="linjur">' + '<span></span>' * n + '</div>'
def ramma(hædd, tekst='', cls=''):
    return f'<div class="ramma {cls}" style="height:{hædd}mm"><span>{tekst}</span></div>'
def mynd(src, tekstur='', breidd=100, cls=''):
    t = f'<figcaption>{tekstur}</figcaption>' if tekstur else ''
    return f'<figure class="mynd {cls}" style="width:{breidd}%"><img src="{src}" alt="">{t}</figure>'
def ráð(t, slag='Gott ráð'): return f'<p class="rad"><b>{slag}:</b> {t}</p>'
def tvey(a, b): return f'<div class="tvey"><div>{a}</div><div>{b}</div></div>'
def felt(heiti, n=1): return f'<div class="felt"><b>{heiti}</b><div class="linjur">' + '<span></span>' * n + '</div></div>'
def partur(nr, heiti, kap): return f'<header class="partur"><span>{kap} · Partur {nr}</span><h2>{heiti}</h2></header>'

def kapittul(nr, heiti, undir, litur, myndir_html):
    return f'''<section class="kapittul" style="--k:{litur}"><span class="kap-nr">Gongd {nr}</span><h1>{heiti}</h1><p>{undir}</p><div class="kap-mynd">{myndir_html}</div></section>'''

def stein_svg(idx, bokst):
    d = SKOP[idx][1]
    return f'<figure class="stein"><svg viewBox="-60 -50 120 100"><path d="{d}" fill="#7E858B" stroke="#1E2326" stroke-width="4" stroke-linejoin="round"/></svg><b>{bokst}</b></figure>'

# ---------- innihaldið ----------
M = 'myndir/'
R = '../myndir/'

forsida = f'''<section class="forsida"><span class="kap-nr">Náttúra og tøkni</span><h1>Jarðfrøði við Jarðfríðu</h1><p class="undir">Næmingabók</p>
<div class="forsida-figurar"><svg class="fs-jf" aria-hidden="true"><use href="#jf"></use></svg><svg class="fs-malli" aria-hidden="true"><use href="#malli"></use></svg></div>
<div class="forsida-navn"><div><b>Navn</b><span></span></div><div><b>Flokkur</b><span></span></div></div></section>'''

inngangur = f'''<section class="inngangur"><h2>Hey! Eg eri Jarðfríða</h2>
{tala('jf', '»Eg eri jarðfrøðingur. Eg kanni grót og steinar og leiti eftir sporum, sum siga okkum, hvat er hent við landinum. Í hesi bókini verður tú eisini jarðfrøðingur!«')}
{tala('malli', '»Og eg eri Malli – steinurin í lummanum hjá Jarðfríðu. Eg havi eina langa søgu at siga tær.«')}
<h3>Soleiðis brúkar tú bókina</h3>
<div class="tekn"><div><span class="merki merki-les">Les</span> Her lesa tit og hyggja at myndum.</div><div><span class="merki merki-uppgava">Uppgáva</span> Her skrivar, teknar ella skrivar tú krossar í bókina.</div><div><span class="merki merki-roynd">Roynd</span> Her gera tit eina roynd saman.</div><div><span class="merki merki-uti">Úti</span> Her fara tit út.</div><div><span class="merki merki-tosid-saman">Tosið saman</span> Her tosa tit saman um tað, tit hava gjørt.</div></div>
{ráð('Gita fyrst, áðrenn tú kannar. Tað er heilt í lagi at gita skeivt – tað ger ein jarðfrøðingur eisini.', 'Minst til')}
{ráð('Aftast í bókini stendur «Soleiðis las Jarðfríða». Har sært tú, hvat Jarðfríða sá. Hygg ikki har, fyrr enn tú hevur gjørt uppgávuna sjálv ella sjálvur.', 'Aftast í bókini')}
<h3>Innihald</h3><ol class="innihald"><li><b>Jarðfríða kannar fjallið fyri ein tunnil</b><span>Kanna steinar · Mín steinur · Kjarnaboring og tunnil · Tykkara egna fjall</span></li><li><b>Hvaðani kom Malli?</b><span>Søgan hjá Malla · Frostið brýtur grótið · Spor eftir ísinum · Søgan hjá tínum steini</span></li><li><b>Soleiðis las Jarðfríða</b><span>Tað, Jarðfríða sá – til tú hevur gjørt uppgávurnar</span></li><li><b>Orðalisti</b></li><li><b>Klippisíða</b><span>Kjarnarnir úr B1, B2 og B3</span></li></ol></section>'''

K1 = 'Gongd 1'
g1 = [kapittul(1, 'Jarðfríða kannar fjallið fyri ein tunnil', 'Vit skulu gera ein tunnil gjøgnum eitt fjall. Kunnu tit hjálpa Jarðfríðu at finna besta staðið?', '#A4533A', f'<img src="{M}t-fjall-bora.png" alt="">'),
partur(1, 'Kanna steinar', K1),
tala('jf', '»Hetta er ein kjarni. Hon vísir grót, sum er borað úr fjallinum. Við sjóneykuni síggi eg smálutir, sum eg annars ikki síggi.«'),
bolkur('Uppgáva', 'Finn seks eyðkenni í kjarnanum',
  mynd(M + 't-kjarni.png', 'Ein kjarni úr fjallinum, teknaður stórur.'),
  p('Hygg væl at kjarnanum. Set ein ring um hvørt eyðkenni, tú finnur, og set kross her:'),
  kross(['Poknur (smá hol)', 'Fyltar poknur (hvítar)', 'Hvítar mineralæðrar', 'Ljós krystall', 'Grøn korn', 'Reyðligur litur'], 'tvikolonna'),
  linjur(3, 'Vel eitt eyðkenni. Hvat kann tað siga okkum um grótið?'),
  ráð('Tá ið tú hevur funnið eyðkennini og skrivað, kanst tú lesa um tey í «Soleiðis las Jarðfríða» aftast í bókini.', 'Síðan')),
mynd(R + 'hjalla-05-kerner-taet-paa.jpg', 'Hjalla, september 2026. Veruligir kjarnar í goymsluni hjá Jarðfeingi. Hvítu blettirnir eru fyltar poknur.', 62),
tala('jf', '»Nú skulu tit hyggja at veruligum steinum. Teir kunnu tit nerta við!«'),
bolkur('Roynd', 'Nú við veruligum steinum',
  ol(['Kenn eftir steininum. Er hann slættur ella grovur? Tungur ella lættur?', 'Hygg við sjóneykuni. Finnur tú poknur, fyltar poknur, ljós krystall, grøn korn, hvítar mineralæðrar ella reyðligan lit?', 'Er steinurin eins innaní og uttaná? Ofta er uttasta lagið brúnt ella ryðlitt, tí grótið er veðrað.', 'Brúkið samanberingarkortini: Hvønn lit hevur grótið? Hvussu nógvar poknur eru? Hvussu stór eru kornini?']),
  ráð('Ger steinin eitt sindur vátan. So síggja tit litirnar betur.'),
  ramma(70, 'Tekna steinin her')),
tala('malli', '»Eg havi eisini poknur og krystall. Kanst tú finna tey á mær?«'),
partur(2, 'Mín steinur', K1),
tala('jf', '»Nú ert tú jarðfrøðingur! Finn ein stein, og vís flokkinum hann.«'),
bolkur('Uppgáva', 'Mín steinur',
  p('Finn ein stein við skúlan ella heima. Hygg væl at honum, og tekna hann.'),
  ramma(75, 'Tekna steinin her'),
  felt('Hvar fann eg steinin?'), felt('Hvat leggi eg merki til við honum?', 2), felt('Hvat undrist eg á?', 2),
  p('Er steinurin hjá tær rundur ella kantutur?'), kross(['Rundur', 'Kantutur', 'Eitt sindur av báðum'], 'linja'),
  ráð('Hygg at steinunum hjá hinum. Finnið tit ein stein við poknum? Ein við ljósum krystallum? Ein reyðan stein? Ein rundan og ein kantutan stein?', 'Tosið saman')),
partur(3, 'Kjarnaboring og tunnil', K1),
tala('jf', '»Vit skulu gera ein tunnil gjøgnum fjallið. Men vit síggja ikki inn í fjallið. Tí bora vit og taka kjarnar upp.«'),
bolkur('Les', 'Tríggjar boringar',
  tvey(mynd(M + 't-fjall-bora.png', 'Fjallið hjá Jarðfríðu við trimum boriholum: B1, B2 og B3.'), mynd(M + 't-kjarnar.png', 'Kjarnarnir úr B1, B2 og B3.')),
  '<div class="litir"><span><i style="background:#5F7A5B"></i>grønt = mold</span><span><i style="background:#7A8086"></i>grátt = basalt</span><span><i style="background:#2E3236"></i>svart = basalt</span><span><i style="background:#A4533A"></i>reytt = royðugrót / bleytari millumløg</span></div>'),
bolkur('Uppgáva', 'Legg kjarnarnar eftir hæddini',
  p('Fjallið er ikki líka høgt allastaðni. Tí byrja kjarnarnir ikki í somu hædd. Á myndini av fjallinum sært tú, í hvørjari hædd hvør boring byrjar.'),
  '<p class="spurn">B1 byrjar í ______ m hædd · B2 í ______ m · B3 í ______ m</p>',
  p('Klipp kjarnarnar út á klippisíðuni aftast í bókini. Legg teir á hæddarmátið, so ovasti endin á hvørjum kjarna liggur í síni hædd. Líma teir fastar.'),
  eyka.haeddarbord(),
  linjur(2, 'Liggur reyða lagið í somu hædd í øllum trimum kjarnunum? Hvat sigur tað okkum um lagið inni í fjallinum?'),
  ráð('Tá ið jarðfrøðingar finna royðugrót í einum kjarna, leita teir eisini eftir sama laginum úti í landslagnum – til dømis í einum hamri ella við eina á.', 'Meira enn reyða lagið')),
bolkur('Uppgáva', 'Hvat er inni í fjallinum?',
  p('Hygg at kjarnunum. Tekna á fjallið niðanfyri, hvussu tú heldur, at løgini halda fram millum boriholini. Brúka litirnar úr kjarnunum.'),
  mynd(M + 't-fjall-bora.png', '', 100, 'tekniflata'),
  linjur(2, 'Hví heldur tú, at løgini liggja soleiðis?'),
  ráð('Tað er sjálv metingin, sum hevur týdning – ikki um hon vísir seg at halda.', 'Minst til')),
bolkur('Uppgáva', 'Samanber – og vel, hvar tunnilin skal ganga',
  p('Tá ið tú hevur teknað tína meting, blaðar tú til «Soleiðis las Jarðfríða» aftast í bókini. Har sært tú fjallið skorið í helvt.'),
  linjur(2, 'Hvat passaði á tíni tekning? Hvat var øðrvísi?'),
  tala('jf', '»Best er, at tunnilin í hesum døminum gongur gjøgnum støðugt grót. Reyða lagið er bleytari og kann krevja meira trygging. Men reyða lagið er ikki tað einasta, sum hevur týdning, tá ið ein tunnil verður gjørdur.«'),
  p('Tekna tunnilin inn á tína tekning av fjallinum.'),
  linjur(2, 'Hvar vilt tú hava tunnilin? Hví?'),
  ráð('Tá ið tú hevur valt, kanst tú síggja, hvat Jarðfríða valdi – aftast í bókini.', 'Síðan')),
mynd(R + 'hjalla-01-kjarnar-hond.jpg', 'Hvør kassi er ein boring. Jarðfrøðingar bora aftur og aftur og samanbera kjarnarnar – júst sum tú gjørdi við B1, B2 og B3.', 62),
bolkur('Les', 'Ein veruligur tunnil: Vestmanna–Kvívík',
  p('Landsverk ætlar at gera ein tunnil millum Vestmanna og Kvívík. Hann verður umleið 4 km langur. Áðrenn tunnilin verður gjørdur, skulu jarðfrøðingar finna út av, hvat er inni í fjallinum. Jarðfeingi hevur kannað tað fyri Landsverk.'),
  p('Jarðfrøðingarnir gjørdu tað sama, sum tú hevur gjørt:'),
  ul(['Tey hugdu at loftmyndum og leitaðu eftir beinum linjum í landslagnum.', 'Tey gingu eftir áum og skrivaðu upp, hvørji løg tey sóu.', 'Tey boraðu og tóku kjarnar upp – á Váli og Frammi í Keldum.', 'Tey samanbóru kjarnarnar við eldri boringar.']),
  mynd(R + 'vt-loftmynd.jpg', 'Loftmynd · Jarðfeingi. Gula strikan vísir, hvar tunnilin skal ganga. Vestmanna er ovast til vinstru, og Kvívík er niðast til høgru.', 78), cls='nýsíða'),
bolkur('Les', 'Eitt lag, sum er lætt at kenna aftur',
  p('Í fjallinum millum Vestmanna og Kvívík er eitt reyðbrúnt lag, sum jarðfrøðingarnir kalla <b>Kvívíkarlagið</b>. Tað er vanliga umleið ein metur tjúkt. Tá ið tey finna tað í fleiri boriholum, vita tey, at tað er sama lagið – júst sum tú gjørdi við reyða laginum í B1, B2 og B3.'),
  mynd(R + 'vt-kvivikarlagid.jpg', 'Stórá í Kvívík · Mynd: Jarðfeingi. Hygg at hamrinum. Kanst tú finna reyðbrúna lagið?', 50),
  p('Lagið liggur ikki heilt flatt. Tað hellir eitt sindur móti eystri.'),
  mynd(R + 'vt-snid.jpg', 'Snið eftir tunnilslinjuni · Jarðfeingi. Soleiðis halda jarðfrøðingarnir, at løgini liggja inni í fjallinum. Báðar svørtu strikurnar eru tunnilin. Strikan, sum er merkt »Kvívík Beds«, er Kvívíkarlagið. Lóðrættu strikurnar eru rivur og gongir. Myndin er á enskum.', 86),
  linjur(2, 'Hvat er líkt fjallinum hjá Jarðfríðu? Hvat er øðrvísi?'), cls='nýsíða'),
bolkur('Les', 'Tvey sløg av basalti',
  p('Vestmannamegin er grótið mest eins: basalt við smáum, ljósum krystallum (feldspatt). Kvívíkarmegin skiftir grótið millum basalt við stórum, ljósum krystallum og basalt við grønum kornum (olivin).'),
  mynd(R + 'vt-feldspatt.jpg', 'Basalt við stórum, ljósum krystallum · Mynd: Jarðfeingi. Blýanturin vísir, hvussu stór tey ljósu kornini eru.', 55),
  linjur(2, 'Hvørji eyðkenni úr 1. parti høvdu tit kunnað funnið í kjarnunum úr fjallinum millum Vestmanna og Kvívík?'),
  linjur(2, 'Hvat kunnu jarðfrøðingarnir ikki vita við vissu, áðrenn tunnilin verður gjørdur?'),
  '<p class="kelda">Kelda, myndir og snið: Turid Madsen, Jarðfeingi: <i>The Vestmanna Tunnel. Geological overview of the Vestmanna–Kvívík area, Streymoy</i>. Gjørd fyri Landsverk.</p>', cls='nýsíða'),
partur(4, 'Tykkara egna fjall', K1),
tala('jf', '»Nú skulu tit sjálv vera jarðfrøðingar! Tit gera eitt fjall úr gandadeiggi. Síðan skal eitt annað par finna fram til, hvat er inni í fjallinum hjá tykkum.«'),
bolkur('Roynd', 'Gerið eitt fjall – tvey og tvey',
  ol(['Gerið 3–4 flatar plátur úr gandadeiggi í ymiskum litum.', 'Leggið pláturnar oman á hvørja aðra. Tað eru løgini í fjallinum hjá tykkum.', 'Formið alt til eitt fjall. Dekkið tað við einum tunnum, grønum lagi, so eingin sær løgini.', 'Setið trý tannsteytarar í fjallið: B1, B2 og B3.', 'Býtið um fjall við eitt annað par.', 'Stingið eitt súgvirør beint niður við B1, snarið eitt sindur, og dragið tað upp. Klippið súgvirørið upp, og leggið kjarnan við síðuna av. Gerið tað sama við B2 og B3.']),
  ráð('Sigið ikki hinum, hvussu fjallið hjá tykkum sær út innaní.', 'Loyndarmál')),
bolkur('Uppgáva', 'Metið – og skerið so fjallið í helvt',
  tvey(ramma(60, 'Okkara meting: soleiðis halda vit, at fjallið sær út innaní'), ramma(60, 'Soleiðis sá tað út, tá ið vit skóru tað í helvt')),
  linjur(2, 'Hvat vísti seg at vera rætt? Hvat var øðrvísi, enn tit væntaðu?'),
  ráð('Tríggjar boringar vísa ikki alt, sum er millum boriholini.', 'Minst til')),
bolkur('Tosið saman', 'Tit hava arbeitt sum jarðfrøðingar!', ul(['Hvat passaði á tekningini? Hvat kom óvart á tykkum?', 'Hví bora jarðfrøðingar, áðrenn teir gera ein tunnil?'])),
bolkur('Uppgáva', 'Hetta havi eg lært',
  linjur(3, 'Hvat hevur tú lært um, hvussu jarðfrøðingar kanna eitt fjall?'),
  linjur(2, 'Hvat undrast tú enn á?'),
  linjur(2, 'Hvat hevði tú spurt ein jarðfrøðing um?')),
]

K2 = 'Gongd 2'
SOGA = [
 ('Grótbræðing', 'Fyri meira enn 50 milliónum árum var eg gløðandi grótbræðing, sum rann út yvir landið. Í mær vóru gassbløðrur og fleiri ymisk mineral – millum annað grøn korn av olivini.'),
 ('Basalt við poknum', 'Eg kólnaði og storknaði til basalt. Har sum gassbløðrurnar vóru, eru nú smá hol, sum kallast poknur.'),
 ('Í fjallinum', 'Fleiri grótløg løgdust oman á meg, og eg gjørdist partur av fjallinum. Vatn seyraði gjøgnum grótið, og mineral úr vatninum settust í nakrar av poknunum og rivunum.'),
 ('Kantutur', 'Vatn frysti í rivunum, og ísurin sprongdi meg leysan úr fjallinum. Ansa tær – eg eri hvassur!'),
 ('Kantutur við skøvum', 'Jøkulsísurin dró meg við sær. Sandur og steinar í ísinum gjørdu skøvur í meg.'),
 ('Eitt sindur avrundaður', 'Nú rulli eg í ánni. Ái! Har fór ein kantur!'),
 ('Avrundaður', 'Hvørja ferð eg stoyti saman við einum øðrum steini, missi eg eitt lítið petti av mær.'),
 ('Næstan rundur', 'Vatnið rullar meg runt og runt. Skøvurnar eru næstan slitnar burtur.'),
 ('Rundur', 'Nú eri eg rundur og liggi í lummanum hjá Jarðfríðu. Soleiðis kann tað hava verið – men er hetta øll søgan?'),
]
soga_html = '<div class="soga">' + ''.join(f'<figure><img src="{M}m-soga-{i+1}.png" alt=""><figcaption><b>{i+1}. {h}</b>»{t}«</figcaption></figure>' for i, (h, t) in enumerate(SOGA)) + '</div>'
random.seed(4)
rod = list(range(6)); random.shuffle(rod)
stein_html = '<div class="steinar">' + ''.join(stein_svg(idx, 'ABCDEF'[i]) for i, idx in enumerate(rod)) + '</div>'
# Fýra ymiskir steinar við hvør sínum sporum – somu tekningar sum á heimasíðuni.
_UT = ' stroke="#1E2326" stroke-width="4" stroke-linejoin="round"'
def _dottar(l): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#5C6369" opacity=".5"/>' for x, y, r in l)
def _strikur(l, op): return '<g stroke="#EDEFE8" stroke-linecap="round" fill="none">' + ''.join(f'<path d="{d}" stroke-width="{w}" opacity="{op}"/>' for d, w in l) + '</g>'
_S = lambda i: SKOP[i][1]
STEINAR4 = [
 (1, f'<path d="{_S(0)}" fill="#7E858B"{_UT}/><path d="M-21 -25 L28 -28 L45 -4 L-4 2 Z" fill="#949BA1"/><path d="M-52 8 L-21 -25 L-4 2 L-18 23 Z" fill="#6B7278"/><path d="M-21 -25 L-4 2 L45 -4 M-4 2 L-18 23" stroke="#1E2326" stroke-width="1.6" fill="none" stroke-linejoin="round"/><path d="{_S(0)}" fill="none"{_UT}/>' + _dottar([(12, -14, 2.2), (8, 14, 2.6), (-30, 4, 2)])),
 (2, f'<path d="{_S(2)}" fill="#7E858B"{_UT}/><path d="M-33 -5 L-9 -25 L23 -16 L32 3 L4 18 L-25 11 Z" fill="#959CA2" stroke="#959CA2" stroke-width="7" stroke-linejoin="round"/>' + _dottar([(-30, 22, 2.2), (26, 22, 2.4)]) + _strikur([('M-28 -3 L14 -17', 2.2), ('M-24 5 L26 -9', 2.4), ('M-14 11 L28 -1', 2), ('M-6 -18 L12 -23', 1.6), ('M-2 16 L18 10', 1.6), ('M-30 3 L-12 -3', 1.4), ('M4 -4 L30 -12', 1.4)], .85)),
 (3, f'<path d="{_S(5)}" fill="#7E858B"{_UT}/>' + _dottar([(-18, -12, 2.8), (10, -16, 2.2), (20, 8, 3), (-8, 14, 2.4), (0, -2, 1.8), (-25, 2, 2)]) + '<path d="M-27 -17 Q-8 -30 16 -25" stroke="#C9CED2" stroke-width="3" stroke-linecap="round" fill="none" opacity=".55"/>'),
 (4, f'<path d="{_S(4)}" fill="#7E858B"{_UT}/>' + _dottar([(-22, -14, 2.4), (18, 10, 2.8), (-10, 16, 2.2), (24, -12, 2)]) + '<path d="M-26 -18 Q-8 -29 14 -25" stroke="#C9CED2" stroke-width="3" stroke-linecap="round" fill="none" opacity=".45"/>' + _strikur([('M-18 -2 L6 -9', 1.6), ('M-6 8 L16 2', 1.4)], .5)),
]
def stein_vid_sporum(nr, svg):
    return (f'<div class="spor"{" style=\"break-before:page\"" if nr == 3 else ""}><svg viewBox="-60 -50 120 100">{svg}</svg><div><b>Steinur {nr}</b>'
            + '<p class="spurn" style="margin:1mm 0 0">Kantarnir eru:</p>' + kross(['hvassir', 'eitt sindur slitnir', 'rundir'], 'linja')
            + '<p class="spurn" style="margin:1mm 0 0">Á flatunum síggi eg:</p>' + kross(['slættar flatur', 'skøvur', 'einki serligt'], 'linja')
            + linjur(2, 'Hvat kann vera hent við steininum? Hvørji spor stuðla tí?')
            + '</div></div>')
spor_html = ''.join(stein_vid_sporum(n, g) for n, g in STEINAR4)

g2 = [kapittul(2, 'Hvaðani kom Malli?', 'Hey, eg eiti Malli. Eg var einaferð partur av einum fjalli – hvassur í kantinum. Nú eri eg rundur og liggi í lummanum hjá Jarðfríðu. Hvat hendi við mær á leiðini?', '#2A6A80', f'<img src="{M}m-soga-9.png" alt="">'),
partur(1, 'Søgan hjá Malla', K2),
bolkur('Les', 'Ferðin hjá Malla', p('Les søguna hjá Malla – frá gløðandi grótbræðing til ein rundan stein.'), soga_html, cls='breiður'),
tala('jf', '»Ein steinur ber spor eftir tí, sum hann hevur verið út fyri. Vit kunnu lesa sporini – men vit kunnu ikki vita alt við vissu.«'),
ráð('Ein steinur kann eisini verða rundur, har hann liggur. Veður og vatn tæra mest í horn og kantar, og so við og við verður steinurin rundur. Tað eitur rundtæring. Aldurnar í fjøruni kunnu eisini gera steinar heilt rundar. Søgan hjá Malla er tí bert ein møgulig søga.', 'Kann søgan vera ein onnur?'),
bolkur('Uppgáva', 'Legg steinarnar í røð',
  p('Hygg at teimum seks steinunum. Skriva bókstavirnar í røð: fyrst tann við flestum kantum, síðst tann rundasta.'),
  stein_html,
  '<div class="rodfelt"><span>flestir kantar</span>' + '<i></i>' * 6 + '<span>rundastur</span></div>',
  linjur(2, 'Hví legði tú steinarnar soleiðis?'),
  ráð('Aftast í bókini sært tú, hvussu Jarðfríða legði steinarnar. Aðrar røðir kunnu eisini vera góðar, um tú kanst grundgeva fyri teimum.', 'Síðan')),
bolkur('Roynd', 'Sukurmolar í krukku',
  p('Steinar kunnu verða rundari, tá ið teir stoyta saman og slitna. Nú skulu tit kanna hetta við sukurmolum.'),
  p('<b>Tit skulu brúka:</b> seks til átta sukurmolar, eina reina krukku við loki, eitt myrkt pappír og eitt ur ella eina telefon at taka tíð.'),
  linjur(1, 'Gitið fyrst: Hvat halda tit fer at henda við sukurmolunum, tá ið tit rista krukkuna?'),
  ol(['Hyggið at einum sukurmola. Teljið kantarnar og hornini. Teknið hann.', 'Leggið hann á pappírið.', 'Leggið hinar sukurmolarnar í krukkuna og setið lokið á.', 'Ristið krukkuna í ein minutt.', 'Takið ein sukurmola upp og leggið hann á pappírið.', 'Ristið krukkuna aftur í ein minutt. Takið ein sukurmola upp hvørja ferð.', 'Samanberið sukurmolarnar. Hvat er hent við hornunum?', 'Hyggið í botnin á krukkuni. Hvat liggur har?']),
  tvey(ramma(24, 'Sukurmolin, áðrenn tit rista'), ramma(24, 'Sukurmolin, sum varð ristur longst')),
  linjur(2, 'Hví verða sukurmolarnir rundari? Hvussu líkist hetta steinum, sum verða skolaðir aftur og fram í fjøruni? Hvat er øðrvísi?'),
  ráð('Sukur er nógv bleytari enn grót. Royndin vísir, hvussu stoytir og slit kunnu broyta skap á einum steini.', 'Gev gætur'),
  ráð('Í krukkuni tekur tað minuttir. Í ánni og í fjøruni tók tað Malla sera langa tíð.', 'Hetta er eitt modell'),
  ráð('Brúkið eina reina krukku og vaskið hendurnar. Etið ikki sukurmolarnar, sum tit hava brúkt í royndini.', 'Til mat')),
partur(2, 'Frostið brýtur grótið', K2),
bolkur('Roynd', 'Latið vatnið frysta í sproytuni',
  tvey(mynd(M + 'm-sproyta.png', 'Oddurin er tættaður við leikleiri, og stempulin er tikin úr.'), ol(['Fyllið eina sproytu uttan nál við køldum vatni og eitt sindur av matliti.', 'Tættið oddin við leikleiri, og takið stempulin úr.', 'Gitið fyrst – setið kross niðanfyri.', 'Mátið vatnssúluna við einari linjal.', 'Setið sproytuna beint upp í frystaran, til vatnið er fryst.', 'Mátið íssúluna.'])),
  p('<b>Gitið fyrst – áðrenn tit máta:</b> Verður íssúlan …'), kross(['longri', 'styttri', 'eins long sum vatnssúlan'], 'linja'),
  '<div class="rokn"><span>Vatnssúlan</span><i></i><span>mm</span><span>Íssúlan</span><i></i><span>mm</span><span>Munurin</span><i></i><span>mm</span></div>',
  ráð('Brúkið ikki glas til vatn, sum skal frysta í einum afturlatnum íláti.', 'Ansið eftir')),
bolkur('Les', 'Frá sproytuni til fjallið',
  '<div class="trý">' + ''.join(f'<figure><img src="{M}m-frost-{i}.png" alt=""><figcaption>{t}</figcaption></figure>' for i, t in [(1, 'Vatn rennur niður í eina rivu.'), (2, 'Vatnið frystir og fyllir meira. Ísurin trýstir – aftur og aftur.'), (3, 'Eitt petti brotnar av.')]) + '</div>',
  linjur(2, 'Hvat kann henda, tá ið vatn frystir inni í eini rivu í grótinum?'),
  linjur(2, 'Hví liggja ofta kantutir steinar undir hamrum?')),
tala('malli', '»Kanska breyt eg meg leysan soleiðis! Jarðfeingi sigur »frostsprongt grót« um grót, sum er brotið niður á henda hátt.«'),
partur(3, 'Spor eftir ísinum', K2),
bolkur('Roynd', 'Gníggið ísin yvir málingina',
  mynd(M + 'm-is-maling.png', 'Eitt málað træpetti og tríggir ísterningar: ein reinur, ein við sandi og ein við grúsi.', 58),
  ol(['Dagin fyri: Koyrið eitt sindur av sandi í nøkur rúm í einum ísterningabakka og grús í onnur. Latið nøkur rúm vera uttan sand og grús. Fyllið øll rúmini við vatni, og setið bakkan í frystaran.', 'Gitið fyrst: Hvat fer at henda við málingini?', 'Gníggið ein reinan ísterning fram og aftur yvir málaða træpettið. Koma skøvur í málingina?', 'Takið ein ísterning, har sandur er frystur inn í ísin, og gníggið hann sama veg.', 'Roynið eisini ein ísterning, har grús er fryst inn í ísin.', 'Kannið málingina við sjóneykuni.']),
  ramma(26, 'Tekna skøvurnar, tú sært'),
  linjur(2, 'Var tað ísurin sjálvur ella tilfarið í honum, sum gjørdi skøvurnar?'),
  ráð('Brúkið klút ella vøtt um ísterningin, so verða hendurnar ikki ov kaldar.')),
bolkur('Roynd', 'Látið ísin skríða oman brekkuna',
  mynd(M + 'm-brekka.png', 'Brekkan: ein djúpur bakki, sum stendur á skák á einari ella tveimum bókum.', 70),
  ol(['Dagin fyri: Fyllið eina plastdós við vatni, sandi og smásteinum, og setið hana í frystaran.', 'Oysið sand og smásteinar í ein djúpan bakka, og leggið hann á skák á bókum.', 'Gitið fyrst: Hvat halda tit fer at henda? Teknið brekkuna, áðrenn tit byrja.', 'Leggið ísklumpin ovast, og skumpið hann varliga oman brekkuna. Hyggið eftir, hvat hann skumpar undan sær, og hvat hann dregur við sær.', 'Latið ísin liggja niðast, til hann er bráðnaður.', 'Teknið brekkuna aftur.']),
  tvey(ramma(30, 'Brekkan áðrenn'), ramma(30, 'Brekkan aftaná')),
  linjur(2, 'Hvar liggur sandurin nú? Og hvar liggja steinarnir? Gittu tit rætt frammanundan?'),
  tala('jf', '»Tað, sum liggur eftir, tá ið ísurin er bráðnaður, eitur morena: blandað, leyst tilfar – grót, sandur og leirur – sum jøkulsísur hevur flutt við sær og lagt frá sær.«')),
bolkur('Uppgáva', 'Frost, ísur ella vatn?', p('Hygg væl at hvørjum steini – fyrst at kantunum og síðan at flatunum. Set kross við tað, tú sært. Skriva síðan, hvat kann vera hent við steininum, og hvørji spor stuðla tí.'), spor_html,
  ráð('Ein rundur steinur ella ein skøva er ikki í sjálvum sær prógv. Hvassir kantar vísa, at vatn ikki hevur rullað steinin. Frost kann spreingja ein stein leysan, men tað ger ikki skøvur. Hygg eftir fleiri sporum.', 'Minst til'),
  ráð('Tá ið tú hevur skrivað um allar fýra steinarnar, kanst tú síggja, hvussu Jarðfríða las teir – aftast í bókini.', 'Síðan')),
partur(4, 'Søgan hjá tínum steini', K2),
bolkur('Úti', 'Áðrenn tit fara út',
  tvey(p('<b>Takið við tykkum:</b>') + ul(['bókina og ein blýant', 'eina sjóneyku', 'ein posa til steinin, tú vilt hava heim við']), linjur(3, 'Gitið fyrst: Hvørjar steinar finna tit – kantutar, rundar ella steinar við skøvum?')),
  ráð('Ansið væl eftir sjónum, ánni og ferðsluni. Steinar í fjøruni kunnu vera hálir.', 'Trygd')),
bolkur('Úti', 'Lesið sporini á trimum steinum',
  '<table class="spor-talva"><thead><tr><th></th><th>Steinur 1</th><th>Steinur 2</th><th>Steinur 3</th></tr></thead><tbody>' +
  ''.join(f'<tr><th>{r}</th><td></td><td></td><td></td></tr>' for r in ['Hvussu eru kantarnir?', 'Hvat sært tú á flatunum?', 'Onnur spor (poknur, krystall …)', 'Hvar lá hann?', 'Hvat kann vera hent? Hví heldur tú tað?']) + '</tbody></table>'),
bolkur('Úti', 'Hyggið eisini at landslagnum', p('Set kross við tað, sum tit síggja nærhendis:'),
  kross(['Kantutir steinar undir einum hamri', 'Ein dalur við skapi sum eitt U', 'Ein dalur við skapi sum eitt V', 'Rundir steinar í fjøruni ella í ánni', 'Skøvur í føstum gróti'])),
bolkur('Uppgáva', 'Grótkortið hjá mær',
  '<div class="grotkort"><div class="gk-hovd"><span>Okkara grótsavn</span><span>nr. ____</span></div>' + ramma(62, 'Tekna steinin – bert tað, tú veruliga sært') + felt('Steinurin eitur') + felt('Eg fann hann') + '<p class="spurn">Hvat kann vera hent við steininum?</p>' + kross(['Frost', 'Ísur', 'Vatn', 'Tæring', 'Eg veit ikki enn'], 'linja') + felt('Eg eiti') + '</div>'),
bolkur('Tosið saman', 'Tit hava lisið søguna hjá einum steini!', ul(['Hvat helt tú fyrst – og hvat heldur tú nú?', 'Hygg aftur at tínum steini. Hvørji spor stuðla tíni søgu um steinin? Hvat hóskar ikki?', 'Hvør steinur hevur týðilig spor eftir slit?', 'Er nakað um ferðina hjá steininum, sum tit ikki kunnu vita við vissu?'])),
bolkur('Uppgáva', 'Hetta havi eg lært',
  linjur(3, 'Hvat hevur tú lært um, hvussu steinar kunnu brotna, flyta seg og slitna?'),
  linjur(2, 'Hvat undrast tú enn á?'),
  linjur(2, 'Hvat hevði tú spurt ein jarðfrøðing um?')),
]

STAVRAD = 'aábcdðeéfghiíjklmnoópqrstuúvwxyýzæø'
ord = sorted(ORD, key=lambda x: [STAVRAD.find(c) for c in x[0].lower()])
ordalisti = '<section class="ordalisti"><header class="partur"><span>Aftast í bókini</span><h2>Orðalisti</h2></header><dl>' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in ord) + '</dl></section>'

# ---------- aftast: Soleiðis las Jarðfríða ----------
def _ávaring(hvar): return f'<p class="ávaring"><b>Hygg ikki her</b>, fyrr enn tú hevur gjørt uppgávuna: {hvar}</p>'
_røð = ''.join(b for _, b in sorted((idx, 'ABCDEF'[i]) for i, idx in enumerate(rod)))
_EYÐ = [('Poknur (smá hol)', 'Tey smáu holini eru eftir gassbløðrum í grótbræðingini. Tá ið grótbræðingin storknaði, vóru holini eftir í grótinum.'),
        ('Fyltar poknur', 'Hesi holini eru fylt við mineralum. Vatn hevur seyrað gjøgnum grótið, og mineral eru úrskild inni í holunum.'),
        ('Hvítar mineralæðrar', 'Ein hvít mineralæðr er ein riva ella sprunga, sum seinni er fylt við mineralum. Rivur og sprungur kunnu ávirka, hvussu støðugt grótið er.'),
        ('Ljós krystall', 'Tey ljósu krystallini eru ofta feldspatt. Krystallini vórðu til, meðan grótbræðingin kólnaði og storknaði.'),
        ('Grøn korn', 'Tey grønu kornini kunnu vera olivin. Olivin er eitt av fleiri mineralum í basaltinum.'),
        ('Reyðligur litur', 'Reyðligi liturin kann benda á veðrað grót ella royðugrót. Men reytt er ikki altíð royðugrót.')]
svarsidur = ('<section class="svarsidur"><header class="partur"><span>Aftast í bókini</span><h2>Soleiðis las Jarðfríða</h2></header>'
 + tala('jf', '»Her sært tú, hvat eg sá. Tað er ikki einasta rætta svarið. Sást tú nakað annað, kann tað vera líka gott – um tú kanst vísa á sporini.«')
 + bolkur('Les', 'Seks eyðkenni í kjarnanum', _ávaring('Gongd 1 · Partur 1 · Finn seks eyðkenni í kjarnanum'),
     '<dl class="eydkenni">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in _EYÐ) + '</dl>')
 + bolkur('Les', 'Kjarnarnir eftir hæddini', _ávaring('Gongd 1 · Partur 3 · Legg kjarnarnar eftir hæddini'),
     p('B1 byrjar í 300 m hædd, B2 í 450 m og B3 í 350 m.'), eyka.haeddarbord(True),
     p('Reytt er í øllum trimum kjarnunum, men ikki í somu hædd. Við B1 liggur reyða lagið í umleið 200 m hædd. Við B2 og B3 liggur tað í umleið 275 m hædd. Lagið hallar sostatt inni í fjallinum.'), cls='nýsíða')
 + bolkur('Les', 'Fjallið skorið í helvt', _ávaring('Gongd 1 · Partur 3 · Hvat er inni í fjallinum?'),
     '<figure class="mynd">' + eyka.fjall_svg() + '<figcaption>Soleiðis sær fjallið hjá Jarðfríðu út innaní. Samanber við tína tekning.</figcaption></figure>',
     ráð('Tríggjar boringar vísa ikki alt, sum er millum boriholini. Tí er tað ikki løgið, um tín tekning er øðrvísi.', 'Minst til'))
 + bolkur('Les', 'Tunnilin hjá Jarðfríðu', _ávaring('Gongd 1 · Partur 3 · Vel, hvar tunnilin skal ganga'),
     '<figure class="mynd">' + eyka.fjall_svg(2.5) + '<figcaption>Her gongur tunnilin gjøgnum gráa basaltið niðanfyri reyða lagið alla leiðina.</figcaption></figure>',
     p('Jarðfríða valdi at lata tunnilin ganga gjøgnum støðugt grót. Hon vildi ikki hava hann gjøgnum reyða, bleytara lagið, og heldur ikki heilt uppi í tindinum á fjallinum.'),
     ráð('Hetta er ein loysn í einfaldaða modellinum hjá Jarðfríðu. Tá ið veruligir tunlar verða gjørdir, kanna jarðfrøðingar eisini rivur, veik løg og vatn í fjallinum.', 'Gev gætur'), cls='nýsíða')
 + bolkur('Les', 'Steinarnir í røð', _ávaring('Gongd 2 · Partur 1 · Legg steinarnar í røð'),
     p(f'Jarðfríða legði steinarnar soleiðis: <b>{" – ".join(_røð)}</b>. Fyrst tann við flestum kantum, síðst tann rundasta.'),
     p('Aðrar røðir kunnu eisini vera góðar, um tú kanst grundgeva fyri teimum.'), cls='nýsíða')
 + bolkur('Les', 'Frostið, ísurin og sandurin', _ávaring('Gongd 2 · Partur 2 og 3 · royndirnar'),
     p('<b>Sproytan:</b> Vatn fyllir meira, tá ið tað frystir. Tí verður íssúlan longri enn vatnssúlan. Frystir vatn í eini rivu í grótinum, kann ísurin trýsta grótið sundur.'),
     p('<b>Ísterningarnir:</b> Reini ísurin skavar næstan einki. Tá ið sandur ella grús situr fast í ísinum, koma skøvur í málingina.'),
     p('<b>Brekkan:</b> Ísklumpurin flytur sand og steinar við sær. Tá ið ísurin bráðnar, verður tilfarið liggjandi. Tað eitur morena.'),
     ráð('Fingu tit eitt annað úrslit? Skrivið, hvat tit sóu, og tosið um, hví tað kann vera øðrvísi.', 'Minst til'))
 + bolkur('Les', 'Frost, ísur ella vatn?', _ávaring('Gongd 2 · Partur 3 · Frost, ísur ella vatn?'),
     p('Reyðgulu strikurnar vísa, hvar Jarðfríða hugdi.'),
     ''.join(f'<div class="spor svar-steinur"><svg viewBox="-60 -50 120 100">{STEINAR4[nr - 1][1]}{hev}</svg><div><b>Steinur {nr}</b><p>{t}</p></div></div>' for nr, hev, t in eyka.lesnadur(SKOP)),
     ráð('Eitt spor er ein ábending, ikki eitt prógv. Ísskøvur eru torførar at finna, so tað er ikki løgið, um tú ikki finnur tær á tínum egnu steinum.', 'Minst til'), cls='nýsíða')
 + '</section>')

# Klippisíðan skal vera ein odda síða, so baksíðan er tóm. Tí stendur ein notusíða framman fyri.
notusida = '<section class="klippisida"><header class="partur"><span>Mínar notur</span><h2>Notur og tekningar</h2></header>' + ramma(225, 'Her kanst tú skriva og tekna') + '</section>'

klippisida = ('<section class="klippisida"><header class="partur"><span>Klippisíða</span><h2>Kjarnarnir úr B1, B2 og B3</h2></header>'
 + p('Klipp kjarnarnar út eftir prikkutu strikunum. Legg teir á hæddarmátið í Gongd 1 · Partur 3.')
 + eyka.klippikjarnar()
 + ráð('Henda síðan skal prentast einsíðað, so einki fer fyri skeytið, tá ið kjarnarnir verða kliptir út.', 'Til læraran')
 + '</section>')

CSS = open(os.path.join(BOK, 'bok.css'), encoding='utf-8').read()
def html_bok(vid_notusidu):
    return f'''<!doctype html><html lang="fo"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Jarðfrøði við Jarðfríðu – næmingabók</title><link rel="stylesheet" href="../skriftir.css"><style>{CSS}</style></head><body>
{SPRITE}
{forsida}{inngangur}
{''.join(g1)}{''.join(g2)}{svarsidur}{ordalisti}{notusida if vid_notusidu else ''}{klippisida}
</body></html>'''

from playwright.sync_api import sync_playwright
from pypdf import PdfReader
PDF = os.path.join(ROT, 'pdf', 'naemingabok.pdf')
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page()
    fot = '<div style="width:100%;font:8px Helvetica,Arial,sans-serif;color:#777;padding:0 14mm;display:flex;justify-content:space-between"><span>Jarðfrøði við Jarðfríðu · Næmingabók</span><span class="pageNumber"></span></div>'
    # Klippisíðan er seinasta síðan. Hon skal vera ein odda síða, so baksíðan er tóm.
    # Er síðutalið javnt, verður ein notusíða sett framman fyri hana.
    for vid_notusidu in (False, True):
        open(os.path.join(BOK, 'index.html'), 'w', encoding='utf-8').write(html_bok(vid_notusidu))
        pg.goto(BASE + '/naemingabok/', wait_until='load'); pg.wait_for_timeout(1200)
        pg.pdf(path=PDF, format='A4', print_background=True, prefer_css_page_size=True,
               display_header_footer=True, header_template='<span></span>', footer_template=fot)
        sidur = len(PdfReader(PDF).pages)
        if sidur % 2 == 1: break
    b.close()
print('html ok · pdf ok ·', sidur, 'síður', '· við notusíðu' if vid_notusidu else '')
