# -*- coding: utf-8 -*-
"""签证类产品：同模板（days=[] 走亮点模块），文字取自 91 原文，删掉绝对化宣传语。
先只做 88 一条看效果，MAP 里加 id 即可续做。
"""
import os, sys, re, html, urllib.request, ssl
from PIL import Image
ssl._create_default_https_context = ssl._create_unverified_context
ROOT = '/Users/wangziming/项目/官网'; sys.path.insert(0, ROOT)
SRC = '/tmp/mg2'
MAP = {'88': 'au-visa-multi-year'}
FB = {'au-visa-multi-year': 'images/australia-melbourne.jpg'}
BAN = [('辽宁中青旅', '我社'), ('大连逗游旅行网', '我社'), ('逗游旅行网', '我社'), ('大连逗游网', '我社'),
       ('大连逗游', '我社'), ('优享德', ''), ('优享', ''), ('大连长龙', ''), ('中青旅', '我社')]
SKIP = ['Nav', '客服热线', '微信：cyt', '上一个', '下一个', '分享到', '回到顶部', '查看手机网站',
        '扫码咨询', 'QQ 客服', '其他账号登录', '我的资料', '留言', '纯享粤港澳', '欢迎咨询', '点击查看大图',
        'previewimg', 'imgDiv', 'javascript', '相关推荐', 'faiWidth', 'hidefocus', '欧洲旅游 东南亚',
        '旅游产品分类', '出境游精选', '国内游精选', '当地参团', '价格：', '编号：', '打印', '收藏']
HARD = ['99%', '100%', '19854', '1985', '第一', '最好', '绝对', '保证出签', '包过', '*', '由于部分城市',
        '客服', '微信', '扫码', '备案', 'QQ', '点击展开']
SELF = ('签证', '领区', '材料', '出签', '加签', '拒签', '护照', '电调', '证明', '受理', '翻译',
        '预约', '面签', '递签', '录指纹', '行程单', '机票', '酒店', '保险')


def scrub(x):
    x = re.sub(r'(咨询热线|联系电话|电话|热线)\s*[：:]?\s*[\d(（][\d\-/\s（）()]*\s*(（?微信同号）?)?', '', x)
    x = re.sub(r'18910375300|13841124431\s*189', '', x)
    x = re.sub(r'超高过签率|超高|独家|百度收录权威攻略点击即查', '', x)
    x = re.sub(r'\+[，,]', '，', x)
    x = re.sub(r'[！!，,]{2,}', '！', x)
    x = re.sub(r'[！!]\s*[！!]', '！', x).replace('！。', '。')
    return x.strip(' ，、！:：')
def blocks(f):
    h = open(os.path.join(SRC, f), encoding='utf-8', errors='ignore').read()
    h = re.sub(r'<script[^>]*>.*?</script>|<style[^>]*>.*?</style>', '', h, flags=re.S)
    h = re.sub(r'<(br|/p|/div|/h\d|/li|/td|/tr)[^>]*>', '\n', h)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', h)).replace('\u00a0', ' ')
    t = re.sub(r'[ \t]+', ' ', t)
    out = []
    for x in t.split('\n'):
        x = x.strip()
        if len(x) < 10 or len(x) > 380:
            continue
        if any(k in x for k in SKIP) or any(k in x for k in HARD):
            continue
        if not re.search(r'[\u4e00-\u9fa5]{4,}', x):
            continue
        for b, r in BAN:
            x = x.replace(b, r)
        x = re.sub(r'(我社)+', '我社', x).strip('}{ ')
        if x[:1] in '}{':
            continue
        out.append(re.sub(r'\s+', ' ', scrub(x)))
    seen, u = set(), []
    for x in out:
        k = re.sub(r'\W', '', x)[:36]
        if k in seen:
            continue
        seen.add(k); u.append(x)
    return u


def meta(f):
    h = open(os.path.join(SRC, f), encoding='utf-8', errors='ignore').read()
    t = html.unescape((re.findall(r'<title>([^<]*)', h) or [''])[0])
    t = re.sub(r'[-_]?\s*(?:大连)?逗游旅行网.*$', '', t).strip('《》|｜ ')
    t = re.sub(r'[|｜]+', '｜', t)
    t = re.sub(r'(我社)+', '我社', t)
    d = html.unescape((re.findall(r'<meta name="description" content="([^"]*)"', h) or [''])[0])
    for b, r in BAN:
        d = d.replace(b, r)
    d = re.sub(r'(我社)+', '我社', d)
    d = scrub(d)
    return t, re.sub(r'\s+', ' ', d).strip()


