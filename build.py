import json, shutil, os, re, pathlib
from urllib.parse import urlsplit

SITE = os.getenv('SITE_URL', 'https://toolora.pages.dev').rstrip('/')
BASE_PATH = urlsplit(SITE).path.rstrip('/')
EMAIL = os.getenv('CONTACT_EMAIL', '')
TAG = 'Free Tools. Less Effort. More Productivity.'

def site_path(path=''):
    return f'{BASE_PATH}/{path.lstrip("/")}' if BASE_PATH else f'/{path.lstrip("/")}'

TOOLS = '''Age Calculator|Find exact age in years, months and days.|Pick a birth date and an end date. Whole months are counted first, then the remaining days. Useful for checking age limits on forms.
Percentage Calculator|Work out shares and percentage change.|Choose a question, then enter X and Y. Percentage change is (new − old) ÷ old × 100.
GST Calculator|Add GST to a price or remove it.|To add GST, multiply by the rate. To remove it, divide the total by 1 + rate/100. Check the rate that applies to your item. Sales between states use IGST instead of CGST and SGST.
BMI Calculator|Calculate adult body mass index.|BMI is weight in kg divided by height in metres squared. It is a screening number for adults, not a diagnosis, and does not suit children or pregnancy.
Word Counter|Count words, lines and reading time.|Paste your text. Words are groups separated by spaces; reading time assumes 200 words a minute.
Character Counter|Count characters and bytes.|Check limits for posts, titles and form fields, with and without spaces.
Case Converter|Change the capitals in your text.|Paste text and pick a style. Check names and acronyms after converting.
QR Code Generator|Turn text or a link into a QR code.|The code is created on your device and does not expire. Scan it once before printing.
Image Resizer|Change an image to a new width.|The height follows the original ratio. JPEG stays JPEG; other formats are saved as PNG. Animation is not kept.
Image Compressor|Reduce image file size.|Lower quality gives smaller files. WebP keeps transparency; JPEG fills it with white.
Unit Converter|Convert length, weight and temperature.|Pick two units of the same type. Length and weight use exact international factors.
JSON Formatter|Format, minify and check JSON.|Invalid JSON shows the parser message so you can find the mistake.
Study Timer|A focus timer you can pause.|Try 25 minutes of study and a 5 minute break. Keep this tab open; the timer shows a message and makes no sound.
Marks Percentage Calculator|Get your total and percentage.|Enter each subject’s marks separated by commas. All subjects share one maximum. Boards with best-of-five rules need only those five.'''

T = [[n.lower().replace(' ', '-'), n, a, b] for n, a, b in (l.split('|') for l in TOOLS.split('\n'))]

def cards(items):
    return '<div class="grid">' + ''.join(
        f'<a class="card" href="{site_path(f"tools/{slug}/")}"><b>{name}</b><small>{desc}</small></a>'
        for slug, name, desc, instructions in items
    ) + '</div>'

search = '<label for="q">Search tools</label><input id="q" type="search" placeholder="Try GST, image or word"><p id="none" hidden>No tool matches. Try a shorter word.</p>'

P = {
    '': ('Toolora: Free Online Tools', TAG, f'<h1>{TAG}</h1><p>{len(T)} everyday tools that run in your browser. No sign-up.</p>{search}<br>{cards(T)}'),
    'tools': ('All Tools | Toolora', 'Browse calculators, text, image and study tools.', f'<h1>All tools</h1>{search}<br>{cards(T)}'),
    'about': ('About Us | Toolora', 'What Toolora is and how it works.', '<h1>About Toolora</h1><p>Toolora is a collection of small tools for everyday study and work. Your text, numbers and images are processed on your own device.</p>'),
    'contact': ('Contact | Toolora', 'Report a problem or suggest a tool.', '<h1>Contact us</h1><p>Report a problem or suggest a tool.</p>' + (
        f'<form id="contact" data-to="{EMAIL}"><label for="msg">Message</label><textarea id="msg" name="msg" required></textarea><p><button class="b">Open in email app</button></p><p>Or write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></form>'
        if EMAIL else '<p>Our contact address is not set up yet.</p>'
    )),
    'privacy': ('Privacy Policy | Toolora', 'How Toolora handles your data.', '<h1>Privacy Policy</h1><p>Tool inputs and images are processed in your browser and are not sent to us. Your theme choice is saved on your device. We add no analytics or advertising cookies.</p><p>Our host, Cloudflare, processes technical data such as IP addresses to deliver and protect the site. Fonts load from Google Fonts, which receives your IP address. If you email us, we receive what you send.</p>'),
    'terms': ('Terms and Conditions | Toolora', 'Terms for using Toolora.', '<h1>Terms and Conditions</h1><p>Toolora is free and provided as is, without warranties. Results can contain errors: verify anything important, including tax, health and exam figures. Use the tools lawfully and only with content you have the right to use. We may change or remove tools.</p>')
}

