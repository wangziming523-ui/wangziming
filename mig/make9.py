# -*- coding: utf-8 -*-
"""527(新西兰10日,B模板) + 471(美国19日,dy-day模板)：文字取 91 原文。产出 au_mig9.py"""
import os, re, html, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = '/tmp/mg'
TODAY = datetime.date(2026, 12, 21)
BAN = ['辽宁中青旅', '优享德', '优享', '国企', '大连长龙', '中青旅']
MAP = {
    '527': ('nz-south-north-10-whale', 'images/aus-nz-queenstown.jpg', '澳新',
            '新西兰访客签证与 NZeTA，由我社代递交，材料按团期倒排。'),
    '471': ('usa-hawaii-mexico-19', 'images/usa-west.jpg', '欧美远途',
            '美国 B1/B2 签证需面签，我社代约面谈时段；墨西哥持有效美签免签入境。'),
}


def txt(s):
    s = re.sub(r'<br\s*/?>', '\n', s)
    s = re.sub(r'</p>', '\n', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s).replace('\u00a0', ' ')
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\n{3,}', '\n\n', s)
    return s.strip()


def clean(s):
    for b in BAN:
        s = s.replace(b, '')
    s = re.sub(r'[ \t]{2,}', ' ', s)
    return s.strip()


def flat(s):
    return re.sub(r'　{2,}', '　', re.sub(r'\n+', '　', s)).strip('　')


CN = {'零': 0, '一': 1, '二': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8, '九': 9}


def cn2int(t):
    if t.isdigit():
        return int(t)
    if '十' not in t:
        return CN.get(t, 0)
    a, _, b = t.partition('十')
    return (CN.get(a, 1) if a else 1) * 10 + (CN.get(b, 0) if b else 0)


def days_of(h):
    d = []
    for part in h.split('<div class="day">')[1:]:
        m = re.search(r'class="dno">第([0-9一二三四五六七八九十]+)天', part)
        if not m:
            continue
        t = re.search(r'class="dtt">(.*?)</span>', part, re.S)
        ps = re.findall(r'<p(?: class="meta")?>(.*?)</p>', part, re.S)
        metas = re.findall(r'<p class="meta">(.*?)</p>', part, re.S)
        body = ''.join(x for x in ps if x not in metas)
        food = stay = ''
        mtxt = clean(txt(metas[0])) if metas else ''
        mm = re.search(r'酒店[：:]\s*([^　]{2,40})', mtxt)
        if mm:
            stay = mm.group(1).strip(' 　。')
        d.append(['D' + str(cn2int(m.group(1))),
                  re.sub(r'\s+', ' ', clean(txt(t.group(1))) if t else ''),
                  clean(flat(txt(body))), '', stay])
    if d:
        return d
    for part in h.split('<div class="dy-day">')[1:]:
        m = re.search(r'class="d">D(\d+)', part)
        if not m:
            continue
        t = re.search(r'<div class="ttl">(.*?)</div>', part, re.S)
        mt = re.search(r'<div class="meta">(.*?)</div>', part, re.S)
        ds = re.search(r'<div class="desc">(.*?)</div>', part, re.S)
        meal = stay = ''
        if mt:
            mtext = clean(txt(mt.group(1)))
            mm = re.search(r'用餐[：:]\s*([^；;]+)', mtext)
            if mm:
                meal = mm.group(1).strip()
            ms = re.search(r'住\s*([^；;]+)', mtext)
            if ms:
                stay = ms.group(1).strip()
        d.append(['D' + m.group(1), clean(txt(t.group(1))) if t else '',
                  clean(flat(txt(ds.group(1)))) if ds else '', meal, stay])
    return d


