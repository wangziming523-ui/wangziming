# -*- coding: utf-8 -*-
import os, sys, re, subprocess, urllib.request, ssl
ssl._create_default_https_context = ssl._create_unverified_context
ROOT = '/Users/wangziming/项目/官网'; sys.path.insert(0, ROOT)
B = 'oss://douyou-new91ly'; OSS = '/Users/wangziming/bin/ossutil'
from au_mig4 import MIG4
slugs = list(MIG4)


def up(src, dst):
    r = subprocess.run([OSS, 'cp', '-f', src, B + '/' + dst], capture_output=True, text=True)
    return r.returncode == 0


print('up1', up(os.path.join(ROOT, 'images/mig3-au-visa-multi-year.jpg'), 'images/mig3-au-visa-multi-year.jpg'),
      up(os.path.join(ROOT, 'lines/au-visa-multi-year.html'), 'lines/au-visa-multi-year.html'))

loc = open(os.path.join(ROOT, 'outbound.html'), encoding='utf-8').read()
i = loc.find('id="out-visa"'); start = loc.rfind('<section', 0, i); end = loc.find('</section>', i) + len('</section>')
block = loc[start:end].replace('region-count">1 条线路<', 'region-count">1 项服务<')
print('block', len(block))

r = urllib.request.Request('https://new.91ly.cn/outbound.html', headers={'User-Agent': 'Mozilla/5.0'})
ob = urllib.request.urlopen(r, timeout=30).read().decode()
assert 'id="out-visa"' not in ob, 'already has visa block'
pos = ob.rfind('</section>') + len('</section>')
nob = ob[:pos] + '\n' + block + ob[pos:]
assert nob.count('<article class="card">') == ob.count('<article class="card">') + 1
open('/tmp/up3_outbound.html', 'w', encoding='utf-8').write(nob)

sm = urllib.request.urlopen(urllib.request.Request('https://new.91ly.cn/sitemap.xml', headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read().decode()
tpl = re.findall(r'<url>.*?</url>', sm, re.S)[0]
add = re.sub(r'<loc>.*?</loc>', '<loc>https://new.91ly.cn/lines/au-visa-multi-year.html</loc>', tpl)
nsm = sm.replace('</urlset>', add + '\n</urlset>', 1)
open('/tmp/up3_sitemap.xml', 'w', encoding='utf-8').write(nsm)

print('up2', up('/tmp/up3_outbound.html', 'outbound.html'), up('/tmp/up3_sitemap.xml', 'sitemap.xml'))
for u in ['https://new.91ly.cn/lines/au-visa-multi-year.html', 'https://new.91ly.cn/outbound.html']:
    try:
        rs = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30)
        d = rs.read().decode()
        print('CHK', rs.status, len(d), 'out-visa' in d if 'outbound' in u else '')
    except Exception as e:
        print('CHK ERR', u, str(e)[:40])
