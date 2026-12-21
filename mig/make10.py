import re, datetime

TODAY = datetime.date.today()

MAP = {
    '442': dict(slug='spain-portugal-14', grp='欧洲', img='images/spain-portugal.jpg',
                h1='西班牙+葡萄牙14日跟团游', start='成都'),
    '443': dict(slug='italy-sicily-15', grp='欧洲', img='images/italy.jpg',
                h1='意大利+西西里15日跟团游', start='上海'),
    '576': dict(slug='france-switzerland-12', grp='欧洲', img='images/alps-europe.jpg',
                h1='法国瑞士12日跟团游', start='成都'),
}


def clean(s):
    return re.sub(r'\s+', ' ', s).strip()


def txt(s):
    s = re.sub(r'<br\s*/?>', '\n', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = (s.replace('&nbsp;', ' ').replace('&amp;', '&')
         .replace('&quot;', '"').replace('&#39;', "'").replace('&mdash;', '—'))
    return clean(s)


def days_of(h):
    out = []
    if 'dy-day' in h:
        for blk in h.split('<div class="dy-day">')[1:]:
            d = re.search(r'<span class="d">(D\d+)</span>', blk)
            t = re.search(r'<div class="ttl">(.*?)</div>', blk, re.S)
            m = re.search(r'<div class="meta">(.*?)</div>', blk, re.S)
            de = re.search(r'<div class="desc">(.*?)</div>', blk, re.S)
            if not d:
                continue
            out.append((d.group(1), txt(t.group(1)) if t else '',
                        txt(de.group(1)) if de else '', '',
                        txt(m.group(1)) if m else ''))
    else:
        pat = (r'>D(\d+)</span><span style="color:#12355B;font-size:15px;font-weight:bold;">'
               r'(.*?)</span>.*?</td></tr><tr><td[^>]*>(.*?)</td>')
        for m in re.finditer(pat, h, re.S):
            body = txt(m.group(3))
            mm = re.search(r'(住宿[：:][^\n]{0,40}|餐食[：:][^\n]{0,40})', body)
            out.append(('D%s' % m.group(1), txt(m.group(2)), body, '',
                        mm.group(1) if mm else ''))
    return out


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
            p = '{:,}'.format(int(float(pm.group(1))))
            for x in re.split(r'[/、,，]', ds.group(1)):
                x = x.strip()[:10]
                if not re.match(r'\d{4}-\d{2}-\d{2}', x):
                    continue
                try:
                    if (datetime.date(*map(int, x.split('-'))) - TODAY).days < 20:
                        continue
                except Exception:
                    pass
                out.append([x, p, '以报名当日系统为准', '以送签截止为准', ''])
    return out


def build(i, h):
    m = MAP[i]
    days, rows = days_of(h), rows_of(h)
    raw = txt(re.search('<title>(.*?)</title>', h, re.S).group(1))
    raw = re.split(r'[-－]大连逗游|[-－]辽宁中青旅|_?[^_]*集散$', raw)[0].strip()
    main = re.split(r'[｜|_]', raw)[0]
    rest = re.split(r'[｜|]', raw)[1] if re.split(r'[｜|]', raw).__len__() > 1 else ''
    chips = [clean(x) for x in re.split(r'[+＋]', re.split(r'[_]', rest)[0]) if clean(x)][:5]
    h1 = m['h1']
    n = len([d for d in days if d[1] or d[2]])
    lo = min(int(r[1].replace(',', '')) for r in rows) if rows else 0
    hi = max(int(r[1].replace(',', '')) for r in rows) if rows else 0
    price_txt = ('%s 元起' % '{:,}'.format(lo)) if rows else ''
    cnt = ip = ''.join(chips[:3])
    lead = ('%s，%s 等精华景点一价全含；%s集散、可配全国联运，含申根签证与司导服务费；'
            '%s，%d 个团期可选。大连逗游旅行网，电话13841124431。'
            % (h1, ip or '精选城市与经典景点', m['start'], price_txt, len(rows)))
    desc = lead
    kw = ','.join(chips[:5] + ['可配全国联运', '申根签证'])
    v = dict(grp=m['grp'], h1=h1,
             seo_title=h1 + '｜大连逗游旅行网',
             desc=desc, kw=kw, img=m['img'],
             alt=h1 + '线路实拍封面', lead=lead, chips=chips,
             days=days, notes=[
                 '行程与航班时刻以出团通知单和当期行程单为准；旺季可能调整入住城市与先后顺序。',
                 '申根签证由我社统一代递交，材料按团期倒排，请提前准备在职或在读证明。',
                 '报价不含护照费、单房差与个人消费；自费项目现场按身体条件选择。'],
             faqs=[('这条线走几天、怎么集散？', '%s，共 %d 天，%s集散。' % (h1, n, m['start'])),
                   ('价格与团期怎么算？', ('%s 起 %s 元/人，共 %d 个团期；最终以出团通知与合同为准。'
                                        % (rows[0][0], price_txt.replace(' 元起', ''), len(rows)))
                   if rows else ('团期与价格以当期系统为准，请来电确认。')),
                   ('签证和费用包含什么？', '含团队申根签证（我社代递交）、国际段机票、酒店、门票与司导服务费；不含护照费、单房差与个人消费。')],
             note='报价不含护照费、单房差与个人消费；自费项目现场按身体条件选择。')
    v['rows'] = rows
    return v, len(days), len(rows)


out = ['# -*- coding: utf-8 -*-', 'MIG10 = {']
for i in MAP:
    h = open('/tmp/mg/p%s.html' % i, encoding='utf-8', errors='ignore').read()
    v, nd, nr = build(i, h)
    print(i, MAP[i]['slug'], '天', nd, '团', nr, '价', v['faqs'][1][1][:30])
    out.append(' %r: %r,' % (MAP[i]['slug'], v))
out.append('}')
open('au_mig10.py', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('OK')
