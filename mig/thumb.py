# -*- coding: utf-8 -*-
"""为一览生成小缩略图：本地线路取 images/<img>，线上独有 16 条抓其页面首图。"""
import os, sys, re, ssl, json, urllib.request
from PIL import Image
ssl._create_default_https_context = ssl._create_unverified_context
ROOT = '/Users/wangziming/项目/官网'; sys.path.insert(0, ROOT)
TH = os.path.join(ROOT, 'images/th'); os.makedirs(TH, exist_ok=True)
import build
L = build.L


def make(src_path, out):
    im = Image.open(src_path).convert('RGB'); w, h = im.size
    t = 16 / 11.0
    if w / float(h) > t:
        nw = int(round(h * t)); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = int(round(w / t)); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    im.resize((160, 110), Image.LANCZOS).save(out, 'JPEG', quality=74, optimize=True)


ok = miss = 0
for d in L:
    src = d.get('img') or ''
    p = os.path.join(ROOT, src)
    out = os.path.join(TH, d['slug'] + '.jpg')
    if src and os.path.exists(p):
        try:
            make(p, out); ok += 1
        except Exception:
            miss += 1
    else:
        miss += 1
print('local thumbs', ok, 'miss', miss)

extra = json.load(open(os.path.join(ROOT, 'extra_lines.json'), encoding='utf-8'))
got = 0
for e in extra:
    slug = re.findall(r'/lines/([^/.]+)', e['href'])[0]
    out = os.path.join(TH, slug + '.jpg')
    if os.path.exists(out):
        got += 1; continue
    try:
        h = urllib.request.urlopen(urllib.request.Request('https://new.91ly.cn' + e['href'],
                                   headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read().decode('utf-8', 'ignore')
        u = re.findall(r'<img[^>]+src="(/images/[^"]+\.jpg)"', h)
        if not u:
            continue
        u = ('https://new.91ly.cn' + u[0])
        data = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read()
        open('/tmp/_e.jpg', 'wb').write(data)
        make('/tmp/_e.jpg', out); got += 1
    except Exception:
        pass
print('extra thumbs', got, '/', len(extra))
print('total files', len([f for f in os.listdir(TH) if f.endswith('.jpg')]),
      'avg KB', round(sum(os.path.getsize(os.path.join(TH, f)) for f in os.listdir(TH) if f.endswith('.jpg')) / 1024 / max(1, len(os.listdir(TH)))))