def rows_of(h):
    out = []
    if 'dy-table' in h:
        for tr in re.findall(r'<tr[^>]*>(.*?)</tr>', h, re.S):
            cells = [clean(txt(c)) for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', tr, re.S)]
            if len(cells) < 3 or not re.match(r'\d{4}-\d{2}-\d{2}', cells[0]):
                continue
            price = re.sub(r'[^\d]', '', cells[-2])
            seat = cells[-1]
            left = re.search(r'余\s*(\d+)', seat)
            if left and int(left.group(1)) <= 0:
                continue
            if re.search(r'满|售罄', seat):
                continue
            vd = re.search(r'\d{4}-\d{2}-\d{2}', cells[3]) if len(cells) > 4 else None
            if vd:
                try:
                    if (datetime.date(*map(int, vd.group(0).split('-'))) - TODAY).days < 20:
                        continue
                except Exception:
                    pass
            if not price:
                continue
            out.append([cells[0][:10], '{:,}'.format(int(price)),
                        ('余 ' + left.group(1)) if left else (seat or '以出团通知为准'),
                        ('送签 ' + vd.group(0)) if vd else '随团送签',
                        cells[2] if len(cells) > 3 else ''])
    if not out:
        ds = re.search(r"title='出团日期'>[^<]*：</td>\s*<td[^>]*>\s*<span[^>]*>([^<]*)</span>", h)
        pm = re.search(r"id='realMallAmount'[^>]*>([\d.]+)", h)
        if ds and pm:
            price = '{:,}'.format(int(float(pm.group(1))))
            for x in re.split(r'[/、,，]', ds.group(1)):
                x = x.strip()
                if not re.match(r'\d{4}-\d{2}-\d{2}', x):
                    continue
                try:
                    if (datetime.date(*map(int, x.split('-'))) - TODAY).days < 25:
                        continue
                except Exception:
                    continue
                out.append([x, price, '以报名当日系统为准', '以送签截止为准', ''])
    seen, uniq = set(), []
    for r in out:
        if r[0] in seen:
            continue
        seen.add(r[0])
        uniq.append(r)
    return sorted(uniq, key=lambda r: r[0])


def chips_of(title, desc):
    cand = re.findall(r'[【\[]([^】\]]{2,14})[】\]]', title + '|' + desc)
    if len(cand) < 5:
        for seg in re.split(r'[，。、＋+｜|·_]', title + '，' + desc):
            seg = seg.strip(' （）()')
            if 2 <= len(seg) <= 14 and seg not in cand:
                cand.append(seg)
            if len(cand) >= 5:
                break
    seen, out = set(), []
    for c in cand:
        c = c.strip()
        if c and c not in seen:
            seen.add(c)
            out.append(c)
        if len(out) == 5:
            break
    return out


def kw_of(title, desc):
    parts = [p for p in re.split(r'[｜|＋+、，,_\s]+', title) if 1 < len(p) <= 12]
    keep = [p for p in parts if p not in parts[:parts.index(p)]]
    out = list(keep[:10])
    if len(out) < 4:
        for c in chips_of(title, desc):
            if c not in out:
                out.append(c)
    return ','.join([x for x in out if x][:10])


mig, dep, log = [], [], []
for pid, (slug, cover, grp, visa) in MAP.items():
    h = open(os.path.join(SRC, 'p%s.html' % pid), encoding='utf-8', errors='ignore').read()
    tm = re.findall(r'<title>([^<]*)', h)
    title = clean(re.sub(r'[-_]大连逗游旅行网.*$', '', (tm or [''])[0]))
    main = re.sub(r'\s+', ' ', re.split(r'[｜|]', title)[0].split('_')[0].strip()).replace('+', '、')
    metas = re.findall(r'<meta[^>]+name="[Dd]escription"[^>]+content="([^"]*)"', h)
    desc = clean(html.unescape(metas[0])) if metas else ''
    d = days_of(h)
    r = rows_of(h)
    if not desc:
        desc = main + '，' + (d[0][2][:90] if d else '')
    pricenote = ''
    k = h.find('价格按双人入住')
    if k > 0:
        pricenote = clean(txt(h[k:k + 1500]).split('\n')[0])[:240]
    notes = ([pricenote] if pricenote else []) + [
        '行程与航班时刻以出团通知单和当期行程单为准；旺季可能调整入住城市与先后顺序。',
        visa,
        '报价不含护照费、单房差与个人消费；自费项目现场按身体条件选择。']
    faqs = [('这条线走几天、经过哪些城市？', '%s，共 %d 天。' % (main, len(d))),
            ('价格与团期怎么算？', (r[0][0] + ' 起 ' + r[0][1] + ' 元/人，共 %d 个团期；' % len(r) if r
                              else '当期团期以报名时系统为准；') + '最终以出团通知与合同为准。'),
            ('费用包含什么？', (pricenote[:150] + '…') if pricenote else '含国际与内陆机票、签证、门票与酒店，具体以合同为准。'),
            ('需要什么签证？', visa)]
    mig.append((slug, dict(grp=grp, h1=main, seo_title=(main + '｜大连逗游旅行网')[:58], desc=desc[:220],
                           kw=kw_of(title, desc), img=cover, alt=main + '线路实拍封面',
                           lead=desc[:180], chips=chips_of(title, desc), days=d,
                           notes=notes, faqs=faqs, note=notes[-1][:60])))
    dep.append((slug, dict(note='团期与余位来自供应商当期计划，以报名当日系统显示为准。', rows=r)))
    log.append('%s %s 天%d 团%d' % (pid, slug, len(d), len(r)))

L = ['# -*- coding: utf-8 -*-', '"""527/471 搬运数据（勿手改，由 mig/make9.py 生成）。"""', 'MIG9 = {}', 'MIGDEP9 = {}', '']
for slug, v in mig:
    L.append('MIG9[%r] = {' % slug)
    for k, val in v.items():
        L.append('    %r: %r,' % (k, val))
    L.append('}')
for slug, v in dep:
    L.append('MIGDEP9[%r] = %r' % (slug, v))
open(os.path.join(ROOT, 'au_mig9.py'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('OK | ' + ' | '.join(log))
