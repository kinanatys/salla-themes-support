# Writes the support page and icon for Eyar Dhahab only. The other themes come from build.py and are not touched.
import json, pathlib, shutil, sys
from playwright.sync_api import sync_playwright
from build import CSS, CTA, FAQ, REV, page

R = pathlib.Path(__file__).resolve().parent; B = R.parent; SRC = B / 'mithqal-salla'; O = R / 'eyar'
D = dict(ar='عيار الذهب', en='Eyar Dhahab', c=('#2F3B3A', '#E0B040', '#DFE7E5', '#F3F6F5', '#74540B'),
  hero=('الواجهة والعيار والوزن', 'hero'), buy=('صندوق الشراء', 'buy box (صندوق الشراء)'),
  tpl=('الأول للمشغولات مثل الخواتم والأساور، والثاني للسبائك.', 'One is for jewellery, such as rings and bracelets. The other is for bars.'),
  s=[('الواجهة والعيار والوزن', 'صورة القطعة مع العنوان والعيار والدمغة والوزن والسعر وزر السلة.', 'Hero, karat and weight', 'The photo of the piece, with the heading, karat, hallmark, weight, price and cart button.'),
   ('صندوق الشراء', 'الصور والخيارات والكمية وعدّاد العرض، وحتى ست فقرات قابلة للفتح. يمكنك إخفاء زر الشراء المباشر.', 'Buy box', 'Photos, options, quantity, offer countdown and up to six expandable notes. You can hide the buy-now button.'),
   ('بيانات القطعة', 'حتى ثماني معلومات مثل اللون والسطح، وحتى ثمانية أشياء تصل مع القطعة. يظهر العيار والوزن هنا تلقائيًا.', 'Piece details', 'Up to eight facts, such as colour and finish, and up to eight things that come with the piece. Karat and weight appear here by themselves.'),
   ('العيارات والدمغة وأسعار اليوم', 'نقاء العيارات 24 و22 و21 و18 ورقم دمغة كل منها. تظهر أسعار اليوم إذا كان تطبيق مثقال مثبتًا في متجرك.', 'Karats, hallmarks and today’s prices', 'The purity and hallmark of 24, 22, 21 and 18 karat gold. Today’s prices appear if the Mithqal app is installed in your store.'),
   ('مقاس الخاتم', 'يقيس العميل القطر الداخلي لخاتم عنده فيعرف المحيط والمقاس الأمريكي التقريبي. هذا القسم في قالب المشغولات فقط.', 'Ring size', 'The customer measures the inside of a ring they own and sees its circumference and approximate US size. This section is in the jewellery template only.'),
   ('العناية والحفظ', 'حتى ست خطوات، مع ملاحظة اختيارية.', 'Care and storage', 'Up to six steps, with an optional note.'),
   ('الفيديو', 'رابط يوتيوب أو ملف MP4 يبدأ بـ https. لا يظهر القسم بلا رابط.', 'Video', 'A YouTube link or an MP4 link that starts with https. Without a link, the section stays hidden.'),
   REV, FAQ, CTA,
   ('شريط الشراء في الجوال', 'شريط ثابت أسفل شاشة الجوال فيه السعر وزر السلة. يمكن إظهار اختيار الكمية فيه.', 'Phone buy bar', 'A bar fixed to the bottom of the phone screen, with the price and cart button. You can show a quantity picker in it.')])
STEP = (('اختر العيار واكتب الوزن', 'في القسم نفسه اختر العيار: 24 أو 22 أو 21 أو 18، فتظهر الدمغة وحدها. اكتب الوزن مثل «12.4 جرام» بالعربية والإنجليزية، أو اتركه فارغًا لإخفائه.'),
        ('Set the karat and weight', 'In the same section, choose 24, 22, 21 or 18 karat. The hallmark follows by itself. Write the weight in Arabic and English, such as “12.4 grams”, or leave it empty to hide it.'))
