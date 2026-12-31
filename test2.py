import subprocess, time, sys, pathlib
from playwright.sync_api import sync_playwright

srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8766', '-d', 'dist'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)
B = 'http://localhost:8766'
r = {}
try:
    with sync_playwright() as p:
        br = p.chromium.launch()
        c = br.new_context(permissions=['clipboard-read', 'clipboard-write'])
        g = c.new_page()
        errs = []
        g.on('pageerror', lambda e: errs.append(str(e)))
        g.route('**/fonts.g*/**', lambda x:x.abort())
        g.goto(B + '/tools/case-converter/')
        g.fill('[data-k=s]', 'abc')
        g.click('.row .b')
        g.click('text=Copy')
        r['copy'] = g.evaluate('navigator.clipboard.readText()') == 'ABC'
        t = g.evaluate('document.documentElement.dataset.theme')
        g.click('#theme')
        n = g.evaluate('document.documentElement.dataset.theme')
        g.reload()
        r['dark mode'] = n != t and g.evaluate('document.documentElement.dataset.theme') == n
        g.goto(B + '/contact/')
        r['contact form'] = g.locator('#contact').count() == 1
        g.goto(pathlib.Path('preview.html').resolve().as_uri())
        g.fill('[data-tool=bmi-calculator] [data-k=w]', '70')
        g.fill('[data-tool=bmi-calculator] [data-k=h]', '175')
        g.click('[data-tool=bmi-calculator] .b')
        r['preview file'] = '22.9' in g.inner_text('[data-tool=bmi-calculator] pre')
finally:
    srv.kill()
print(r, errs)
