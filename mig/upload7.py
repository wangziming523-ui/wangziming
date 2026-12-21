# -*- coding: utf-8 -*-
"""巴尔干 2 条 + 非洲 3 条：单页上传 + 频道页两区增量插卡 + 首页 + sitemap"""
import os, re, sys, subprocess, urllib.request, ssl
ssl._create_default_https_context = ssl._create_unverified_context
ROOT = '/Users/wangziming/项目/官网'
sys.path.insert(0, ROOT)
B = 'oss://douyou-new91ly'
OSS = '/Users/wangziming/bin/ossutil'
from au_mig7 import MIG7

REG = [('out-europe', ['balkan-5-12', 'balkan-10-22']),
       ('out-africa', ['kenya-10', 'southern-africa-4-12', 'kenya-tanzania-12'])]
slugs = [s for _, g in REG for s in g]
UP = os.environ.get('NOUP') != '1'


def up(src, dst):
    r = subprocess.run([OSS, 'cp', '-f', src, B + '/' + dst], capture_output=True, text=True)
    return r.returncode == 0


def get(url):
    url = url + ('&' if '?' in url else '?') + 'v=%d' % __import__('time').time()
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
base_cards = ob.count('<article class="card">')
out = ob
total = 0
for rid, group in REG:
    li = loc.find('id="%s"' % rid)
    le = loc.find('</section>', li)
    cards = re.findall(r'<article class="card">.*?</article>', loc[li:le], re.S)
    sel = [c for c in cards if any('/lines/%s.html' % s in c for s in group)]
    print(rid, 'local cards', len(cards), 'matched', len(sel))
    assert len(sel) == len(group), 'card mismatch ' + rid
    assert not [c for c in sel if c in out], 'already live ' + rid
    oi = out.find('id="%s"' % rid)
    oe = out.find('</section>', oi)
    grid_end = out.rfind('</div>', oi, oe)
    out = out[:grid_end] + '\n'.join(sel) + '\n' + out[grid_end:]
    seg = out[oi:]
    m = re.search(r'region-count">(\d+) 条线路<', seg)
    old_n = int(m.group(1))
    out = out[:oi] + seg.replace('region-count">%d 条线路<' % old_n,
                                 'region-count">%d 条线路<' % (old_n + len(sel)), 1)
    total += len(sel)
    print(' ', rid, 'count', old_n, '->', old_n + len(sel))

assert out.count('<article class="card">') == base_cards + total
open('/tmp/n_outbound.html', 'w', encoding='utf-8').write(out)
print('outbound cards %d -> %d' % (base_cards, base_cards + total))

ix = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
print('local index lines', ix.count('/lines/'), 'KB', round(len(ix.encode()) / 1024))

sm = get('https://new.91ly.cn/sitemap.xml')
tpl = re.findall(r'<url>.*?</url>', sm, re.S)[0]
add = ''.join(re.sub(r'<loc>.*?</loc>', '<loc>https://new.91ly.cn/lines/%s.html</loc>' % s, tpl)
              for s in slugs if '/lines/%s.html' % s not in sm)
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


for s in slugs:
    print('CHK', s, head('https://new.91ly.cn/lines/%s.html' % s))
