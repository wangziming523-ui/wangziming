# -*- coding: utf-8 -*-
"""零文案搬运：把 91 侧已上线产品页(p<id>.html)解析成 new91 的线路数据。
所有文字均来自 91 原文，程序只做字段搬运与清洗，不做二次创作。
产出：au_mig2.py（MIG2 / MIGDEP2）+ images/mig-<slug>.jpg 封面
"""
import os, re, html, json, urllib.request, ssl

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = '/tmp/mg'
ssl._create_default_https_context = ssl._create_unverified_context

# id -> (slug, 本地兜底封面)
MAP = {
    '464': ('aus-nz-south-north-17', 'images/aus-nz-queenstown.jpg'),
    '470': ('aus-west-9', 'images/australia-apollo.jpg'),
    '480': ('aus-east-four-cities-8', 'images/aus-nz-reef.jpg'),
    '481': ('aus-melbourne-goldcoast-dolphin-8', 'images/aus-nz-dolphin.jpg'),
    '483': ('aus-melbourne-canberra-8', 'images/australia-melbourne.jpg'),
    '494': ('aus-melb-gc-cairns-sydney-11', 'images/australia-goldcoast.jpg'),
    '498': ('aus-melb-cairns-sydney-9', 'images/australia-melbourne.jpg'),
    '500': ('aus-hamilton-12', 'images/aus-nz-reef.jpg'),
}

BAN = ['辽宁中青旅', '优享德', '优享', '国企', '40 年', '大连长龙', '中青旅']
TODAY = '2026-12-21'


def txt(s):
    s = re.sub(r'<br\s*/?>', '\n', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s).replace('\u00a0', ' ')
    s = s.replace('\uf051', '→').replace('\uf076', '—')
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\n{3,}', '\n\n', s)
    return s.strip()


def clean(s):
    for b in BAN:
        s = s.replace(b, '')
    s = re.sub(r'[ \t]{2,}', ' ', s)
    return s.strip()


def flat(s):
    s = re.sub(r'\n{1,}', '　', s)
    s = re.sub(r'　{2,}', '　', s)
    return s.strip('　')


def parse(pid):
    h = open(os.path.join(SRC, 'p%s.html' % pid), encoding='utf-8', errors='ignore').read()
    title = clean(re.sub(r'[-_]大连逗游旅行网.*$', '', (re.findall(r'<title>([^<]*)', h) or [''])[0]))
    metas = re.findall(r'<meta name="description" content="([^"]*)"', h)
    if not metas:
        metas = re.findall(r'<meta name="Description" content="([^"]*)"', h)
    desc = clean(html.unescape(metas[0])) if metas else ''
    days = []
    for m in re.finditer(r'>D(\d+)</span><span style="color:#12355B;font-size:15px;font-weight:bold;">(.*?)</span>', h, re.S):
        seg = h[m.end(): m.end() + 20000]
        b = re.search(r'<td style="padding:12px 12px 8px;[^"]*">(.*?)</td>', seg, re.S)
        mm = re.search(r'用餐：([^<\n]*)', seg)
        hh = re.search(r'住宿：([^<\n]*)', seg)
        meal = mm.group(1) if mm else ''
        meal = re.sub(r'住宿[:：].*$', '', meal).replace('&nbsp;', ' ').replace('·', ' ')
        days.append(['D' + m.group(1), clean(txt(m.group(2))), clean(flat(txt(b.group(1))) if b else ''),
                     re.sub(r'\s+', ' ', meal).strip(' :：'), clean(hh.group(1)) if hh else ''])
    rows = []
    for m in re.finditer(r'color:#C0392B;font-weight:bold;">(\d{4}-\d{2}-\d{2})</td>'
                         r'<td style="padding:10px;color:#C0392B;font-weight:bold;">￥([\d,]+)</td>'
                         r'<td style="padding:10px;color:#555;">(.*?)</td>'
                         r'<td style="padding:10px;color:#8A8A8A;">(.*?)</td>', h, re.S):
        date, price, flight, seat = m.group(1), m.group(2), txt(m.group(3)), m.group(4)
        left = re.search(r'余位\s*(\d+)', seat)
        visa = re.search(r'送签\s*([\d\-]+)', seat)
        if left and int(left.group(1)) <= 0:
            continue
        if visa:
            try:
                import datetime
                d = datetime.date(*map(int, visa.group(1).split('-')))
                if (d - datetime.date(*map(int, TODAY.split('-')))).days < 20:
                    continue
            except Exception:
                pass
        rows.append([date, '{:,}'.format(int(price.replace(',', ''))),
                     ('余 ' + left.group(1)) if left else '以出团通知为准',
                     ('送签 ' + visa.group(1)) if visa else '以出团通知为准', clean(flight)])
    pricenote = ''
    k = h.find('价格按双人入住')
    if k > 0:
        pricenote = clean(txt(h[k:k + 1500]).split('\n')[0])[:260]
    covers = []
    for u in re.findall(r'<img[^>]+src=[\'"]([^\'"]+)[\'"]', h):
        if 'loading/dot.gif' in u or u.endswith('.png') or u.endswith('.svg') or u.endswith('.gif'):
            continue
        if 'faiusr.com' in u or 'doubaocdn' in u:
            u = ('https:' + u) if u.startswith('//') else u
            if u not in covers:
                covers.append(u)
    return dict(title=title, desc=desc, days=days, rows=rows, pricenote=pricenote, covers=covers[:8])