FIXES = ((('أسعار اليوم لا تظهر', 'تأتي الأسعار من تطبيق مثقال، ولا تظهر إن لم يكن مثبتًا في متجرك. بدونه يعرض القسم نقاء كل عيار، وتعمل باقي الصفحة كالمعتاد.'),
          ('هل يتغير سعر المنتج مع سعر الذهب؟', 'لا. القالب يعرض سعر المنتج المسجل في متجرك. غيّره من صفحة المنتج في سلة.'),
          ('هل يناسب القالب الفضة؟', 'لا. العيارات والدمغات فيه للذهب فقط.')),
         (('Today’s prices do not appear', 'Prices come from the Mithqal app, so they appear only if it is installed in your store. Without it, the section shows the purity of each karat and the rest of the page works as usual.'),
          ('Does the product price follow the gold price?', 'No. The page shows the price saved for the product in your store. Change it from the product page in Salla.'),
          ('Can I use it for silver?', 'No. Its karats and hallmarks are for gold only.')))
ICON = ('<rect width="512" height="512" fill="#2F3B3A"/><path d="M148 170h216l36 56H112z" fill="#F3D88F"/><path d="M112 226h288l44 126H68z" fill="#E0B040"/>'
        '<rect x="186" y="262" width="140" height="54" rx="27" fill="none" stroke="#2F3B3A" stroke-width="10"/>')

def once(s, a, b):
    assert s.count(a) == 1, (s.count(a), a)
    return s.replace(a, b)

def html(ar):
    i = 0 if ar else 1; s = page('eyar', D, ar)
    write = '<li><h3>' + ('اكتب نصوصك' if ar else 'Write your text')
    s = once(s, write, '<li><h3>%s</h3><p>%s</p></li>\n' % STEP[i] + write)
    end = '</div></section>\n<section id="contact">'
    return once(s, end, ''.join('<details><summary>%s</summary><p>%s</p></details>\n' % f for f in FIXES[i]) + end)

out = pathlib.Path(sys.argv[1]); O.mkdir(exist_ok=True)
names = [c['title'] for c in json.loads((SRC / 'twilight-bundle.json').read_text('utf8'))['components']]
assert names == [x[0] for x in D['s']], names
faces = ''
for f, r in (('arabic', 'U+0600-06FF,U+200C-200E,U+FB50-FDFF,U+FE70-FEFF'), ('latin', 'U+0000-00FF,U+2000-206F')):
    shutil.copyfile(B / f'mithqal-zid/fonts/Alexandria-{f}.woff2', O / f'font-{f}.woff2')
    faces += f'@font-face{{font-family:Head;src:url(font-{f}.woff2) format("woff2");font-weight:100 900;font-display:swap;unicode-range:{r}}}\n'
shutil.copyfile(B / 'mithqal-zid/fonts/OFL-alexandria.txt', O / 'OFL-alexandria.txt')
(O / 'style.css').write_text(faces + (CSS % D['c']).split('\n', 1)[1] + 'bdi[dir=ltr]{white-space:nowrap}\n', 'utf8', newline='\n')
for f, ar in (('index.html', True), ('en.html', False)): (O / f).write_text(html(ar), 'utf8', newline='\n')
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{ICON}</svg>'
(O / 'icon.svg').write_text(svg, 'utf8')
bad = 0
with sync_playwright() as p:
    b = p.chromium.launch()
    g = b.new_page(viewport={'width': 512, 'height': 512}); g.set_content(f'<body style="margin:0">{svg}'); g.screenshot(path=str(O / 'icon.png'))
    shutil.copyfile(O / 'icon.png', SRC / 'listing/icon.png')
    for f, w in (('index', 1280), ('en', 1280), ('index', 390), ('en', 390)):
        g = b.new_page(viewport={'width': w, 'height': 900}); errs = []
        g.on('requestfailed', lambda r: errs.append(r.url)); g.goto((O / f'{f}.html').as_uri()); g.evaluate('document.fonts.ready')
        over = g.evaluate('document.documentElement.scrollWidth-innerWidth'); fonts = g.evaluate("document.fonts.check('700 20px Head',document.querySelector('h1').textContent)&&[...document.fonts].some(f=>f.status=='loaded')")
        g.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
        ok = over <= 0 and fonts and not errs and g.locator('details').count() == 6 and g.locator('ol li').count() == 6 and g.locator('dt').count() == 11
        bad += not ok; print(f, w, 'OK' if ok else ('BAD', over, fonts, errs)); g.screenshot(path=str(out / f'{f}-{w}.png'), full_page=True)
    b.close()
sys.exit(bad)
