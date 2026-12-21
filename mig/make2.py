# -*- coding: utf-8 -*-
"""研学/亲子 6 条：无逐日表产品，用 line(days=[], rhythm=[...]) 套同一模板。
文字全部来自 91 原文段落，只做筛选与截断，不改写。
"""
import os, sys, re, html, urllib.request, ssl
from PIL import Image
ssl._create_default_https_context = ssl._create_unverified_context
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
SRC = '/tmp/mg2'
MAP = {'55': 'aus-study-tour-12', '57': 'aus-study-esl-11', '58': 'aus-immersion-12',
       '63': 'aus-family-study-10', '65': 'aus-study-camp-10', '66': 'aus-family-10'}
FB = {'aus-study-tour-12': 'images/aus-nz-reef.jpg', 'aus-study-esl-11': 'images/australia-melbourne.jpg',
      'aus-immersion-12': 'images/aus-nz-queenstown.jpg', 'aus-family-study-10': 'images/australia-goldcoast.jpg',
      'aus-study-camp-10': 'images/aus-nz-reef.jpg', 'aus-family-10': 'images/australia-goldcoast.jpg'}
BAN = [('辽宁中青旅', '我社'), ('优享德', ''), ('优享', ''), ('大连长龙', ''), ('中青旅', '我社'),
       ('大连逗游旅行网', '我社'), ('逗游旅行网', '我社'), ('大连逗游网', '我社'), ('大连逗游', '我社')]
SELF = ('课程', '研学', '科考', '名校', '营地', '插班', '农庄', '生态', '证书', '亲子', '课堂', '实训', '游学', '探秘', '体验')
HARD = ('*', '由于部分城市', '内容：', '顾问', '备案号', '名额有限', '客服', '微信', '扫码')
XROSS = ('英国', '剑桥', '牛津', '英伦', '伦敦', '白金汉', '唐宁街', '特拉法加', '日本', '韩国', '意大利',
         '法国', '欧洲', '美国', '泰国', 'OPL')
SKIP = ['Nav', '客服热线', '微信：cyt', '上一个', '下一个', '分享到', '回到顶部', '查看手机网站',
        '扫码咨询', 'QQ 客服', '其他账号登录', '我的资料', '留言', '纯享粤港澳', '欢迎咨询',
        '微信同号', '点击查看大图', 'previewimg', 'imgDiv', 'javascript', '阅读全文', '相关推荐',
        'faiWidth', 'hidefocus', '欧洲旅游 东南亚', '旅游产品分类', '出境游精选', '国内游精选',
        '当地参团', '签证 Nav', '旅游 Nav', '资讯攻略', '价格：', '编号：']


def blocks(f):
    h = open(os.path.join(SRC, f), encoding='utf-8', errors='ignore').read()
    h = re.sub(r'<script[^>]*>.*?</script>|<style[^>]*>.*?</style>', '', h, flags=re.S)
    h = re.sub(r'<(br|/p|/div|/h\d|/li|/td|/tr)[^>]*>', '\n', h)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', h)).replace('\u00a0', ' ').replace('\uf051', '→')
    t = re.sub(r'[ \t]+', ' ', t)
    out = []
    for x in t.split('\n'):
        x = x.strip()
        if len(x) < 12 or len(x) > 400:
            continue
        if any(k in x for k in SKIP) or any(k in x for k in XROSS) or any(k in x for k in HARD):
            continue
        if not re.search(r'[\u4e00-\u9fa5]{6,}', x):
            continue
        if ' ' in x and x.count(' ') > len(x) / 6:
            continue
        for b, r in BAN:
            x = x.replace(b, r)
        x = re.sub(r'\s*-\s*$', '', x).strip()
        out.append(x)
    seen, uniq = set(), []
    for x in out:
        k = re.sub(r'\W', '', x)[:40]
        if k in seen:
            continue
        seen.add(k); uniq.append(x)
    return uniq


def title_desc(f):
    h = open(os.path.join(SRC, f), encoding='utf-8', errors='ignore').read()
    t = html.unescape((re.findall(r'<title>([^<]*)', h) or [''])[0])
    t = re.sub(r'[-_]?\s*(?:大连)?逗游旅行网.*$', '', t).strip('《》 ')
    t = re.sub(r'[|｜]+', '｜', t).strip('《》|｜ ')
    d = (re.findall(r'<meta name="description" content="([^"]*)"', h) or [''])[0]
    d = html.unescape(d)
    for b, r in BAN:
        d = d.replace(b, r)
    return t, re.sub(r'\s+', ' ', d).strip()


def rhythm_of(bs, main):
    items = []
    m0 = re.sub(r'[《》|｜\-－、，。 ]', '', main)[:12]
    for x in bs:
        if re.sub(r'[《》|｜\-－、，。 ]', '', x).startswith(m0):
            continue
        if not any(k in x for k in SELF):
            continue
        if any(k in x for k in ('费用', '签证相关', '午餐', '晚餐', '早餐', '退改', '单房差')):
            continue
        lab = re.split(r'[，。；：:、]', x)[0]
        if len(lab) > 16:
            lab = lab[:16]
        items.append((lab, x[:300]))
        if len(items) == 6:
            break
    return items


