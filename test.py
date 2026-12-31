import subprocess, time, re, pathlib, sys
from playwright.sync_api import sync_playwright

srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8765', '-d', 'dist'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)
B = 'http://localhost:8765'
pathlib.Path('t.svg').unlink(missing_ok=True)
cases = {
    'age-calculator': ({'a':'2000-01-31','b':'2000-03-01'}, '0 years, 1 months, 1 days'),
    'percentage-calculator': ({'x':'10','y':'250'}, '25'),
    'gst-calculator': ({'a':'100'}, '118.00'),
    'bmi-calculator': ({'w':'70','h':'175'}, '22.9'),
    'word-counter': ({'s':'one two three'}, 'Words: 3'),
    'character-counter': ({'s':'ab c'}, 'Without spaces: 3'),
    'case-converter': ({'s':'abc'}, 'ABC'),
    'unit-converter': ({'x':'2','a':'km','b':'m'}, '2000 m'),
    'json-formatter': ({'s':'{"a":1}'}, '"a": 1'),
    'marks-percentage-calculator': ({'a':'80,90'}, '85%'),
    'qr-code-generator': ({'s':'hello नमस्ते'}, None),
    'image-resizer': ({'w':'50'}, None),
    'image-compressor': ({}, None)
}
bad = []
try:
    with sync_playwright() as p:
        br = p.chromium.launch()
        g = br.new_page()
        errs = []
        g.on('pageerror', lambda e: errs.append(str(e)))
        g.set_viewport_size({'width':360,'height':700})
        g.route('**/fonts.g*/**', lambda r:r.abort())
        g.goto(B)
        g.screenshot(path='shot.png')
        for slug, (vals, exp) in cases.items():
            g.goto(f'{B}/tools/{slug}/')
            for k, v in vals.items():
                el = g.locator(f'[data-k="{k}"]')
                el.select_option(v) if el.evaluate('e=>e.tagName') == 'SELECT' else el.fill(v)
            if 'image' in slug:
                g.set_input_files('input[type=file]', 'shot.png')
            g.click('.row .b')
            g.wait_for_selector('pre:visible' if exp else '.out canvas')
            if exp and exp not in g.inner_text('pre'):
                bad.append((slug, g.inner_text('pre')))
            with g.expect_download():
                g.click('text=Download')
        g.goto(B + '/tools/study-timer/')
        g.fill('[data-k=m]', '0.02')
        g.click('text=Start')
        g.wait_for_selector('text=Time is up', timeout=5000)
        g.goto(B + '/tools/json-formatter/')
        g.click('.row .b')
        assert 'Invalid JSON' in g.inner_text('.err')
        g.goto(B)
        g.fill('#q', 'gst')
        assert g.locator('.card:visible').count() == 1
        for f in pathlib.Path('dist').rglob('*.html'):
            for h in re.findall(r'(?:href|src)="(/[^"]*)"', f.read_text()):
                t = pathlib.Path('dist') / h[1:]
                if not (t.is_file() or (t / 'index.html').is_file()):
                    bad.append(('link', h))
        over = g.evaluate('document.documentElement.scrollWidth>innerWidth')
finally:
    srv.kill()
print('failures', bad, 'js errors', errs, 'overflow', over)
