# Builds the static preview pages. Run: python3 _src/build.py  (from repo root)
import os,re
R=os.path.dirname(os.path.abspath(__file__))
def part(n): return open(os.path.join(R,'parts_%s.html'%n),encoding='utf-8').read()
NAV=[('shop.html','חנות'),('cups.html','כוסות'),('how.html','איך מכינים'),('business.html','לעסקים ואירועים'),('story.html','הסיפור'),('contact.html','צרו קשר')]
def nav(active):
    return ''.join('<a href="%s"%s>%s</a>'%(h,' aria-current="page"' if h==active else '',t) for h,t in NAV)
LAYOUT='''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="canonical" href="https://heshek.coffee/{fn}">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="חשק">
<meta property="og:locale" content="he_IL">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://heshek.coffee/{fn}">
<meta property="og:image" content="https://heshek.coffee/img/og-logo.jpg">
<meta name="twitter:card" content="summary_large_image">
{ld}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Suez+One&family=Assistant:wght@400;600;700&family=Karantina:wght@700&display=swap">
<link rel="stylesheet" href="style.css?v={ver}">
</head>
<body>
<div class="wrap">


<a class="skip" href="#top">דילוג לתוכן הראשי</a>
<header>
  <div class="in">
    <div class="hdr-start">
      <button class="menu-btn" id="menuBtn" type="button" aria-expanded="false" aria-controls="mnav" aria-label="תפריט"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path d="M3 7h18M3 12h18M3 17h18" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" fill="none"/></svg></button>
      <nav aria-label="ראשי">{nav}</nav>
    </div>
    <a class="logo" href="index.html" aria-label="חשק, חברה של קפה, לעמוד הבית"><img src="img/logo.svg" alt="חשק, חברה של קפה"></a>
    <div class="hdr-end">
      <button class="cart" id="cart" type="button" aria-label="סל קניות"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path d="M5 8h14l-1.2 11.2a1 1 0 0 1-1 .8H7.2a1 1 0 0 1-1-.8L5 8z" stroke="currentColor" stroke-width="1.8" fill="none" stroke-linejoin="round"/><path d="M9 10V7a3 3 0 0 1 6 0v3" stroke="currentColor" stroke-width="1.8" fill="none" stroke-linecap="round"/></svg><span id="count" class="badge">0</span></button>
    </div>
  </div>
  <div id="mnav" hidden><div class="in">{nav}</div></div>
  <nav class="chips" aria-label="קיצורי דרך"><div class="track">{chips}</div></nav>
</header>

<main id="top" tabindex="-1">
{body}
</main>

<footer>
  <div class="in">
    <a class="logo" href="index.html"><img src="img/logo.svg" alt="חשק, חברה של קפה"></a>
    <nav aria-label="תחתון">{fnav}<a href="terms.html">תקנון</a><a href="shipping.html">משלוחים והחזרות</a><a href="privacy.html">פרטיות</a><a href="accessibility.html">הצהרת נגישות</a><a href="https://www.instagram.com/heshek.coffee/" target="_blank" rel="noopener">אינסטגרם</a></nav>
    <small>ברד אנד ברקפסט בע״מ · ח.פ. 513969154 · ז׳בוטינסקי 3, רעננה</small>
  </div>
</footer>

</div>
<script src="cart.js?v={ver}"></script>
<script src="site.js?v={ver}"></script>
</body>
</html>
'''
import hashlib,os,sys
sys.path.insert(0,R)
from ld import ORG,CUPS,SHOP
_R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VER=hashlib.md5((open(os.path.join(_R,'style.css'),'rb').read()+open(os.path.join(_R,'site.js'),'rb').read()+open(os.path.join(_R,'cart.js'),'rb').read())).hexdigest()[:8]

def chips(active):
    L=[('shop.html','דריפ באגז')]+[x for x in NAV if x[0]!='shop.html']
    return ''.join('<a href="%s"%s>%s</a>'%(h,' aria-current="page"' if h==active else '',t) for h,t in L)

def page(fn,title,desc,body,active=None,ld=''):
    html=LAYOUT.format(ld=ld,fn='' if fn=='index.html' else fn,title=title,desc=desc,body=body,nav=nav(active),fnav=nav(None),chips=chips(active),ver=VER)
    open(os.path.join(R,'..',fn),'w',encoding='utf-8').write(html)