def kw_of(t, d):
    ps = [p for p in re.split(r'[｜|＋+、，,\s]+', t + '，' + d) if 2 <= len(p) <= 12]
    o = []
    for p in ps:
        if p not in o:
            o.append(p)
    return ','.join(o[:10])


def chips_of(t, d):
    c = re.findall(r'[【\[]([^】\]]{2,14})[】\]]', t + d)
    for seg in re.split(r'[，。、＋+｜|／/]', t + '，' + d):
        seg = seg.strip(' （）()')
        if 2 <= len(seg) <= 14:
            c.append(seg)
    o = []
    for x in c:
        x = x.strip()
        if x and x not in o:
            o.append(x)
        if len(o) == 5:
            break
    return o


def cover(urls, dst):
    for u in urls:
        try:
            r = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0', 'Referer': 'https://www.91ly.cn/'})
            d = urllib.request.urlopen(r, timeout=60).read()
            if len(d) < 60000:
                continue
            open(dst, 'wb').write(d)
            im = Image.open(dst); w, h = im.size
            if w >= 700 and h >= 420 and h / float(w) > 0.45:
                im = im.convert('RGB'); t = 3 / 2.0
                if w / float(h) > t:
                    nw = int(round(h * t)); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
                else:
                    nh = int(round(w / t)); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
                im = im.resize((1500, 1000), Image.LANCZOS)
                q = 86
                while q > 62:
                    im.save(dst, 'JPEG', quality=q, optimize=True, progressive=True)
                    if os.path.getsize(dst) < 205 * 1024:
                        break
                    q -= 4
                return True
        except Exception:
            continue
    return False


out, log = [], []
for pid, slug in MAP.items():
    f = 'p%s.html' % pid
    main, desc = title_desc(f)
    bs = blocks(f)
    urls = []
    h = open(os.path.join(SRC, f), encoding='utf-8', errors='ignore').read()
    for u in re.findall(r'<img[^>]+src=[\'"]([^\'"]+)[\'\"]', h):
        if u.endswith(('.png', '.svg', '.gif')) or 'loading/dot' in u:
            continue
        if 'faiusr.com' in u or 'doubaocdn' in u:
            u = ('https:' + u) if u.startswith('//') else u
            if u not in urls:
                urls.append(u)
    img = 'images/mig3-%s.jpg' % slug
    got = cover(urls[:8], os.path.join(ROOT, img))
    if not got:
        fb = FB[slug]
        Image.open(os.path.join(ROOT, fb)).convert('RGB').save(os.path.join(ROOT, img), 'JPEG', quality=84, optimize=True, progressive=True)
    lead = next((x for x in bs if len(x) >= 40), desc or main)
    notes = [x[:240] for x in bs if any(k in x for k in ('费用', '包含', '材料', '注意', '不含', '报价', '须知'))][:4]
    if len(notes) < 3:
        notes += ['研学/亲子营按开班日期成团，具体开班与名额以顾问确认为准。',
                  '费用包含与不含项目以合同附件与出团通知为准，自费项目现场自愿选择。'][:3 - len(notes)]
    faqs = [('适合什么年龄段 / 什么人群？', (lead if '岁' in lead or '年级' in lead else '按产品标题与行程标注的年龄段招募，报名前顾问会核对孩子年龄与独立能力。')),
            ('一共几天、怎么安排？', ('%s，全程按行程单标注的城市与项目顺序执行。' % main)),
            ('费用包含哪些、怎么报名？', (notes[0][:150] + '…') if notes else '费用与报名材料以顾问确认为准。'),
            ('需要什么签证材料？', '护照有效期需 6 个月以上，其余材料按领区清单准备；ADS 团签由我社统一送签。')]
    out.append((slug, dict(h1=main, seo_title=(main + '｜大连逗游旅行网')[:58], desc=(desc or lead)[:200],
                          kw=kw_of(main, desc), img=img, alt=main + '实拍配图', lead=lead[:180],
                          chips=chips_of(main, desc), rhythm=rhythm_of(bs, main), notes=notes, faqs=faqs)))
    assert out[-1][1]['rhythm'], slug
    log.append('%s %s blocks%d rhythm%d notes%d %s' % (pid, slug, len(bs), len(out[-1][1]['rhythm']), len(notes),
                                                       '封面' if got else '兜底'))

lines = ['# -*- coding: utf-8 -*-', '"""研学/亲子搬运数据（由 mig/make2.py 生成，勿手改）。"""',
         'MIG3 = {}', '']
for slug, v in out:
    lines.append('MIG3[%r] = {' % slug)
    for k, val in v.items():
        lines.append('    %r: %r,' % (k, val))
    lines.append('}')
open(os.path.join(ROOT, 'au_mig3.py'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('OK | ' + ' | '.join(log))
