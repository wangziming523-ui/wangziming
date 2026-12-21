import re, datetime

TODAY = datetime.date.today()

MAP = {
    '373': dict(slug='msc-goddess-11', grp='欧洲', img='images/italy.jpg', kind='europe',
                h1='MSC神女号 地中海5国11日邮轮', start='大连'),
    '374': dict(slug='msc-asia-11', grp='欧洲', img='images/europe.jpg', kind='europe',
                h1='MSC亚细亚号 西地中海5国11日邮轮', start='大连'),
    '433': dict(slug='spain-portugal-morocco-19', grp='欧洲', img='images/spain-portugal.jpg', kind='europe',
                h1='三色欧非 摩洛哥+西班牙+葡萄牙19日', start='大连'),
}
CITIES = ('北京', '上海', '成都', '广州', '深圳', '大连', '杭州', '南京', '武汉', '重庆')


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
    elif 'padding:10px 14px">D' in h:
        pat = (r'padding:10px 14px">D(\d+)｜(.*?)</td></tr><tr><td[^>]*>(.*?)</td>'
               r'(?:</tr><tr><td[^>]*>(.*?)</td>)?')
        for m in re.finditer(pat, h, re.S):
            body = txt(m.group(3))
            out.append(('D%s' % m.group(1), txt(m.group(2)), body, '',
                        txt(m.group(4) or '')))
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
    raw = re.split(r'[-－]大连逗游|[-－]辽宁中青旅', raw)[0].strip()
    parts = re.split(r'[｜|_]', raw)
    rest = parts[1] if len(parts) > 1 else ''
    tail = parts[-1] if len(parts) > 2 else ''
    chips = [clean(x) for x in re.split(r'[+＋]', rest) if clean(x)][:5]
    start = m['start']
    if not start:
        mm = re.search('|'.join(CITIES) + r'(?:浦东|天府|宝安)?(?:机场)?(?:集合|集散)', ''.join([d[2] for d in days[:1]]))
        start = mm.group(0)[:2] if mm else '上海'
    h1 = m['h1']
    n = len([d for d in days if d[1] or d[2]])
    lo = min(int(r[1].replace(',', '')) for r in rows) if rows else 0
    price_txt = ('%s 元起' % '{:,}'.format(lo)) if rows else ''
    lead = ('%s，%s 等精华景点一价全含；%s集散、可配全国联运，含签证与司导服务费；'
            '%s，%d 个团期可选。大连逗游旅行网，电话13841124431。'
            % (h1, '、'.join(chips[:3]) or '精选城市与经典景点', start, price_txt, len(rows)))
    v = dict(grp=m['grp'], kind=m['kind'], h1=h1,
             seo_title=h1 + '｜大连逗游旅行网',
             desc=lead, kw=','.join(chips[:5] + ['可配全国联运', '签证代办']),
             img=m['img'], alt=h1 + '线路实拍封面', lead=lead, chips=chips,
             days=days, rows=rows,
             notes=['行程与航班时刻以出团通知单和当期行程单为准；旺季可能调整入住城市与先后顺序。',
                    '签证由我社统一代递交，材料按团期倒排，请提前准备在职或在读证明。',
                    '报价不含护照费、单房差与个人消费；自费项目现场按身体条件选择。'],
             faqs=[('这条线走几天、怎么集散？', '%s，共 %d 天，%s集散。' % (h1, n, start)),
                   ('价格与团期怎么算？', ('%s 起 %s 元/人，共 %d 个团期；最终以出团通知与合同为准。'
                                        % (rows[0][0], price_txt.replace(' 元起', ''), len(rows)))
                   if rows else '团期与价格以当期系统为准，请来电确认。'),
                   ('签证和费用包含什么？', '含团队签证（我社代递交）、国际段机票、酒店、门票与司导服务费；不含护照费、单房差与个人消费。')],
             note='报价不含护照费、单房差与个人消费；自费项目现场按身体条件选择。')
    return v, n, len(rows), start


out = ['# -*- coding: utf-8 -*-', 'MIG17 = {}', 'MIGDEP17 = {}']
for i in MAP:
    h = open('/tmp/mg/p%s.html' % i, encoding='utf-8', errors='ignore').read()
    v, n, nr, st = build(i, h)
    print(i, MAP[i]['slug'], '天', n, '团', nr, '集散', st, '价', (v['rows'][0][1] if v['rows'] else '-'))
    out.append('MIG17[%r] = %r' % (MAP[i]['slug'], v))
    out.append("MIGDEP17[%r] = {'note': '团期与余位来自供应商当期计划，以报名当日系统显示为准。', 'rows': %r}" % (MAP[i]['slug'], v['rows']))
# end
open('au_mig17.py', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('OK')