def L(s):  # in-page anchors -> pages
    return (s.replace('href="#shop"','href="shop.html"').replace('href="#how"','href="how.html"')
             .replace('href="#biz"','href="business.html"').replace('href="#story"','href="story.html"'))

hero=L(part('hero'))
shop=part('shop')
cards=re.findall(r'<article data-cat.*?</article>',shop,re.S)
# product links
cards_c=cards
cups=part('cups'); how=part('how'); where=part('where'); biz=part('biz'); story=part('story'); insta=part('insta')

# ---------- home ----------
home_shop=shop.replace('<div class="grid">','<div class="grid rail">').replace('</div>\n  </div>\n</section>','</div>\n    <p class="more"><a class="btn alt" href="shop.html">לכל המוצרים</a></p>\n  </div>\n</section>')
home_how=how.replace('</div>\n    <div class="steps">','</div>\n    <div class="panel comicpanel"><span class="todo pin">איור AI, לגרסה סופית</span><img src="img/comic.jpg" alt="קומיקס: קורעים, תולים, מוזגים, בלי דרמה" loading="lazy"></div>\n    <div class="steps">',1).replace('<p class="note">בכל שקית 12 גרם קפה.</p>','<p class="more"><a class="btn alt" href="how.html">עוד על ההכנה</a></p>')
ticker=re.search(r'<div class="ticker".*?</div></div>',biz,re.S).group(0)
floaty=re.search(r'<div class="ph floaty">.*?</div>',biz,re.S).group(0)
leadform=re.search(r'    <form id="bizform".*?</form>',biz,re.S).group(0)
home_biz=ticker+'''

<section id="biz" class="biz">
  <div class="in">
    <div class="head">
      <h2>דריפ באגז עם המותג שלכם</h2>
      <p>לחברות, לאירועים ולמתנות, עם הקפה שלנו. ולבתי קלייה ובתי קפה, עם הקפה שלהם.</p>
    </div>
    <div class="cols">
      <div>'''+floaty+'''</div>
      <div>
        <div class="proof"><p>ל<b>Wix</b> השקנו דריפ באגז עם הלוגו שלהם, בשלושה סוגי קפה סינגל (קפה חד־זני), שנארזו במיוחד בשבילם ליום הקפה הבינלאומי. מאז אפשר לקנות אותם גם ב־Deli שלהם.</p><p>וב<b>יקב רמות נפתלי</b> מוכרים למבקרים שקיות עם המותג של היקב, בסוף סיור היין.</p></div>
        <div class="works" aria-label="עבודות שעשינו"><figure><img src="img/works/wix-cafe.jpg" alt="דריפ באג ממותג WIX CAFE" loading="lazy"><figcaption>Wix</figcaption></figure><figure><img src="img/works/ramot-naftaly.jpg" alt="דריפ באג ממותג של יקב רמות נפתלי" loading="lazy"><figcaption>יקב רמות נפתלי</figcaption></figure></div>
        <div class="event">
          <h3>יש לכם אירוע?</h3>
          <p>חתונה, כנס או מתנה לעובדים. דריפ באגז עם העיצוב שלכם.</p>
        </div>
        <p class="fits-label">מתאים ל:</p>
        <ul class="fits"><li>בתי קפה</li><li>בתי קלייה</li><li>מטבחונים במשרד</li><li>צימרים</li><li>חתונות</li><li>כנסים</li><li>מתנות לעובדים</li></ul>
        <p class="more"><a class="btn alt" href="business.html">לפרטים והצעת מחיר</a></p>
      </div>
    </div>
'''+leadform+'''
  </div>
</section>'''
home_story='''<section id="story" class="story">
  <div class="in cols">
    <div class="panel"><span class="todo pin">תמונה: ידיים אורזות, או איור שלך</span><img src="img/hug.jpg" alt="איור: בחורה מחבקת כוס קפה ענקית"></div>
    <div>
      <div class="head" style="margin-bottom:16px"><h2>חברה של קפה</h2></div>
      <div class="prose">
        <p class="big">חשק נולד מתוך ברד אנד ברקפסט, כדי לתת לקפה שם משלו ולקחת אותו גם מעבר לבית הקפה.</p>
        <p>קפה מבתי קלייה בארץ, בדריפ באג אישי שקל להכין איפה שבא לכם.</p>
      </div>
      <p class="more"><a class="btn alt" href="story.html">לסיפור המלא</a></p>
    </div>
  </div>
</section>'''
home_cups='''<section class="vidhero light" aria-label="כוסות Fressko">
  <video autoplay muted loop playsinline preload="metadata" poster="img/cups/cups-poster.jpg"><source src="img/cups/cups-loop.webm" type="video/webm"><source src="img/cups/cups-loop.mp4" type="video/mp4"></video>
  <div class="veil"></div>
  <div class="in">
    <div class="label">חדש בחשק</div>
    <h2>כוסות Fressko</h2>
    <p>ציפוי קרמי בפנים. שני גדלים, 10 צבעים.</p>
    <p class="vcap" aria-hidden="true"><span></span></p>
    <div class="btns"><a class="btn" href="cups.html#bino">Bino · 230 מ״ל</a><a class="btn alt" href="cups.html#camino">Camino · 340 מ״ל</a></div>
  </div>
</section>'''
page('index.html','חשק | חברה של קפה','דריפ באגז, קפה טרי, כוסות של Fressko',
     '\n\n'.join([hero,home_shop,home_cups,home_how,where,home_biz,home_story,insta]),ld=ORG)

