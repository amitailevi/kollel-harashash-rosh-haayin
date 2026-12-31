# python3 tools/build-stories.py  ->  midrashiya/sipurim.html
import html,sys,os
sys.path.insert(0,os.path.dirname(__file__));sys.dont_write_bytecode=True
from stories import GROUPS
E=html.escape
K='stroke="#12213f" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
def g(x): return f'<g {K} fill="none">{x}</g>'
G,C,B,R,N,W,S='#f3b93a','#fff7e3','#1272dc','#c8480f','#04245c','#ffffff','#e5d3a4'
ICON={
'star':f'<path fill="{G}" d="M50 14l9 22 24 2-18 16 6 23-21-13-21 13 6-23-18-16 24-2z"/><circle fill="{C}" cx="22" cy="24" r="4"/><circle fill="{C}" cx="80" cy="74" r="4"/>',
'lamp':f'<path fill="{G}" d="M50 14c10 12 12 18 12 24a12 12 0 0 1-24 0c0-6 2-12 12-24z"/><path fill="{C}" d="M36 52h28v26H36z"/><path fill="{R}" d="M26 78h48v8H26z"/>',
'window':f'<path fill="{S}" d="M22 86V42a28 28 0 0 1 56 0v44z"/><path fill="{N}" d="M31 78V43a19 19 0 0 1 38 0v35z"/><path d="M50 25v53M31 52h38" stroke="{S}"/><path fill="{G}" d="M60 34a7 7 0 1 0 4 11 9 9 0 0 1-4-11z" stroke-width="2"/>',
'flame':f'<path fill="{R}" d="M50 10c6 16 24 24 24 46a24 24 0 0 1-48 0c0-12 8-16 10-26 6 4 8 8 8 12 6-8 8-18 6-32z"/><path fill="{G}" d="M50 48c8 8 12 14 12 20a12 12 0 0 1-24 0c0-6 6-10 12-20z"/>',
'horseshoe':f'<path fill="{B}" d="M24 20h15v28a11 11 0 0 0 22 0V20h15v30a26 26 0 0 1-52 0z" transform="translate(0 6)"/><path fill="{G}" d="M22 20h19v12H22zM59 20h19v12H59z"/><path d="M34 60l1 0M43 73l1 0M57 73l1 0M66 60l1 0" stroke="{C}" stroke-width="6"/>',
'broom':f'<path d="M66 12L46 54" stroke-width="7"/><path fill="{G}" d="M34 50l24 12-4 26c-14 2-26-4-32-14z"/><path d="M38 60l-7 20M46 64l-4 22"/><path fill="{C}" d="M66 62h18v12a9 9 0 0 1-18 0zM84 65h6v7h-6"/>',
'note':f'<path fill="{B}" d="M14 30c14-6 26-4 36 4 10-8 22-10 36-4v50c-14-6-26-4-36 4-10-8-22-10-36-4z"/><path fill="{C}" d="M20 34c11-4 21-2 30 6 9-8 19-10 30-6v38c-11-4-21-2-30 5-9-7-19-9-30-5z"/><path d="M50 40v37"/><path fill="{G}" d="M56 12h22v34H56z" transform="rotate(8 67 29)"/><path d="M63 22l10 1M62 30l10 1" stroke-width="3"/>',
'halva':f'<path fill="{S}" d="M18 44l32-14 32 14v28L50 86 18 72z"/><path fill="{C}" d="M18 44l32 14 32-14-32-14z"/><path d="M50 58v28"/><path fill="{G}" d="M42 14c6 4 10 4 16 0l-3 16h-10z"/><path d="M28 56l8 4M62 62l10-5" stroke-width="3"/>',
'chair':f'<path fill="{G}" d="M28 14h44v40H28z"/><path fill="{R}" d="M36 22h28v24H36z"/><path fill="{G}" d="M22 54h56v12H22z"/><path d="M28 66v22M72 66v22" stroke-width="7"/>',
'shoes':f'<path fill="{R}" d="M14 34h18c2 14 14 18 26 20 4 1 6 6 5 12H14z"/><path fill="{N}" d="M12 66h52v7H12z"/><path fill="{R}" d="M36 50h16c2 12 12 16 26 18 5 1 7 5 6 11H36z"/><path fill="{N}" d="M34 79h52v7H34z"/><path fill="{C}" d="M76 16l0 14M69 23h14M71 18l10 10M81 18L71 28" stroke="{C}" stroke-width="3"/>',
'ring':'<circle cx="50" cy="50" r="28"/>'+''.join(f'<circle fill="{[G,C,B,R][i%4]}" cx="{50+28*__import__("math").cos(i*3.14159/6):.1f}" cy="{50+28*__import__("math").sin(i*3.14159/6):.1f}" r="7.5" stroke-width="3"/>' for i in range(12)),
'three':''.join(f'<path fill="{C}" d="M{x} {y}h14v{86-y}h-14z"/><path fill="{G}" d="M{x+7} {y-26}c7 9 8 13 8 16a8 8 0 0 1-16 0c0-3 1-7 8-16z"/>' for x,y in ((18,52),(43,42),(68,52))),
'kotel':f'<path fill="{S}" d="M12 36h76v50H12z"/><path d="M12 53h76M12 70h76M36 36v17M64 36v17M24 53v17M50 53v17M76 53v17M38 70v16M66 70v16"/><path fill="{G}" d="M72 10a11 11 0 1 0 8 18 14 14 0 0 1-8-18z"/><path fill="#3f8f3a" d="M22 53c-2-9 4-12 8-9 3-5 10-1 8 9z" stroke-width="3"/>',
'bars':f'<path fill="{S}" d="M16 14h68v72H16z"/><path fill="{N}" d="M26 24h48v52H26z"/><path d="M38 24v52M50 24v52M62 24v52" stroke="{G}" stroke-width="5"/><path d="M26 50h48" stroke="{G}" stroke-width="5"/>',
'sun':f'<path d="M50 8v12M50 80v12M8 50h12M80 50h12M20 20l9 9M71 71l9 9M80 20l-9 9M29 71l-9 9"/><circle fill="{G}" cx="50" cy="50" r="22"/><path fill="{R}" d="M50 63c-16-10-13-21-6-21 4 0 6 4 6 4s2-4 6-4c7 0 10 11-6 21z" stroke-width="3"/>',
'letter':f'<path fill="{C}" d="M12 26h76v52H12z"/><path d="M12 28l38 30 38-30M12 78l28-28M88 78L60 50"/><circle fill="{R}" cx="50" cy="62" r="9"/>',
'mountain':f'<path fill="{G}" d="M50 14a13 13 0 1 1-.1 0z" transform="translate(16 2)"/><path fill="#8a9a4a" d="M6 84c14-30 24-42 36-42 14 0 34 20 52 42z"/><path fill="#5f7a35" d="M22 66m-8 0a8 7 0 1 0 16 0 8 7 0 1 0-16 0M46 60m-8 0a8 7 0 1 0 16 0 8 7 0 1 0-16 0M70 74m-7 0a7 6 0 1 0 14 0 7 6 0 1 0-14 0" stroke-width="3"/><path d="M22 73v9M46 67v12"/>',
}
cards=[];n=0
for title,L in GROUPS:
    cards.append(f'<section class="chap wrap"><h2>{E(title)}</h2><div class="cards">')
    for x in L:
        n+=1
        cards.append(f'''<article class="card" id="{x['id']}">
<svg viewBox="0 0 100 100" aria-hidden="true">{g(ICON[x['icon']])}</svg>
<div class="txt"><h3>{E(x['t'])}</h3><span class="kind">{x['k']}</span>
{''.join(f'<p>{E(p)}</p>' for p in x['p'])}
<p class="ask"><b>שאלה לשולחן:</b> {E(x['q'])}</p>
<p class="src">מקור: {E(x['s'])}</p></div>
</article>''')
    cards.append('</div></section>')