for slug, name, description, instructions in T:
    P['tools/' + slug] = (
        f'{name}: Free Online Tool | Toolora',
        description,
        f'<h1>{name}</h1><p>{description}</p><div class="tool" data-tool="{slug}"><noscript>Turn on JavaScript to use this tool.</noscript></div><h2>How it works</h2><p>{instructions}</p><p><a href="{site_path("tools/")}">See all tools</a></p>'
    )

nav = f'<a href="{site_path("tools/")}">All tools</a><a href="{site_path("about/")}">About</a><a href="{site_path("contact/")}">Contact</a>'

def page(title, description, body, path, css, js, extra=''):
    ld = {
        '@context': 'https://schema.org',
        '@type': 'WebApplication' if path.startswith('tools/') else 'WebPage',
        'name': title.split(':')[0].split(' |')[0],
        'description': description,
        'url': f'{SITE}/{path}'
    }
    if path.startswith('tools/'):
        ld.update(applicationCategory='UtilitiesApplication', operatingSystem='Any',
                  offers={'@type': 'Offer', 'price': '0', 'priceCurrency': 'INR'})
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{description}">{extra}<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;800&amp;display=swap" rel="stylesheet">{css}<script type="application/ld+json">{json.dumps(ld)}</script></head><body><header><nav class="w" aria-label="Main"><a class="logo" href="{site_path()}">Toolora</a>{nav}<button id="theme" aria-label="Toggle dark mode">◐</button></nav></header><main class="w">{body}</main><footer><div class="w">Toolora. {TAG}<br><a href="{site_path("privacy/")}">Privacy Policy</a> · <a href="{site_path("terms/")}">Terms and Conditions</a></div></footer>{js}</body></html>'''

d = pathlib.Path('dist')
shutil.rmtree(d, ignore_errors=True)
(d / 'assets').mkdir(parents=True)
for filename in ('style.css', 'app.js'):
    shutil.copy('src/' + filename, d / 'assets' / filename)
shutil.copy('node_modules/qrcode-generator/qrcode.js', d / 'assets/qrcode.js')

urls = []
for key, (title, description, body) in P.items():
    path = key + '/' if key else ''
    urls.append(f'{SITE}/{path}')
    js = (f'<script src="{site_path("assets/qrcode.js")}"></script>' if 'qr-' in key else '') + f'<script src="{site_path("assets/app.js")}"></script>'
    (d / path).mkdir(parents=True, exist_ok=True)
    (d / path / 'index.html').write_text(page(
        title, description, body, path,
        f'<link rel="stylesheet" href="{site_path("assets/style.css")}">',
        js, f'<link rel="canonical" href="{SITE}/{path}">'
    ))

(d / '404.html').write_text(page(
    'Page not found | Toolora', 'Page not found.',
    f'<h1>Page not found</h1><p><a href="{site_path("tools/")}">Browse all tools</a></p>',
    '404', f'<link rel="stylesheet" href="{site_path("assets/style.css")}">',
    f'<script src="{site_path("assets/app.js")}"></script>'
))
(d / 'sitemap.xml').write_text(
    '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
    ''.join(f'<url><loc>{url}</loc></url>' for url in urls) + '</urlset>'
)
(d / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')

body = P[''][2].replace('href="/tools/', 'href="#').replace('/"><b>', '"><b>') + ''.join(
    f'<h2 id="{slug}">{name}</h2><div class="tool" data-tool="{slug}"></div>'
    for slug, name, description, instructions in T
)
pre = page(
    'Toolora preview', 'Preview', body, '',
    '<style>' + open('src/style.css').read() + '</style>',
    '<script>' + (d / 'assets/qrcode.js').read_text() + '</script><script>' +
    open('src/app.js').read() + '</script>'
)
pathlib.Path('preview.html').write_text(re.sub(r'href="/[^"]*"', 'href="#"', pre))