# ---------- shop ----------
page('shop.html','דריפ באגז, פולי קפה ומאצ׳ה | חשק','דריפ באגז, פולי קפה 250 גרם מבתי קלייה בישראל, קפה טורקי ומאצ׳ה.','''<div class="pagehead sun"><div class="in">
  <div class="label">חנות</div>
  <h1>קפה</h1>
  <p>דריפ באגז, פולי קפה, קפה טורקי ומאצ׳ה.</p>
</div></div>
<section><div class="in">
  <div class="chips" role="group" aria-label="סינון">
    <button class="chip" type="button" data-filter="all" aria-pressed="true">הכול</button>
    <button class="chip" type="button" data-filter="drip" aria-pressed="false">דריפ באגז</button>
    <button class="chip" type="button" data-filter="beans" aria-pressed="false">פולי קפה</button>
    <button class="chip" type="button" data-filter="ground" aria-pressed="false">קפה טורקי</button>
    <button class="chip" type="button" data-filter="matcha" aria-pressed="false">מאצ׳ה</button>
    <button class="chip" type="button" data-filter="soon" aria-pressed="false">בקרוב</button>
  </div>
  <div class="grid">
'''+'\n'.join(cards_c)+'''
  </div>
</div></section>''','shop.html',ld=SHOP)

