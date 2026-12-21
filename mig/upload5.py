# -*- coding: utf-8 -*-
"""第二批澳新 23 条：单页上传 + 频道页/首页/sitemap 增量补丁（不整站覆盖线路页）"""
import os, re, sys, subprocess, urllib.request, ssl
ssl._create_default_https_context = ssl._create_unverified_context
ROOT = '/Users/wangziming/项目/官网'
sys.path.insert(0, ROOT)
B = 'oss://douyou-new91ly'
OSS = '/Users/wangziming/bin/ossutil'
from au_mig5 import MIG5
slugs = list(MIG5.keys())
UP = os.environ.get('NOUP') != '1'


def up(src, dst):
    r = subprocess.run([OSS, 'cp', '-f', src, B + '/' + dst], capture_output=True, text=True)
    return r.returncode == 0


def get(url):
    r = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    return urllib.request.urlopen(r, timeout=60).read().decode('utf-8', 'ignore')


bad = []
if UP:
    for s in slugs:
        if not up(os.path.join(ROOT, 'lines/%s.html' % s), 'lines/%s.html' % s):
            bad.append('page:' + s)
print('UP pages', len(slugs), 'OK' if not bad else bad)

ob = get('https://new.91ly.cn/outbound.html')
loc = open(os.path.join(ROOT, 'outbound.html'), encoding='utf-8').read()
oi = ob.find('id="out-oceania"')
oe = ob.find('</section>', oi)
li = loc.find('id="out-oceania"')
le = loc.find('</section>', li)
cards = re.findall(r'<article class="card">.*?</article>', loc[li:le], re.S)
sel = [c for c in cards if any('/lines/%s.html' % s in c for s in slugs)]
print('local oceania cards', len(cards), 'matched', len(sel))
assert len(sel) == len(slugs), 'local card mismatch'
dup = [c for c in sel if c in ob]
assert not dup, 'already on live: %d' % len(dup)
grid_end = ob.rfind('</div>', oi, oe)
newob = ob[:grid_end] + '\n'.join(sel) + '\n' + ob[grid_end:]
mcnt = re.search(r'region-count">([^<]*)<', ob[oi:oe])
old_n = int(re.search(r'(\d+)', mcnt.group(1)).group(1))
newob2 = ob[:oi] + newob[oi:].replace('region-count">%d 条线路<' % old_n,
                                     'region-count">%d 条线路<' % (old_n + len(sel)), 1)
assert newob2.count('<article class="card">') == ob.count('<article class="card">') + len(sel)
open('/tmp/n_outbound.html', 'w', encoding='utf-8').write(newob2)
print('outbound cards %d -> %d, count %d -> %d' % (ob.count('<article class="card">'),
                                                   newob2.count('<article class="card">'),
                                                   old_n, old_n + len(sel)))

ix = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
print('local index lines', ix.count('/lines/'), 'KB', round(len(ix.encode()) / 1024))

sm = get('https://new.91ly.cn/sitemap.xml')
tpl = re.findall(r'<url>.*?</url>', sm, re.S)[0]
add = ''.join(re.sub(r'<loc>.*?</loc>', '<loc>https://new.91ly.cn/lines/%s.html</loc>' % s, tpl) for s in slugs
              if '/lines/%s.html' % s not in sm)
sm2 = sm.replace('</urlset>', add + '\n</urlset>', 1)
open('/tmp/n_sitemap.xml', 'w', encoding='utf-8').write(sm2)
print('sitemap', sm.count('<url>'), '->', sm2.count('<url>'))

if UP:
    for f, d in [('/tmp/n_outbound.html', 'outbound.html'),
                 (os.path.join(ROOT, 'index.html'), 'index.html'),
                 ('/tmp/n_sitemap.xml', 'sitemap.xml')]:
        print('UP', d, 'OK' if up(f, d) else 'FAIL', f)


def head(u):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30)
        return r.status, len(r.read())
    except Exception as e:
        return 'ERR', str(e)[:40]


for s in slugs[:4]:
    print('CHK', s, head('https://new.91ly.cn/lines/%s.html' % s))
print('CHK img', head('https://new.91ly.cn/images/aus-nz-reef.jpg'))