def cover(f, dst):
    h = open(os.path.join(SRC, f), encoding='utf-8', errors='ignore').read()
    urls = []
    for u in re.findall(r'<img[^>]+src=[\'"]([^\'"]+)[\'"]', h):
        if u.endswith(('.png', '.svg', '.gif')) or 'loading/dot' in u:
            continue
        if 'faiusr.com' in u or 'doubaocdn' in u:
            u = ('https:' + u) if u.startswith('//') else u
            if u not in urls:
                urls.append(u)
    for u in urls[:8]:
        try:
            r = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0', 'Referer': 'https://www.91ly.cn/'})
            d = urllib.request.urlopen(r, timeout=60).read()
            if len(d) < 60000:
                continue
            open(dst, 'wb').write(d)
            im = Image.open(dst); w, hh = im.size
            if w >= 700 and hh >= 420 and hh / float(w) > 0.45:
                im = im.convert('RGB'); t = 3 / 2.0
                if w / float(hh) > t:
                    nw = int(round(hh * t)); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, hh))
                else:
                    nh = int(round(w / t)); im = im.crop((0, (hh - nh) // 2, w, (hh - nh) // 2 + nh))
                im = im.resize((1500, 1000), Image.LANCZOS)
                im.save(dst, 'JPEG', quality=84, optimize=True, progressive=True)
                return True
        except Exception:
            continue
    return False


def chips_of(t, d):
    o = []
    for seg in re.split(r'[，。、＋+｜|（(]', t + '，' + d):
        seg = seg.strip(' ）)')
        if 2 <= len(seg) <= 12 and seg not in o and seg not in ('微信同号', '电话', '热线', '咨询') and not re.search(r'\d{6,}', seg):
            o.append(seg)
        if len(o) == 5:
            break
    for seg in ['一年多次往返', '全国领区受理', '材料预审', '拒签退费', '电调指导', '代办翻译']:
        if len(o) >= 5:
            break
        if seg not in o:
            o.append(seg)
    return o


out = []
for pid, slug in MAP.items():
    f = 'p%s.html' % pid
    main, desc = meta(f)
    bs = blocks(f)
    img = 'images/mig3-%s.jpg' % slug
    got = cover(f, os.path.join(ROOT, img))
    if not got:
        Image.open(os.path.join(ROOT, FB[slug])).convert('RGB').save(
            os.path.join(ROOT, img), 'JPEG', quality=84, optimize=True, progressive=True)
    rh = []
    m0 = re.sub(r'[《》|｜\-－、，。）（(){} ]', '', main)[:14]
    for x in bs:
        core = re.sub(r'[《》|｜\-－、，。）（(){} ]', '', x)
        if m0[:8] in core or len(x) < 18 or ('【' in x[:3] and '受理' in x):
            continue
        if not any(k in x for k in SELF):
            continue
        if any(k in x for k in ('费用', '发票', '退改')):
            continue
        rh.append((re.split(r'[，。；：:、]', x)[0][:16], x[:280]))
        if len(rh) == 6:
            break
    notes = [x[:220] for x in bs if any(k in x for k in ('材料', '费用', '注意', '须知', '不含', '包含', '退', '提交'))
             and m0[:8] not in re.sub(r'[《》|｜\-－、，。）（(){} ]', '', x)][:4]
    if len(notes) < 3:
        notes += ['签证结果由使馆或移民局决定，我社负责材料预审、翻译与递签跟进，不作结果承诺。',
                  '费用与加急档位以报名当日报价为准，拒签退费按合同条款执行。'][:3 - len(notes)]
    faqs = [('多久能出签？', next((x for x in bs if '工作日' in x or '出签时间' in x), '常规与加急档位的出签周期不同，按报名当日顾问给的档期为准。')),
            ('需要准备哪些材料？', next((n for n in notes if '材料' in n), None) or '护照、照片、在职与资产材料，按领区清单准备。'),
            ('被拒签怎么办？', '按合同约定的拒签退费条款处理；材料瑕疵会在递签前由顾问先做预审。'),
            ('可以代做行程与机酒吗？', '可以。递签用的行程单、机票与酒店预订单由我社出具，与真实行程一致。')]
    out.append((slug, dict(h1=main, seo_title=(main + '｜大连逗游旅行网')[:58], desc=(desc or bs[0] if bs else main)[:200],
                           kw='澳大利亚签证,一年多次往返,签证代办,大连,澳新签证',
                           img=img, alt=main + '办理说明配图', lead=(desc or (bs[0] if bs else main))[:170],
                           chips=chips_of(main, desc), rhythm=rh, notes=notes, faqs=faqs)))
    print('##', slug, 'blocks', len(bs), 'rhythm', len(rh), 'notes', len(notes), 'cover', got)
    for b, p in rh: print('   ·', b, '=>', p[:90])
    for n in notes: print('   N:', n[:100])
    for q, a in faqs: print('   Q:', q, '|', a[:80])

lines = ['# -*- coding: utf-8 -*-', '"""签证类数据（mig/make3.py 生成）。"""', 'MIG4 = {}', '']
for slug, v in out:
    lines.append('MIG4[%r] = {' % slug)
    for k, val in v.items():
        lines.append('    %r: %r,' % (k, val))
    lines.append('}')
open(os.path.join(ROOT, 'au_mig4.py'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('written au_mig4.py')
