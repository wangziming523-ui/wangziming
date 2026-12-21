# -*- coding: utf-8 -*-
"""8 条搬运线路：单页上传 + 频道页/首页/sitemap 增量补丁（绝不整站覆盖）"""
import os, sys, re, subprocess, urllib.request, ssl
ssl._create_default_https_context = ssl._create_unverified_context
ROOT = '/Users/wangziming/项目/官网'
sys.path.insert(0, ROOT)
B = 'oss://douyou-new91ly'
OSS = '/Users/wangziming/bin/ossutil'
from au_mig3 import MIG3 as MIG2
slugs = list(MIG2.keys())


def up(src, dst):
    r = subprocess.run([OSS, 'cp', '-f', src, B + '/' + dst], capture_output=True, text=True)
    return r.returncode == 0


bad = []
for s in (slugs if not os.environ.get('SKIP1') else []):
    if not up(os.path.join(ROOT, 'images/mig3-%s.jpg' % s), 'images/mig3-%s.jpg' % s):
        bad.append('img:' + s)
for s in (slugs if not os.environ.get('SKIP1') else []):
    if not up(os.path.join(ROOT, 'lines/%s.html' % s), 'lines/%s.html' % s):
        bad.append('page:' + s)
print('UP1', 'OK' if not bad else bad)

# 线上原文件（刚抓过）+ 本地构建
ob = open('/tmp/up2/L2_outbound.html', encoding='utf-8').read()
loc = open(os.path.join(ROOT, 'outbound.html'), encoding='utf-8').read()
oi, oe = ob.find('id="out-oceania"'), None
oe = ob.find('</section>', oi)
li, le = loc.find('id="out-oceania"'), loc.find('</section>', loc.find('id="out-oceania"'))
cards = re.findall(r'<article class="card">.*?</article>', loc[li:le], re.S)
sel = [c for c in cards if any('/lines/%s.html' % s in c for s in slugs)]
print('cards', len(cards), 'selected', len(sel))
assert len(sel) == 6
grid_end = ob.rfind('</div>', oi, oe)
newob = ob[:grid_end] + '\n'.join(sel) + '\n' + ob[grid_end:]
newob = newob.replace('region-count">18 条线路<', 'region-count">24 条线路<', 1)
assert newob.count('<article class="card">') == ob.count('<article class="card">') + 6
open('/tmp/up2/N_outbound.html', 'w', encoding='utf-8').write(newob)

ix = open('/tmp/up2/L2_index.html', encoding='utf-8').read()
k = ix.find('>大洋洲</a>')
assert k > 0, 'sidebar anchor not found'
end = k + len('>大洋洲</a>')
m = re.match(r'(?:\s*<a href="/lines/[^"]+\.html">[^<]+</a>)+', ix[end:end + 9000])
assert m, 'sidebar block not found'
end = end + len(m.group(0))
ins = ''.join('<a href="/lines/%s.html">%s</a>' % (s, MIG2[s]['h1'][:26]) for s in slugs)
nix = ix[:end] + ins + ix[end:]
open('/tmp/up2/N_index.html', 'w', encoding='utf-8').write(nix)
print('index +%d links' % len(slugs))

sm = open('/tmp/up2/L2_sitemap.xml', encoding='utf-8').read()
tpl = re.findall(r'<url>.*?</url>', sm, re.S)[0]
add = ''.join(re.sub(r'<loc>.*?</loc>', '<loc>https://new.91ly.cn/lines/%s.html</loc>' % s, tpl) for s in slugs)
sm2 = sm.replace('</urlset>', add + '\n</urlset>', 1)
open('/tmp/up2/N_sitemap.xml', 'w', encoding='utf-8').write(sm2)
print('sitemap', sm.count('<url>'), '->', sm2.count('<url>'))

for f, d in [('/tmp/up2/N_outbound.html', 'outbound.html'), ('/tmp/N2/N_index.html', 'index.html'),
             ('/tmp/up2/N_sitemap.xml', 'sitemap.xml')]:
    ok = up(f, d)
    print('UP2', d, 'OK' if ok else 'FAIL')


def head(u):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30)
        return r.status, len(r.read())
    except Exception as e:
        return 'ERR', str(e)[:40]


for s in slugs:
    print('CHK', s, head('https://new.91ly.cn/lines/%s.html' % s))
print('CHK outbound', head('https://new.91ly.cn/outbound.html'))
