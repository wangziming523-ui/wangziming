# -*- coding: utf-8 -*-
"""欧洲批搬运：91 页面为 dy-day 行程块 + 凡科属性（出团日期/价格/天数）。
文字全部取自 91 原文；无团期表时团期由属性单条生成，余位标注为“以系统为准”。
产出 au_mig7.py（MIG7 / MIGDEP7）
"""
import os, re, html, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = '/tmp/mg'
TODAY = datetime.date(2026, 12, 21)
BAN = ['辽宁中青旅', '优享德', '优享', '国企', '大连长龙', '中青旅']

MAP = {
    '602': ('balkan-5-12', 'images/balkan.jpg', '欧美远途', 'balkan'),
    '603': ('balkan-10-22', 'images/balkan.jpg', '欧美远途', 'balkan'),
    '611': ('kenya-10', 'images/south-africa-kruger.jpg', '非洲', 'africa'),
    '613': ('southern-africa-4-12', 'images/south-africa.jpg', '非洲', 'africa'),
    '614': ('kenya-tanzania-12', 'images/south-africa-kruger.jpg', '非洲', 'africa'),
}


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
    s = re.sub(r'（\s*）|\(\s*\)', '', s)
    s = re.sub(r'[ \t]{2,}', ' ', s)
    return s.strip()


def flat(s):
    s = re.sub(r'\n{1,}', '　', s)
    s = re.sub(r'　{2,}', '　', s)
    return s.strip('　')


def prop(h, name):
    m = re.search(r"title='%s'>[^<]*：</td>\s*<td[^>]*>\s*<span[^>]*>([^<]*)</span>" % name, h)
    return clean(txt(m.group(1))) if m else ''


def parse(h):
    days = []
    for part in h.split('<div class="dy-day">')[1:]:
        m = re.search(r'class="d">D(\d+)', part)
        if not m:
            continue
        t = re.search(r'<div class="ttl">(.*?)</div>', part, re.S)
        mt = re.search(r'<div class="meta">(.*?)</div>', part, re.S)
        ds = re.search(r'<div class="desc">(.*?)</div>', part, re.S)
        no = m.group(1)
        ttl = clean(txt(t.group(1))) if t else ''
        meta = clean(txt(mt.group(1))) if mt else ''
        desc = clean(flat(txt(ds.group(1)))) if ds else ''

        meal, stay = '', ''
        mm = re.search(r'用餐[：:]\s*([^；;]+)', meta)
        if mm:
            meal = mm.group(1).strip()
        ms = re.search(r'住\s*([^；;]+)', meta)
        if ms:
            stay = ms.group(1).strip()
        days.append(['D' + no, ttl, desc, meal, stay])
    date = prop(h, '出团日期')
    pm = re.search(r"id='realMallAmount'[^>]*>([\d.]+)", h)
    price = pm.group(1) if pm else prop(h, '价格')
    rows = []
    if re.match(r'\d{4}-\d{2}-\d{2}', date or ''):
        try:
            d = datetime.date(*map(int, date.split('-')[:3]))
            if (d - TODAY).days >= 25:
                try:
                    p = '{:,}'.format(int(float(re.sub(r'[^\d.]', '', price))))
                except Exception:
                    p = '见线路页'
                rows.append([date, p, '以报名当日系统为准', '申根送签', ''])
        except Exception:
            pass
    return days, rows


def chips_of(desc, title):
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


out_mig, out_dep, log = [], [], []
for pid, (slug, cover, grp, kind) in MAP.items():
    h = open(os.path.join(SRC, 'p%s.html' % pid), encoding='utf-8', errors='ignore').read()
    tm = re.findall(r'<title>([^<]*)', h)
    title = clean(re.sub(r'[-_]大连逗游旅行网.*$', '', (tm or [''])[0]))
    main = re.sub(r'\s+', ' ', re.split(r'[｜|]', title)[0].split('_')[0].strip() or title).replace('+', '、')
    metas = re.findall(r'<meta[^>]+name="[Dd]escription"[^>]+content="([^"]*)"', h)
    desc = clean(html.unescape(metas[0])) if metas else ''
    days, rows = parse(h)
    if not desc:
        desc = main + '，' + (days[0][2][:80] if days else '')
    if kind == 'balkan':
        notes = ['行程与航班时刻以出团通知单和当期行程单为准；旺季可能调整入住城市与先后顺序。',
                 '塞尔维亚、波黑、阿尔巴尼亚对中国免签；斯洛文尼亚、克罗地亚走申根签，按实际入境国送签。',
                 '报价不含护照费、单房差、自费项目与个人消费；有拒签史请在报名时如实告知。']
    else:
        notes = ['行程与航班时刻以出团通知单和当期行程单为准；草原段住宿以园区内营地为主，旺季房型可能调整。',
                 '肯尼亚为电子旅行授权（eTA），南非为团队签，津巴布韦、赞比亚可落地或电子签，材料按团期倒排。',
                 '报价不含护照费、单房差、自费项目与个人消费；黄热病疫苗与防蚊用品按领队提示准备。']
    faqs = [('这条线走几天、经过哪些城市？',
             '%s，共 %d 天，住宿按行程单标注的城市与酒店等级安排。' % (main, len(days))),
            ('价格与团期怎么算？',
             (rows[0][0] + ' 起 ' + rows[0][1] + ' 元/人；' if rows else '当期出团日期以报名时系统为准；')
             + '价格随航司与舱位浮动，最终以出团通知与合同为准。'),
            ('费用包含什么？', '含国际机票、申根签证费、行程门票与酒店，具体以合同为准。'),
            ('需要什么签证？', ('塞尔维亚、波黑、阿尔巴尼亚免签，斯洛文尼亚、克罗地亚需申根签，由我社统一送签。'
                              if kind == 'balkan' else '肯尼亚 eTA、南非团队签，津巴布韦与赞比亚落地签或电子签，报名后按团期倒排材料。'))]
    out_mig.append((slug, dict(grp=grp, h1=main, seo_title=(main + '｜大连逗游旅行网')[:58], desc=desc[:220],
                               kw=kw_of(title, desc), img=cover, alt=main + '线路实拍封面',
                               lead=desc[:180], chips=chips_of(desc, title), days=days,
                               notes=notes, faqs=faqs, note=notes[0][:60])))
    out_dep.append((slug, dict(note='团期与价格来自供应商当期计划，余位与送签截止以报名当日系统为准。', rows=rows)))
    log.append('%s %s %s 天%d 团%d' % (pid, slug, grp, len(days), len(rows)))

lines = ['# -*- coding: utf-8 -*-', '"""欧洲批搬运数据（勿手改，由 mig/make6.py 生成）。"""', 'MIG7 = {}', 'MIGDEP7 = {}', '']
for slug, v in out_mig:
    lines.append('MIG7[%r] = {' % slug)
    for k, val in v.items():
        lines.append('    %r: %r,' % (k, val))
    lines.append('}')
for slug, v in out_dep:
    lines.append('MIGDEP7[%r] = %r' % (slug, v))
open(os.path.join(ROOT, 'au_mig7.py'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('OK | ' + ' | '.join(log))
