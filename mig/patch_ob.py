# -*- coding: utf-8 -*-
"""把 MIG10 三条卡片插入本地 outbound.html 的欧洲子段（样式复制现有卡）"""
import re, html, sys

ROOT = '/Users/wangziming/项目/官网'
sys.path.insert(0, ROOT)
import au_mig10

OB = ROOT + '/outbound.html'
h = open(OB, encoding='utf-8').read()

SUB = {'france-switzerland-12': 'eu-fir', 'spain-portugal-14': 'eu-sp',
       'italy-sicily-15': 'eu-south'}
OLD = {'france-switzerland-12': 'france-14', 'spain-portugal-14': 'sp-port-andorra-13',
       'italy-sicily-15': 'italy-dolomites-13'}


def clip(t, n=54):
    if len(t) <= n:
        return t
    head = t[:n]
    for sep in ('，', '。', '、', '；', '！', ' '):
        k = head.rfind(sep)
        if k >= n - 16:
            return head[:k] + '…'
    return head.rstrip('，。、；') + '…'


def card_for(slug):
    v = au_mig10.MIG10[slug]
    i = h.find('id="%s"' % SUB[slug])
    j = h.find('</section>', i)
    m = re.search(r'<article class="card">.*?</article>', h[i:j], re.S)
    tpl = m.group(0)
    old = OLD[slug]
    pts = [(d[0], d[2]) for d in v['days'][:3]]
    chips = ''.join('<span>%s</span>' % html.escape(c, quote=False) for c in v['chips'][:2])
    points = ''.join('<li>%s</li>' % html.escape(clip(p), quote=False) for _, p in pts)
    t = tpl
    t = re.sub(r'/lines/[^"]+\.html', '/lines/%s.html' % slug, t)
    t = re.sub(r'<h3><a href="[^"]+">.*?</a></h3>',
               '<h3><a href="/lines/%s.html">%s</a></h3>' % (slug, html.escape(v['h1'].split('：')[0])), t, count=1)
    t = re.sub(r'<img src="/images/[^"]+"', '<img src="/%s"' % v['img'], t)
    t = re.sub(r'alt="[^"]*"', 'alt="%s"' % html.escape(v['alt']), t, count=1)
    t = re.sub(r'<div class="meta">.*?</div>', '<div class="meta">%s</div>' % chips, t, count=1)
    t = re.sub(r'<ul>.*?</ul>', '<ul>%s</ul>' % points, t, count=1)
    return t


for slug in SUB:
    c = card_for(slug)
    i = h.find('id="%s"' % SUB[slug])
    j = h.find('</section>', i)
    ge = h.rfind('</div>', i, j)          # 该子段 grid 结束
    h = h[:ge] + '\n' + c + '\n' + h[ge:]
    print('insert', slug, '->', SUB[slug], len(c))

# 总计数 81 -> 84
i = h.find('id="out-europe"'); j = h.find('</section>', i)
m = re.search(r'region-count">(\d+) 条线路<', h[i:j])
old_n = int(m.group(1))
seg = h[i:j].replace('region-count">%d 条线路<' % old_n, 'region-count">%d 条线路<' % (old_n + 3), 1)
h = h[:i] + seg + h[j:]
open(OB, 'w', encoding='utf-8').write(h)
print('cards', h.count('<article class="card">'), 'eu count', old_n, '->', old_n + 3)