# ---------- product ----------
page('product.html','אינדונזיה | חשק','דריפ באגז אינדונזיה של חשק.','''<section><div class="in">
  <p class="crumbs"><a href="shop.html">חנות</a> / דריפ באגז / אינדונזיה</p>
  <div class="product" style="margin-top:16px">
    <div class="gallery">
      <div class="main"><img src="img/p/drip-indonesia.webp" alt="דריפ באגז אינדונזיה"></div>
      <img class="thumb" src="img/hang.jpg" alt="השקית תלויה על כוס">
      <img class="thumb" src="img/pour.jpg" alt="מוזגים מים">
      <img class="thumb" src="img/hand-bag.jpg" alt="השקית ביד">
    </div>
    <div class="pinfo">
      <div class="label">דריפ באגז</div>
      <h1>אינדונזיה</h1>
      <p class="sub" dir="ltr">Sumatra · Sesongot · Gayo · Natural</p>
      <p>מאינדונזיה לרעננה. מכאן לאן שבא לכם.</p>
      <p>ענבים אדומים, דומדמניות ושוקולד חלב. מתוק ונקי, בלי הכבדות הרגילה של סומטרה.</p>
      <dl class="facts">
        <dt>מקור</dt><dd>גאיו, סומטרה, אינדונזיה</dd>
        <dt>גובה</dt><dd>1,300–1,600 מ׳</dd>
        <dt>עיבוד</dt><dd dir="ltr">Natural</dd>
        <dt>קלייה</dt><dd>בלומס, פרדס חנה · בינונית־בהירה</dd>
        <dt>בכוס</dt><dd>ענבים אדומים, דומדמניות, שוקולד חלב</dd>
        <dt>בקופסה</dt><dd>10 שקיות</dd>
        <dt>בכל שקית</dt><dd>12 גרם</dd>
      </dl>
      <fieldset class="opts"><legend class="sr-only">גודל</legend>
        <label><input type="radio" name="size" value="box" checked data-opt="אריזה=קופסה של 10" data-price="75" data-sub="קופסה של 10"> קופסה של 10 · ₪75</label>
        <label><input type="radio" name="size" value="one" data-opt="אריזה=שקית בודדת" data-price="10" data-sub="שקית בודדת"> שקית בודדת · ₪10</label>
      </fieldset>
      <div class="buy">
        <div class="qty"><button type="button" data-step="1" aria-label="עוד אחד">+</button><input id="qty" value="1" inputmode="numeric" aria-label="כמות"><button type="button" data-step="-1" aria-label="אחד פחות">−</button></div>
        <button class="add" type="button" data-handle="drip-sumatra" data-radio="size" data-qty="qty" data-title="דריפ באגז אינדונזיה">הוספה לסל</button>
      </div>
      <div class="mini">
        <b>קורעים. תולים. מוזגים.</b>
        <span>בלי ציוד מיוחד, בלי התעסקות. <a href="how.html">איך מכינים</a></span>
      </div>
      <p class="shipnote">משלוח לנקודת איסוף ₪25, חינם בהזמנה מעל ₪200. אפשר גם לאסוף בחינם מברד אנד ברקפסט ברעננה.</p>
    </div>
  </div>
</div></section>''')

# ---------- cups ----------
CUPFAQ=[
 ('כמה זמן הקפה נשאר חם?','עד 3 שעות, תלוי בשימוש. מבחוץ הכוס לא מתחממת, אז נוח להחזיק אותה.'),
 ('מה ההבדל בין Bino ל־Camino?','Bino מכילה 230 מ״ל, ו־Camino מכילה 340 מ״ל. שרוול העור מתאים ל־Camino.'),
 ('אפשר לשים בה משקה קר?','כן. הבידוד עובד גם למשקאות קרים.'),
 ('היא נכנסת מתחת למכונת קפה ולמחזיק כוסות באוטו?','כן. היא נכנסת מתחת למכונות קפה רגילות ולמחזיקי כוסות רגילים ברכב.'),
 ('אפשר לשטוף במדיח?','ממליצים לשטוף את הכוס ביד. המכסה עצמו מתאים למדיח. לא מכניסים את הכוס למיקרוגל.'),
 ('היא מגיעה באריזת מתנה?','כן. כל כוס מגיעה בגליל קרטון בצבע שלה.'),
]
import json as _json
cupfaq_html='<section id="faq" class="cupfaq"><div class="in"><h2>שאלות על הכוסות</h2><p class="faqsrc">המידע לפי היצרנית, Made by Fressko האוסטרלית.</p><div class="faq">'+''.join('<details><summary>%s</summary><p>%s</p></details>'%(q,a) for q,a in CUPFAQ)+'</div></div></section>'
cupfaq_ld='<script type="application/ld+json">'+_json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in CUPFAQ]},ensure_ascii=False)+'</script>'
page('cups.html','כוס תרמית Fressko עם ציפוי קרמי | חשק','כוסות Fressko עם ציפוי קרמי, Bino ‏230 מ״ל ו־Camino ‏340 מ״ל. שומרות על הקפה חם עד 3 שעות, בלי טעם של מתכת. משלוח לנקודת איסוף או איסוף מרעננה.','''<div class="pagehead sky"><div class="in">
  <h1>כוסות Fressko</h1>
  <p>כוס תרמית עם ציפוי קרמי בפנים, בשני גדלים.</p>
</div></div>
'''+cups+cupfaq_html,'cups.html',ld=CUPS+cupfaq_ld)

