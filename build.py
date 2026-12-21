# Writes the support pages and the 512px icons for Qaws Anaqa, Khulasa and Mufassal.
import base64, pathlib, re
R = pathlib.Path(__file__).resolve().parent; B = R.parent
WA, WAT, MAIL = 'https://wa.me/966580745586', '+966 58 074 5586', 'kinanatys@gmail.com'
VID = ('رابط يوتيوب أو ملف MP4 يبدأ بـ https. بلا رابط تظهر صورة.', 'A YouTube link or an MP4 link that starts with https. Without a link, a photo appears.')
REV = ('التقييمات', 'متوسط تقييمات المنتج في متجرك، وحتى عشرين نص تقييم تضيفها أنت. أضف تقييمات عملاء حقيقيين فقط.', 'Reviews', 'The product’s average rating in your store, plus up to twenty review texts you add. Add reviews from real customers only.')
FAQ = ('الأسئلة الشائعة', 'حتى اثني عشر سؤالًا وجوابًا.', 'FAQ', 'Up to twelve questions and answers.')
CTA = ('دعوة الشراء الأخيرة', 'تذكير بالمنتج وزر السلة في آخر الصفحة.', 'Final call', 'A last reminder of the product, with a cart button.')
USES = ('طرق الاستخدام', 'حتى أربعة استخدامات، لكل منها عنوان وشرح وصورة، وحتى أربع خطوات.', 'Ways to use it', 'Up to four uses, each with a title, text and photo, and up to four steps.')
BAR = ('شريط الشراء في الجوال', 'شريط ثابت أسفل شاشة الجوال فيه السعر وزر السلة. يمكن إظهار اختيار الكمية فيه.', 'Phone buy bar', 'A bar fixed to the bottom of the phone screen, with the price and cart button. You can show a quantity picker in it.')
T = {
 'qaws': dict(ar='قوس الأناقة', en='Qaws Anaqa', font='Qaws Anaqa Amiri', c=('#081747', '#C6A15B', '#F3ECDF', '#FBF8F2', '#6f5524'), buy=('بطاقة الشراء', 'buy card', 'بطاقة الشراء'),
  tpl=('الأول كحلي وذهبي للعطور والعناية، والثاني عنابي ووردي للهدايا.', 'One is navy and gold, for perfume and care. The other is burgundy and rose, for gifts.'), hero=('الواجهة', 'hero'),
  s=[('الواجهة', 'صورة المنتج داخل قوس، ومعها السعر وزر السلة وحتى أربع مزايا قصيرة.', 'Hero', 'The product photo in an arch, with the price, cart button and up to four short points.'),
   ('الوعد', 'حتى ست كلمات تلخص وعد متجرك، وتحتها نص قصير.', 'Promise', 'Up to six words that sum up your store’s promise, with a short text below.'), USES,
   ('لماذا تختاره', 'حتى ست مزايا، وحتى أربعة أرقام تخص منتجك.', 'Why choose it', 'Up to six features, and up to four numbers about your product.'), ('الفيديو أو الصورة', VID[0], 'Video or photo', VID[1]),
   ('بطاقة الشراء', 'الصور والخيارات والكمية وعدّاد العرض ومحتويات الطلب، مع زر شراء مباشر إن أردت.', 'Buy card', 'Photos, options, quantity, offer countdown and order contents. A buy-now button is optional.'), REV, FAQ, CTA, BAR],
  art='<rect width="512" height="512" fill="#081747"/><path d="M112 432V232a144 144 0 0 1 288 0v200z" fill="#FBF8F2"/><path d="M136 408V232a120 120 0 0 1 240 0v176z" fill="none" stroke="#C6A15B" stroke-width="8"/><rect x="226" y="196" width="60" height="50" rx="8" fill="#C6A15B"/><rect x="184" y="258" width="144" height="150" rx="16" fill="#081747"/>'),
 'khulasa': dict(ar='خلاصة', en='Khulasa', font='Khulasa Amiri', c=('#081747', '#C6A15B', '#F3ECDF', '#FBF8F2', '#6f5524'), buy=('المنتج والشراء', 'buy section', 'المنتج والشراء'),
  tpl=('الأول كحلي وذهبي للعناية، والثاني أخضر وبرتقالي للرياضة.', 'One is navy and gold, for care products. The other is green and orange, for sport.'), hero=('الواجهة', 'hero'),
  s=[('الواجهة', 'العنوان والوصف وحتى أربع مزايا قصيرة، وتحتها صورة المنتج في عمود واحد.', 'Hero', 'The heading, text and up to four short points, with the product photo below in one column.'),
   ('شريط المزايا', 'حتى ست مزايا قصيرة، لكل منها أيقونة يمكنك استبدالها.', 'Points', 'Up to six short points, each with an icon you can replace.'), USES,
   ('لماذا تختاره', 'حتى ست معلومات، لكل منها عنوان وشرح ورقم اختياري.', 'Why choose it', 'Up to six facts, each with a title, text and an optional number.'), ('الفيديو أو الصورة', VID[0], 'Video or photo', VID[1]),
   ('المنتج والشراء', 'خيارات المنتج وسعره وزر السلة وعدّاد العرض، مع زر شراء مباشر إن أردت.', 'Buy section', 'Product options, price, cart button and offer countdown. A buy-now button is optional.'), REV, FAQ,
   ('شريط الشراء الثابت', 'شريط أسفل الشاشة فيه السعر وزر السلة. يمكن إظهار اختيار الكمية فيه.', 'Buy bar', 'A bar at the bottom of the screen, with the price and cart button. You can show a quantity picker in it.')],
  art='<rect width="512" height="512" fill="#F3ECDF"/><rect x="136" width="240" height="512" fill="#081747"/><path d="M256 92c44 66 78 106 78 156a78 78 0 0 1-156 0c0-50 34-90 78-156z" fill="#C6A15B"/><rect x="178" y="372" width="156" height="18" rx="9" fill="#FBF8F2"/><rect x="214" y="408" width="120" height="18" rx="9" fill="#FBF8F2"/>'),
 'mufassal': dict(ar='مفصّل', en='Mufassal', font='Mufassal Alexandria', c=('#2A1B5C', '#FFC21A', '#E9E4FA', '#ffffff', '#5a3db0'), buy=('الواجهة وشريط الشراء', 'hero', 'الواجهة وشريط الشراء'),
  tpl=('الأول أصفر وبنفسجي للأجهزة، والثاني أخضر فاتح للمنزل.', 'One is yellow and purple, for devices. The other is mint green, for the home.'), hero=('الواجهة وشريط الشراء', 'hero'),
  s=[('الواجهة وشريط الشراء', 'صورة المنتج مع حتى ست نقاط، لكل نقطة عنوان وشرح. تحتها السعر والخيارات وزر السلة.', 'Hero and buy strip', 'The product photo with up to six points, each with a title and text. The price, options and cart button sit below.'),
   ('المقارنة', 'جدول حتى عشرة صفوف بين منتجك والبديل. اكتب معلومات صحيحة يمكنك إثباتها.', 'Comparison', 'A table of up to ten rows between your product and the alternative. Write only what you can back up.'),
   ('المشهد (صورة أو فيديو)', VID[0], 'Scene', VID[1]), ('معرض الصور', 'يعرض صور المنتج من متجرك. يظهر عندما يكون للمنتج ثلاث صور أو أكثر.', 'Gallery', 'Shows the product photos from your store. It appears when the product has three photos or more.'),
   ('محتويات العلبة', 'حتى اثنتي عشرة قطعة، لكل منها اسم وعدد.', 'In the box', 'Up to twelve items, each with a name and count.'), REV, FAQ, CTA, BAR],
  art='<rect width="512" height="512" fill="#FFC21A"/><rect x="72" y="150" width="256" height="256" rx="56" fill="#2A1B5C"/><path d="M200 278L312 122H444" fill="none" stroke="#fff" stroke-width="20" stroke-linejoin="round" stroke-linecap="round"/><circle cx="200" cy="278" r="44" fill="#fff"/><circle cx="200" cy="278" r="24" fill="#FFC21A"/>'),
}
CSS = '''@font-face{font-family:Head;src:url(font.woff2) format("woff2");font-weight:400 800;font-display:swap}
:root{--dark:%s;--main:%s;--soft:%s;--page:%s;--link:%s}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--page);color:var(--dark);font:1.0625rem/1.8 "Segoe UI",Tahoma,system-ui,sans-serif}
h1,h2,h3,dt,summary,strong{font-family:Head,"Segoe UI",Tahoma,sans-serif;font-weight:700;line-height:1.45;margin:0;text-wrap:balance}
h1{font-size:clamp(2.2rem,6vw,3.5rem)}h2{font-size:clamp(1.6rem,3.4vw,2.2rem);margin-bottom:1.25rem}h3,dt,summary{font-size:1.2rem}
p{margin:.35rem 0 0;max-width:62ch}a{color:var(--link);text-underline-offset:.2em}
:focus-visible{outline:3px solid var(--link);outline-offset:3px}header :focus-visible,footer :focus-visible{outline-color:var(--main)}
.w{width:min(64rem,100%% - 2.5rem);margin-inline:auto}
header{background:var(--dark);color:#fff;padding:1.25rem 0 3rem}header a{color:#fff}
nav{display:flex;justify-content:flex-end}
.lead{display:grid;grid-template-columns:auto 1fr;gap:2rem;align-items:center;padding:2rem 0 2.5rem;font-size:1.125rem}
.lead img{width:9rem;height:9rem;border-radius:1.5rem;outline:1px solid rgb(255 255 255/.25)}
.ways{display:grid;grid-template-columns:repeat(3,1fr);border-top:3px solid var(--main)}
.ways a{padding:1rem 0;text-decoration:none;overflow-wrap:anywhere}.ways a:hover{text-decoration:underline}
.ways strong{display:block;color:var(--main);font-size:1.25rem}
section{padding:clamp(2.5rem,6vw,4rem) 0}section:nth-child(even){background:var(--soft)}
ol{padding-inline-start:1.4rem;margin:0;display:grid;gap:1.1rem}li::marker{font-weight:700;color:var(--link)}
dl{margin:0;display:grid;grid-template-columns:minmax(9rem,15rem) 1fr;gap:.9rem 2rem}dd{margin:0;max-width:62ch}
details{border-top:1px solid var(--dark);padding:.9rem 0}summary{cursor:pointer}
footer{background:var(--dark);color:#fff;padding:1.75rem 0}
@media(max-width:44rem){.lead{grid-template-columns:1fr;gap:1.25rem}.lead img{width:6rem;height:6rem;border-radius:1rem}.ways{grid-template-columns:1fr}.ways a{padding:.6rem 0}dl{grid-template-columns:1fr;gap:.2rem}dd{margin-bottom:1rem}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
'''
def page(k, d, ar):
    n = d['ar' if ar else 'en']; h = d['hero'][0]; buy = d['buy'][0]
    L = (lambda a, e: a) if ar else (lambda a, e: e)
    fixes = [
      (L('لا يظهر المنتج أو السعر', 'The product or price is missing'), L(f'تأكد من اختيار المنتج في قسم «{h}»، ومن أنه منشور ومتوفر في متجرك.', 'Check that you picked a product in the hero section, and that it is published and in stock.')),
      (L('كيف أضبط عدّاد العرض؟', 'How do I set the offer countdown?'), L(f'في قسم «{buy}» اكتب التاريخ في «نهاية العرض» بهذا الشكل: <bdi dir="ltr">2027-01-31</bdi>. إن تركته فارغًا استخدم القسم تاريخ نهاية تخفيض المنتج.', f'In the {d["buy"][1]}, enter the offer end date (نهاية العرض) like this: 2027-01-31. If you leave it empty, the section uses the end date of the product’s sale.')),
      (L('أريد خط متجري في العناوين', 'I want my store font in the headings'), L(f'شغّل «استخدم خط المتجر في العناوين» في قسم «{h}».', 'Turn on the store font option (استخدم خط المتجر في العناوين) in the hero section.'))]
    if k == 'mufassal': fixes.insert(1, (L('النقطة ليست على الجزء الصحيح من الصورة', 'A point is not on the right part of the photo'), L('في «الميزة» غيّر «مكان النقطة من اليسار» و«مكان النقطة من الأعلى»، من 2 إلى 98، حتى تصل إلى الجزء المطلوب.', 'In that feature (الميزة), change the distance from the left (مكان النقطة من اليسار) and from the top (مكان النقطة من الأعلى), from 2 to 98, until it sits on the right part.')))
    steps = [
      (L('ابدأ من قالب', 'Start from a template'), L(f'بعد تثبيت {n} أنشئ صفحة هبوط في لوحة تحكم سلة واختر أحد قالبيها. ', f'After installing {n}, create a landing page in your Salla dashboard and choose one of its two templates. ') + d['tpl'][0 if ar else 1]),
      (L('اختر المنتج', 'Choose the product'), L(f'افتح قسم «{h}» وحدد المنتج. يكفي اختياره هنا مرة واحدة، فتستخدمه باقي الأقسام.', f'Open the hero section ({h}) and pick the product. You only do this once. The other sections use the same product.')),
      (L('اكتب نصوصك', 'Write your text'), L('استبدل النصوص الجاهزة بنصوص منتجك. لكل نص خانة عربية وخانة إنجليزية.', 'Replace the ready-made text with your own. Every text has an Arabic and an English field.')),
      (L('غيّر الألوان', 'Change the colours'), L('ألوان قسم الواجهة تنطبق على الصفحة كلها. ليأخذ قسم واحد ألوانًا مختلفة، شغّل فيه «ألوان خاصة لهذا القسم».', 'The hero colours apply to the whole page. To give one section different colours, turn on its own colours (ألوان خاصة لهذا القسم).')),
      (L('جرّب الشراء قبل النشر', 'Test before you publish'), L('افتح المعاينة من الجوال، واختر لونًا أو مقاسًا، ثم أضف المنتج إلى السلة وتأكد من السعر.', 'Open the preview on your phone, choose a colour or size, add the product to the cart and check the price.'))]
    return f'''<!doctype html>
<html lang="{L('ar','en')}" dir="{L('rtl','ltr')}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{L(f'دعم {n} لمتاجر سلة', f'{n} support for Salla stores')}</title>
<meta name="description" content="{L(f'دليل إعداد {n}، صفحة الهبوط لمنتج واحد على سلة، وطرق التواصل مع الدعم.', f'Setup guide and support contacts for {n}, a one-product landing page for Salla stores.')}">
<link rel="icon" type="image/png" href="icon.png"><link rel="stylesheet" href="style.css">
</head>
<body>
<header><div class="w">
<nav>{L('<a href="en.html" lang="en" dir="ltr">English</a>', '<a href="index.html" lang="ar" dir="rtl">العربية</a>')}</nav>
<div class="lead"><img src="icon.png" alt="" width="144" height="144"><div><h1>{L(f'دعم {n}', f'{n} support')}</h1><p>{L(f'{n} صفحة هبوط لمنتج واحد على متاجر سلة. هنا دليل الإعداد، وطرق الوصول إلينا إن احتجت مساعدة.', f'{n} is a one-product landing page for Salla stores. Here is the setup guide, and how to reach us if you need help.')}</p></div></div>
<div class="ways"><a href="{WA}"><strong>{L('واتساب','WhatsApp')}</strong><bdi dir="ltr">{WAT}</bdi></a><a href="mailto:{MAIL}"><strong>{L('البريد','Email')}</strong><bdi>{MAIL}</bdi></a><a href="#guide"><strong>{L('دليل الإعداد','Setup guide')}</strong>{L('من التركيب إلى أول طلب','From install to first order')}</a></div>
</div></header>
<main>
<section id="guide"><div class="w"><h2>{L('إعداد الصفحة','Set up your page')}</h2><ol>
{chr(10).join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in steps)}
</ol></div></section>
<section><div class="w"><h2>{L('أقسام الصفحة','The sections')}</h2><dl>
{chr(10).join(f'<dt>{s[0 if ar else 2]}</dt><dd>{s[1 if ar else 3]}</dd>' for s in d['s'])}
</dl></div></section>
<section><div class="w"><h2>{L('حلول سريعة','Quick fixes')}</h2>
{chr(10).join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a, b in fixes)}
</div></section>
<section id="contact"><div class="w"><h2>{L('لم تجد الحل؟','Still stuck?')}</h2><p>{L(f'راسلنا على <a href="{WA}">واتساب</a> أو <a href="mailto:{MAIL}">البريد</a>، وأرفق رابط متجرك وصورة للمشكلة. نرد خلال يومي عمل.', f'Message us on <a href="{WA}">WhatsApp</a> or by <a href="mailto:{MAIL}">email</a>, with your store link and a picture of the problem. We reply within two business days.')}</p><p>{L('لا ترسل كلمة مرور متجرك أو رمز التحقق. لن نطلبهما منك.','Do not send your store password or a verification code. We will never ask for them.')}</p></div></section>
</main>
<footer><div class="w">{L(f'{n} لمتاجر سلة', f'{n} for Salla stores')}</div></footer>
</body></html>
'''
if __name__ == '__main__':
    import json, sys
    from playwright.sync_api import sync_playwright
    out = pathlib.Path(sys.argv[1])
    with sync_playwright() as p:
        b = p.chromium.launch()
        for k, d in T.items():
            o = R / k; o.mkdir(exist_ok=True); src = B / f'{k}-salla'
            n = len(json.loads((src / 'twilight-bundle.json').read_text('utf8'))['components']); assert n == len(d['s']), (k, n)
            font = next(m for f in (src / 'src/shared').rglob('*.ts') for m in re.findall(r'[A-Za-z0-9+/=]{5000,}', f.read_text('utf8')))
            (o / 'font.woff2').write_bytes(base64.b64decode(font))
            for f in (src / 'src/shared').glob('OFL-*.txt'): (o / f.name).write_bytes(f.read_bytes())
            (o / 'style.css').write_text(CSS % d['c'], 'utf8', newline='\n')
            for f, ar in (('index.html', True), ('en.html', False)): (o / f).write_text(page(k, d, ar), 'utf8', newline='\n')
            svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{d["art"]}</svg>'
            (o / 'icon.svg').write_text(svg, 'utf8')
            g = b.new_page(viewport={'width': 512, 'height': 512}); g.set_content(f'<body style="margin:0">{svg}'); g.screenshot(path=str(o / 'icon.png')); g.close()
            (src / 'listing/icon.png').write_bytes((o / 'icon.png').read_bytes())
            for f, w in (('index', 1280), ('en', 1280), ('index', 390)):
                g = b.new_page(viewport={'width': w, 'height': 900}); g.goto((o / f'{f}.html').as_uri()); g.evaluate('document.fonts.ready')
                print(k, f, w, 'overflow', g.evaluate('document.documentElement.scrollWidth-innerWidth'), 'font', g.evaluate("[...document.fonts].map(f=>f.status)"))
                g.screenshot(path=str(out / f'{k}-{f}-{w}.png'), full_page=w == 390); g.close()
        b.close()