home=open('midrashiya/index.html').read()
foot=home[home.index('<footer>'):home.index('</footer>')+9]
page=f'''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>סיפורי הרש״ש | מדרשיית הרש״ש</title>
<meta name="description" content="{n} סיפורים קטנים על רבי שלום שרעבי, הרש״ש. לכל סיפור מקור ושאלה לשולחן השבת.">
<meta name="theme-color" content="#04245c">
<meta property="og:type" content="website">
<meta property="og:title" content="סיפורי הרש״ש">
<meta property="og:description" content="{n} סיפורים קטנים לשולחן השבת">
<meta property="og:url" content="https://harashash.web.app/sipurim">
<meta property="og:image" content="https://harashash.web.app/img/share.jpg">
<link rel="icon" href="img/icon.png">
<link rel="apple-touch-icon" href="img/icon.png">
<link rel="preload" href="fonts/frank.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
</head>
<body class="stories">
<header class="hero">
  <div class="top wrap"><span>בס״ד</span><span id="today"></span></div>
  <nav class="tabs wrap" aria-label="עמודים"><a href="/">ראשי</a><a href="sipurim" aria-current="page">סיפורי הרש״ש</a></nav>
  <div class="wrap hero-in">
    <div class="say">
      <h1>סיפורי <br>הרש״ש</h1>
      <p class="lead">{n} סיפורים קטנים על רבי שלום שרעבי</p>
      <p class="sub">הוא בא מתימן, עבד כמשרת בישיבה, ונעשה ראש המקובלים בירושלים.</p>
    </div>
    <img class="mori" src="img/harashash.webp" width="880" height="880" alt="הציור של מדרשיית הרש״ש: חכם תימני מחייך עם ספר ביד">
  </div>
</header>
<main>
<dl class="wrap key">
  <div><dt class="kind">כתוב</dt><dd>מופיע בספר או במסמך</dd></div>
  <div><dt class="kind">מסורת</dt><dd>סיפרו אותו מדור לדור</dd></div>
  <div><dt class="kind">אגדה</dt><dd>סיפור עממי. יפה, אבל אין לו הוכחה</dd></div>
</dl>
{chr(10).join(cards)}
<p class="wrap end">את הסיפורים כתבנו במילים שלנו. הציור הוא ציור שלנו, ולא תמונה אמיתית של הרש״ש.</p>
</main>
{foot}
<script src="page.js"></script>
</body>
</html>
'''
open('midrashiya/sipurim.html','w').write(page);print(n)
