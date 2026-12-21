# -*- coding: utf-8 -*-
"""528/540 搬运：91 页面为「蓝底日头 + 逐日表 + 四列团期表」模板（模板 D）。
文字全部取自 91 原文。产出 au_mig8.py（MIG8 / MIGDEP8）
"""
import os, re, html, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = '/tmp/mg'
TODAY = datetime.date(2026, 12, 21)
BAN = ['辽宁中青旅', '优享德', '优享', '国企', '大连长龙', '中青旅']

MAP = {
    '528': ('faroes-iceland-greenland-23', 'images/nordic-16.jpg', '欧美远途'),
    '540': ('caucasus-3-16', 'images/europe-east.jpg', '欧美远途'),
    '619': ('south-africa-namibia-12', 'images/south-africa-cape.jpg', '非洲'),
}
VISA = {
    '528': '丹麦申根签（含法罗 · 格陵兰），随团一签通行，由我社统一送签。',
    '540': '格鲁吉亚、亚美尼亚免签，阿塞拜疆电子签，由我社代办。',
    '619': '南非团队签 + 纳米比亚免签，由我社统一办理。',
}


def txt(s):
    s = re.sub(r'<br\s*/?>', '\n', s)
    s = re.sub(r'</p>', '\n', s)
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
    return re.sub(r'　{2,}', '　', s).strip('　')


def parse(h):
    parts = re.split(r'background:#12355B;color:#fff;font-size:15px;font-weight:bold;padding:10px 14px">', h)[1:]
    days = []
    for p in parts:
        head = p[:p.find('<')]
        m = re.search(r'D(\d+)', head)
        if not m:
            continue
        city = clean(head.split('｜')[-1]) if '｜' in head else clean(head)
        body = re.findall(r'<p>(.*?)</p>', p, re.S)
        desc = clean(flat(txt('\n'.join(body)))) if body else ''
        foot = re.search(r'住宿：([^｜<]*)｜餐饮：([^｜<]*)｜交通：([^<]*)', p)
        stay = clean(txt(foot.group(1))) if foot else ''
        meal = clean(txt(foot.group(2))) if foot else ''
        days.append(['D' + m.group(1), city, desc, meal, stay])
    # 团期表
    k = h.find('在售团期与报价')
    seg = h[k:k + 40000] if k > 0 else h
    rows = []
    hdr = re.findall(r'<tr>(.*?)</tr>', seg, re.S)
    names = None
    for tr in hdr[:3]:
        cs = [clean(txt(c)) for c in re.findall(r'<td[^>]*>(.*?)</td>', tr, re.S)]
        if cs and any('出发日期' in c for c in cs):
            names = cs
            break
    def idx(*keys, default=None):
        if not names:
            return default
        for i, n in enumerate(names):
            if any(k in n for k in keys):
                return i
        return default
    i_price = idx('直客价', '价格', default=1)
    i_seat = idx('余位', default=3)
    i_visa = idx('送签', default=None)
    i_fl = idx('航班', '报价口径', default=2)
    for tr in re.findall(r'<tr>(.*?)</tr>', seg, re.S):
        cells = [clean(txt(c)) for c in re.findall(r'<td[^>]*>(.*?)</td>', tr, re.S)]
        if not cells or not re.match(r'\d{4}-\d{2}-\d{2}', cells[0]):
            continue
        date = cells[0][:10]
        price = re.sub(r'[^\d]', '', cells[i_price]) if i_price < len(cells) else ''
        seat = cells[i_seat] if i_seat < len(cells) else ''
        visa_txt = cells[i_visa] if (i_visa is not None and i_visa < len(cells)) else ''
        left = re.search(r'余位?\s*(\d+)', seat) or re.search(r'^\s*(\d+)\s*$', seat)
        if left and int(left.group(1)) <= 0:
            continue
        if re.search(r'满|售罄|已满', seat):
            continue
        visa_d = re.search(r'\d{4}-\d{2}-\d{2}', visa_txt)
        if visa_d:
            try:
                if (datetime.date(*map(int, visa_d.group(0).split('-'))) - TODAY).days < 20:
                    continue
            except Exception:
                pass
        rows.append([date[:10], '{:,}'.format(int(price)) if price else '见线路页',
                     ('余 ' + left.group(1)) if left else (seat or '以出团通知为准'),
                     ('送签 ' + visa_d.group(0)) if visa_d else '随团送签',
                     cells[i_fl] if i_fl < len(cells) else ''])
    pricenote = ''
    k2 = h.find('价格按双人入住')
    if k2 > 0:
        pricenote = clean(txt(h[k2:k2 + 2000]).split('\n')[0])[:240]
    return days, rows, pricenote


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
for pid, (slug, cover, grp) in MAP.items():
    h = open(os.path.join(SRC, 'p%s.html' % pid), encoding='utf-8', errors='ignore').read()
    tm = re.findall(r'<title>([^<]*)', h)
    title = clean(re.sub(r'[-_]大连逗游旅行网.*$', '', (tm or [''])[0]))
    main = re.sub(r'\s+', ' ', re.split(r'[｜|]', title)[0].split('_')[0].strip() or title).replace('+', '、')
    metas = re.findall(r'<meta[^>]+name="[Dd]escription"[^>]+content="([^"]*)"', h)
    desc = clean(html.unescape(metas[0])) if metas else ''
    days, rows, pricenote = parse(h)
    if not desc:
        desc = main + '，' + (days[0][2][:90] if days else '')
    notes = ([pricenote] if pricenote else []) + [
        '行程与航班时刻以出团通知单和当期行程单为准；旺季可能调整入住城市与先后顺序。',
        VISA[pid],
        '报价不含护照费、单房差与个人消费；自费项目现场预约、按身体条件选择。']
    faqs = [('这条线走几天、经过哪些城市？',
             '%s，共 %d 天，住宿按行程单标注的城市与酒店等级安排。' % (main, len(days))),
            ('价格与团期怎么算？',
             (rows[0][0] + ' 起 ' + rows[0][1] + ' 元/人，当期共 %d 个团期；' % len(rows) if rows
              else '当期团期以报名时系统为准；') + '价格随航司与舱位浮动，最终以出团通知与合同为准。'),
            ('费用包含什么？', (pricenote[:150] + '…') if pricenote else '含国际与内陆机票、签证费、行程门票与酒店，具体以合同为准。'),
            ('需要什么签证？', VISA[pid])]
    out_mig.append((slug, dict(grp=grp, h1=main, seo_title=(main + '｜大连逗游旅行网')[:58], desc=desc[:220],
                               kw=kw_of(title, desc), img=cover, alt=main + '线路实拍封面',
                               lead=desc[:180], chips=chips_of(desc, title), days=days,
                               notes=notes, faqs=faqs, note=notes[-1][:60])))
    out_dep.append((slug, dict(note='团期与余位来自供应商当期计划，以报名当日系统显示为准。', rows=rows)))
    log.append('%s %s 天%d 团%d' % (pid, slug, len(days), len(rows)))

lines = ['# -*- coding: utf-8 -*-', '"""528/540 搬运数据（勿手改，由 mig/make8.py 生成）。"""', 'MIG8 = {}', 'MIGDEP8 = {}', '']
for slug, v in out_mig:
    lines.append('MIG8[%r] = {' % slug)
    for k, val in v.items():
        lines.append('    %r: %r,' % (k, val))
    lines.append('}')
for slug, v in out_dep:
    lines.append('MIGDEP8[%r] = %r' % (slug, v))
open(os.path.join(ROOT, 'au_mig8.py'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('OK | ' + ' | '.join(log))