# ---------- how (drip bag guide) ----------
page('how.html','דריפ באג: מה זה ואיך מכינים | חשק','מה זה דריפ באג, איך מכינים אותו בשלושה צעדים, כמה מים ובאיזו טמפרטורה. בלי מכונה ובלי ציוד.','''<div class="pagehead sky"><div class="in">
  <div class="label">איך מכינים</div>
  <h1>דריפ באג: מה זה ואיך מכינים</h1>
  <p>דריפ באג הוא פילטר אישי עם קפה טחון טרי, ארוז בשקית שקורעים כשרוצים כוס. בלי מכונה, בלי מטחנה ובלי ציוד: רק כוס ומים חמים.</p>
</div></div>
<section class="guide"><div class="in">
  <h2>איך מכינים דריפ באג?</h2>
  <ol class="gsteps">
    <li><img src="img/how/rip.webp" alt="קורעים את הפילטר של הדריפ באג לאורך הקו" loading="lazy"><b>קורעים</b><span>קורעים את הפילטר לאורך הקו.</span></li>
    <li><img src="img/how/flip.webp" alt="הדריפ באג תלוי על שפת הכוס" loading="lazy"><b>תולים</b><span>פותחים את הכנפיים ותולים על הכוס.</span></li>
    <li><img src="img/how/drip.webp" alt="מוזגים מים חמים על הקפה בדריפ באג" loading="lazy"><b>מוזגים</b><span>מוזגים קצת מים על הקפה ומחכים (נקרא בלום). ממלאים מים עד סוף השקית, פעמיים.</span></li>
    <li><img src="img/how/enjoy.webp" alt="אישה נהנית מכוס קפה" loading="lazy"><b>נהנים</b><span>זורקים את השקית ונהנים מהקפה.</span></li>
  </ol>
  <div class="prose gprose">
    <h2>מה זה דריפ באג?</h2>
    <p>שקית פילטר קטנה עם 12 גרם קפה טחון, ושתי כנפיים מקרטון שנתלות על שפת הכוס. המים עוברים דרך הקפה ודרך הפילטר, ובכוס נשאר קפה פילטר נקי, כמו בבית קפה.</p>
    <h2>כמה מים ובאיזו טמפרטורה?</h2>
    <p>בערך 180–200 מ״ל מים, אחרי שהקומקום רתח. אם רוצים לדייק, אפשר 93 מעלות. בשביל קפה חזק יותר, שמים פחות מים.</p>
    <h2>למה דריפ באג?</h2>
    <ul>
      <li>קפה פילטר טרי בלי שום ציוד.</li>
      <li>נכנס לכיס: לעבודה, לטיול, לחופשה.</li>
      <li>כל יום אפשר לנסות קפה אחר, בלי לקנות כל פעם שקית שלמה של 250 גרם.</li>
    </ul>
    <h2>דריפ באג או קפה נמס?</h2>
    <p>קפה נמס הוא קפה שיובש לאבקה. בדריפ באג יש פולי קפה טחונים, והקפה מחלחל מהם ממש כמו במכונת פילטר. לכן הטעם שונה לגמרי.</p>
    <h2>איזה קפה יש בדריפ באגז של חשק?</h2>
    <p>קפה מבתי קלייה בישראל, מאתיופיה, קולומביה ואינדונזיה, ויש גם נטול קפאין.</p>
    <p class="more"><a class="btn" href="shop.html">לכל הדריפ באגז</a></p>
  </div>
</div></section>''','how.html')
# ---------- business ----------
page('business.html','לעסקים ואירועים | חשק','דריפ באגז עם המותג שלכם: לחברות, לאירועים, לבתי קלייה ולבתי קפה.',biz.replace('<h2>דריפ באגז עם המותג שלכם</h2>','<h1>דריפ באגז עם המותג שלכם</h1>',1),'business.html')