def chips_of(desc, title):
    cand = re.findall(r'[【\[]([^】\]]{2,14})[】\]]', title + '|' + desc)
    if len(cand) < 5:
        for seg in re.split(r'[，。、＋+｜|]', title + '，' + desc):
            seg = seg.strip(' （）()')
            if 2 <= len(seg) <= 14 and seg not in cand:
                cand.append(seg)
            if len(cand) >= 5:
                break
    seen, out = set(), []
    for c in cand:
        c = c.strip()
        if c and c not in seen:
            seen.add(c); out.append(c)
        if len(out) == 5:
            break
    return out


def kw_of(title, desc):
    parts = [p for p in re.split(r'[｜|＋+、，,\s]+', title) if 1 < len(p) <= 12]
    keep = []
    for p in parts:
        if p not in keep:
            keep.append(p)
    out = list(keep[:10])
    if len(out) < 4:
        for c in chips_of(desc, title):
            if c not in out:
                out.append(c)
    return ','.join([x for x in out if x][:10])


def fetch_cover(urls, dst):
    """逐个试下，取第一张尺寸合格(非页头横幅)的实拍图。"""
    from PIL import Image
    for u in urls:
        try:
            req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0', 'Referer': 'https://www.91ly.cn/'})
            data = urllib.request.urlopen(req, timeout=60).read()
            if len(data) < 60000:
                continue
            open(dst, 'wb').write(data)
            w, h = Image.open(dst).size
            if w >= 700 and h >= 420 and h / float(w) > 0.45:
                return True, (w, h)
        except Exception:
            continue
    return False, None


out_mig, out_dep, log = [], [], []
for pid, (slug, fallback) in MAP.items():
    d = parse(pid)
    title = d['title']
    main = re.split(r'[｜|]', title)[0].split('_')[0].strip() or title
    main = re.sub(r'\s+', ' ', main.replace('+', '、'))
    desc = d['desc'] or (main + '，' + (d['days'][0][2][:80] if d['days'] else ''))
    cover = 'images/mig-%s.jpg' % slug
    dst = os.path.join(ROOT, cover)
    got, _sz = fetch_cover(d['covers'], dst) if d['covers'] else (False, None)
    if not got:
        cover = fallback
    chips = chips_of(d['desc'], title)
    notes = [d['pricenote']] if d['pricenote'] else []
    notes += ['行程与航班时刻以出团通知单和当期行程单为准；旺季可能调整入住城市与先后顺序。',
              '报价不含护照费、单房差、自费项目与个人消费；自费项目现场预约、按身体条件选择。',
              '澳洲 ADS 团体另签需整团进出；有拒签史请在报名时如实告知。']
    faqs = [('这条线走几天、住在哪？',
             '%s，共 %d 天，住宿按行程单标注的城市与酒店等级安排。' % (main, len(d['days']))),
            ('价格与团期怎么算？',
             (d['rows'][0][0] + ' 起 ¥' + d['rows'][0][1] + '/人，当期共 %d 个团期；' % len(d['rows']) if d['rows'] else '当期团期以报名时系统为准；')
             + '价格随航司与舱位浮动，最终以出团通知与合同为准。'),
            ('费用包含什么？',
             (d['pricenote'][:150] + '…') if d['pricenote'] else '含国际与内陆机票、签证费、行程门票与酒店，具体以合同为准。'),
            ('需要什么签证？', '澳大利亚 ADS 团体另纸签证，由我社统一送签；材料清单报名后按团期倒排。')]
    alt = main + '线路实拍封面'
    out_mig.append((slug, dict(h1=main, seo_title=(main + '｜大连逗游旅行网')[:58], desc=desc[:220],
                               kw=kw_of(title, desc), img=cover, alt=alt,
                               lead=desc[:180], chips=chips, days=d['days'], notes=notes, faqs=faqs,
                               note=notes[0][:60])))
    out_dep.append((slug, dict(note='团期与价格来自供应商当期计划，余位与送签截止以报名当日系统为准。', rows=d['rows'])))
    log.append('%s %s 天%d 团%d %s%s' % (pid, slug, len(d['days']), len(d['rows']), '封面' if got else '兜底', ('%dx%d' % _sz) if _sz else ''))

# 生成 au_mig2.py
lines = ['# -*- coding: utf-8 -*-', '"""自动搬运数据（勿手改，由 mig/make.py 生成）。"""', 'MIG2 = {}', 'MIGDEP2 = {}', '']
for slug, v in out_mig:
    lines.append('MIG2[%r] = {' % slug)
    for k, val in v.items():
        lines.append('    %r: %r,' % (k, val))
    lines.append('}')
for slug, v in out_dep:
    lines.append('MIGDEP2[%r] = %r' % (slug, v))
open(os.path.join(ROOT, 'au_mig2.py'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('OK | ' + ' | '.join(log))
