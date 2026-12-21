# -*- coding: utf-8 -*-
"""第二批澳新搬运：支持两种 91 页面模板。
A = 供应商原页（>D1</span> 行程块 + 团期表四列）
B = 我社自建页（div.day 逐日 + 三列团期表）
文字全部取自 91 原文，只搬运不清洗品牌以外的内容。
产出 au_mig5.py（MIG5 / MIGDEP5）
"""
import os, re, html, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = '/tmp/mg'
TODAY = datetime.date(2026, 12, 21)

BAN = ['辽宁中青旅', '优享德', '优享', '国企', '大连长龙', '中青旅']

# id -> (slug, 模板, 兜底实拍封面)
MAP = {
    '463': ('aus-syd-mel-cairns-10', 'A', 'images/aus-nz-reef.jpg'),
    '473': ('nz-south-north-13', 'A', 'images/aus-nz-queenstown.jpg'),
    '486': ('aus-nz-14', 'A', 'images/aus-nz-reef.jpg'),
    '487': ('aus-nz-cairns-mel-15', 'A', 'images/aus-nz-reef.jpg'),
    '488': ('aus-nz-north-13', 'A', 'images/aus-nz-queenstown.jpg'),
    '489': ('aus-nz-16', 'A', 'images/aus-nz-reef.jpg'),
    '490': ('aus-nz-17', 'A', 'images/aus-nz-reef.jpg'),
    '491': ('nz-south-north-12', 'A', 'images/aus-nz-queenstown.jpg'),
    '492': ('nz-south-north-15', 'A', 'images/aus-nz-queenstown.jpg'),
    '495': ('nz-south-north-10', 'A', 'images/aus-nz-queenstown.jpg'),
    '496': ('nz-south-north-14', 'A', 'images/aus-nz-queenstown.jpg'),
    '497': ('nz-south-island-10', 'A', 'images/aus-nz-queenstown.jpg'),
    '499': ('aus-sydney-melbourne-7', 'A', 'images/australia-melbourne.jpg'),
    '502': ('aus-nz-11', 'A', 'images/aus-nz-reef.jpg'),
    '560': ('aus-cairns-mel-10', 'B', 'images/aus-nz-reef.jpg'),
    '561': ('aus-cairns-mel-9', 'B', 'images/aus-nz-reef.jpg'),
    '562': ('aus-cairns-mel-10-kuranda', 'B', 'images/aus-nz-reef.jpg'),
    '564': ('aus-cairns-mel-12', 'B', 'images/aus-nz-reef.jpg'),
    '565': ('aus-cairns-melbourne-12', 'B', 'images/aus-nz-reef.jpg'),
    '566': ('aus-east-coast-8', 'B', 'images/australia-goldcoast.jpg'),
    '567': ('aus-east-coast-10', 'B', 'images/australia-goldcoast.jpg'),
    '570': ('aus-east-coast-10-b', 'B', 'images/australia-goldcoast.jpg'),
    '571': ('aus-east-coast-10-c', 'B', 'images/australia-goldcoast.jpg'),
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


def meta_desc(h):
    m = re.findall(r'<meta[^>]+name="[Dd]escription"[^>]+content="([^"]*)"', h)
    return clean(html.unescape(m[0])) if m else ''


def parse_a(h):
    """供应商模板：D 块 + 四列团期表。"""
    days = []
    for m in re.finditer(r'>D(\d+)</span><span style="color:#12355B;font-size:15px;font-weight:bold;">(.*?)</span>', h, re.S):
        seg = h[m.end(): m.end() + 20000]
        b = re.search(r'<td style="padding:12px 12px 8px;[^"]*">(.*?)</td>', seg, re.S)
        mm = re.search(r'用餐：([^<\n]*)', seg)
        hh = re.search(r'住宿：([^<\n]*)', seg)
        meal = mm.group(1) if mm else ''
        meal = re.sub(r'住宿[:：].*$', '', meal).replace('&nbsp;', ' ').replace('·', ' ')
        days.append(['D' + m.group(1), clean(txt(m.group(2))),
                     clean(flat(txt(b.group(1))) if b else ''),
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
                d = datetime.date(*map(int, visa.group(1).split('-')))
                if (d - TODAY).days < 20:
                    continue
            except Exception:
                pass
        if not left and not visa:
            continue
        rows.append([date, '{:,}'.format(int(price.replace(',', ''))),
                     ('余 ' + left.group(1)) if left else '以出团通知为准',
                     ('送签 ' + visa.group(1)) if visa else '以出团通知为准', clean(flight)])
    pricenote = ''
    k = h.find('价格按双人入住')
    if k > 0:
        pricenote = clean(txt(h[k:k + 1500]).split('\n')[0])[:260]
    return days, rows, pricenote


def parse_b(h):
    """自建模板：div.day 逐日 + 三列团期。"""
    m = re.search(r'<div class="mask"><h1>(.*?)</h1>', h, re.S)
    title = clean(txt(m.group(1))) if m else ''
    days = []
    for m in re.finditer(r'<div class="day"><div class="dayhd"><span class="dno">(第\d+天)</span>'
                         r'<span class="dtt">(.*?)</span></div><p>(.*?)</p></div>', h, re.S):
        no, city, body = m.group(1), clean(txt(m.group(2))), clean(flat(txt(m.group(3))))
        stay = ''
        mm = re.search(r'酒店[：:]\s*([^　]{2,40})', body)
        if mm:
            stay = mm.group(1).strip(' 　。')
            body = body.replace(mm.group(0), '').strip('　 ')
        city = re.sub(r'\s+', ' ', city).replace('　', ' ')
        days.append(['D' + no.replace('第', '').replace('天', ''), city, body, '', stay])
    rows = []
    for m in re.finditer(r'<tr><td>(\d{4}-\d{2}-\d{2})</td><td>([\d,]+)</td><td[^>]*>(余\s?\d+|[^<]*)</td></tr>', h):
        date, price, seat = m.group(1), m.group(2), m.group(3)
        left = re.search(r'余\s?(\d+)', seat)
        if left and int(left.group(1)) <= 0:
            continue
        rows.append([date, '{:,}'.format(int(price.replace(',', ''))),
                     ('余 ' + left.group(1)) if left else '以出团通知为准', '以出团通知为准', ''])
    pricenote = ''
    k = h.find('class="note"')
    if k > 0:
        pricenote = clean(txt(h[k:k + 900]).split('\n')[0])[:260]
    return title, days, rows, pricenote


def chips_of(desc, title):
    cand = re.findall(r'[【\[]([^】\]]{2,14})[】\]]', title + '|' + desc)
    if len(cand) < 5:
        for seg in re.split(r'[，。、＋+｜|·]', title + '，' + desc):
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


def faq_of(main, days, rows, pricenote, visa_name):
    out = [('这条线走几天、住在哪？',
            '%s，共 %d 天，住宿按行程单标注的城市与酒店等级安排。' % (main, len(days))),
           ('价格与团期怎么算？',
            (rows[0][0] + ' 起 ¥' + rows[0][1] + '/人，当期共 %d 个团期；' % len(rows) if rows
             else '当期团期以报名时系统为准；')
            + '价格随航司与舱位浮动，最终以出团通知与合同为准。'),
           ('费用包含什么？',
            (pricenote[:150] + '…') if pricenote else '含国际与内陆机票、签证费、行程门票与酒店，具体以合同为准。'),
           ('需要什么签证？', visa_name)]
    return out


out_mig, out_dep, log = [], [], []
for pid, (slug, tpl, cover) in MAP.items():
    path = os.path.join(SRC, 'p%s.html' % pid)
    h = open(path, encoding='utf-8', errors='ignore').read()
    desc = meta_desc(h)
    pricenote = ''
    visa_name = '澳大利亚 ADS 团体另签，由我社统一送签；材料清单报名后按团期倒排。'
    if tpl == 'A':
        tm = re.findall(r'<title>([^<]*)', h)
        title = clean(re.sub(r'[-_]大连逗游旅行网.*$', '', (tm or [''])[0]))
        days, rows, pricenote = parse_a(h)
        main = re.split(r'[｜|]', title)[0].split('_')[0].strip() or title
    else:
        title, days, rows, pricenote = parse_b(h)
        main = re.split(r'[｜|]', title)[0].strip() or title
        if '新西兰' in title and '澳' not in title:
            visa_name = '新西兰访客签证，由我社统一送签；材料清单报名后按团期倒排。'
    main = re.sub(r'\s+', ' ', main.replace('+', '、'))
    if not title:
        tm = re.findall(r'<title>([^<]*)', h)
        title = clean(re.sub(r'[-_]大连逗游旅行网.*$', '', (tm or [''])[0])) or main
    if not desc:
        desc = main + '，' + (days[0][2][:80] if days else '')
    nz_only = ('新西兰' in title) and ('澳大利亚' not in title) and ('澳新' not in title)
    if nz_only:
        visa_name = '新西兰访客签证与 NZeTA，由我社代递交；材料清单报名后按团期倒排。'
    notes = [pricenote] if pricenote else []
    notes += ['行程与航班时刻以出团通知单和当期行程单为准；旺季可能调整入住城市与先后顺序。',
              '报价不含护照费、单房差、自费项目与个人消费；自费项目现场预约、按身体条件选择。',
              ('新西兰访客签证与 NZeTA 需提前在线申请，材料清单报名后按团期倒排；有拒签史请如实告知。' if nz_only
               else 'ADS 团体另签需整团进出；有拒签史请在报名时如实告知。')]
    out_mig.append((slug, dict(h1=main, seo_title=(main + '｜大连逗游旅行网')[:58], desc=desc[:220],
                               kw=kw_of(title, desc), img=cover, alt=main + '线路实拍封面',
                               lead=desc[:180], chips=chips_of(desc, title), days=days,
                               notes=notes, faqs=faq_of(main, days, rows, pricenote, visa_name),
                               note=notes[0][:60], **({'kind': 'oceania_nz'} if nz_only else {}))))
    out_dep.append((slug, dict(note='团期与价格来自供应商当期计划，余位与送签截止以报名当日系统为准。',
                               rows=rows)))
    log.append('%s %s[%s] 天%d 团%d' % (pid, slug, tpl, len(days), len(rows)))

lines = ['# -*- coding: utf-8 -*-', '"""第二批澳新搬运数据（勿手改，由 mig/make5.py 生成）。"""', 'MIG5 = {}', 'MIGDEP5 = {}', '']
for slug, v in out_mig:
    lines.append('MIG5[%r] = {' % slug)
    for k, val in v.items():
        lines.append('    %r: %r,' % (k, val))
    lines.append('}')
for slug, v in out_dep:
    lines.append('MIGDEP5[%r] = %r' % (slug, v))
open(os.path.join(ROOT, 'au_mig5.py'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('OK\n' + '\n'.join(log))