# ---------- story ----------
page('story.html','הסיפור | חשק','למה חשק, ומי מאחוריו.','''<div class="pagehead blush"><div class="in">
  <div class="label">הסיפור</div>
  <h1>חברה של קפה</h1>
</div></div>
'''+story.replace('<div class="head" style="margin-bottom:16px"><h2>חברה של קפה</h2></div>','')+'\n'+where,'story.html')
page('contact.html','צרו קשר | חשק','איך מגיעים לחשק.','''<div class="pagehead"><div class="in">
  <div class="label">צרו קשר</div>
  <h1>מדברים?</h1>
  <p>שאלה על הזמנה, רעיון לשיתוף פעולה, או סתם בא לכם לדבר על קפה.</p>
</div></div>
<section><div class="in contact">
  <div class="ways">
    <div class="way"><span class="label">מייל</span><b><a href="mailto:info@heshek.coffee" dir="ltr">info@heshek.coffee</a></b></div>
    <div class="way"><span class="label">אינסטגרם</span><b><a href="https://www.instagram.com/heshek.coffee/" target="_blank" rel="noopener" dir="ltr">@heshek.coffee</a></b></div>
    <div class="way"><span class="label">לעסקים ואירועים</span><b><a href="business.html">לבקשת הצעת מחיר</a></b></div>
  </div>
  <form id="contactform" class="leadform" data-subject="הודעה מהאתר של חשק" novalidate>
    <h3>השאירו הודעה</h3>
    <div class="f2">
      <label for="c-name">שם<input id="c-name" name="name" autocomplete="name"></label>
      <label for="c-phone">טלפון או מייל<input id="c-phone" name="contact" autocomplete="email" dir="ltr"></label>
    </div>
    <label for="c-msg">ההודעה<textarea id="c-msg" name="msg"></textarea></label>
    <button class="btn" type="submit">שליחה</button>
    <p id="formmsg" aria-live="polite"></p>
  </form>
</div></section>''','contact.html')
print('built')

# ---------- subscription (DRAFT, not in nav) ----------
page('subscription.html','מנוי | חשק','מנוי הדריפ באגז של חשק.','''<div class="pagehead"><div class="in">
  <div class="label">מנוי הדריפ באגז של חשק</div>
  <h1>חשק קבוע.</h1>
  <p>יש קפה שטועמים ורוצים שוב.<br>ויש את זה שעוד לא מכירים.</p>
  <p>בכל חודש נשלח לכם מארז דריפ באגז עם קפה ששווה לפנות בשבילו כמה דקות. אפשר להישאר עם האהוב עליכם, לטעום כמה סוגים או להשאיר לנו את הבחירה.</p>
  <p><a class="btn" href="#plans">מה במנוי?</a></p>
</div></div>
<section class="tight"><div class="in">
  <div class="roasters">
    <p class="big">בתי קלייה בארץ עושים דברים נהדרים.</p>
    <p>אנחנו טועמים ובוחרים, ואתם יכולים להכיר את הקפה שלהם כוס בכל פעם.</p>
    <p class="nos">בלי להתחייב לשקית פולים שלמה, בלי מטחנה ובלי ציוד מיוחד.</p>
  </div>
</div></section>
<section id="plans"><div class="in">
  <div class="head"><h2>מכירים את הטעם שלכם, או שבא לכם לגלות?</h2></div>
  <fieldset class="plans"><legend class="sr-only">מסלול</legend>
    <label class="plan"><input type="radio" name="plan" value="one" checked>
      <h3>מצאנו אחד.</h3><span class="kind">קפה קבוע</span>
      <p>הקפה שאהבתם, שוב אצלכם. 10 דריפ באגז מאותו סוג בכל חודש, לרגעים שבהם אתם יודעים בדיוק מה בא לכם.</p></label>
    <label class="plan"><input type="radio" name="plan" value="mix">
      <h3>עוד לא החלטנו.</h3><span class="kind">מארז מגוון</span>
      <p>חמישה סוגי קפה, שתי שקיות מכל אחד. לטעום זה לצד זה, לחזור לעוד כוס ולגלות מה הכי אהבתם.</p></label>
    <label class="plan"><input type="radio" name="plan" value="pick">
      <h3>תבחרו לנו.</h3><span class="kind">בחירה חודשית שלנו</span>
      <p>בכל חודש נבחר בשבילכם קפה אחר. אתם תגלו מה הגיע כשתפתחו את החבילה.</p></label>
  </fieldset>
</div></section>
<section><div class="in">
  <div class="pinfo" style="max-width:560px">
    <h2>כמה מארזים בחודש</h2>
    <fieldset class="opts"><legend class="sr-only">כמה מארזים בחודש</legend>
      <label><input type="radio" name="boxes" value="1" checked> 1</label>
      <label><input type="radio" name="boxes" value="2"> 2</label>
      <label><input type="radio" name="boxes" value="3"> 3</label>
    </fieldset>
    <dl class="facts">
      <dt>בכל מארז</dt><dd>10 דריפ באגז, 12 גרם בכל אחד</dd>
      <dt>מחיר</dt><dd><span class="todo">מחיר למארז במנוי</span></dd>
      <dt>משלוח</dt><dd><span class="todo">ימים ועלות</span></dd>
      <dt>עצירה וביטול</dt><dd><span class="todo">תנאים</span></dd>
    </dl>
    <div class="buy"><button class="add" type="button" data-soon>עדכנו אותי כשנפתח</button></div>
  </div>
</div></section>''')
# ---------- legal (drafts for Ron's approval) ----------
BIZ='חשק מופעל על ידי ברד אנד ברקפסט בע״מ, ח.פ. 513969154, ז׳בוטינסקי 3, רעננה. מייל: <a href="mailto:info@heshek.coffee" dir="ltr">info@heshek.coffee</a>.'
def legal(fn,title,h1,body):
    page(fn,title+' | חשק',title+' של חשק.','''<div class="pagehead"><div class="in"><h1>%s</h1></div></div>
<section class="legal"><div class="in"><div class="prose">
<p>%s</p>
%s
<p><small>עודכן לאחרונה: דצמבר 2026</small></p>
</div></div></section>'''%(h1,BIZ,body))
legal('shipping.html','משלוחים והחזרות','משלוחים והחזרות','''
<h2>איך זה עובד</h2>
<p>מזמינים באתר. בשלב הזה התשלום הוא ב־Bit או ב־PayBox: אחרי ההזמנה נשלח לכם קישור לתשלום. ברגע שהתשלום מתקבל, אנחנו אורזים ושולחים.</p>
<h2>משלוח לנקודת איסוף</h2>
<ul>
<li>₪25 להזמנה. בהזמנה מעל ₪200 המשלוח עלינו.</li>
<li>החבילה מגיעה לנקודת האיסוף שבחרתם תוך 3–5 ימי עסקים מהתשלום. כשהיא מחכה לכם, תקבלו הודעה.</li>
<li>החבילה מחכה בנקודה כמה ימים. אם לא אספתם אותה בזמן, היא חוזרת אלינו, ונתאם איתכם משלוח חוזר.</li>
</ul>
<h2>איסוף עצמי מרעננה</h2>
<p>אפשר לאסוף בחינם מברד אנד ברקפסט, ז׳בוטינסקי 3, רעננה, בשעות הפתיחה. נעדכן אתכם כשההזמנה מוכנה.</p>
<h2>ביטול עסקה והחזרות</h2>
<ul>
<li>כוסות ושרוולים: אפשר לבטל תוך 14 ימים מהיום שקיבלתם את המוצר, כל עוד לא השתמשתם בו והוא באריזה המקורית. ההחזרה על חשבונכם, או במסירה בבית הקפה ברעננה.</li>
<li>קפה ודריפ באגז: זה מוצר מזון, ולכן אי אפשר להחזיר אותו אחרי שנמסר, אלא אם הגיע פגום.</li>
<li>הזיכוי יגיע תוך 14 ימים מהיום שקיבלנו את הודעת הביטול, באותו אמצעי תשלום. לפי החוק, אנחנו רשאים לנכות דמי ביטול של 5% ממחיר העסקה או ₪100, הנמוך מביניהם.</li>
<li>את הודעת הביטול שולחים במייל ל־info@heshek.coffee, עם שם ומספר הזמנה.</li>
</ul>
<h2>הגיע פגום או לא נכון?</h2>
<p>כתבו לנו תוך 7 ימים, רצוי עם תמונה. נחליף או נחזיר את הכסף, והמשלוח עלינו.</p>''')
legal('terms.html','תקנון','תקנון האתר','''
<h2>כללי</h2>
<p>האתר heshek.coffee מוכר קפה, דריפ באגז, כוסות ומוצרים נלווים. ההזמנה באתר כפופה לתקנון הזה ולחוק הגנת הצרכן.</p>
<h2>מחירים ומלאי</h2>
<ul>
<li>המחירים באתר בשקלים וכוללים מע״מ. דמי המשלוח מופיעים בקופה לפני התשלום.</li>
<li>המלאי מתעדכן באתר. אם בכל זאת מוצר אזל אחרי שהזמנתם, נעדכן אתכם ונציע מוצר אחר או החזר מלא.</li>
<li>תמונות המוצרים להמחשה. גוון הצבע יכול להיראות קצת אחרת במסך.</li>
</ul>
<h2>תשלום</h2>
<p>בשלב הזה התשלום הוא ב־Bit או ב־PayBox, בקישור שנשלח אחרי ההזמנה. ההזמנה יוצאת אחרי שהתשלום מתקבל. אם התשלום לא מתקבל תוך 48 שעות, ההזמנה מתבטלת.</p>
<h2>משלוחים, ביטולים והחזרות</h2>
<p>הכל מפורט בעמוד <a href="shipping.html">משלוחים והחזרות</a>.</p>
<h2>אחריות</h2>
<p>כוסות Fressko מגיעות עם האחריות של היצרן לפגמי ייצור. האחריות לא חלה על נזק משימוש לא נכון, נפילה או מדיח כלים, אם היצרן לא מתיר אותו.</p>
<h2>קניין רוחני</h2>
<p>התכנים, האיורים והתמונות באתר שייכים לחשק או לבעלי הזכויות בהם. אין להעתיק אותם בלי אישור.</p>
<h2>יצירת קשר</h2>
<p>לכל שאלה: info@heshek.coffee.</p>''')
legal('privacy.html','מדיניות פרטיות','מדיניות פרטיות','''
<h2>מה אנחנו אוספים</h2>
<p>שם, טלפון, מייל וכתובת שאתם מוסרים בהזמנה או בטופס יצירת קשר, ופרטי ההזמנה עצמה.</p>
<h2>בשביל מה</h2>
<p>כדי לטפל בהזמנה, לשלוח אותה ולחזור אליכם. נשלח לכם עדכונים ותוכן שיווקי רק אם אישרתם את זה.</p>
<h2>עם מי זה משותף</h2>
<p>רק עם מי שעוזר לנו לספק את ההזמנה: פלטפורמת החנות (Shopify), אמצעי התשלום וחברת המשלוחים. אנחנו לא מוכרים מידע לאף אחד.</p>
<h2>הזכויות שלכם</h2>
<p>אפשר לבקש לראות, לתקן או למחוק את המידע שלכם. כתבו ל־info@heshek.coffee.</p>''')
legal('accessibility.html','הצהרת נגישות','הצהרת נגישות','''
<p>אנחנו בחשק רוצים שכל אחד יוכל לגלוש באתר ולהזמין בו בנוחות, גם אנשים עם מוגבלות.</p>
<h2>מה עשינו באתר</h2>
<ul>
<li>האתר נבנה לפי התקן הישראלי ת״י 5568, ברמה AA, שמבוסס על הנחיות WCAG 2.0.</li>
<li>אפשר לנווט בכל האתר עם המקלדת, ויש קישור לדילוג ישר לתוכן הראשי.</li>
<li>לכל התמונות יש טקסט חלופי, ולכל הכפתורים והשדות בטפסים יש שמות שקוראי מסך מקריאים.</li>
<li>הצבעים נבחרו כך שיהיה ניגוד מספיק בין הטקסט לרקע.</li>
<li>אפשר להגדיל את הטקסט בדפדפן בלי שהעמוד יישבר.</li>
<li>מי שהגדיר במכשיר הפחתת תנועה, האנימציות באתר כבויות אצלו.</li>
<li>האתר עובד בדפדפנים הנפוצים, במחשב ובנייד.</li>
</ul>
<h2>מה עוד לא מושלם</h2>
<ul>
<li>עמוד התשלום מופעל על ידי Shopify, וקישורי התשלום בביט ובפייבוקס הם של החברות האלה. הנגישות שלהם באחריותן.</li>
<li>אם נתקלתם בבעיה, נשמח לעזור להשלים את ההזמנה גם במייל.</li>
</ul>
<h2>פניות בנושא נגישות</h2>
<p>מצאתם משהו שלא עובד או לא נוח? כתבו לנו לכתובת <a href="mailto:info@heshek.coffee">info@heshek.coffee</a>, ונחזור אליכם בהקדם.</p>''')
