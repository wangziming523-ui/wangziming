# -*- coding: utf-8 -*-
"""大连逗游旅行网 · 站点生成器（首页 + 线路独立页 + sitemap）"""
import os, json, html, re

from itinerary import DETAIL as ITIN
try:
    from depart import DEPART
except Exception:
    DEPART = {}
try:
    from au_mig import MIG, MIGDEP
    for _k, _v in MIGDEP.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG, MIGDEP = {}, {}
try:
    from au_visa3 import VISAV3
except Exception:
    VISAV3 = {}
try:
    from au_visa2 import VISAV2
except Exception:
    VISAV2 = {}
try:
    from au_visa4 import VISAV4
except Exception:
    VISAV4 = {}
try:
    from au_visa5 import VISAV5
except Exception:
    VISAV5 = {}
try:
    from au_visa6 import VISAV6
except Exception:
    VISAV6 = {}
try:
    from au_visa7 import VISAV7
except Exception:
    VISAV7 = {}
try:
    from au_mig4 import MIG4
except Exception:
    MIG4 = {}
try:
    from au_mig3 import MIG3
except Exception:
    MIG3 = {}
try:
    from au_mig23 import MIG23, MIGDEP23
    for _k, _v in MIGDEP23.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG23, MIGDEP23 = {}, {}
try:
    from au_mig24 import MIG24, MIGDEP24
    for _k, _v in MIGDEP24.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG24, MIGDEP24 = {}, {}
try:
    from au_mig25 import MIG25, MIGDEP25
    for _k, _v in MIGDEP25.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG25, MIGDEP25 = {}, {}
try:
    from au_mig26 import MIG26, MIGDEP26
    for _k, _v in MIGDEP26.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG26, MIGDEP26 = {}, {}
try:
    from am_mig1 import MIGAM, MIGAMDEP
    for _k, _v in MIGAMDEP.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIGAM, MIGAMDEP = {}, {}
try:
    from au_mig22 import MIG22, MIGDEP22
    for _k, _v in MIGDEP22.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG22, MIGDEP22 = {}, {}
try:
    from au_mig20 import MIG20, MIGDEP20
    for _k, _v in MIGDEP20.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG20, MIGDEP20 = {}, {}
try:
    from au_mig19 import MIG19, MIGDEP19
    for _k, _v in MIGDEP19.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG19, MIGDEP19 = {}, {}
try:
    from au_mig18 import MIG18, MIGDEP18
    for _k, _v in MIGDEP18.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG18, MIGDEP18 = {}, {}
try:
    from au_mig17 import MIG17, MIGDEP17
    for _k, _v in MIGDEP17.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG17, MIGDEP17 = {}, {}
try:
    from au_mig16 import MIG16, MIGDEP16
    for _k, _v in MIGDEP16.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG16, MIGDEP16 = {}, {}
try:
    from au_mig15 import MIG15, MIGDEP15
    for _k, _v in MIGDEP15.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG15, MIGDEP15 = {}, {}
try:
    from au_mig14 import MIG14, MIGDEP14
    for _k, _v in MIGDEP14.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG14, MIGDEP14 = {}, {}
try:
    from au_mig13 import MIG13, MIGDEP13
    for _k, _v in MIGDEP13.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG13, MIGDEP13 = {}, {}
try:
    from au_mig12 import MIG12, MIGDEP12
    for _k, _v in MIGDEP12.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG12, MIGDEP12 = {}, {}
try:
    from au_mig11 import MIG11, MIGDEP11
    for _k, _v in MIGDEP11.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG11, MIGDEP11 = {}, {}
try:
    from au_mig10 import MIG10, MIGDEP10
    for _k, _v in MIGDEP10.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG10, MIGDEP10 = {}, {}
try:
    from au_mig9 import MIG9, MIGDEP9
    for _k, _v in MIGDEP9.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG9, MIGDEP9 = {}, {}
try:
    from au_mig8 import MIG8, MIGDEP8
    for _k, _v in MIGDEP8.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG8, MIGDEP8 = {}, {}
try:
    from au_mig7 import MIG7, MIGDEP7
    for _k, _v in MIGDEP7.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG7, MIGDEP7 = {}, {}
try:
    from au_mig6 import MIG6, MIGDEP6
    for _k, _v in MIGDEP6.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG6, MIGDEP6 = {}, {}
try:
    from au_mig5 import MIG5, MIGDEP5
    for _k, _v in MIGDEP5.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG5, MIGDEP5 = {}, {}
try:
    from au_mig2 import MIG2, MIGDEP2
    for _k, _v in MIGDEP2.items():
        DEPART.setdefault(_k, _v)
except Exception:
    MIG2, MIGDEP2 = {}, {}
from blocks import promo_html, fee_html, visa_html, notice_html, depart_fallback, selfpay_html, kind_of

try:
    from body_boost import BOOST_A
except Exception:
    BOOST_A = {}
try:
    from body_boost2 import BOOST_B
except Exception:
    BOOST_B = {}
try:
    from body_boost3 import BOOST_C
except Exception:
    BOOST_C = {}
try:
    from body_boost4 import BOOST_D
except Exception:
    BOOST_D = {}
try:
    from body_boost5 import BOOST_E
except Exception:
    BOOST_E = {}
try:
    from body_boost6 import BOOST_F
except Exception:
    BOOST_F = {}
import datetime
TODAY = datetime.date.today().isoformat()
BASE = "https://new.91ly.cn"
ROOT = os.path.dirname(os.path.abspath(__file__))
SITE_NAME = "大连逗游旅行网"
TEL1, TEL2 = "13841124431", "13840984095"
ADDR = "大连市中山区远大大厦 B 座 2302"

L = []

# ---- 加厚内容（线路页第二版：适合谁 / 为什么这样走 / 费用与包含 / 签证与证件）----
try:
    from content_extra import EXTRA as _EX1, FEE_TMPL, VISA_TMPL, region_key
    from content_extra2 import EXTRA2 as _EX2
    from content_extra3 import WHY_MORE
    XTRA = dict(_EX1)
    XTRA.update(_EX2)
    from content_extra4 import TRAVEL as _TR
    for _k, _v in _TR.items():
        if _k in XTRA:
            XTRA[_k]["travel"] = _v
    for _k, _v in WHY_MORE.items():
        if _k in XTRA:
            XTRA[_k]["why"] = list(XTRA[_k].get("why", [])) + [_v]
except Exception as _e:
    print('警告：加厚内容未加载', _e)
    XTRA, FEE_TMPL, VISA_TMPL = {}, {}, {}

def region_key_fallback(d):
    return '欧洲'

def line(**kw):
    L.append(kw)

# ---- 池内待上线线路（自动生成，勿手改）----
POOL_LOADED = []
try:
    from pool_work.pool_data import POOL as _POOL
    for _p in _POOL:
        line(**_p)
    POOL_LOADED = _POOL
except Exception as _e:
    print("警告：POOL 未加载", _e)

try:
    from pool_work.extra_island import EXTRA_ISLAND as _IS
    for _p in _IS:
        line(**_p)
    POOL_LOADED = POOL_LOADED + _IS
except Exception as _e:
    print("警告：海岛 EXTRA_ISLAND 未加载", _e)

# ---- 南极两条样板线（2026-12-24）----
try:
    from pool_work.extra_nanji import EXTRA_NANJI as _NJ, NANJIDEP as _NJDP
    for _p in _NJ:
        line(**_p)
    POOL_LOADED = POOL_LOADED + _NJ
    for _k, _v in _NJDP.items():
        DEPART.setdefault(_k, _v)
except Exception as _e:
    print("警告：南极 EXTRA_NANJI 未加载", _e)

# ---------------- 栏目体系 ----------------
# 六大栏目：国内 / 出境 / 大连旅游 / 定制旅行 / 签证服务 / 旅游攻略
CATS = [
    ("domestic", "国内", "/domestic.html", "国内按省份：云南、新疆、湖南、内蒙古、青甘、广西、海南，其余省份可定制"),
    ("outbound", "出境", "/outbound.html", "出境按洲：亚洲、欧洲、美洲、大洋洲、非洲与中东"),
    ("dalian", "大连旅游", "/dalian.html", "辽宁本地：旅顺口、长海县海岛、丹东、盘锦、千山本溪"),
]
def _write_channel(path, content):
    """频道页/首页一旦存在就默认不覆盖：这类页面在线上是按真实卡片逐条补出来的，
    重跑 build 会退回到 L 里能装出来的少卡片版本。确需整页重排时设 REBUILD_CHANNELS=1。"""
    import os as _os
    if _os.environ.get("REBUILD_CHANNELS") == "1" or not _os.path.exists(path):
        open(path, "w", encoding="utf-8").write(content)
        return True
    print("skip channel rewrite:", _os.path.basename(path))
    return False

CAT_OF_GROUP = {
    "国内长线": "domestic",
    "亚洲近程": "outbound",
    "欧美远途": "outbound",
    "澳新": "outbound",
    "非洲": "outbound",
    "中东非": "outbound",
    "大连周边": "dalian",
    "辽东山水": "dalian",
    "海岛": "dalian",
    "专项服务": "special",
    "签证服务": "outbound",
}
CAT_NAME = {k: n for k, n, p, _ in CATS}
CAT_PATH = {k: p for k, n, p, _ in CATS}


# ---------------- 地区体系（国内按省份 / 出境与签证按洲） ----------------
# 已有线路的省份；顺序即页面顺序
DOM_REGIONS = [
    ("云南", "yunnan", ["yunnan", "yunnan-xishuangbanna", "yunnan-tengchong"]),
    ("新疆", "xinjiang", ["xinjiang", "xinjiang-kanas", "xinjiang-kashgar"]),
    ("湖南", "zhangjiajie", ["zhangjiajie"]),
    ("内蒙古", "neimenggu", ["hulunbuir"]),
    ("青海·甘肃", "qinggan", ["qinghai"]),
    ("广西", "guangxi", ["guilin"]),
    ("海南", "hainan", ["hainan"]),
]
# 待上线路的省份（先占位，标可定制，不放死链接）
DOM_SOON = ["四川", "西藏", "贵州", "陕西·西安", "北京", "上海", "福建·厦门",
            "江西", "山东", "湖北·重庆", "黑龙江·吉林", "河南"]

OUT_REGIONS = [
    ("亚洲", "asia", ["korea", "japan-kansai", "japan-kanto", "hokkaido",
                     "thailand", "thailand-chiangmai", "vietnam", "vietnam-nhatrang",
                     "singapore", "hokkaido-panorama-7", "japan-disney-family-7", "japan-onsen-8", "japan-shirakawago-7", "japan-izu-onsen-7", "japan-kamakura-nara-7", "japan-three-parks-7", "japan-tokyo-osaka-free-7"]),
    ("欧洲", "europe", ["europe", "europe-13", "spain-portugal", "uk-ireland", "uk-study-13",
                     "greece", "switzerland", "europe-east", "nordic", "nordic-16", "iceland", "serbia"] + list(MIG6.keys()) + ["balkan-5-12", "balkan-10-22"] + ["faroes-iceland-greenland-23", "caucasus-3-16"] + list(MIG10.keys()) + list(MIG11.keys()) + list(MIG12.keys()) + list(MIG13.keys()) + list(MIG14.keys()) + list(MIG15.keys()) + list(MIG16.keys()) + list(MIG17.keys()) + list(MIG18.keys()) + list(MIG19.keys()) + list(MIG20.keys()) + list(MIG22.keys()) + list(MIG23.keys()) + list(MIG24.keys()) + list(MIG25.keys())),
    ("美洲", "america", ["usa-west", "usa-west-11", "usa-east", "usa-south", "hawaii", "alaska", "usa-hawaii-mexico-19", "southamerica-22"] + list(MIGAM.keys()) + list(MIG26.keys())),
    ("签证服务", "visa", list(MIG4.keys()) + list(VISAV2.keys()) + list(VISAV3.keys()) + list(VISAV4.keys()) + list(VISAV5.keys()) + list(VISAV6.keys()) + list(VISAV7.keys())),
    ("大洋洲", "oceania", ["aus-nz-13", "newzealand-11", "melbourne-sydney", "aus-nz-cairns-12", "aus-nz-south-north-16", "aus-nz-dolphin-12", "tahiti-spirit-12", "aus-nz-tasmania-25", "aus-east-five-cities-12", "aus-cairns-melbourne-sydney-12", "nz-south-north-10-whale"] + list(MIG2.keys()) + list(MIG3.keys()) + list(MIG5.keys())),
    ("非洲", "africa", ["south-africa-10", "morocco-tunisia-15", "south-africa-kruger-12",
                     "kenya-10", "southern-africa-4-12", "kenya-tanzania-12", "south-africa-namibia-12", "egypt-15"]),
    ("中东", "middleeast", ["turkey-egypt-15", "centralasia-2-11"]),
]
# 欧洲二级分区（按产品线分：法意瑞 / 英国 / 西葡 / 东欧 / 北欧 / 南欧）
EU_SUB = [
    ("法意瑞", "fir", ["europe", "europe-13", "switzerland", "france-14", "italy-dolomites-13", "de-fr-ch-it-13-chengdu"]),
    ("英国", "uk", ["uk-ireland", "uk-study-13", "uk-ireland-13", "uk-ireland-scotland-16", "msc-preciosa-19"]),
    ("西葡", "sp", ["spain-portugal", "sp-port-andorra-13", "spain-canary-13", "spain-portugal-14"]),
    ("荷比德", "nl", ["holland-11", "holland-iceland-10", "benelux-germany-12", "germany-15"]),
    ("东欧", "ee", ["europe-east", "serbia", "east-europe-15", "balkan-5-12", "balkan-10-22", "caucasus-3-16", "poland-14", "croatia-10", "croatia-slovenia-13", "balkan-greece-19", "balkan-ussr-23", "serbia-bosnia-11", "baikal-6", "balkan-5-14", "russia-two-capitals-8"]),
    ("北欧", "nordic", ["nordic", "nordic-16", "iceland", "nordic-tallinn-15", "faroes-iceland-greenland-23", "iceland-8", "nordic-tallinn-11", "nordic-lofoten-11", "nordic-norway-8"]),
    ("南欧·地中海", "south", ["greece", "greece-zakynthos-10", "italy-sicily-15", "greece-turkey-15", "malta-sicily-13", "greece-15", "msc-europa-14", "msc-splendida-17", "msc-goddess-11", "msc-asia-11", "msc-dual-med-24"]),
]
SUBGROUPS = {"europe": EU_SUB}

OUT_SOON = ["中亚·高加索（哈萨克斯坦·乌兹别克斯坦）", "南北极·邮轮"]

# 签证按洲
VISA_REGIONS = [
    ("亚洲", "visa-asia", [("日本单次旅游签（大连领区）", "1299 起", "停留 15 天、3 个月有效，大连户籍或居住证", "japan-visa-single"),
                          ("日本单次（沈阳领区）", "600 起", "东三省户籍或居住证明，沈阳领区通道", "japan-visa-single-sy"),
                          ("日本三年多次", "2499 起 / 沈阳 1000 起", "停留 30 天，年薪 20 万或两次访日记录", "japan-visa-3y"),
                          ("日本五年多次", "2999 起 / 沈阳 1200 起", "停留 30-90 天，年薪 50 万或完税证明", "japan-visa-5y"),
                          ("韩国单次（沈阳领区）", "700 起，加急 1000 起", "停留 30 天、3 个月有效，东三省户籍", "korea-visa-single"),
                          ("韩国五年多次（沈阳领区）", "1100 起", "停留 90 天、5 年有效、多次，东三省户籍", "korea-visa-5y"),
                          ("韩国同胞 C-3-8（朝鲜族）", "800 起", "5 年有效、多次，每次停留 90 天以下", "korea-visa-c38"),
                          ("柬埔寨电子签", "799 起", "停留 30 天、3 个月有效，免寄护照，3-4 工出", "cambodia-evisa"),
                          ("柬埔寨两年多次（贴纸）", "850 起", "两年内不限次数，每次停留 30 天，需寄护照", "cambodia-visa-2y"),
                          ("泰国养老签（O-A）", "42000 起", "多次入境，需存款、无犯罪公证与体检", "thailand-retire-visa"),
                          ("泰国留学陪读签", "1500 起", "停留 90 天，需 5 万存款与关系证明", "thailand-guardian-visa"),
                          ("菲律宾团签（3人成团）", "600 起", "停留 7-14 天、团进团出，需 3 人以上同进同出", "philippines-visa"),
                          ("马来西亚商务签（半年多次）", "950 起", "停留 30 天、6 个月有效，E-VISA 免寄护照", "malaysia-visa"),
                          ("马来西亚工作签（一年多次）", "45000 起", "使馆审核 40-50 个工作日，需寄护照原件", "malaysia-visa"),
                          ("新加坡个人旅游签", "询价", "免面试、全国受理，东三省走沈阳送签通道，约 10 个工作日", "singapore-visa"),
                          ("越南旅游签（另纸 / 电子）", "询价", "一个月 / 三个月，单次与多次；生效日期自定，停留期同有效期", "vietnam-visa"),
                          ("印度尼西亚旅游电子签", "询价", "免寄护照，停留 30 天可延一次，约 4-5 个工作日出签", "indonesia-visa")],
     ),
    ("欧洲", "visa-europe", [("英国两年多次", "2200 起", "停留 180 天，含 15 天行程险与拒签赔付", "uk-visa-2y"),
                            ("英国五年多次", "9500 起", "停留 180 天，需多次出境记录更稳", "uk-visa-5y"),
                            ("英国十年多次", "11800 起", "停留 180 天，全国受理，沈阳/大连通道", "uk-visa-10y"),
                            ("法国申根", "1800 起", "材料代审+行程机酒，按主要停留国送签", "france-visa"),
                            ("德国申根", "1800 起", "含 30 天机酒保障与拒签退款，按居住地划领区", "germany-visa"),
                            ("意大利申根", "1800 起", "旅游商务探亲均可，商务需邀请函", "italy-visa"),
                            ("西班牙申根", "1800 起", "全类型受理，探亲需邀请函与居留证明", "spain-visa"),
                            ("瑞士申根", "1800 起", "专家 1 对 1 审核+加急预约", "switzerland-visa"),
                            ("荷兰申根", "1880 起", "含 30 天机酒行程保障+拒签退款", "netherlands-visa"),
                            ("挪威申根", "1800 起", "签证费 90 欧+中心费 50 元全含", "norway-visa"),
                            ("希腊申根", "1800 起", "北京送签，预计 13 个工作日，辽宁在受理范围", "greece-visa"),
                            ("葡萄牙申根", "1800 起", "沈阳送签通道，预计 13 个工作日，旅游/商务/探亲", "portugal-visa"),
                            ("马耳他申根", "1800 起", "全国受理，预计 15 个工作日，按主要停留国送签", "malta-visa"),
                            ("俄罗斯电子签", "1200 起", "约 5-12 工，加急最快 4 工，优质档拒签全退", "russia-evisa")],
     ),
    ("美洲", "visa-america", [("美国 B1/B2 十年多次", "1999 起", "需面签，含 DS160、约号与面签培训", "usa-visa-b1b2"),
                             ("加拿大多次", "2000 起", "通常批十年，需本人录指纹", "canada-visa"),
                             ("加拿大超级简化", "2200 起", "持美签/加国记录，免部分资产证明", "canada-visa-simplified")],
     ),
    ("大洋洲", "visa-oceania", [("澳大利亚一年多次", "1800 起", "全国受理、免面试，加急最快 48 小时出", "au-visa-multi-year"),
                               ("新西兰旅游电子签（一年多次）", "2900 起 / 两人同行 2000 起", "电子签免邮寄、含中文材料翻译，审核 15-30 个工作日", "newzealand-visa")],
     ),
    ("中东", "visa-middleeast", [("土耳其电子签", "1380 起", "加急最快 1 工出，含拒签预警", "turkey-evisa"),
                                 ("阿曼电子签", "850 起", "停留 30 天，1-2 工出签，全国受理", "oman-evisa"),
                                 ("科威特商务签", "15000 起", "男女分档受理，使馆审核 15-17 个工作日", "kuwait-visa")],
     ),
    ("非洲", "visa-africa", [],
     ),
]

_MIDEAST_SLUGS = {"turkey-evisa", "oman-evisa", "kuwait-visa", "saudi-visa", "uae-visa",
                  "qatar-visa", "jordan-visa", "israel-visa", "bahrain-visa", "yemen-visa",
                  "syria-visa", "lebanon-visa"}

for _s, _v in list(VISAV6.items()) + list(VISAV7.items()):
    _vsid = _v["region_sid"]
    if _vsid == "visa-africa" and _s in _MIDEAST_SLUGS:
        _vsid = "visa-middleeast"
    for _n, _sid, _rows in VISA_REGIONS:
        if _sid == _vsid:
            _rows.append((_v["row_name"], _v["row_price"], _v["row_note"], _s))

_KIND_SID = {"america": "america", "europe": "europe", "middleeast": "middleeast",
             "africa": "africa", "asia": "asia", "oceania": "oceania",
             "turkey": "middleeast", "america_canada": "america",
             "europe_turkey": "europe", "caucasus": "europe"}
for _p in POOL_LOADED:
    _sid = _KIND_SID.get(_p.get("kind"))
    if not _sid:
        continue
    for _n, _s, _sl in OUT_REGIONS:
        if _s == _sid and _p["slug"] not in _sl:
            _sl.append(_p["slug"])
    if _p.get("kind") == "europe":
        for _sn, _ss, _ssl in EU_SUB:
            if _ss == _p.get("eu_sub") and _p["slug"] not in _ssl:
                _ssl.append(_p["slug"])

REGION_OF = {}
for _n, _sid, _slugs in DOM_REGIONS + OUT_REGIONS:
    for _s in _slugs:
        REGION_OF[_s] = (_n, _sid)


def region_name(d):
    r = REGION_OF.get(d["slug"])
    return r[0] if r else d["group"]


def _extras():
    """extra_lines.json：早期单独上过页、但没有进 L 注册表的历史线路。"""
    try:
        rows = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                          "extra_lines.json"), encoding="utf-8"))
    except Exception:
        return []
    out = []
    for e in rows:
        m = re.findall(r"/lines/([^/.]+)", e.get("href", ""))
        if m:
            out.append((m[0], e.get("title", "")))
    return out


def _more_list(pairs):
    if not pairs:
        return ""

    def _t(x):
        x = re.split(r"｜|\|", x)[0].strip()
        return x if len(x) <= 24 else x[:23] + "…"

    return ('        <div class="region-more">\n'
            '          <h3>更多在售线路<span>%d 条</span></h3>\n'
            '          <ul>%s</ul>\n'
            '        </div>') % (len(pairs), "".join(
                '<li><a href="/lines/%s.html">%s</a></li>' % (s, esc(_t(t))) for s, t in pairs))


def grouped_sections(items, regions, soon, id_prefix, extra=None, extra_cards=None):
    """按省份 / 洲分组渲染卡片区，空洲与待开省份单独占位。

    extra: {sid: [(slug, title), ...]} 只上过页、不在 L 注册表里的历史线路，
    以紧凑链接追加到对应分区末尾，避免首页截断后这些线路没有入口。
    extra_cards: {"out-america": [L 中的 dict, ...]} 已注册但没进分区 slug 表的线路，
    按卡片并入对应分区，保证二级页是全量。
    """
    by_slug = {x["slug"]: x for x in items}
    _xc = extra_cards or {}
    out = []
    for name, sid, slugs in regions:
        got = [by_slug[s] for s in slugs if s in by_slug] + list(_xc.get("%s-%s" % (id_prefix, sid), []))
        if not got:
            continue
        if sid in SUBGROUPS:
            sub_html = []
            _scnt = 0
            for sname, ssid, sslugs in SUBGROUPS[sid]:
                sgot = [by_slug[x] for x in sslugs if x in by_slug] + list(_xc.get("eu-%s" % ssid, []))
                if not sgot:
                    continue
                _scnt += len(sgot)
                scards = "\n".join(card_html(d) for d in sgot)
                sub_html.append("""        <div class="sub-region" id="eu-%s">
          <h3>%s<span>%d 条</span></h3>
          <div class="grid">
%s
          </div>
        </div>""" % (ssid, esc(sname), len(sgot), scards))
            out.append("""      <section class="region-block" id="%s-%s">
        <div class="region-head">
          <h2>%s</h2><span class="region-count">%d 条线路</span>
        </div>
%s
      </section>""" % (id_prefix, sid, esc(name), max(len(got), _scnt), "\n".join(sub_html)))
            continue
        cards = "\n".join(card_html(d) for d in got)
        _x = len((extra or {}).get(sid) or [])
        _cnt = len(got) + _x
        cls = "region-block split" if len(got) <= 2 else "region-block"
        if len(got) <= 2:
            cards += """
        <article class="card ghost-card">
          <b>%s其他城市与线路</b>
          <p>这一省目前只上了 %d 条，剩下的（含小团、自驾、研学）按需定制，报价单列。</p>
          <a class="go" href="tel:%s">打电话 %s →</a>
        </article>""" % (esc(name), len(got), TEL1, TEL1)
        out.append("""      <section class="%s" id="%s-%s">
        <div class="region-head">
          <h2>%s</h2><span class="region-count">%d 条线路</span>
        </div>
        <div class="grid">
%s
        </div>
%s
      </section>""" % (cls, id_prefix, sid, esc(name), _cnt, cards,
                       _more_list((extra or {}).get(sid))))
    if soon:
        pills = "".join('<span class="soon-pill">%s</span>' % esc(x) for x in soon)
        out.append("""      <section class="region-block soon" id="%s-soon">
        <div class="region-head"><h2>筹备中</h2><span class="region-count">可先定制</span></div>
        <p class="note-sm">下面这些方向线路正在整理，暂时可以按需定制，报价与团期单独核算。</p>
        <div class="soon-wrap">%s</div>
      </section>""" % (id_prefix, pills))
    return "\n".join(out)


def cat_of(d):
    return CAT_OF_GROUP.get(d["group"], "domestic")

line(slug="lvshunkou", group="大连周边",
     h1="旅顺口人文一日 / 两日：从大连出发看半部近代史",
     seo_title="旅顺口一日游两日游｜大连出发旅顺口人文线路-大连逗游旅行网",
     desc="大连出发旅顺口一日游、两日游：白玉山、东鸡冠山北堡垒、旅顺博物馆、太阳沟老街。亲子友好，可自驾可包车，节奏可放慢。电话13841124431。",
     kw="旅顺口一日游,旅顺口两日游,大连旅顺旅游,旅顺博物馆,白玉山,太阳沟,大连周边亲子游",
     img="images/lvshunkou.jpg", alt="旅顺口海湾与老城区远景，大连出发旅顺口人文一日游",
     lead="旅顺口离大连市区不到一小时车程，却把近代中国的一段历史摊开在海岸线上。这条线不赶，一天能看个大概，两天才看得进去。",
     chips=["亲子友好", "可自驾或包车", "全年可走"],
     rhythm=[("市区出发", "早上八点半前后从大连市区出发，走旅顺南路，车程约 50 分钟，路上不安排购物点。"),
             ("白玉山与军港", "登白玉山看旅顺军港全貌，塔下讲解不多说废话，只讲清楚这里为什么是兵家必争之地。"),
             ("东鸡冠山北堡垒", "保存较完整的要塞遗址，孩子能直观看到战壕与炮位，步行强度中等，老人可在观景平台等。"),
             ("旅顺博物馆与太阳沟", "博物馆看馆藏，太阳沟看老建筑和法国梧桐。傍晚回市区，或留一晚看海边日落。")],
     notes=["一日线适合周末；两日线可加黄渤海分界线、老铁山灯塔。",
            "博物馆周一闭馆，行程按开放日排。",
            "包车按天计价，含油费与司机，不含门票与餐。",
            "海边风大，秋冬记得加外套；夏季注意防晒。",
            "可对接研学与团队定制，按人数单独核算。"],
     faqs=[("旅顺口一日游和两日游差在哪？",
            "一日线走白玉山、东鸡冠山、旅顺博物馆三个核心点，节奏偏紧凑；两日线会加上太阳沟老街慢逛、老铁山灯塔与黄渤海分界线，住宿一晚，适合带孩子或带老人。"),
           ("旅顺口需要门票吗，孩子要买票吗？",
            "白玉山、东鸡冠山北堡垒、旅顺博物馆等各自单独售票，部分景点对学生和儿童有优惠，具体以景区当期公示为准。我们报价时会把门票单列，不打包。")])

line(slug="anshan-benzhi", group="辽东山水",
     h1="鞍山千山 + 本溪水洞两日：辽东山水不赶路",
     seo_title="鞍山千山本溪水洞两日游｜大连出发辽东山水-大连逗游旅行网",
     desc="大连出发鞍山千山、本溪水洞两日游：千山轻徒步可选缆车，本溪水洞乘船看溶洞，含门票，中老年友好，两日往返不赶路。电话13841124431。",
     kw="鞍山千山,本溪水洞,千山两日游,本溪水洞门票,大连出发辽东游,中老年旅游",
     img="images/mountain.jpg", alt="辽东山地秋色，鞍山千山与本溪水洞两日游线路",
     lead="千山看石与松，水洞看地下河。两地相距不远，拼成两日刚好，第一天爬山，第二天钻洞，强度一高一低，老人孩子都能跟。",
     chips=["中老年友好", "含门票", "两日往返"],
     rhythm=[("第一天上午", "大连出发走沈海高速，中午前后到鞍山，午饭后进千山，先走无量观一线。"),
             ("第一天下午", "千山可选缆车省力，也能走台阶；傍晚下山住鞍山或本溪，不连夜赶路。"),
             ("第二天上午", "本溪水洞乘船进洞，洞内恒温，夏天凉、冬天暖，全程有讲解。"),
             ("第二天下午", "返程，途中可加小市一庄或关门山（季节合适时）。")],
     notes=["千山台阶多，穿软底鞋；缆车按季节运行，行前确认。",
            "水洞内温度常年偏低，备一件薄外套。",
            "两日线含一晚住宿与门票，餐费单列。",
            "五一、十一景区排队时间长，建议错峰或提前进山。",
            "可加一天做成三日，串桓仁五女山。"],
     faqs=[("千山爬山累不累，老人能走吗？",
            "核心景点可以靠缆车加电瓶车解决大部分爬升，只走平缓段，老人能完成；如果要走全程台阶，体力要求较高，行程单里我们会标清楚每天步行时长。"),
           ("本溪水洞需要提前预约吗？",
            "旺季建议提前订票，团队票需实名。我们出方案时会按你的日期查当期预约情况，含门票的报价里已经算进去。")])

line(slug="changhai", group="海岛",
     h1="长海县海岛慢两日：大连人自己的海岛",
     seo_title="长海县海岛两日游｜大连海岛旅游皮口乘船-大连逗游旅行网",
     desc="大连出发长海县海岛两日游：皮口或杏树屯乘船，赶海、环岛、渔家饭，避开人挤人的时段，含船票，视风浪备选行程。电话13841124431。",
     kw="长海县,大连海岛游,哈仙岛,广鹿岛,海岛两日游,赶海,皮口港",
     img="images/island.jpg", alt="黄海海岛礁石与渔村，大连长海县海岛两日游",
     lead="大连最好的海不在市区，在长海县。坐一段船，岛上人少、水清，晚上能听见浪。两日刚好，不慌。",
     chips=["夏季推荐", "含船票", "渔家住宿"],
     rhythm=[("第一天上午", "皮口或杏树屯港乘船进岛，船程一小时上下，提前半小时到港取票。"),
             ("第一天下午", "入住渔家，下午赶海或环岛，退潮时间按当日潮汐表安排。"),
             ("第一天晚上", "渔家饭，海鲜按当季来，不吃辣可以提前说。"),
             ("第二天", "早起看日出，上午自由活动，午后乘船返回，傍晚到大连。")],
     notes=["船票受风浪影响，遇停航改期或退票，我们会提前一天盯天气预报。",
            "岛上住宿以渔家为主，条件朴素但干净，独立卫浴需提前确认。",
            "海鲜按市价称重，餐费单列，不吃不点。",
            "7—8 月是旺季，房间紧俏，建议提前两周定。",
            "带孩子的注意防晒与礁石湿滑，赶海穿防滑鞋。"],
     faqs=[("海岛遇上台风停航怎么办？",
            "出发前一天我们会看船务公告，确定停航就改期或全额退未产生的费用；已经在岛上的，按实际滞留晚数补住宿，不额外收服务费。"),
           ("长海县哪个岛更适合带孩子？",
            "哈仙岛、广鹿岛船程短、配套成熟，适合第一次带娃上岛；想清静可选更远的岛，但船班少、补给弱，需要预留弹性。")])

line(slug="yunnan", group="国内长线",
     h1="云南六日：昆明、大理、丽江，一次走完",
     seo_title="云南六日游｜昆明大理丽江纯玩线路-大连逗游旅行网",
     desc="大连出发云南六日游：昆明、大理、丽江，纯玩无购物，可拼团可定制，洱海环湖、玉龙雪山按季节安排。电话13841124431。",
     kw="云南六日游,昆明大理丽江,云南纯玩团,洱海,玉龙雪山,大连出发云南",
     img="images/yunnan.jpg", alt="云南大理洱海与苍山村落，云南六日线路",
     lead="云南的坑多在“低价团”上。这条线按纯玩做，把该慢的地方留够时间：大理一整天，丽江一整天，昆明只做进出港。",
     chips=["纯玩无购物", "可拼团可定制", "5—8 日可调"],
     rhythm=[("D1", "大连飞昆明，接机入住，不安排行程，先把时差和疲劳倒过来。"),
             ("D2", "昆明到大理，动车两小时；下午环洱海西线，喜洲、海舌。"),
             ("D3", "大理古城与苍山索道，傍晚自由活动。"),
             ("D4", "大理到丽江，下午丽江古城慢逛，不赶景点。"),
             ("D5", "玉龙雪山与蓝月谷，索道票按当期预约；高原反应预案随行。"),
             ("D6", "丽江返昆明或直飞大连，行程结束。")],
     notes=["雪山索道需实名预约，旺季一票难求，报名越早越稳。",
            "云南日照强，防晒与唇膏必备；早晚温差大。",
            "纯玩线不进购物店，自费项目在行程单上逐条列出。",
            "海拔 2400—3200 米，有高血压、心脏病的先问医生。",
            "机票价格波动大，报价按出票当日计。"],
     faqs=[("云南六日大概什么预算？",
            "按机票、酒店档次、是否含雪山索道分档核算，报价单逐项列明机票、房、车、门票、导游，不含隐形消费。你给日期和人数，我们出两版对比。"),
           ("会不会被拉去购物店？",
            "主推的是纯玩线，行程单上不写购物点就不进；如果某条低价产品含购物，我们会提前标出来，让你自己选。")])

line(slug="xinjiang", group="国内长线",
     h1="新疆八日：伊犁与北疆环线，按季节选",
     seo_title="新疆八日游｜伊犁北疆环线纯玩-大连逗游旅行网",
     desc="大连出发新疆八日游：伊犁草原或北疆喀纳斯环线，纯玩无购物，越野车小团，6—9 月花海草原，9—10 月秋色。电话13841124431。",
     kw="新疆八日游,伊犁草原,北疆环线,喀纳斯,那拉提,新疆小团",
     img="images/west.jpg", alt="西北草原与雪山公路，新疆八日环线",
     lead="新疆大，八日是底线。伊犁看草原花海，北疆看湖与秋色，两条线的季节不一样，选错了会白跑。",
     chips=["小团越野", "纯玩无购物", "季节性线路"],
     rhythm=[("D1—D2", "大连飞乌鲁木齐，转机到伊宁或阿勒泰，第一天只做落地与休整。"),
             ("D3—D5", "伊犁线走那拉提、喀拉峻、赛里木湖；北疆线走禾木、喀纳斯、白哈巴。"),
             ("D6—D7", "沿途小镇住两晚，看日出日落，不赶路。"),
             ("D8", "返回乌鲁木齐，转机回大连。")],
     notes=["伊犁最佳期 6 月中到 7 月中，北疆秋色 9 月中到 10 月初。",
            "车程长，单日最长 5—6 小时，中间安排休息点。",
            "小团用越野车或商务车，按人数配车，不拼陌生人。",
            "昼夜温差极大，8 月也要带厚外套。",
            "部分景区需换乘区间车，票务提前订。"],
     faqs=[("新疆八日会不会太赶？",
            "八日只够走一条环线。我们建议伊犁或北疆二选一，硬要都走会变成每天在车上。行程单会标出每天车程时长，你能直观判断。"),
           ("新疆安全吗，带孩子合适吗？",
            "常规旅游线路治安良好，检查站多、节奏慢。孩子建议 8 岁以上，长途车程对小孩是主要考验。")])

line(slug="zhangjiajie", group="国内长线",
     h1="张家界与凤凰五日：山看三天，城住一晚",
     seo_title="张家界凤凰五日游｜森林公园天门山-大连逗游旅行网",
     desc="大连出发张家界五日游：张家界国家森林公园、天门山、凤凰古城，纯玩无购物，索道与电梯票单列，节奏可调。电话13841124431。",
     kw="张家界五日游,张家界森林公园,天门山,凤凰古城,玻璃栈道",
     img="images/zhangjiajie.jpg", alt="张家界石英砂岩峰林云雾，张家界与凤凰五日线路",
     lead="张家界的山要三天才看得顺，凤凰只需要一晚。五天把它拼起来，不硬塞别的景点。",
     chips=["纯玩无购物", "含索道可选", "摄影友好"],
     rhythm=[("D1", "大连飞张家界，入住武陵源，晚上早睡。"),
             ("D2", "森林公园金鞭溪、袁家界，百龙天梯上行省力。"),
             ("D3", "天子山、杨家界，看日出要早起，也可换成大峡谷玻璃桥。"),
             ("D4", "天门山索道与玻璃栈道，下午赴凤凰，夜游沱江。"),
             ("D5", "凤凰古城白天慢逛，午后返程。")],
     notes=["森林公园门票四天有效，刷脸进园，证件随身。",
            "索道、电梯、环保车票单列，不打包进团费。",
            "雨季山路湿滑，鞋要防滑；旺季排队两小时起。",
            "凤凰住宿分江边与城内，江边夜景好但吵。",
            "张家界机场航班少，可考虑长沙进出。"],
     faqs=[("张家界三天够吗？",
            "核心景区三天比较从容，两天要砍掉一条线。带孩子或老人建议三天，把爬山段用索道和电梯替代。"),
           ("玻璃栈道要另外买票吗？",
            "天门山玻璃栈道含在景区门票内，另有鞋套费用；大峡谷玻璃桥是单独景区，需要另外买票。")])

line(slug="korea", group="亚洲近程",
     h1="韩国首尔五日：直飞一小时半，说走就走",
     seo_title="韩国首尔五日游｜大连直飞首尔自由行半自由行-大连逗游旅行网",
     desc="大连出发韩国首尔五日游：直飞一小时半，市区自由加近郊，签证可代办，适合首次出境与闺蜜购物。电话13841124431。",
     kw="韩国首尔五日游,大连飞首尔,首尔自由行,韩国签证代办,明洞,南山塔",
     img="images/korea-seoul.jpg", alt="首尔北村韩屋村清晨，韩国首尔五日线路",
     lead="大连飞首尔比飞很多国内城市还快。五日刚好：两天市区、一天近郊、一天购物，剩下一天留白。",
     chips=["签证可代办", "直飞", "半自由行"],
     rhythm=[("D1", "大连直飞仁川，机场快线进市区，晚上明洞。"),
             ("D2", "景福宫、北村、仁寺洞，穿韩服可免门票。"),
             ("D3", "近郊一日：南怡岛或小法国村，按季节选。"),
             ("D4", "南山塔与梨泰院，或全天自由购物。"),
             ("D5", "返程，机场退税提前两小时到。")],
     notes=["韩国签证可代办，基础材料护照、照片、身份证、在职证明。",
            "单人出行、白本护照的拒签率相对高，材料要备足。",
            "免税店提货在登机口，别放托运。",
            "地铁充值卡在便利店买，退卡有押金。",
            "汇率按当日结汇价，报价含机票与住宿。"],
     faqs=[("韩国签证需要什么材料？",
            "护照、白底照片、身份证复印件、在职或在读证明、财力证明（银行流水或存款），个体户加营业执照。不同领区细节不同，我们按你的户籍列清单。"),
           ("首尔五日自由行和跟团哪个合适？",
            "首尔交通方便，自由行更自在；如果带老人或第一次出境，可以选半自由行，前两天有人带，后面自己走。")])

line(slug="japan-kansai", group="亚洲近程",
     h1="日本关西六日：大阪、京都、奈良慢慢走",
     seo_title="日本关西六日游｜大阪京都奈良线路-大连逗游旅行网",
     desc="大连出发日本关西六日游：大阪、京都、奈良，直飞航线，签证可代办，赏樱赏枫按季节排期，小团或自由行可选。电话13841124431。",
     kw="日本关西六日游,大阪京都奈良,日本自由行,日本签证代办,赏樱,赏枫",
     img="images/japan-kansai.jpg", alt="京都祇园老街与五重塔，日本关西六日线路",
     lead="关西的好处是三个城市挨着，坐电车就能串。六天不赶：京都两天、大阪两天、奈良一天，留一天机动。",
     chips=["签证可代办", "小团可选", "季节性强"],
     rhythm=[("D1", "大连飞大阪，入住，晚上心斋桥一带。"),
             ("D2—D3", "京都：清水寺、伏见稻荷、岚山，早晚避人流。"),
             ("D4", "奈良看鹿与东大寺，下午回大阪。"),
             ("D5", "大阪城、环球影城或自由购物，二选一。"),
             ("D6", "返程，关西机场退税与提货留足时间。")],
     notes=["樱花季 3 月底到 4 月初，红叶季 11 月中下旬，房价涨幅大。",
            "日本签证需通过指定旅行社送签，我们代为整理材料。",
            "关西周游券按天数买，跨城多才划算。",
            "餐馆多不收小费，也不用给小费。",
            "民宿需登记，入住前确认门禁方式。"],
     faqs=[("日本签证现在好签吗？",
            "常规旅游签按领区要求提交材料即可，收入证明是关键项。单次、三年多次条件不同，我们按你的情况建议申请类型。"),
           ("关西六日要不要买 JR Pass？",
            "只在关西活动一般不用买全国版 JR Pass，买关西周游券或直接刷 IC 卡更划算。跨东京、北陆才考虑全国版。")])

line(slug="europe", group="欧美远途",
     h1="法瑞意十二日：巴黎进、罗马出，一路向南",
     seo_title="法瑞意十二日游｜巴黎瑞士意大利小团-大连逗游旅行网",
     desc="大连出发法瑞意十二日游：巴黎进罗马出，含接送机，小团慢走，申根签证代办，铁力士或少女峰按季节安排。电话13841124431。",
     kw="法瑞意十二日游,欧洲小团,巴黎,瑞士,罗马,申根签证",
     img="images/europe.jpg", alt="欧洲老城街道与教堂尖顶，法瑞意十二日线路",
     lead="欧洲长线最怕“十国十五天”。这条只走三个国家，城市之间用高铁，巴黎三天、瑞士三天、意大利四天，剩下两天在路上和倒时差。",
     chips=["小团", "含接送机", "申根签证代办"],
     days=[("D1", "大连—中转—巴黎", "大连周水子机场集合，经北京/上海/多哈/法兰克福等地中转飞巴黎，全程约 15—18 小时，机上休息。", "机上", "飞机"),
           ("D2", "巴黎", "抵达戴高乐机场，中文司机接机后市区游览：凯旋门、香榭丽舍大街、协和广场、亚历山大三世桥；傍晚塞纳河游船（约 1 小时），从水上看法国的“左岸”。", "午·晚", "巴黎四星"),
           ("D3", "巴黎", "上午卢浮宫（提前预约时段，含中文讲解器）：蒙娜丽莎、胜利女神、维纳斯三件必看；下午巴黎圣母院外观、拉丁区、先贤祠，自由活动。", "早·午", "巴黎四星"),
           ("D4", "巴黎", "上午凡尔赛宫（含镜厅），下午返回市区看埃菲尔铁塔（可登二层，需提前订票）、战神广场，老佛爷/春天百货购物。", "早·午", "巴黎四星"),
           ("D5", "巴黎—卢塞恩", "巴黎里昂站乘 TGV 约 4 小时到巴塞尔转瑞士国铁，抵达卢塞恩：卡佩尔廊桥、狮子纪念碑、天鹅广场，湖畔散步。", "早·晚", "卢塞恩"),
           ("D6", "卢塞恩—因特拉肯", "上午铁力士山（360° 旋转缆车，含冰川乐园）或皮拉图斯山二选一；下午驱车约 1.5 小时到因特拉肯，何维克街看少女峰落日。", "早·晚", "因特拉肯"),
           ("D7", "因特拉肯—米兰", "清晨上少女峰（齿轨火车，欧洲海拔最高火车站）或小镇自由活动；午后驱车过施皮茨、过境意大利，傍晚到米兰：多莫大教堂外观、埃马努埃莱二世拱廊。", "早·晚", "米兰"),
           ("D8", "米兰—威尼斯", "上午驱车约 2 小时 40 分到威尼斯，上主岛：圣马可广场、圣马可大教堂、叹息桥、总督府外观，乘贡多拉（6 人一船）；下午自由逛玻璃工坊。", "早·午", "威尼斯/梅斯特雷"),
           ("D9", "威尼斯—佛罗伦萨", "驱车约 3 小时到佛罗伦萨：圣母百花大教堂、乔托钟楼、市政广场大卫像复制品、老桥；乌菲兹美术馆可选加购。", "早·午", "佛罗伦萨"),
           ("D10", "佛罗伦萨—罗马", "上午高铁约 1.5 小时到罗马，下午梵蒂冈：圣彼得大教堂（含登顶可选）、圣彼得广场；随后许愿池、西班牙广场台阶。", "早·午", "罗马"),
           ("D11", "罗马", "上午斗兽场（入内）、君士坦丁凯旋门、古罗马废墟、真理之口；午后视航班时间送机，办理退税。", "早·午", "飞机"),
           ("D12", "抵达大连", "经中转返回大连，行程结束。", "机上", "—")],
     notes=["申根签证需录指纹，提前 45 天准备更稳。",
            "欧洲酒店房间小、电梯窄，大件行李注意。",
            "博物馆预约制，热门馆要提前锁时段。",
            "小费不是强制，餐厅服务费通常已含。",
            "退税在离境机场办，留足两小时。"],
     faqs=[("法瑞意十二日会不会太赶？",
            "三个国家、五个城市，平均每地两天以上，属于中等节奏。如果带老人，建议砍掉一个城市或改成十四日。"),
           ("申根签证好办吗？",
            "按主要停留国送签，材料齐全的情况下通过率较高。白本护照建议先走日韩或东南亚，再办申根更稳。")])

line(slug="iceland", group="欧美远途",
     h1="冰岛一地十日：斯奈山、蓝冰洞与北极光",
     seo_title="冰岛十日游｜斯奈山半岛蓝冰洞极光-大连逗游旅行网",
     desc="大连出发冰岛一地十日：斯奈山半岛、黄金圈、维克黑沙滩、蓝冰洞冰川徒步、蓝湖温泉与午夜极光游船，国航北京直飞、大连联运，含冰岛签证。电话13841124431。",
     kw="冰岛十日游,冰岛极光,蓝冰洞,斯奈山半岛,蓝湖温泉,冰岛签证",
     img="images/nordic.jpg", alt="冰岛冰雪地貌与峡湾风光，冰岛一地十日线路",
     lead="冰岛只有一条环岛主路，十天走东西全景刚好：雷克雅未克进，斯奈山、黄金圈、南岸、杰古沙龙湖一路向东，再回首都。九晚住在冰岛小镇，晚上出门就能守极光，不用每天长途折返。",
     chips=["20 人成团", "国航直飞", "大连联运", "含蓝冰洞与蓝湖"],
     days=[], 
     notes=["极光是自然现象，出船也可能看不到，别把行程押在这件事上。",
            "蓝冰洞一次限入 16 人，需分批进入，遇暴风雪或封路会关闭。",
            "冰岛法规禁止路边随意停车拍照，也禁止踩踏苔藓，违者罚款。",
            "冰岛小镇酒店不标星，房间小、热水有硫味，属当地正常。",
            "1—3 月路面结冰，行车时间以领队现场判断为准。"],
     faqs=[("十天能看到极光吗？",
            "1—3 月是极光季，行程里排了午夜极光游船和草帽山机位两处，遇上晴天概率更高；极光属自然现象，无法承诺一定看到，因不可抗力取消游船可退 680 元/人。"),
           ("冰岛签证难办吗？",
            "走冰岛 ADS 团队签（申根），材料按常规申根准备：护照、在职证明、流水余额 3 万以上、房产车产等；1 月团期送签时间在 12 月底，材料要提前交齐。"),
           ("要不要自己带泳衣？",
            "要。蓝湖温泉不含泳衣租赁，现场买贵且尺码不全。")])

line(slug="europe-13", group="欧美远途",
     h1="德法瑞意十三日：古堡、名峰与两个都城",
     seo_title="德法瑞意13日游｜新天鹅堡雪朗峰卢浮宫-大连逗游旅行网",
     desc="大连出发德法瑞意十三日：法兰克福进、巴黎出，新天鹅堡、威尼斯贡多拉、雪朗峰、卢浮宫与凡尔赛宫入内，一价全含、全程四星，申根签证代办。电话13841124431。",
     kw="德法瑞意13日游,欧洲四国,新天鹅堡,雪朗峰,卢浮宫,申根签证",
     img="images/europe.jpg", alt="欧洲老城与教堂尖顶，德法瑞意十三日线路",
     lead="这是欧洲四国的标准走法：德国落地，往南进意大利，翻阿尔卑斯上瑞士，最后巴黎收尾。十三天住十一晚，最长一段车程五小时，第一次去欧洲想把经典看全的人走这条最省心。",
     chips=["一价全含", "四国连线", "全程四星", "含申根签证"],
     days=[],
     notes=["新天鹅堡限流时改高天鹅堡，两堡隔山相望，不影响当天行程。",
            "雪朗峰检修时改铁力士山或其他阿尔卑斯山峰，上山索道以当日开放为准。",
            "罗马市区对大巴限流，团队可能改乘公共交通进城。",
            "欧洲酒店房间小、电梯窄，双人间常为两张单人床拼合。",
            "城市税需在酒店前台现付，巴黎、罗马、佛罗伦萨几处金额较高。"],
     faqs=[("十三天会不会太赶？",
            "四国十城，平均每地一天以上，属于欧洲长线的中等节奏。带老人可以把五渔村或比萨换成半天休息。"),
           ("一价全含都含什么？",
            "含国际段机票、全程酒店与早餐、中式午晚餐六菜一汤、行程所列入内门票、中文领队与司机小费、申根团队签证费；不含护照费、单房差、酒店内私人消费和自理餐。")])

line(slug="melbourne-sydney", group="澳新",
     h1="墨尔本+悉尼八日：大洋路十二门徒与普芬比利蒸汽火车",
     seo_title="墨尔本悉尼8日游｜大洋路十二门徒普芬比利火车-大连逗游旅行网",
     desc="上海集散墨尔本+悉尼八日：大洋路十二门徒、普芬比利蒸汽火车、华勒比野生动物园、邦迪海滩与悉尼歌剧院官方导览，HO 吉祥航空直飞，澳签代办。电话13841124431。",
     kw="墨尔本悉尼8日游,大洋路十二门徒,普芬比利蒸汽火车,悉尼歌剧院,澳洲旅游签证",
     img="images/australia-melbourne.jpg", alt="普芬比利蒸汽火车穿越丹顿农山脉，墨尔本悉尼八日线路",
     lead="澳洲最省事的一条双城线：墨尔本进、悉尼出，中间不必折返。八天六晚，一天坐蒸汽火车穿山林，一天沿大洋路看十二门徒，剩下时间给两座城市的街区与海港。",
     chips=["HO 上海集散", "纯玩无购物", "歌剧院入内导览", "含澳签"],
     days=[],
     notes=["境内段为 HO 吉祥航空上海浦东起止，东北客人需自行衔接上海段，可代订。",
            "澳洲内陆段参考 VA897，行李额按航司规定，超重另付。",
            "大洋路当天车程较长（往返约 6 小时），晕车客人提前备药。",
            "歌剧院入内为 60 分钟官方导览，遇演出封场改外观讲解。",
            "十二门徒观景台风大，直升机票为自费项目，现场按天气决定是否起飞。"],
     faqs=[("八天够玩墨尔本和悉尼吗？",
            "城市核心 + 大洋路 + 蒸汽火车是够的，属于紧凑型。想加黄金海岸或大堡礁要选十天以上的线路。"),
           ("澳洲签证要准备什么？",
            "走 ADS 团签，材料为护照、在职证明、近半年流水（余额 3 万以上）、房产车产等；送签时间以出团通知为准，出团前 45 天材料要交齐。")])

line(slug="aus-nz-13", group="澳新",
     h1="澳新连线十三日：凯库拉观鲸与米佛峡湾",
     seo_title="澳新13日游｜凯库拉观鲸米佛峡湾蓝山缆车-大连逗游旅行网",
     desc="上海集散澳大利亚新西兰南北岛十三日：悉尼歌剧院入内、蓝山缆车、黄金海岸抱考拉、凯库拉观鲸、米佛峡湾游船、皇后镇与罗托鲁瓦毛利文化村，MU 东航含全国联运。电话13841124431。",
     kw="澳新13日游,凯库拉观鲸,米佛峡湾,蓝山缆车,皇后镇,澳洲新西兰连线",
     img="images/aus-nz-whale.jpg", alt="凯库拉观鲸船与抹香鲸，澳新连线十三日线路",
     lead="十三天把澳洲东岸和新西兰南北岛串一遍：悉尼进、奥克兰出，中间不重复走回头路。观鲸放在凯库拉，峡湾放在米佛，山景给库克山与皇后镇，是这条线最值钱的三段。",
     chips=["MU 上海集散", "含全国联运", "凯库拉观鲸", "南北岛全覆盖"],
     days=[],
     notes=["凯库拉观鲸受海况影响，遇大风浪取消按船公司规则退费或改期。",
            "直升机、跳伞、蹦极等为自费项目，体重与健康状况有要求，现场预约。",
            "新西兰段使用 NZeTA 电子签，澳洲段为 ADS 团签，两套材料需分别准备。",
            "南岛公路多弯道，皇后镇至米佛峡湾单程约 4 小时，途中安排休息站。",
            "全程网评四星，南岛小镇酒店房间偏小，属当地常态。"],
     faqs=[("澳新连线要办两个签证吗？",
            "澳洲走 ADS 团签，新西兰走 NZeTA 电子授权，两套都要办，我社统一代办。"),
           ("十三天会不会太累？",
            "两段长途飞行 + 一次跨塔斯曼海峡，节奏中等偏紧。带老人建议选新西兰一地的线路。")])

line(slug="newzealand-11", group="澳新",
     h1="新西兰南北岛十一日：库克山、米佛峡湾与蓝企鹅",
     seo_title="新西兰南北岛11日游｜库克山米佛峡湾蓝企鹅-大连逗游旅行网",
     desc="上海集散新西兰南北岛十一日：库克山国家公园入内、蒂卡波湖、瓦纳卡、皇后镇、米佛峡湾游船、奥马鲁蓝企鹅归巢、怀托摩萤火虫洞与罗托鲁瓦地热，NZ 新西兰航空直飞。电话13841124431。",
     kw="新西兰南北岛11日游,库克山,米佛峡湾,蓝企鹅归巢,萤火虫洞,新西兰团队签证",
     img="images/newzealand.jpg", alt="库克山与普卡基湖，新西兰南北岛十一日线路",
     lead="南北岛一次走全，十一天八晚不赶：南岛给山与湖（库克山、蒂卡波、瓦纳卡、皇后镇），北岛给地热与毛利文化（罗托鲁瓦、怀托摩）。三月出发正好是南半球初秋，湖水颜色最好看。",
     chips=["NZ 上海集散", "南北岛一次走全", "库克山入内", "含萤火虫洞"],
     days=[],
     notes=["本期为 2027-03-10 单团期，售完即止，其他日期可另询。",
            "单房差 5400 元/人；12 周岁以下儿童不占床减 3800 元，占床同成人。",
            "报名确认后收取订金 7000 元/人；因客人原因拒签仅收签证费 1200 元/人。",
            "米佛峡湾游船受天气影响，封航时改其他峡湾或退门票。",
            "蓝企鹅归巢禁止拍照闪光灯，现场有工作人员引导。"],
     faqs=[("十一日和十三日那条怎么选？",
            "只看新西兰选这条；想把澳洲也走一遍选澳新十三日。这条南岛待四晚，节奏更松。"),
           ("新西兰签证复杂吗？",
            "团队签，材料为护照、在职证明、流水、房产车产，另需填写行程与住宿信息，由我社统一递送。")])
# ---------------- 非洲 / 中东（第四批）----------------
line(slug="south-africa-10", group="非洲",
     h1="南非花园大道十日：桌山缆车、好望角与比林斯堡 Safari",
     seo_title="南非花园大道10日游｜桌山缆车好望角比林斯堡Safari-大连逗游旅行网",
     desc="深圳集散南非花园大道十日：开普敦桌山 360 度旋转缆车、好望角、查普曼大洋公路、企鹅滩、花园大道、比林斯堡野生动物保护区 Safari，CA 国航直飞，含南非团队签。电话13841124431。",
     kw="南非旅游,南非花园大道,开普敦桌山,好望角,比林斯堡野生动物园,南非跟团游,南非签证",
     img="images/south-africa.jpg", alt="桌山缆车俯瞰开普敦与桌湾，南非花园大道十日线路",
     lead="南非最经典的一条环线：约堡进、开普敦出，先把比林斯堡的草原 Safari 走完，再一路向南把花园大道开到头。十天七晚，节奏不赶，动物、海景、酒庄各占一段。",
     chips=["CA 深圳集散", "含南非团队签", "草原 Safari", "花园大道全程"],
     days=[], rhythm=[("D1", "全国各地联运至深圳，次日凌晨直飞约翰内斯堡。"),
                      ("D3", "开普敦半岛：海豹岛、查普曼大洋公路、企鹅滩与好望角。"),
                      ("D7", "花园大道：奈斯纳泻湖、齐齐卡马与伊丽莎白港。" )],
     notes=["深圳集散，境内联运段可代订；国际段参考 CA867 / CA868，实际航班以出团通知为准。",
            "南非昼夜温差大，草原清晨约 10℃，需带一件抓绒或薄羽绒。",
            "比林斯堡 Safari 用园区越野车，长袖长裤、避免鲜艳颜色，防蚊用品自备。",
            "南非插座为三圆孔（M 型），需自备转换头；部分酒店不提供牙刷拖鞋。",
            "当地治安差异大，夜间不单独外出，贵重物品随身，不放在车内显眼处。"],
     faqs=[("十天够走南非精华吗？",
            "够。约堡 + 比林斯堡 + 开普敦 + 花园大道是南非最成熟的一条环线，十天七晚不赶路。想加克鲁格看全天 Safari，要选十二日那条。"),
           ("南非签证麻烦吗？",
            "走团队签，材料为护照、照片、在职证明、近半年流水（余额建议 3 万以上）、房产车产，出团前 20 天要交齐。")])

line(slug="morocco-tunisia-15", group="非洲",
     h1="摩洛哥+突尼斯十五日：撒哈拉骑骆驼、舍夫沙万蓝城与迦太基遗址",
     seo_title="摩洛哥突尼斯15日游｜撒哈拉沙漠舍夫沙万菲斯迦太基-大连逗游旅行网",
     desc="成都天府集散摩洛哥+突尼斯十五日：卡萨布兰卡哈桑二世清真寺、马拉喀什不眠广场、撒哈拉沙漠骑骆驼住帐篷、菲斯古城、舍夫沙万蓝城、突尼斯蓝白小镇与迦太基遗址，两国免签。电话13841124431。",
     kw="摩洛哥旅游,突尼斯旅游,撒哈拉沙漠,舍夫沙万,菲斯古城,卡萨布兰卡,迦太基,摩洛哥免签",
     img="images/morocco.jpg", alt="舍夫沙万蓝城全景，摩洛哥突尼斯十五日线路",
     lead="北非两国一次走完：摩洛哥看色彩——蓝城、红城、黄土古城，突尼斯看历史——迦太基、埃尔杰姆斗兽场。十五天里有一晚睡在撒哈拉帐篷里，这是整条线记得最久的一夜。",
     chips=["成都天府集散", "两国免签", "撒哈拉住一晚", "蓝城+古城"],
     days=[], rhythm=[("D1", "成都天府集合，经转机飞卡萨布兰卡。"),
                      ("D6", "梅祖卡进撒哈拉，骑骆驼看日落，夜宿沙漠帐篷。"),
                      ("D12", "突尼斯：蓝白小镇西迪布赛义德与迦太基遗址。" )],
     notes=["成都天府机场集散；摩洛哥、突尼斯对中国免签，报名只需护照首页，护照有效期需 6 个月以上。",
            "撒哈拉帐篷营地条件有限，洗漱为公共设施，建议自带湿巾与头灯。",
            "沙漠昼夜温差极大，白天 30℃、夜里可到 5℃，冲锋衣必备。",
            "老城麦地那巷道复杂，跟紧导游，购物先谈价；拍摄当地人需先征得同意。",
            "全程车程较长，单日最长约 6 小时，晕车客人提前备药。"],
     faqs=[("摩洛哥和突尼斯真的免签吗？",
            "是的，两国对中国普通护照免签，凭往返机票与酒店订单入境，停留期分别为 90 天。我们只做材料整理与行程单，不额外收签证费。"),
           ("撒哈拉住帐篷安全吗？",
            "营地是固定营地，有水有电有独立卫浴的房型可加价升级；骑骆驼进出沙漠由当地向导带队，全程有车跟随。")])

line(slug="south-africa-kruger-12", group="非洲",
     h1="南非花园大道+克鲁格十二日：全天敞篷车 Safari 与桌山 360 度缆车",
     seo_title="南非克鲁格12日游｜全天敞篷车Safari花园大道桌山缆车-大连逗游旅行网",
     desc="深圳宝安集散南非十二日：克鲁格国家公园全天敞篷越野车 Safari、布莱德河峡谷、花园大道、奈斯纳泻湖、开普敦桌山 360 度缆车与好望角，含南非团队签。电话13841124431。",
     kw="南非克鲁格,克鲁格国家公园,南非Safari,花园大道,桌山缆车,南非12日游",
     img="images/south-africa-kruger.jpg", alt="克鲁格国家公园敞篷越野车旁的大象群，南非十二日线路",
     lead="和十日那条的区别就在克鲁格：这里给足一整天，敞篷越野车从日出开到日落，看到什么全凭运气，但概率比半日团高得多。剩下六天走花园大道与开普敦。",
     chips=["深圳宝安集散", "克鲁格全天 Safari", "含南非团队签", "花园大道"],
     days=[], rhythm=[("D1", "出发地飞深圳集合，次日直飞约翰内斯堡。"),
                      ("D4", "克鲁格国家公园全天敞篷越野车 Safari，日出进园日落出园。"),
                      ("D9", "开普敦：桌山 360 度缆车、东印度花园与博卡普彩色街区。" )],
     notes=["深圳宝安集散；2 月 3 日团期为 ET 埃塞俄比亚航空执飞、价格 28900，其余团期 CA 国航 24900。",
            "克鲁格全天 Safari 建议带望远镜、防晒帽与防风外套，园内午餐为餐盒。",
            "克鲁格属疟疾低风险区，五月至十月风险更低，是否需要预防用药请遵医嘱。",
            "全程内陆段航班行李额按航司规定，超重另付；建议用软包而非硬箱。",
            "花园大道段车程较长，晕车客人提前备药。"],
     faqs=[("克鲁格能看到非洲五霸吗？",
            "全天 Safari 看到大象、水牛、犀牛、狮子、豹的概率明显高于半日团，但不承诺一定看全——野生动物没有保证，这也是它的魅力。"),
           ("和十日花园大道比怎么选？",
            "想要动物优先选这条十二日；只想看城市、海景与酒庄，十日那条更省时间也更便宜。")])

line(slug="turkey-egypt-15", group="中东非",
     h1="土耳其全境+埃及深度十五日：卡帕多奇亚洞穴酒店与金字塔红海",
     seo_title="土耳其埃及15日游｜卡帕多奇亚热气球棉花堡金字塔红海-大连逗游旅行网",
     desc="成都天府集散土耳其+埃及十五日：伊斯坦布尔蓝色清真寺与博斯普鲁斯游船、卡帕多奇亚洞穴酒店与热气球、棉花堡、以弗所，埃及金字塔、卢克索神庙与红海度假，土耳其电子签+埃及落地签。电话13841124431。",
     kw="土耳其埃及15日游,卡帕多奇亚,热气球,棉花堡,以弗所,埃及金字塔,卢克索,红海",
     img="images/turkey-egypt.jpg", alt="卡帕多奇亚热气球日出，土耳其埃及十五日线路",
     lead="一次走两国，把「地上」和「地下」的文明连起来：土耳其看罗马与奥斯曼的层叠，埃及看更早三千年的神庙与陵墓。中间用红海两天把节奏放慢。",
     chips=["成都天府集散", "洞穴酒店一晚", "红海度假两晚", "电子签+落地签"],
     days=[], rhythm=[("D1", "成都天府集合，飞伊斯坦布尔。"),
                      ("D5", "卡帕多奇亚：热气球（自费）、格雷梅露天博物馆与洞穴酒店。"),
                      ("D11", "埃及：吉萨金字塔、狮身人面像与埃及博物馆。" )],
     notes=["成都天府机场集散；土耳其电子签我社代办，埃及落地签由领队统一办理，随身带 25 美元现金。",
            "卡帕多奇亚热气球为自费项目（约 250—300 美元），看天气决定，前一天傍晚确认是否起飞。",
            "土耳其夏季干热、卡帕多奇亚早晚凉，需带薄外套；埃及景区日晒强，帽子墨镜必备。",
            "进清真寺需脱鞋、女士备头巾；拍摄当地人先征得同意，军事设施禁止拍摄。",
            "红海两天为度假节奏，浮潜等水上项目另行付费，按当天海况安排。"],
     faqs=[("十五天走两国会不会太赶？",
            "土耳其九天、埃及六天，各留了完整的城市日，属于紧凑但不赶。想更松就拆成两条线分别走。"),
           ("埃及安全吗？",
            "常规线路走开罗、卢克索与红海，全程有当地持证导游与警车护送，团队行动不单独外出。")])



line(slug="usa-west-11", group="欧美远途", kind="america",
     h1="美国西海岸四城十一日：旧金山、洛杉矶、拉斯维加斯与圣地亚哥",
     seo_title="美国西海岸11日游｜旧金山洛杉矶拉斯维加斯圣地亚哥-大连逗游旅行网",
     desc="大连联运（北京中转）飞旧金山的美国西海岸十一日：硅谷与苹果总部、17 英里、金门大桥、星光大道、环球影城、棕榈泉奥特莱斯、66 号公路金曼、马蹄湾、拉斯维加斯与圣地亚哥，11 天 8 晚四城环线。电话 13841124431。",
     kw="美国西海岸旅游,美国11日游,旧金山金门大桥,拉斯维加斯跟团游,圣地亚哥军港,马蹄湾,大连到美国旅游",
     img="images/usa-west-11.jpg", alt="金门大桥与旧金山湾，美国西海岸十一日线路",
     lead="大连联运（经北京中转）飞旧金山，落地就开走：硅谷、苹果总部、17 英里、金门大桥，一路南下洛杉矶，接棕榈泉奥特莱斯、66 号公路金曼、马蹄湾与拉斯维加斯，再回洛杉矶连住两晚不挪窝，最后一天去圣地亚哥看军港和老城。11 天 8 晚，美西四城一条线走完。",
     chips=["国航 CA 大连联运（北京中转）", "四城不走回头路", "马蹄湾 + 66 号公路", "棕榈泉奥特莱斯"],
     days=[],
     rhythm=[("D2", "硅谷与苹果总部、17 英里海岸线、金门大桥，旧金山一天看全。"),
             ("D6", "马蹄湾 270 度大回转，傍晚进拉斯维加斯。"),
             ("D8", "圣地亚哥：军港、老城与巴尔博亚公园，当天往返洛杉矶。")],
     notes=["美签需提前预约面签，建议出团前 45 天启动；已有美签的客人请核对 EVUS 是否在有效期内。",
            "全程为舒适型酒店（当地三星标准），美国酒店普遍不配牙刷、拖鞋，建议自备。",
            "美国内陆段托运行李可能单独收费，具体以航司柜台为准，贵重物品随身。",
            "司导服务费按行程天数另计，金额与支付方式见出团通知。",
            "拉斯维加斯与沙漠地带昼夜温差大，夏季防晒、冬季外套都要带；奥特莱斯购物请留意退税规则。"],
     faqs=[("11 天走四城会不会太赶？",
            "主线是旧金山—洛杉矶—拉斯维加斯—圣地亚哥，两段长途都在白天走，洛杉矶连住两晚不换酒店，节奏在美西线里算松的。"),
           ("购物时间够吗？",
            "棕榈泉奥特莱斯留了约 3 小时，拉斯维加斯和洛杉矶市区另有自由活动时间，具体以当期行程单为准。")])

line(slug="uk-study-13", group="欧美远途", kind="uk",
     h1="英国亲子游学十三日：剑桥、爱丁堡、牛津与哈利波特影城",
     seo_title="英国亲子游学13日｜剑桥牛津爱丁堡哈利波特影城-大连逗游旅行网",
     desc="伦敦进伦敦出的英国亲子游学十三日：剑桥撑篙与国王学院、约克、爱丁堡城堡、阿尼克城堡与蒸汽火车、温德米尔湖区彼得兔、曼彻斯特大学、莎士比亚故居、牛津大学城、巨石阵、大英博物馆中文讲解与哈利波特影城，13 天 11 晚。电话 13841124431。",
     kw="英国亲子游学,英国13日游,剑桥大学,牛津大学,爱丁堡城堡,哈利波特影城,大英博物馆,大连到英国",
     img="images/uk-study-13.jpg", alt="爱丁堡城堡，英国亲子游学十三日线路",
     lead="伦敦进、伦敦出，一条把“游”和“学”拧在一起的线：剑桥撑篙进国王学院，爱丁堡城堡，阿尼克城堡配两百年蒸汽火车，温德米尔湖区找彼得兔，曼彻斯特大学、莎士比亚故居、牛津大学城一路走，再看巨石阵。最后三天全留给伦敦——大英博物馆中文讲解、自然史博物馆、帝国理工，外加一整天的哈利波特影城。",
     chips=["国航 CA 大连联运（北京中转）", "剑桥 + 牛津双名校", "哈利波特影城", "大英博物馆中文讲解"],
     days=[],
     rhythm=[("D2", "剑桥：国王学院入内，康河撑篙，徐志摩《再别康桥》现场版。"),
             ("D4", "阿尼克城堡（哈利波特取景地）＋两百年蒸汽火车。"),
             ("D11", "全天哈利波特主题影城，孩子的主场。")],
     notes=["英国团签需按领队通知时间交材料，护照有效期需覆盖归国后 6 个月以上。",
            "行程含多段长途车程（伦敦—爱丁堡约 180 英里），晕车的孩子请提前备药。",
            "英国酒店房间偏小、多为双床，家庭出行如需三人间请提前说明。",
            "景点入内以当期预约为准，遇闭馆或限流会调换先后顺序，门票不退。",
            "英镑现金少量即可，大部分场所可刷卡；转换插头为英标三孔，需自备。"],
     faqs=[("这条线适合多大孩子？",
            "内容偏人文与名校，小学高年级到初中最合适；剑桥撑篙、蒸汽火车、哈利波特影城这几个点对低龄孩子也友好。"),
           ("“游学”有课程吗？",
            "没有固定课时，是名校参访 + 博物馆讲解的形式：剑桥、牛津、曼彻斯特大学入内参观，大英博物馆配中文讲解。")])

line(slug="nordic-16", group="欧美远途",
     h1="北欧六国十六日：两大峡湾、冰岛环岛与波罗的海老城",
     seo_title="北欧六国16日游｜挪威峡湾冰岛环岛塔林斯德哥尔摩-大连逗游旅行网",
     desc="大连联运（北京往返）的北欧六国十六日：丹麦、瑞典、挪威、冰岛、芬兰、爱沙尼亚，含松恩峡湾与哈当厄尔峡湾、卑尔根布吕根码头、冰岛观鲸与杰古沙龙冰湖、飞机残骸、赫尔辛基岩石教堂、塔林老城与斯德哥尔摩，16 天 14 晚。电话 13841124431。",
     kw="北欧六国旅游,北欧16日游,挪威峡湾,冰岛环岛,杰古沙龙冰湖,塔林老城,斯德哥尔摩,大连到北欧",
     img="images/nordic-16.jpg", alt="挪威峡湾云雾，北欧六国十六日线路",
     lead="北欧线里走得最全的一档：哥本哈根与哥德堡的城市漫步，挪威的弗洛姆与松恩峡湾、哈当厄尔峡湾，卑尔根的布吕根码头，飞冰岛走南岸——出海观鲸、杰古沙龙冰湖两栖船、黑沙滩与飞机残骸，再转赫尔辛基、塔林老城、斯德哥尔摩收尾。16 天 14 晚，六个国家一次走完。",
     chips=["国航 CA 大连联运（北京往返）", "松恩 + 哈当厄尔双峡湾", "冰岛南岸环线", "塔林 + 斯德哥尔摩"],
     days=[],
     rhythm=[("D4", "弗洛姆小镇与松恩峡湾，挪威缩影段。"),
             ("D9", "杰古沙龙冰湖乘两栖船，黑沙滩看浮冰。"),
             ("D12", "赫尔辛基乘船过芬兰湾，塔林老城中世纪街区。")],
     notes=["北欧六国涉及申根签证，需按领队通知备齐材料；冰岛段另需确认护照有效期。",
            "峡湾与冰岛段天气多变，防风防水外套、抓绒、防水鞋是必备三件。",
            "冰岛出海观鲸受风浪影响可能取消，按船公司规则处理，不另行补偿。",
            "北欧物价高，正餐外的咖啡简餐自理部分建议预留预算；多数场所可刷卡。",
            "全程酒店为当地四星或同级特色酒店，峡湾与冰岛小镇房型不标准，以实际安排为准。"],
     faqs=[("16 天走六国是不是一直在赶路？",
            "长途靠飞机衔接（奥斯陆—雷克雅未克、雷克雅未克—赫尔辛基），陆路主要是峡湾与冰岛南岸的风景段，车程本身就是行程的一部分。"),
           ("冰岛能看到极光吗？",
            "这条线主体在南岸，极光要看季节与天气。追极光是另一条冬季专线（挪威罗弗敦 + 拉普兰），这条不承诺极光。")])

line(slug="usa-west", group="欧美远途",
     h1="美西十日：一号公路与峡谷，自驾或包车",
     seo_title="美西十日游｜一号公路洛杉矶旧金山-大连逗游旅行网",
     desc="大连出发美西十日游：洛杉矶、一号公路、旧金山、拉斯维加斯与峡谷，含接送机，美签代办，可自驾可包车。电话13841124431。",
     kw="美西十日游,一号公路,洛杉矶,旧金山,拉斯维加斯,美国签证",
     img="images/usa-west.jpg", alt="加州一号公路海岸线日落，美西十日线路",
     lead="美西是一条“公路线”，风景在车窗外。十天够走洛杉矶到旧金山再折回拉斯维加斯，不硬塞黄石。",
     chips=["含接送机", "美签代办", "可自驾可包车"],
     rhythm=[("D1—D2", "大连经转机到洛杉矶，第二天市区与好莱坞。"),
             ("D3—D5", "一号公路北上，圣巴巴拉、赫氏古堡、十七英里、蒙特雷。"),
             ("D6—D7", "旧金山市区，金门大桥、渔人码头，可加纳帕。"),
             ("D8—D9", "飞或开车到拉斯维加斯，走大峡谷南缘。"),
             ("D10", "返程。")],
     notes=["美签需面签，建议提前两个月启动，我们做材料预审与面签演练。",
            "自驾需国际驾照认证件，国内驾照不能直接开。",
            "国家公园门票按车计费，年票长途更划算。",
            "小费文化：餐厅 15%—20%，酒店行李员按件。",
            "一号公路部分路段封闭时改走 101 号。"],
     faqs=[("美签被拒过还能再签吗？",
            "可以。关键是找出上次拒签的原因（约束力不足、材料不一致或面签表达），针对性补材料再约，不要原样重复提交。"),
           ("美西自驾还是包车？",
            "两人以下、会开车的建议自驾，灵活便宜；三人以上或不想开车，包车带司机的成本摊下来差不多，还省心。")])

line(slug="alaska", group="欧美远途",
     h1="阿拉斯加八日：极光季与冰川",
     seo_title="阿拉斯加八日游｜极光冰川费尔班克斯-大连逗游旅行网",
     desc="大连出发阿拉斯加八日游：费尔班克斯极光、安克雷奇冰川巡游，冬季极光季与夏季冰川季两条版本，美签代办。电话13841124431。",
     kw="阿拉斯加八日游,极光,费尔班克斯,安克雷奇,冰川巡游,美国签证",
     img="images/alaska.jpg", alt="阿拉斯加冰川与极光，阿拉斯加八日线路",
     lead="阿拉斯加分两个季节：冬天看极光，夏天看冰川。八天只够选一个，别想着两头都占。",
     chips=["季节分明", "美签代办", "小团"],
     rhythm=[("D1—D2", "大连转机到西雅图，再飞安克雷奇或费尔班克斯。"),
             ("D3—D4", "冬季：极光观测两晚，白天狗拉雪橇、温泉；夏季：冰川巡游、基奈峡湾。"),
             ("D5—D6", "德纳利国家公园，天气好能看到麦金利峰。"),
             ("D7—D8", "返回安克雷奇，转机回国。")],
     notes=["极光季 9 月到次年 3 月，最佳在 2—3 月，需连住三晚提高概率。",
            "冬季气温零下 20—40 度，装备要专业，可当地租。",
            "夏季邮轮与巡游需提前订，旺季一位难求。",
            "美签需面签，行程单与酒店订单要一致。",
            "阿拉斯加物价高，餐饮预算按 1.5 倍国内一线估。"],
     faqs=[("看极光一定要住三晚吗？",
            "极光受天气影响，单晚成功率有限。连住三晚能把概率提到七成以上，行程里我们把观测安排在中间两晚，天气不好可调。"),
           ("阿拉斯加冬天能自驾吗？",
            "不建议。冬季路面结冰，需要雪地胎和经验。我们安排当地司机与四驱车，安全系数更高。")])

line(slug="visa", group="专项服务",
     h1="签证代办：美签、日签、韩签、申根，材料预审到面签辅导",
     seo_title="大连签证代办｜美签日签韩签申根材料预审-大连逗游旅行网",
     desc="大连签证代办服务：美国、日本、韩国、申根签证材料预审、面签辅导、拒签分析与再签建议，按领区列清单逐项核对。电话13841124431。",
     kw="大连签证代办,美国签证,日本签证,韩国签证,申根签证,面签辅导",
     img="images/visa.jpg", alt="护照与签证材料整理，签证代办服务",
     lead="签证的核心不是表格填得漂亮，是让签证官相信你会按时回来。我们把材料按领区要求过一遍，把能补的坑提前补上。",
     chips=["材料预审", "面签辅导", "拒签再签"],
     rhythm=[("第一步 定位", "确认出行目的、户籍领区、护照记录，判断该申哪类签证。"),
             ("第二步 清单", "按领区当期要求列材料清单，逐项标注难点（在职、财力、行程）。"),
             ("第三步 预审", "材料到手先过一遍，逻辑冲突、时间断层、金额异常的提前改。"),
             ("第四步 递交", "预约、送签、跟踪进度，出签后核对签证页信息。")],
     notes=["美签需本人面签，我们做材料与问答准备，不代面。",
            "日签、韩签通过指定送签社递交，我们代为整理。",
            "申根按主要停留国送签，需录指纹。",
            "白本护照先走一两个国家积累记录，再申欧美更稳。",
            "拒签不退签证费，报价前会说明。"],
     faqs=[("代办签证要本人去吗？",
            "美国签证必须本人到使馆面签；日本、韩国、申根（首次）需要本人递交或录指纹。我们负责材料与预约，不能替代本人到场。"),
           ("拒签了怎么办？",
            "先调拒签原因，再决定是补材料重申还是换国家。盲目重复提交会留下记录，我们一般建议隔一段时间、把约束力材料补强后再约。")])

line(slug="custom", group="专项服务",
     h1="一对一定制旅行：先说预算，再出方案",
     seo_title="大连定制旅行｜亲子中老年闺蜜小团定制-大连逗游旅行网",
     desc="大连定制旅行服务：亲子、中老年、闺蜜小团三种节奏模板，机票酒店用车门票分项报价，行前建群、行中对接。电话13841124431。",
     kw="大连定制旅行,私人定制旅游,亲子游定制,小团定制,分项报价",
     img="images/visa.jpg", alt="定制旅行行程单与地图规划",
     lead="定制不是把跟团行程换个名字。我们先把你的约束条件问清楚——几个人、几天、预算上限、谁走不动路——再决定路线怎么排。",
     chips=["按人按预算", "分项报价", "行程可改"],
     rhythm=[("说清约束", "人数、日期、目的地、预算上限、同行人的体力与口味。"),
             ("给两版方案", "一版按预算上限做，一版更省，差异写清楚，方便你取舍。"),
             ("分项报价", "机票、酒店、用车、门票、导游分列，哪项贵一眼能看到。"),
             ("落地对接", "行前建群发须知，落地有人接，行中随时改。")],
     notes=["方案与报价不收费，确认成行后签合同付定金。",
            "亲子线按孩子年龄调步行与坐船时长。",
            "中老年线控制单日车程，酒店优先电梯与无障碍。",
            "闺蜜线重住宿与拍照点，行程留白多。",
            "旺季资源紧张，越早定越能压价。"],
     faqs=[("定制会不会比跟团贵很多？",
            "不一定。跟团的低价来自大交通切位和批量房，人数够时我们也能拿到；定制贵在用车与导游的固定成本，人越多摊得越薄。"),
           ("方案不满意要付钱吗？",
            "不收。先出初版，改到你认可再签合同，签约前不产生费用。")])

line(slug="usa-south", group="欧美远途",
     h1="美国南方韵律十一日：从新奥尔良到纳什维尔",
     seo_title="美国南方十一日游｜新奥尔良孟菲斯纳什维尔-大连逗游旅行网",
     desc="大连出发美国南方十一日：新奥尔良法国区与爵士、孟菲斯猫王故居、纳什维尔乡村音乐，含接送机，美签代办，音乐主题深度线。",
     kw="美国南方游,新奥尔良,孟菲斯,纳什维尔,爵士乐,乡村音乐,美签代办",
     img="images/usa-south.jpg", alt="新奥尔良法国区街景，美国南方韵律十一日线路",
     lead="南方不是打卡线。从密西西比河口往北，一路是爵士、蓝调、乡村三种音乐的源头，也是美国节奏最慢的一段。",
     chips=["音乐主题", "含接送机", "美签代办"],
     rhythm=[("D1—D2", "大连转机到新奥尔良，第二天只逛法国区和杰克逊广场，先把时差倒过来。"),
             ("D3—D4", "花园区老宅、密西西比河蒸汽船，晚上听一场现场爵士，不做赶场式安排。"),
             ("D5—D6", "开车北上到孟菲斯，比尔街与猫王故居雅园，蓝调博物馆按兴趣选。"),
             ("D7—D8", "纳什维尔乡村音乐名人堂、大奥普里演出，白天留白购物。"),
             ("D9—D11", "返回经纽约或洛杉矶转机，落地大连。")],
     notes=["美签需本人面签，我们做材料预审与面签演练。",
            "南方夏季湿热，5—9 月体感温度高，行程多安排在早晚。",
            "城市间车程 3—6 小时，也可改成内陆航班，成本另计。",
            "演出场次按当地当期排期，热门场次需提前锁票。",
            "小费文化：餐厅 15%—20%，酒吧按单另加。"],
     faqs=[("南方这条线十天够吗？",
            "新奥尔良、孟菲斯、纳什维尔三城加往返，十一日是舒适节奏，十天要砍掉一晚演出。想加亚特兰大或查尔斯顿，建议十三日。"),
           ("带孩子走音乐线合适吗？",
            "适合 10 岁以上。博物馆和历史街区信息量大，纯打卡的孩子容易无聊，我们会把游船、蒸汽船和现场演出放在前面。")])

line(slug="hawaii", group="欧美远途",
     h1="夏威夷八日：欧胡岛与大岛，两个岛刚好",
     seo_title="夏威夷八日游｜欧胡岛大岛自由行-大连逗游旅行网",
     desc="大连出发夏威夷八日：欧胡岛威基基与钻石头山、大岛火山国家公园与观星，含接送机与岛间航班，美签代办，自由行半自助可选。",
     kw="夏威夷八日游,欧胡岛,大岛,威基基,火山国家公园,夏威夷自由行",
     img="images/hawaii.jpg", alt="威基基海滩与钻石头山远景，夏威夷八日线路",
     lead="夏威夷的坑在岛太多。八天只够两个岛：欧胡岛住海边，大岛看火山和星空；塞第三个岛，就变成每天赶飞机。",
     chips=["两岛安排", "含岛间航班", "美签代办"],
     rhythm=[("D1—D2", "大连转机到檀香山，入住威基基，第二天海边慢走，不排景点。"),
             ("D3—D4", "钻石头山徒步、珍珠港纪念馆，下午自由浮潜或冲浪课。"),
             ("D5—D6", "飞大岛，黑沙滩与火山国家公园，晚上冒纳凯阿观星。"),
             ("D7", "返回欧胡岛，购物或北岸看浪，行李留出空间。"),
             ("D8", "返程，落地大连。")],
     notes=["岛间航班行李另计费，20 公斤以上提前买额度。",
            "火山国家公园路况与喷发状态以当期公告为准，风大时部分步道关闭。",
            "观星点海拔约 4200 米，备厚外套，心血管疾病者谨慎。",
            "美签需面签，建议提前两个月启动。",
            "12—3 月是旺季，海边酒店房价涨幅明显。"],
     faqs=[("八天走两个岛够不够？",
            "够。欧胡岛三晚、大岛两晚是常规配比，第三个岛只会增加转场时间。想加可爱岛或茂宜岛，建议十到十二日。"),
           ("不会英语能自由行吗？",
            "夏威夷旅游区英语为主，酒店、租车、景点都能用翻译软件应付。第一次去建议半自助：前三天有人带，后面自己走。")])

line(slug="usa-east", group="欧美远途",
     h1="美东十日：纽约、华盛顿、波士顿与尼亚加拉",
     seo_title="美东十日游｜纽约华盛顿波士顿尼亚加拉-大连逗游旅行网",
     desc="大连出发美东十日：纽约、费城、华盛顿、波士顿与尼亚加拉瀑布，含接送机，美签代办，以城市交通为主，可加名校参访。",
     kw="美东十日游,纽约,华盛顿,波士顿,尼亚加拉瀑布,美国东部,美签代办",
     img="images/usa-east.jpg", alt="纽约曼哈顿天际线与河面，美东十日线路",
     lead="美东是一条城市线，靠地铁、火车和高速串起来。十天走四城加一道瀑布不算紧，但每天都要走路，鞋要舒服。",
     chips=["城市线", "含接送机", "可加名校参访"],
     rhythm=[("D1—D2", "大连转机到纽约，第二天时广场、中央公园，晚上时代广场。"),
             ("D3—D4", "自由女神与华尔街、大都会博物馆，一天走一片，不跨区折返。"),
             ("D5", "费城独立宫，下午到华盛顿，住市区。"),
             ("D6", "华盛顿博物馆群，航空航天与国家美术馆二选一。"),
             ("D7", "波士顿自由之路，可加哈佛与 MIT 校园。"),
             ("D8—D9", "尼亚加拉瀑布，Canada 侧观景更近，可加康宁玻璃中心。"),
             ("D10", "返程。")],
     notes=["城市间可用 Amtrak，提前订票价差很大。",
            "史密森尼系列博物馆免费，但热门馆需预约入场时段。",
            "尼亚加拉冬季部分游船停运，5—10 月项目最全。",
            "美签需面签，行程单与酒店订单要一致。",
            "小费文化：餐厅 15%—20%，行李员按件。"],
     faqs=[("十天四城会不会太赶？",
            "纽约四晚、华盛顿两晚、波士顿一晚、瀑布两晚，属于中等节奏。带老人建议砍掉波士顿或瀑布，改十一日。"),
           ("名校参访怎么安排？",
            "波士顿的哈佛、MIT 可自行预约校园导览；纽约的哥大、纽大看开放日。我们按你的时间表把校园点插进行程，不额外收费。")])

line(slug="europe-east", group="欧美远途",
     h1="东欧五国十二日：布拉格进、华沙出",
     seo_title="东欧五国十二日游｜布拉格维也纳布达佩斯-大连逗游旅行网",
     desc="大连出发东欧五国十二日：布拉格、维也纳、布达佩斯、布拉迪斯拉发与华沙，申根签证代办，小团慢走，含接送机与城际火车。",
     kw="东欧五国游,布拉格,维也纳,布达佩斯,华沙,东欧小团,申根签证",
     img="images/europe-east.jpg", alt="布拉格老城红屋顶与查理大桥，东欧五国线路",
     lead="东欧比西欧便宜，也比西欧松弛。五个国家挨着，城际火车三小时上下，十二天走下来不赶，还能留出逛街的时间。",
     chips=["小团", "申根签证代办", "城际火车"],
     rhythm=[("D1—D3", "大连飞布拉格，老城广场、查理大桥、城堡区，早上避人流。"),
             ("D4—D5", "维也纳：美泉宫、霍夫堡，晚上听一场音乐会可选。"),
             ("D6—D7", "布达佩斯：国会大厦、渔人堡，多瑙河夜游。"),
             ("D8", "布拉迪斯拉发半日，老城与城堡，下午转场。"),
             ("D9—D10", "克拉科夫老城与奥斯维辛纪念馆（需预约），随后到华沙。"),
             ("D11—D12", "华沙老城重建区，返程落地大连。")],
     notes=["申根按主要停留国送签，首次需本人录指纹。",
            "城际火车提前 30 天订有折扣，一等座差价不大。",
            "换汇避开机场与车站，市区兑换点汇率更好。",
            "冬季 16:30 就天黑，行程白天要排满，晚上安排室内。",
            "小费非强制，餐厅服务费通常已含在账单里。"],
     faqs=[("东欧安全吗？",
            "五国都是申根国，旅游区治安良好，主要防扒手，布拉格老城和布达佩斯地铁是重点区域。夜里少走偏僻小巷即可。"),
           ("十二天走五国是不是太赶？",
            "平均每城两晚，属于中等偏慢。要更从容可砍掉布拉迪斯拉发，改成十一日四国；想加克罗地亚十六湖，建议十四日。")])

line(slug="nordic", group="欧美远途",
     h1="北欧四国十一日：峡湾、极光与童话老城",
     seo_title="北欧四国十一日游｜挪威峡湾芬兰极光-大连逗游旅行网",
     desc="大连出发北欧四国十一日：丹麦、瑞典、芬兰与挪威峡湾，含峡湾游船与高山火车，冬季可追极光，申根签证代办，小团慢走。",
     kw="北欧四国游,挪威峡湾,芬兰极光,哥本哈根,斯德哥尔摩,北欧小团",
     img="images/nordic.jpg", alt="挪威峡湾岩壁与瀑布，北欧四国十一日线路",
     lead="北欧贵，但贵得看得见：峡湾、极光、老城，三样都在。十一天走四国是底线，再压缩就只剩在车上和机场。",
     chips=["峡湾游船", "冬季可追极光", "申根签证代办"],
     rhythm=[("D1—D2", "大连转机到哥本哈根，新港与蒂沃利乐园（季节开放）。"),
             ("D3—D4", "斯德哥尔摩：老城、瓦萨沉船博物馆，可加群岛渡轮。"),
             ("D5—D6", "赫尔辛基：岩石教堂、渡轮去芬兰堡，晚上乘船或飞挪威。"),
             ("D7—D9", "挪威峡湾：松恩峡湾游船、弗洛姆高山火车，住峡湾小镇两晚。"),
             ("D10", "奥斯陆：维格兰雕塑公园、歌剧院屋顶。"),
             ("D11", "返程。")],
     notes=["北欧物价高，餐饮预算按国内一线三倍估。",
            "极光季 9 月到次年 3 月，需连住三晚以上才有把握。",
            "峡湾游船与高山火车旺季一位难求，越早订越稳。",
            "申根需本人录指纹，按主要停留国送签。",
            "夏季白夜、冬季日照短，行程节奏按季节调整。"],
     faqs=[("北欧自由行还是跟团？",
            "挪威峡湾公共交通班次少，自驾或包车更灵活；丹麦、瑞典、芬兰城市内自由行完全够用。常见做法是城市段自由、峡湾段跟车。"),
           ("看极光要安排几天？",
            "建议在极光带连住三晚，成功率能到七成以上。我们一般把观测放在行程中间，遇到阴天可前后调换。")])

line(slug="serbia", group="欧美远途",
     h1="塞尔维亚与巴尔干九日：免签直飞，说走就走",
     seo_title="塞尔维亚九日游｜贝尔格莱德免签巴尔干-大连逗游旅行网",
     desc="大连出发塞尔维亚九日：贝尔格莱德、诺维萨德与南部山区，免签入境，含接送机，可包车可自驾，适合第一次去欧洲的客人。",
     kw="塞尔维亚旅游,贝尔格莱德,免签欧洲,巴尔干半岛,诺维萨德,塞尔维亚九日",
     img="images/serbia.jpg", alt="贝尔格莱德老城与萨瓦河，塞尔维亚九日线路",
     lead="塞尔维亚对中国免签，是欧洲门槛最低的一站。物价接近国内二线，九日能把北部平原和南部山区都走到。",
     chips=["免签入境", "物价友好", "可包车可自驾"],
     rhythm=[("D1—D2", "转机到贝尔格莱德，卡莱梅格丹要塞与米哈伊洛大公街。"),
             ("D3—D4", "泽蒙老城与多瑙河，北上诺维萨德，彼得罗瓦拉丁要塞。"),
             ("D5—D6", "南部山区：木头城、塔拉国家公园，住山区民宿。"),
             ("D7—D8", "返回贝尔格莱德，圣萨瓦教堂与自由活动，晚上斯卡达利亚街。"),
             ("D9", "返程。")],
     notes=["免签停留 30 天，护照有效期需 6 个月以上。",
            "无直飞，多经伊斯坦布尔或迪拜转机，转机签证按航司要求。",
            "租车需国际驾照认证件，山区路窄，夜间尽量不开。",
            "部分小店只收现金第纳尔，机场汇率一般，市区兑换点更好。",
            "冬季山区有雪，夏季 7—8 月贝尔格莱德较热。"],
     faqs=[("塞尔维亚真的免签吗？",
            "对中国普通护照免签，单次停留不超过 30 天，180 天内累计不超过 90 天。入境可能要求出示住宿订单与返程机票，随身打印一份更稳。"),
           ("九天大概什么预算？",
            "不含机票，住宿、包车、餐食加门票按中等标准，人均每天 500—700 元人民币可以走得舒服。机票价格波动大，按出票当日计。")])

line(slug="japan-kanto", group="亚洲近程",
     h1="日本关东七日：东京、箱根、镰仓",
     seo_title="日本关东七日游｜东京箱根镰仓自由行-大连逗游旅行网",
     desc="大连出发日本关东七日：东京市区、箱根温泉与芦之湖、镰仓江之岛，签证代办，可自由行可半自助，含接送机与周游券建议。",
     kw="日本关东七日游,东京自由行,箱根温泉,镰仓,江之岛,日本签证代办",
     img="images/japan-kanto.jpg", alt="东京涩谷十字路口夜景，日本关东七日线路",
     lead="关东的玩法是「城市加一日郊游」。东京住五晚不动，箱根泡一次温泉，镰仓看一次海，比每天换酒店轻松得多。",
     chips=["签证代办", "半自由行", "含接送机"],
     rhythm=[("D1", "大连直飞东京，接机入住，晚上便利店解决晚饭。"),
             ("D2", "浅草寺、上野公园，下午秋叶原或银座。"),
             ("D3", "涩谷十字路口、新宿御苑、表参道，一天走一片。"),
             ("D4", "箱根一日：登山电车、芦之湖海盗船、温泉旅馆住一晚。"),
             ("D5", "箱根到镰仓，江之电沿线与江之岛，傍晚回东京。"),
             ("D6", "台场或自由购物，把行李重量留够。"),
             ("D7", "返程，机场退税与提货提前两小时。")],
     notes=["日本签证需通过指定送签社递交，我们代整理材料。",
            "箱根周游券按两日买比单程划算，覆盖大部分交通。",
            "周末镰仓人极多，尽量排在工作日。",
            "温泉多不接受有纹身客人，订房前确认。",
            "退税在机场办，免税品需随身，不可托运。"],
     faqs=[("关东和关西怎么选？",
            "第一次去日本、想购物和都市感，选关东（东京、箱根、镰仓）；想看古寺和慢节奏，选关西（大阪、京都、奈良）。两边都想要，建议十到十二日。"),
           ("箱根当天往返够吗？",
            "够走主要景点，但会赶。建议住一晚温泉旅馆，第二天顺路去镰仓，这是关东最顺的一段。")])

line(slug="dandong", group="大连周边",
     h1="丹东鸭绿江与桓仁五女山三日：辽宁的边境线",
     seo_title="丹东鸭绿江三日游｜桓仁五女山边境线-大连逗游旅行网",
     desc="大连出发丹东三日游：鸭绿江断桥、虎山长城、绿江村与桓仁五女山，秋季银杏最美，可自驾可包车，周末短假就能走。电话13841124431。",
     kw="丹东三日游,鸭绿江断桥,虎山长城,绿江村,桓仁五女山,辽宁周边游",
     img="images/dandong.jpg", alt="丹东鸭绿江断桥与江面晨雾，辽宁边境三日线路",
     lead="辽宁最美的一段边境线在丹东。江对岸就是另一个国家，桥断在那里七十多年，风一吹，历史感比任何讲解都直接。",
     chips=["周末可行", "银杏季推荐", "可自驾可包车"],
     rhythm=[("D1", "大连到丹东，高铁约四小时；下午鸭绿江断桥与江边步道，晚上江边夜市吃黄蚬子。"),
             ("D2", "虎山长城登一段明长城东端起点，下午去宽甸绿江村，秋季银杏与江湾最好看。"),
             ("D3", "桓仁五女山城与浑江水库，午后返程，晚上到大连。")],
     notes=["断桥景区门票分淡旺季，学生与老人有优惠。",
            "绿江村秋季（10 月中下旬）人多，建议早到或住一晚。",
            "虎山长城台阶陡，老人走半程即可。",
            "江边风大，秋天要带外套；夏季注意防晒。",
            "对岸为朝鲜，拍照避开哨所、岗楼等军事设施。"],
     faqs=[("丹东三天够吗，怎么安排最顺？",
            "三天刚好：一天市区与断桥，一天虎山长城加绿江村，一天桓仁五女山返程。想把绿江村拍透，建议住一晚改成四天。"),
           ("能带孩子去吗？",
            "可以，五岁以上比较合适。断桥和长城都是走路的活，绿江村路窄弯多，孩子容易晕车，备好晕车贴。")])

line(slug="panjin", group="大连周边",
     h1="盘锦红海滩与鲅鱼圈两日：辽宁秋天最上镜的一段",
     seo_title="盘锦红海滩两日游｜营口鲅鱼圈海边-大连逗游旅行网",
     desc="大连出发盘锦红海滩两日游：红海滩廊道、苇海蟹滩与营口鲅鱼圈海边，秋季限定景观，含门票，亲子与摄影都合适。电话13841124431。",
     kw="盘锦红海滩,红海滩廊道,营口鲅鱼圈,辽宁秋季旅游,盘锦河蟹,亲子两日游",
     img="images/panjin.jpg", alt="盘锦红海滩碱蓬草与蜿蜒河道，秋季航拍",
     lead="红海滩只在秋天红。碱蓬草从绿转红就三四周，赶上了是满眼猩红，赶不上就是一地芦苇。所以这条线的时间点比什么都重要。",
     chips=["秋季限定", "亲子友好", "含门票"],
     rhythm=[("D1", "大连出发到盘锦，下午红海滩廊道，坐景区电瓶车到观景平台，傍晚看落日。"),
             ("D2", "上午苇海蟹滩或辽河口湿地，中午吃河蟹与蟹田米，下午到营口鲅鱼圈海边，傍晚返程。")],
     notes=["最佳观赏期在 9 月中到 10 月中，具体看当年气温。",
            "涨潮前后观景效果更好，出发前查当日潮汐。",
            "红海滩景区面积大，电瓶车单独收费，步行会走很久。",
            "盘锦河蟹按季节供应，9—10 月最肥，餐费单列。",
            "海边风大，秋天带一件防风外套。"],
     faqs=[("红海滩什么时候最红？",
            "一般 9 月中下旬开始转红，10 月上旬最浓，10 月下旬开始褪色。每年气温不同会差一周左右，我们会按你的日期判断值不值得跑。"),
           ("两天够吗？",
            "够。红海滩和鲅鱼圈各半天到一天，属于轻松的周末线。想加盘锦芦苇荡游船或营口望儿山，可以拉成三天。")])

line(slug="hulunbuir", group="国内长线",
     h1="呼伦贝尔六日：草原、额尔古纳与满洲里",
     seo_title="呼伦贝尔六日游｜草原额尔古纳满洲里-大连逗游旅行网",
     desc="大连出发呼伦贝尔六日游：莫日格勒河、额尔古纳湿地、室韦与满洲里，包车小团，6—9 月草原季，含草原住宿体验。电话13841124431。",
     kw="呼伦贝尔六日游,莫日格勒河,额尔古纳湿地,满洲里,室韦,草原包车",
     img="images/hulunbuir.jpg", alt="呼伦贝尔草原曲流与牛羊，六日草原线路",
     lead="呼伦贝尔的看点不在景点，在路上的曲线。草原、湿地、白桦林、边境小村，六天刚好走一圈，不重复回头路。",
     chips=["6—9 月最佳", "包车小团", "含草原住宿"],
     rhythm=[("D1", "大连飞海拉尔，入住后市区适应，晚上吃手把肉。"),
             ("D2", "莫日格勒河九曲十八弯，沿草原公路北上，住额尔古纳。"),
             ("D3", "额尔古纳湿地与白桦林，下午到恩和或室韦，住木刻楞。"),
             ("D4", "边境线一路向北，临江屯与老鹰嘴，傍晚看界河日落。"),
             ("D5", "南下满洲里，套娃广场与国门，晚上俄式西餐。"),
             ("D6", "呼伦湖或直接返海拉尔，飞回大连。")],
     notes=["草原最佳 6 月中到 9 月上，7—8 月最绿也最贵。",
            "昼夜温差大，夏天早晚也要外套。",
            "包车按天计价，含油费与司机，草原路段限速严。",
            "草原住宿以木刻楞、蒙古包为主，独立卫浴需提前确认。",
            "边境公路有检查站，身份证随身带。"],
     faqs=[("六天走一圈够吗？",
            "海拉尔—额尔古纳—室韦—满洲里—海拉尔是标准小环线，六天不赶。想加阿尔山或莫尔道嘎，建议八到九天。"),
           ("带孩子合适吗？",
            "合适，六岁以上更好。草原上活动空间大，但车程每天三到四小时，孩子容易坐不住，我们会安排中途休息点。")])

line(slug="qinghai", group="国内长线",
     h1="青甘大环线八日：青海湖到敦煌",
     seo_title="青甘大环线八日游｜青海湖敦煌张掖-大连逗游旅行网",
     desc="大连出发青甘大环线八日：青海湖、茶卡盐湖、敦煌莫高窟、张掖丹霞与祁连草原，包车小团，含莫高窟预约协助。电话13841124431。",
     kw="青甘大环线,青海湖,茶卡盐湖,敦煌莫高窟,张掖丹霞,西北包车",
     img="images/qinghai.jpg", alt="青海湖畔油菜花与远处雪山，青甘大环线",
     lead="这条线的反差感是它最大的卖点：一天前还在高原湖边看油菜花，两天后就在戈壁里看壁画。八天走完一圈，不折返。",
     chips=["大环线", "包车小团", "高原线路"],
     rhythm=[("D1—D2", "大连飞西宁，塔尔寺与青海湖，住黑马河看日出。"),
             ("D3", "茶卡盐湖，下午翻橡皮山到大柴旦。"),
             ("D4", "翡翠湖与雅丹地貌，傍晚进敦煌。"),
             ("D5", "莫高窟与鸣沙山月牙泉，晚上沙洲夜市。"),
             ("D6", "嘉峪关城楼，下午到张掖看丹霞日落。"),
             ("D7", "祁连草原与门源，回西宁。"),
             ("D8", "返程，落地大连。")],
     notes=["全程海拔 2000—3800 米，青海湖段最高，别剧烈运动。",
            "莫高窟需实名预约，旺季提前 30 天锁票，我们协助。",
            "紫外线强、空气干，防晒霜与润唇膏必备。",
            "昼夜温差大，8 月晚上也要外套。",
            "包车按天计价，含油费过路费与司机食宿。"],
     faqs=[("会有高原反应吗？",
            "大部分人只是轻微头痛或睡不好。行程从西宁（2200 米）逐步上升，给身体适应时间。有高血压、心脏病的先问医生。"),
           ("八月人多吗？",
            "七八月是西北旺季，青海湖和莫高窟人最多，酒店涨价明显。想避开人流，建议 6 月或 9 月。")])

line(slug="guilin", group="国内长线",
     h1="桂林阳朔五日：漓江、遇龙河与龙脊梯田",
     seo_title="桂林阳朔五日游｜漓江遇龙河龙脊梯田-大连逗游旅行网",
     desc="大连出发桂林阳朔五日游：漓江竹筏、兴坪古镇、遇龙河与龙脊梯田，纯玩无购物，可拼团可定制，亲子与摄影都合适。电话13841124431。",
     kw="桂林阳朔五日游,漓江竹筏,遇龙河,龙脊梯田,兴坪古镇,桂林亲子游",
     img="images/guilin.jpg", alt="漓江喀斯特峰林与竹筏，桂林阳朔五日线路",
     lead="桂林的山是长在水里的。漓江一段竹筏、遇龙河一段骑行、龙脊一片梯田，五天刚好把三种看法都占到。",
     chips=["纯玩无购物", "含竹筏", "亲子友好"],
     rhythm=[("D1", "大连飞桂林，东西巷与两江四湖夜景。"),
             ("D2", "漓江竹筏（杨堤到兴坪段），下午兴坪古镇与老寨山。"),
             ("D3", "遇龙河竹筏与十里画廊骑行，住阳朔。"),
             ("D4", "龙脊梯田平安寨，看日落，住山上或返回桂林。"),
             ("D5", "返程，或加一天银子岩与世外桃源。")],
     notes=["漓江竹筏受水位影响，枯水期改游船。",
            "龙脊山路弯多，容易晕车，备药。",
            "阳朔西街夜里吵，怕吵选遇龙河边的酒店。",
            "3—6 月雨季，随身带雨具，竹筏可能临时停运。",
            "景区门票实名，身份证随身。"],
     faqs=[("漓江选竹筏还是游船？",
            "竹筏贴近水面，体验好但受水位限制；游船稳、时间长、适合老人。杨堤到兴坪这段是精华，两种方式都能看到九马画山。"),
           ("五天够吗？",
            "桂林一天、漓江一天、阳朔一天、龙脊一天，加往返刚好。想加龙脊两天或三江侗寨，建议七天。")])

line(slug="hainan", group="国内长线",
     h1="海南三亚六日：海湾躺平加一趟雨林",
     seo_title="三亚六日游｜亚龙湾海棠湾蜈支洲岛-大连逗游旅行网",
     desc="大连出发三亚六日游：海棠湾与亚龙湾、蜈支洲岛、呀诺达雨林，含接送机免签，可自由行可半自助，冬季避寒首选。电话13841124431。",
     kw="三亚六日游,亚龙湾,海棠湾,蜈支洲岛,呀诺达,三亚自由行",
     img="images/hainan.jpg", alt="三亚亚龙湾白沙滩与蓝绿色海水，海南六日线路",
     lead="东北人去三亚，图的就是十二月还能穿短袖。六天不用赶景点，选两个湾住下来，中间插一天海岛、一天雨林就够。",
     chips=["冬季首选", "含接送机", "可自由行"],
     rhythm=[("D1", "大连飞三亚，接机到海棠湾，晚上酒店沙滩散步。"),
             ("D2", "亚龙湾浮潜或沙滩，下午回酒店泳池。"),
             ("D3", "蜈支洲岛一日，早班船上岛避人流。"),
             ("D4", "呀诺达雨林，走栈道与玻璃桥，晚上第一市场吃海鲜。"),
             ("D5", "免税城购物或自由活动，傍晚椰梦长廊看日落。"),
             ("D6", "返程，落地大连。")],
     notes=["12 月到次年 2 月是旺季，房价翻倍，越早订越省。",
            "蜈支洲岛上岛排队久，建议赶早班船。",
            "离岛免税每人每年 10 万元额度，提货在机场。",
            "紫外线强，防晒要补涂，孩子戴帽子。",
            "海鲜市场称重看清价格，加工费另算。"],
     faqs=[("三亚几月去最合适？",
            "11 月到次年 4 月最舒服，气温 22—28℃。7—9 月台风季，航班容易延误，价格倒是便宜。"),
           ("带孩子住哪个湾？",
            "海棠湾酒店新、沙滩长，适合泡酒店；亚龙湾水更清，适合下水；三亚湾便宜但海水一般。")])

line(slug="thailand", group="亚洲近程",
     h1="泰国曼谷芭提雅六日：免签，直飞或转机都方便",
     seo_title="泰国曼谷芭提雅六日游｜免签直飞跟团自由行-大连逗游旅行网",
     desc="大连出发泰国六日游：曼谷大皇宫、湄南河、芭提雅海岛与东芭乐园，中泰互免签证，含接送机，可跟团可半自助。电话13841124431。",
     kw="泰国六日游,曼谷,芭提雅,大皇宫,中泰免签,泰国海岛",
     img="images/thailand.jpg", alt="曼谷湄南河畔金色佛塔与渡船，泰国六日线路",
     lead="泰国是东北人最熟的出境目的地：飞行时间可接受、物价低、免签。六天走曼谷加芭提雅，不折腾也不空。",
     chips=["免签入境", "含接送机", "可半自助"],
     rhythm=[("D1", "大连转机或直飞曼谷，接机入住，晚上考山路或夜市。"),
             ("D2", "大皇宫、玉佛寺与湄南河游船，傍晚河畔夜市。"),
             ("D3", "芭提雅，珊瑚岛与水上项目，晚上步行街。"),
             ("D4", "东芭乐园或自由活动，下午回曼谷。"),
             ("D5", "暹罗商圈购物与免税店，晚上按摩。"),
             ("D6", "返程，机场退税留足时间。")],
     notes=["中泰互免签证，单次停留不超过 30 天，护照有效期需 6 个月以上。",
            "寺庙着装要求：不露肩、不穿短裤短裙。",
            "海岛项目认准有资质的商家，别贪低价。",
            "小费文化：按摩与行李员给 20—50 泰铢。",
            "购物退税在机场办，需保留小票。"],
     faqs=[("泰国现在免签吗？",
            "中泰已互免签证，普通护照单次停留不超过 30 天，入境可能抽查返程机票与酒店订单，打印一份随身带。"),
           ("带老人去合适吗？",
            "合适。曼谷到芭提雅车程两小时，节奏不快。注意寺庙台阶多、天热容易累，行程里我们会留出午休时间。")])

line(slug="vietnam", group="亚洲近程",
     h1="越南岘港会安六日：海边住三晚，古城住一晚",
     seo_title="越南岘港会安六日游｜巴拿山佛手桥-大连逗游旅行网",
     desc="大连出发越南六日游：岘港美溪海滩、巴拿山佛手桥、会安古城灯笼夜景，电子签代办，含接送机，性价比高。电话13841124431。",
     kw="越南六日游,岘港,会安古城,巴拿山,佛手桥,美溪海滩,越南电子签",
     img="images/vietnam.jpg", alt="会安古城夜色灯笼与河面倒影，越南六日线路",
     lead="岘港是东南亚性价比最高的一段海岸线：海滩免费、咖啡两块钱一杯、古城晚上点满灯笼。六天刚好够慢下来。",
     chips=["电子签代办", "含接送机", "性价比高"],
     rhythm=[("D1", "转机到岘港，入住美溪海滩附近，晚上海鲜大排档。"),
             ("D2", "美溪海滩与山茶半岛灵应寺，下午咖啡店发呆。"),
             ("D3", "巴拿山一日，佛手桥与法国村，傍晚下山。"),
             ("D4", "会安古城，白天做灯笼、晚上看灯河，住一晚。"),
             ("D5", "顺化皇城一日，或回岘港自由活动。"),
             ("D6", "返程。")],
     notes=["越南需签证，电子签（E-visa）约 3—5 个工作日出，我们代办。",
            "换汇用越盾，机场汇率一般，市区金店更划算。",
            "摩托车多，过马路要匀速走，别犹豫。",
            "10—12 月是雨季，可能遇台风；2—8 月最干爽。",
            "小费非强制，导游与司机按服务给。"],
     faqs=[("越南签证怎么办？",
            "普通护照可申请电子签，线上提交照片与护照页，3—5 个工作日出签，打印后随身带。我们代整理材料，出签后核对姓名与护照号。"),
           ("六天够玩吗？",
            "岘港加会安是标准配比，六天不赶。加顺化或美山圣地就是七天，想去河内下龙湾建议单独一趟。")])

line(slug="singapore", group="亚洲近程",
     h1="新加坡马来西亚六日：一城一国，走路就能逛完",
     seo_title="新加坡马来西亚六日游｜滨海湾马六甲吉隆坡-大连逗游旅行网",
     desc="大连出发新马六日游：新加坡滨海湾与圣淘沙，马六甲古城与吉隆坡双子塔，两国免签，含接送机，亲子与首次出境友好。电话13841124431。",
     kw="新加坡马来西亚六日游,滨海湾,圣淘沙,马六甲,吉隆坡,新马免签",
     img="images/singapore.jpg", alt="新加坡滨海湾天际线与水面倒影，新马六日线路",
     lead="新加坡小而密，两天能走完主要景点；马来西亚松弛便宜，过关两小时就换一种节奏。两国拼一起，六天不重复。",
     chips=["两国免签", "含接送机", "亲子友好"],
     rhythm=[("D1", "大连飞新加坡，入住市区，晚上克拉码头。"),
             ("D2", "滨海湾花园、鱼尾狮与牛车水，晚上灯光秀。"),
             ("D3", "圣淘沙一日，环球影城或海洋馆二选一。"),
             ("D4", "过关到马六甲，荷兰红屋与鸡场街，住古城。"),
             ("D5", "吉隆坡双子塔、黑风洞与茨厂街。"),
             ("D6", "返程。")],
     notes=["中新、中马均已互免签证，单次停留不超过 30 天。",
            "新加坡法规严：地铁禁食、禁口香糖、乱丢垃圾罚款高。",
            "新马陆路口岸高峰排队久，避开周五傍晚与周日晚上。",
            "两国货币不同，新加坡用新币，马来西亚用马币。",
            "地铁与 Grab 打车都方便，不用包车也能走。"],
     faqs=[("新加坡和马来西亚都免签吗？",
            "是的，中国普通护照赴新加坡、马来西亚均免签，单次停留不超过 30 天。入境可能要求出示返程机票与住宿订单。"),
           ("带孩子合适吗？",
            "非常适合。新加坡环球影城、动物园、海洋馆都在一小时车程内，城市干净、推车友好，是首次带娃出境的首选。")])

line(slug="hokkaido", group="亚洲近程",
     h1="日本北海道七日：札幌、富良野与小樽",
     seo_title="日本北海道七日游｜富良野薰衣草小樽-大连逗游旅行网",
     desc="大连出发北海道七日游：札幌、富良野花田、美瑛青池、登别温泉与小樽运河，签证代办，可跟团可自驾，季节性强。电话13841124431。",
     kw="北海道七日游,富良野薰衣草,美瑛青池,登别温泉,小樽运河,日本签证",
     img="images/hokkaido.jpg", alt="北海道夏季丘陵花田与远处山峦，七日线路",
     lead="北海道一年有四张脸：夏天花田、秋天红叶、冬天雪、春天樱花。七天只够看一张，选季节比选线路更重要。",
     chips=["季节性", "签证代办", "可自驾"],
     rhythm=[("D1", "大连飞札幌，市区大通公园与狸小路。"),
             ("D2", "富良野花田与美瑛拼布之路，住富良野或旭川。"),
             ("D3", "美瑛青池与白须瀑布，下午旭川动物园。"),
             ("D4", "登别温泉与地狱谷，住温泉旅馆一晚。"),
             ("D5", "小樽运河与堺町通，傍晚回札幌。"),
             ("D6", "札幌市区购物与白色恋人公园。"),
             ("D7", "返程，机场退税留足时间。")],
     notes=["薰衣草 7 月中到 8 月上；雪祭 2 月上旬；红叶 9 月下到 10 月中。",
            "北海道面积大，城市间车程两到三小时，JR 或自驾都行。",
            "自驾需国际驾照认证件，冬季必须雪地胎。",
            "温泉多不接受有纹身客人，订房前确认。",
            "海鲜市场价格问清再点，避免称重纠纷。"],
     faqs=[("北海道什么时候去最好？",
            "看你要什么：7 月花田、2 月雪祭、10 月红叶。第一次去建议夏天，天气舒服、路况好、行程容错高。"),
           ("七天够吗？",
            "札幌、富良野、登别、小樽这条小环线七天刚好。想加函馆或知床，至少十天。")])

# ---------------- 模板 ----------------
HEAD = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{kw}">
<meta name="author" content="{site}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{base}{path}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.png" sizes="32x32" type="image/png">
<link rel="shortcut icon" href="/favicon.ico">
<link rel="apple-touch-icon" href="/apple-touch-icon.png" sizes="180x180">
<meta name="theme-color" content="#0F4C5C">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{site}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{base}{path}">
<meta property="og:image" content="{base}/images/{imgname}">
<meta property="og:locale" content="zh_CN">
<link rel="stylesheet" href="/site.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
"""

def _line_links(cat):
    items = [x for x in L if cat_of(x) == cat]
    return "".join('<a href="/lines/%s.html">%s</a>'
                   % (x["slug"], esc(x["h1"].split("：")[0].split("｜")[0])) for x in items)


# 出境下拉按区域分组（对齐 91ly.cn 的真实分类：日韩 / 东南亚 / 欧洲 / 美洲）
OUT_GROUPS = [
    ("日韩", ["korea", "japan-kansai", "japan-kanto", "hokkaido"]),
    ("东南亚", ["thailand", "vietnam", "singapore"]),
    ("欧洲", ["europe", "europe-east", "nordic", "serbia"]),
    ("美洲", ["usa-west", "usa-east", "usa-south", "hawaii", "alaska"]),
]


ASIA_SUB = [
    ("日韩", ["korea", "japan-kansai", "japan-kanto", "hokkaido"]),
    ("东南亚", ["thailand", "thailand-chiangmai", "vietnam", "vietnam-nhatrang", "singapore"]),
]


def _out_links():
    by_slug = {x["slug"]: x for x in L}
    out = []
    for gname, sid, slugs in OUT_REGIONS:
        out.append('<a class="sub-h" href="/outbound.html#out-%s">%s</a>' % (sid, gname))
        if sid == "asia":
            for sname, sslugs in ASIA_SUB:
                out.append('<a class="sub-sub" href="/outbound.html#out-asia">%s</a>' % sname)
                for s in sslugs:
                    x = by_slug.get(s)
                    if x:
                        out.append('<a href="/lines/%s.html">%s</a>'
                                   % (x["slug"], esc(x["h1"].split("：")[0].split("｜")[0])))
            continue
        if sid in SUBGROUPS:
            for sname, ssid, _ in SUBGROUPS[sid]:
                out.append('<a class="sub-sub" href="/outbound.html#eu-%s">%s</a>' % (ssid, sname))
            continue
        for s in slugs:
            x = by_slug.get(s)
            if x:
                out.append('<a href="/lines/%s.html">%s</a>'
                           % (x["slug"], esc(x["h1"].split("：")[0].split("｜")[0])))
    out.append('<a class="sub-h" href="/outbound.html#out-soon">其他方向</a>')
    return "".join(out)


def _dom_links():
    return "".join('<a class="sub-h" href="/domestic.html#dom-%s">%s</a>' % (sid, name)
                   for name, sid, _ in DOM_REGIONS)


THEME_LINKS = [
    ("亲子家庭", "travel-with-kids"),
    ("带父母出行", "travel-with-parents"),
    ("海岛 · 闺蜜", "island-compare"),
    ("周末短途", "dalian-weekend"),
    ("季节出行", "season-calendar"),
]


def _theme_links():
    return "".join('<a href="/guides/%s.html">%s</a>' % (s, n) for n, s in THEME_LINKS)


def nav_html(active="", lang="zh"):
    dom = _dom_links()
    out = _out_links()
    dal = _line_links("dalian")
    theme = _theme_links()
    cls = lambda k: ' class="on"' if active == k else ""
    if lang == "en":
        nav_items = """        <li><a href="/en/inbound.html"%s>China Tours</a></li>
        <li><a href="/en/inbound.html#inb-local">City Tours</a></li>
        <li><a href="/custom.html">Tailor-Made</a></li>
        <li><a href="/visa.html">Visa</a></li>
        <li><a href="/inbound.html">中文</a></li>""" % cls("inbound")
        brand_href = "/"
    else:
        nav_items = """        <li class="has-sub"><a href="/domestic.html"%s>国内</a><div class="sub">%s</div></li>
        <li class="has-sub"><a href="/outbound.html"%s>出境</a><div class="sub wide">%s</div></li>
        <li><a href="/inbound.html"%s>入境游</a></li>
        <li class="has-sub"><a href="/dalian.html"%s>大连旅游</a><div class="sub">%s</div></li>
        <li class="has-sub"><a href="/guides.html"%s>主题游</a><div class="sub">%s</div></li>
        <li><a href="/custom.html"%s>定制旅行</a></li>
        <li><a href="/visa.html"%s>签证服务</a></li>""" % (
            cls("domestic"), dom, cls("outbound"), out, cls("inbound"),
            cls("dalian"), dal, cls("guides"), theme, cls("custom"), cls("visa"))
        brand_href = "/"
    return """<header>
  <div class="wrap nav">
    <a class="brand" href="%s">
      <div class="seal">逗<br>游</div>
      <div>
        <div class="brand-name">大连逗游旅行网</div>
        <div class="brand-sub">DALIAN · CHINA</div>
      </div>
    </a>
    <nav class="mainnav">
      <ul>
%s
      </ul>
    </nav>
    <a class="btn" href="tel:%s">%s</a>
  </div>
</header>
""" % (brand_href, nav_items, TEL1, ("Call Us" if lang == "en" else "打电话咨询"))

FOOT = """<footer>
  <div class="wrap">
    <div class="foot">
      <div>
        <b>大连逗游旅行网</b>
        <p>{addr}<br>营业时间 09:00—21:00</p>
      </div>
      <div>
        <b>联系电话</b>
        <p><a href="tel:{tel1}">{tel1}</a><br><a href="tel:{tel2}">{tel2}</a>（微信同号）</p>
      </div>
      <div>
        <b>栏目导航</b>
        <p>{catlinks}</p>
      </div>
    </div>
    <div class="copy">
      <span>© 2026 {site}</span>
      <span>大连本地出行 · 内容持续更新</span>
    </div>
  </div>
</footer>
<script>
document.addEventListener("click",function(e){{
  var b=e.target.closest("[data-copy]"); if(!b) return;
  var t=b.getAttribute("data-copy"), o=b.textContent;
  function done(){{b.textContent="已复制"; setTimeout(function(){{b.textContent=o;}},1600);}}
  function fb(){{var a=document.createElement("textarea");a.value=t;a.style.position="fixed";a.style.opacity="0";
    document.body.appendChild(a);a.select();try{{document.execCommand("copy");done();}}catch(x){{b.textContent="请手动复制";}}
    document.body.removeChild(a);}}
  if(navigator.clipboard&&window.isSecureContext){{navigator.clipboard.writeText(t).then(done,fb);}}else{{fb();}}
}});
</script>
</body>
</html>
"""


def catlinks_html(lang="zh"):
    if lang == "en":
        parts = ['<a href="/en/inbound.html">China Tours</a>',
                 '<a href="/custom.html">Tailor-Made</a>',
                 '<a href="/visa.html">Visa</a>',
                 '<a href="/guides.html">Guides</a>']
    else:
        parts = ['<a href="%s">%s</a>' % (p, n) for _, n, p, _ in CATS]
        parts += ['<a href="/inbound.html">入境游</a>',
                  '<a href="/custom.html">定制旅行</a>',
                  '<a href="/visa.html">签证服务</a>',
                  '<a href="/guides.html">旅游攻略</a>']
    return " · ".join(parts)



def min_depart_price(slug):
    """线路最低团期价（整数），用于立减到手价示例。"""
    dd = DEPART.get(slug)
    vals = []
    for r in (dd or {}).get("rows", []):
        try:
            vals.append(int(str(r[1]).replace(",", "")))
        except Exception:
            pass
    return min(vals) if vals else None


def depart_html(slug):
    dd = DEPART.get(slug)
    if not dd:
        return ""
    rows_all = dd["rows"]
    # 送签截止全部缺失时不占一列，改在表下统一说明，表格更清爽
    has_visa = any((r[3] or "").strip() not in ("", "以出团通知为准") for r in rows_all)
    if has_visa:
        head = "".join("<th>%s</th>" % h for h in ("出发日期", "参考价 / 人", "余位", "送签截止", "航班 / 出发地"))
        rows = "".join(
            '<tr><td class="n">%s</td><td>¥%s 起</td><td>%s</td><td>%s</td><td>%s</td></tr>'
            % (esc(a), esc(b), esc(c), esc(d), esc(e)) for a, b, c, d, e in rows_all)
    else:
        head = "".join("<th>%s</th>" % h for h in ("出发日期", "参考价 / 人", "余位", "航班 / 出发地"))
        rows = "".join(
            '<tr><td class="n">%s</td><td>¥%s 起</td><td>%s</td><td>%s</td></tr>'
            % (esc(a), esc(b), esc(c), esc(e)) for a, b, c, d, e in rows_all)
    note = dd.get("note", "")
    visa_note = "" if has_visa else "送签截止日以出团通知为准，报名后我们按团期倒排材料清单。"
    return ('<h2>可报团期</h2>\n      <div class="table-wrap"><table class="ptable"><thead><tr>%s</tr></thead>'
            '<tbody>%s</tbody></table></div>\n      <p class="ask-ps">%s 团期与价格随航司与舱位浮动，'
            '最终以出团通知与合同为准；%s</p>' % (head, rows, esc(note), visa_note))


def nl2spans(txt):
    """逐行渲染为块级小段，避免长行程挤成一坨。"""
    parts = [x.strip() for x in txt.split("\n")]
    parts = [x for x in parts if x]
    return "".join('<span class="pl">%s</span>' % esc(x) for x in parts)


def itin_detail(d):
    """逐日详细行程：每天分上午/下午/晚上，附车程、用餐、住宿。"""
    cards = []
    for row in d["days"]:
        no, city, am, pm, ev, drive, meals, hotel = (list(row) + [""] * 8)[:8]
        body = []
        for lab, txt in (("上午", am), ("下午", pm), ("晚上", ev)):
            if txt:
                for w in (lab, "傍晚", "次日"):
                    if txt.startswith(w):
                        txt = txt[len(w):].lstrip("，, 、")
                        break
                if lab == "下午":
                    txt = txt.replace("。下午", "。").replace("，下午", "，")
                if lab == "晚上":
                    txt = txt.replace("。晚上", "。")
                body.append('<dt>%s</dt><dd>%s</dd>' % (lab, nl2spans(txt)))
        meta = []
        if drive:
            meta.append('<span><b>车程</b>%s</span>' % esc(drive))
        if meals:
            meta.append('<span><b>用餐</b>%s</span>' % esc(meals))
        if hotel:
            meta.append('<span><b>住宿</b>%s</span>' % esc(hotel))
        cards.append("""  <article class="iday">
    <div class="iday-h"><span class="ino">%s</span><b>%s</b></div>
    <dl>%s</dl>
    %s
  </article>""" % (esc(no), esc(city), "".join(body),
                   ('<p class="iday-m">%s</p>' % "".join(meta)) if meta else ""))
    note = d.get("note")
    tail = '<p class="note-sm">%s</p>' % esc(note) if note else ""
    return '<div class="itin-days">\n%s\n</div>\n      %s\n      <p class="note-sm">逐日安排为参考版本，航班时刻、酒店与景点顺序以出团通知单和当期行程单为准。</p>' % ("\n".join(cards), tail)


def esc(s):
    return html.escape(s, quote=True)


def itin_html(days):
    rows = []
    for d in days:
        if isinstance(d, dict):
            no, city, txt = d.get("d", ""), d.get("city", ""), d.get("txt", "")
            meals, hotel = d.get("meals", ""), d.get("hotel", "")
        else:
            no, city, txt, meals, hotel = (list(d) + ["", ""])[:5]
        rows.append("""        <tr>
          <td class="d">%s</td>
          <td class="c">%s</td>
          <td class="t">%s</td>
          <td class="m">%s</td>
          <td class="h">%s</td>
        </tr>""" % (esc(no), esc(city), esc(txt), esc(meals), esc(hotel)))
    return """<div class="itin-wrap"><table class="itin">
        <thead><tr><th>天</th><th>城市 / 地区</th><th>行程安排</th><th>用餐</th><th>住宿</th></tr></thead>
        <tbody>
%s
        </tbody></table></div>
      <p class="note-sm">逐日行程为参考版本，航班时刻、酒店与景点顺序以出团通知单和当期行程单为准。</p>""" % "\n".join(rows)



def build_line(d):
    path = "/lines/%s.html" % d["slug"]
    if d["slug"] in ("visa", "custom"):
        tgt = "/visa.html" if d["slug"] == "visa" else "/custom.html"
        open(os.path.join(ROOT, "lines", d["slug"] + ".html"), "w", encoding="utf-8").write(
            redirect_page(tgt, "签证服务" if d["slug"] == "visa" else "定制旅行"))
        return
    ld = [{
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "首页", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": d["group"], "item": BASE + "/"},
            {"@type": "ListItem", "position": 3, "name": d["h1"], "item": BASE + path},
        ]},
        {"@context": "https://schema.org", "@type": "TravelAgency",
         "name": SITE_NAME, "url": BASE + "/", "telephone": ["+86-" + TEL1, "+86-" + TEL2],
         "address": {"@type": "PostalAddress", "addressCountry": "CN", "addressRegion": "辽宁省",
                     "addressLocality": "大连市", "streetAddress": "中山区远大大厦B座2302"}},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}}
                        for q, a in (list(d["faqs"]) + list(XTRA.get(d["slug"], {}).get("faq", [])))]}]

    chips = "".join('<span class="chip">%s</span>' % esc(c) for c in d["chips"])
    rhythm = ""
    is_visa = d.get("group") == "签证服务"
    dep = "" if is_visa else depart_html(d["slug"])
    if not dep and not is_visa and d["slug"] not in ("visa", "custom"):
        dep = depart_fallback(d)
    if d["slug"] in ITIN:
        itin = itin_detail(ITIN[d["slug"]])
    elif d.get("days"):
        itin = itin_html(d["days"])
    else:
        rhythm = "".join('<li><b>%s</b><p>%s</p></li>' % (esc(b), esc(p)) for b, p in d["rhythm"])
        itin = '<ol class="rhythm">%s</ol>' % rhythm
    notes = "".join("<li>%s</li>" % esc(n) for n in d["notes"])
    _faq_all = list(d["faqs"]) + list(XTRA.get(d["slug"], {}).get("faq", []))
    faqs = "".join(
        '<details class="qa"%s><summary>%s</summary><p>%s</p></details>'
        % (" open" if i == 0 else "", esc(q), esc(a)) for i, (q, a) in enumerate(_faq_all))

    ck = cat_of(d)
    crumb = ('<a href="/">首页</a><span>/</span><a href="%s">%s</a><span>/</span>'
             '<span class="crumb-cur">%s</span>') % (CAT_PATH.get(ck, "/"), CAT_NAME.get(ck, d["group"]), esc(d["h1"]))

    x = XTRA.get(d["slug"], {})
    extra_secs = []
    if d["slug"] not in ("visa", "custom"):
        extra_secs.append(promo_html(min_depart_price(d["slug"])))
    if x.get("who"):
        extra_secs.append('<h2>这条线适合谁</h2>\n      <ul class="note-list">%s</ul>'
                          % "".join("<li>%s</li>" % esc(t) for t in x["who"]))
    if x.get("why"):
        extra_secs.append('<h2>为什么这样安排</h2>\n      ' +
                          "\n      ".join("<p>%s</p>" % esc(t) for t in x["why"]))
    if x.get("travel"):
        extra_secs.append('<h2>怎么去、在哪集合</h2>\n      <p>%s</p>' % esc(x["travel"]))
    REGION_FIG = {"国内长线": "images/west.jpg", "大连周边": "images/island.jpg",
                  "辽东山水": "images/mountain.jpg", "海岛": "images/island.jpg",
                  "亚洲近程": "images/asia.jpg", "欧美远途": "images/europe.jpg"}
    SLUG_FIG = {"usa-west-11": "images/usa-parks.jpg", "uk-study-13": "images/uk-ireland.jpg",
                "nordic-16": "images/nordic.jpg",
                "iceland": "images/iceland-lagoon.jpg",
                "nordic-iceland-14": "images/iceland-lagoon.jpg"}
    # 非欧洲线路不能套 europe.jpg：按标题关键词 → 再按签证类型 → 最后才用分组兜底
    FIG_HINT = [("夏威夷", "images/hawaii.jpg"), ("阿拉斯加", "images/alaska.jpg"),
                ("加勒比", "images/caribbean.jpg"),
                ("加拿大", "images/canada-rockies.jpg"), ("洛矶", "images/canada-rockies.jpg"),
                ("黄石", "images/usa-parks.jpg"),
                ("拱门", "images/usa-parks.jpg"), ("大峡谷", "images/usa-parks.jpg"),
                ("美东", "images/usa-east.jpg"), ("纽约", "images/usa-east.jpg"),
                ("尼亚加拉", "images/usa-east.jpg"),
                ("极光", "images/canada-rockies.jpg"),
                ("英国", "images/uk-ireland.jpg"), ("爱尔兰", "images/uk-ireland.jpg"),
                ("俄罗斯", "images/russia.jpg"), ("莫斯科", "images/russia.jpg"),
                ("高加索", "images/alps-europe.jpg"),
                ("美国", "images/usa-west.jpg"), ("墨西哥", "images/usa-west.jpg")]
    FIG_KIND = {"canada": "images/canada-rockies.jpg", "uk": "images/uk-ireland.jpg",
                "russia": "images/russia.jpg", "caucasus": "images/alps-europe.jpg",
                "turkey": "images/turkey-pamukkale.jpg"}
    _h1 = d.get("h1", "")
    fig2 = SLUG_FIG.get(d["slug"])
    if not fig2:
        for _kw, _fg in FIG_HINT:
            if _kw in _h1:
                fig2 = _fg
                break
    if not fig2:
        fig2 = FIG_KIND.get(kind_of(d)) or REGION_FIG.get(d.get("group"))
    if fig2 and fig2 != d.get("img"):
        extra_secs.append('<figure class="mid-fig">\n        <img src="/%s" alt="%s沿线风景" '
                          'width="1200" height="800" loading="lazy">\n        <figcaption>%s</figcaption>\n      </figure>'
                          % (fig2, esc(d["h1"].split("：")[0]), esc(d["h1"].split("：")[0])))
    for _src in (BOOST_A, BOOST_B, BOOST_C, BOOST_D, BOOST_E, BOOST_F):
        _b = _src.get(d["slug"])
        if _b:
            extra_secs.append(_b)
    _sp = ITIN.get(d["slug"], {}).get("selfpay")
    if _sp:
        extra_secs.append(selfpay_html(_sp))
    if d.get("group") != "签证服务":
        extra_secs.append(fee_html(d))
        extra_secs.append(visa_html(d))
        extra_secs.append(notice_html(d))
    if x.get("best"):
        extra_secs.append('<h2>什么时候去最好</h2>\n      <p>%s</p>' % esc(x["best"]))
    extra_secs = "\n\n      ".join(extra_secs)

    _short = d["h1"].split("：")[0]
    asktxt = ("你好，我在 new.91ly.cn 看到「%s」，想咨询：人数__人，计划__月出发，预算__元/人，"
              "方便给份行程和分项报价吗？" % _short).replace('"', '&#34;')
    _rel = [x for x in L if x.get("group") == d.get("group") and x["slug"] != d["slug"]
            and x["slug"] not in ("visa", "custom")][:3]
    if len(_rel) < 3:
        _rel += [x for x in L if x["slug"] != d["slug"] and x not in _rel
                 and x["slug"] not in ("visa", "custom")][:3 - len(_rel)]
    rel = "".join('<a href="/lines/%s.html"><img src="/%s" alt="%s" width="600" height="400" loading="lazy">'
                  '<b>%s</b></a>' % (x["slug"], x["img"], esc(x["alt"]), esc(x["h1"].split("：")[0]))
                  for x in _rel)

    itin_title = "签证信息与材料" if is_visa else "每日行程"
    kicker_tail = "全国受理" if is_visa else "大连出发"
    body = """<main class="prose-page">
  <div class="wrap">
    <nav class="crumb" aria-label="面包屑">
      {crumb}
    </nav>

    <article class="prose">
      <span class="kicker">{group} · {kicker_tail}</span>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
      <div class="chips">{chips}</div>

      <figure class="hero-fig">
        <img src="/{img}" alt="{alt}" width="1200" height="800" loading="eager">
      </figure>

      <h2>{itin_title}</h2>
      {itin}

      {dep}

      {extra_secs}

      <h2>行前须知</h2>
      <ul class="note-list">{notes}</ul>

      <h2>常被问到</h2>
      <div class="faq">{faqs}</div>

      <div class="ask" id="ask">
        <b>想走这条线？三步就定下来</b>
        <ol class="ask-steps">
          <li><span>1</span>复制问价话术</li>
          <li><span>2</span>发微信或打电话</li>
          <li><span>3</span>当天回方案和分项报价</li>
        </ol>
        <div class="ask-actions">
          <button class="btn" type="button" data-copy="{asktxt}">复制问价话术</button>
          <a class="btn ghost" href="tel:{tel1}">打电话 {tel1}</a>
          <button class="btn ghost" type="button" data-copy="cyts07">复制微信号 cyts07</button>
        </div>
        <p class="ask-ps">话术里留着空格，填上人数、月份、预算发出去就行；不想打字就打电话。</p>
      </div>

      <div class="rel">
        <b>同方向还可以看</b>
        <div class="rel-grid">{rel}</div>
      </div>
    </article>
  </div>
</main>""".format(crumb=crumb, group=esc(region_name(d) if d["slug"] in REGION_OF else d["group"]),
                    itin_title=itin_title, kicker_tail=kicker_tail,
                    h1=esc(d["h1"]), lead=esc(d["lead"]), itin=itin,
                    chips=chips, img=d["img"], alt=esc(d["alt"]), rhythm=rhythm, notes=notes,
                    dep=dep, extra_secs=extra_secs, faqs=faqs, tel1=TEL1, asktxt=asktxt, rel=rel,
                    catpath=CAT_PATH.get(ck, "/"), catname=CAT_NAME.get(ck, "其他"))

    page = (HEAD.format(title=esc(d["seo_title"]), desc=esc(d["desc"]), kw=esc(d["kw"]), site=SITE_NAME,
                        base=BASE, path=path, imgname=os.path.basename(d["img"]),
                        ld=json.dumps(ld, ensure_ascii=False, indent=1))
            + nav_html(ck) + body + FOOT.format(addr=ADDR, tel1=TEL1, tel2=TEL2, site=SITE_NAME,
                                                catlinks=catlinks_html()))
    open(os.path.join(ROOT, "lines", d["slug"] + ".html"), "w", encoding="utf-8").write(page)


def _clip(t, n=54):
    if len(t) <= n:
        return t
    head = t[:n]
    for sep in ("，", "。", "、", "；", "！", " "):
        k = head.rfind(sep)
        if k >= n - 16:
            return head[:k] + "…"
    return head.rstrip("，。、；") + "…"


def card_html(d):
    return """        <article class="card">
          <a class="card-img" href="/lines/{slug}.html"><img src="/{img}" alt="{alt}" width="1200" height="800" loading="lazy"></a>
          <span class="tag">{group} · 大连出发</span>
          <h3><a href="/lines/{slug}.html">{card_title}</a></h3>
          <div class="meta">{chips}</div>
          <ul>{points}</ul>
          <a class="go" href="/lines/{slug}.html">查看线路详情</a>
        </article>""".format(
        slug=d["slug"], img=d["img"], alt=esc(d["alt"]),
        group=esc((region_name(d) if d["slug"] in REGION_OF else d["group"])),
        card_title=esc(d["h1"].split("：")[0]),
        chips="".join("<span>%s</span>" % esc(c) for c in d["chips"][:2]),
        points="".join("<li>%s</li>" % esc(_clip(p)) for _, p in (d.get("rhythm") or [(x[0], x[2]) for x in d["days"][:3]])[:3]))


GUIDES = [
    dict(slug="dalian-weekend", title="大连周末去哪儿：五个两小时内能到的方向",
         seo_title="大连周末去哪儿｜周边两天一夜线路推荐-大连逗游旅行网",
         desc="大连周末两天一夜去哪：旅顺口、长海县海岛、丹东边境、盘锦红海滩、鞍山千山本溪水洞，附车程与适合人群。",
         kw="大连周末去哪,大连周边两天一夜,大连亲子周末,旅顺口,长海县,丹东,盘锦红海滩",
         blocks=[
             ("p", "周末只有两天，最怕把时间花在路上。大连的地理位置其实很好：往南是旅顺口，往东是丹东，往北是鞍山本溪，往西是盘锦，海上还有长海县一串岛。下面五个方向，单程都在四小时以内，两天一夜够用。"),
             ("h2", "一、旅顺口：一小时车程的半部近代史"),
             ("p", "市区出发走旅顺南路，五十分钟到。白玉山看军港全貌，东鸡冠山北堡垒看要塞遗址，旅顺博物馆看馆藏，太阳沟看老建筑和梧桐。一天能走完，两天可以加老铁山灯塔和黄渤海分界线，住一晚海边的民宿。带孩子最合适——路程短，景点密，走不动随时能撤。"),
             ("h2", "二、长海县海岛：坐一段船，换一种节奏"),
             ("p", "皮口或杏树屯港上船，一小时上下进岛。哈仙岛、广鹿岛船程短、配套成熟，适合第一次带娃上岛；想清静可以选更远的岛，但船班少、补给弱，要留弹性。上岛前一定看船务公告和潮汐表，赶海安排在退潮前后两小时。"),
             ("p", "海岛线最怕风浪停航。我们的做法是出发前一天盯天气预报，确定停航就改期或退未产生的费用，不让客人自己扛。"),
             ("h2", "三、丹东：辽宁最美的一段边境线"),
             ("p", "高铁四小时，比开车省心。鸭绿江断桥、虎山长城、宽甸绿江村，秋天银杏和江湾最好看。三天更从容，两天只能取断桥加长城。拍照避开哨所、岗楼等军事设施，这是基本规矩。"),
             ("h2", "四、盘锦红海滩：只在秋天红的景观"),
             ("p", "碱蓬草从绿转红就三四周，九月中到十月中是窗口。红海滩廊道面积大，景区电瓶车单独收费，步行会走很久。回程可以顺路到营口鲅鱼圈吃一顿海鲜再回大连。"),
             ("h2", "五、鞍山千山与本溪水洞：一高一低，老人孩子都能跟"),
             ("p", "第一天爬山，第二天钻洞，强度一高一低。千山台阶多，走不动可以用缆车加电瓶车解决大部分爬升；水洞常年恒温，夏天凉、冬天暖，全程有讲解。两天往返不赶路，适合带父母。"),
             ("h2", "怎么选"),
             ("ul", ["带三岁以下的孩子：旅顺口，车程最短，随时能回。",
                     "想玩水、愿意坐船：长海县，但避开台风季。",
                     "想看不一样的风景：丹东，边境线的观感和省内其他地方完全不同。",
                     "只有一天假：旅顺口或千山单点，别硬塞两个方向。",
                     "拍照片：十月去盘锦，其余月份去丹东绿江村。"]),
         ]),
    dict(slug="first-passport-visa", title="第一次出境：护照、签证、机票的先后顺序",
         seo_title="第一次出境攻略｜护照签证机票办理顺序-大连逗游旅行网",
         desc="第一次出国先办什么：护照有效期要求、签证与机票的先后、白本护照怎么积累记录、免签国家有哪些，一次说清。",
         kw="第一次出境,护照办理,签证办理顺序,白本护照,免签国家,大连出境游",
         blocks=[
             ("p", "第一次出境最常见的错误是先买机票再办签证。顺序应该是：先确认护照有效期，再定目的地和签证类型，签证有把握了再出票。机票便宜两百块，签证被拒退票亏两千，这笔账不难算。"),
             ("h2", "第一步：护照"),
             ("p", "护照在户籍地或居住地的出入境管理部门办，一般七个工作日左右出证。关键是有效期——多数国家要求入境时护照剩余有效期不少于六个月，申根、美国都是这样。护照只剩半年，先去换新证，别指望边检放行。"),
             ("h2", "第二步：定目的地，看签证门槛"),
             ("p", "按门槛从低到高排：免签（泰国、新加坡、马来西亚、塞尔维亚等）、落地签或电子签（越南电子签约三到五个工作日）、需要送签的常规签证（日本、韩国）、需要面签的（美国）。第一次出境建议从免签或电子签国家起步。"),
             ("h2", "第三步：签证与机票的顺序"),
             ("p", "签证材料里通常要机票预订单和酒店订单，所以机票不能真出，可以先做预订单或选可退票的舱位。签证下来再出正式票。日本、韩国、申根都是这个逻辑；美国面签时更看重行程合理性，订单要和你说的一致。"),
             ("h2", "白本护照怎么办"),
             ("p", "白本不是拒签理由，但约束力证明要更足：稳定的在职记录、连续的银行流水、明确的行程。实操上更稳的路径是先走一两个免签或电子签国家，护照上有了出入境记录，再申日本、韩国，最后申根或美国。"),
             ("h2", "容易踩的三个坑"),
             ("ul", ["护照有效期不足六个月就订票，出发前才发现要换证。",
                     "签证材料里的行程和实际订的酒店对不上，面签时答不出来。",
                     "把签证费当成可退的——拒签不退签证费，报价前要问清。"]),
             ("p", "签证这件事我们做的是材料预审：按你的户籍领区列清单，逐项标注难点，逻辑冲突和时间断层提前改。美国签证必须本人面签，我们只做材料和问答准备。"),
         ]),
    dict(slug="dalian-islands", title="大连海岛怎么选：长海县几个岛的差别",
         seo_title="大连海岛怎么选｜长海县哈仙岛广鹿岛对比-大连逗游旅行网",
         desc="大连海岛游怎么选岛：哈仙岛、广鹿岛、大小长山岛的船程、配套、适合人群对比，含船票与住宿注意事项。，附船班与住宿怎么挑",
         kw="大连海岛游,长海县哪个岛好,哈仙岛,广鹿岛,大长山岛,皮口港船票",
         blocks=[
             ("p", "大连的海岛集中在长海县，从皮口或杏树屯港上船。岛不少，但真正适合旅游的就那几个，差别主要在船程、配套和人多不多。"),
             ("h2", "哈仙岛：第一次上岛的首选"),
             ("p", "船程一小时内，岛不大，环岛一圈半天够。渔家乐密度高，吃饭住宿都好安排，沙滩和礁石都有，带孩子赶海方便。缺点是七八月人多，房源紧。"),
             ("h2", "广鹿岛：配套最成熟"),
             ("p", "岛上有镇，超市、饭店、药店都有，住宿从渔家到酒店都有选择。适合带老人——万一身体不舒服，岛上能解决基本问题。海蚀地貌和铁山景区值得走一趟。"),
             ("h2", "大小长山岛：离大陆最近"),
             ("p", "船程最短，适合一日往返或临时起意。景观不如外岛野，但胜在方便，风浪影响也小一些。"),
             ("h2", "更远的岛：清静，但要能接受不确定"),
             ("p", "海洋岛、獐子岛这类，水更清、人更少，船班少、补给弱，遇上停航可能多住一晚。适合不赶时间、能接受变化的人。"),
             ("h2", "订岛之前先确认这四件事"),
             ("ul", ["船票是不是含在报价里，儿童票怎么算。",
                     "渔家有没有独立卫浴，能不能洗澡热水。",
                     "退潮时间，赶海要按潮汐表安排。",
                     "停航怎么处理：改期还是退未产生的费用。"]),
             ("p", "海岛线我们只做一件事：出发前一天盯船务公告和天气，把不确定性提前告诉客人，而不是等到了码头再说。"),
         ]),
    dict(slug="season-calendar", title="大连出发的四季日历：每个月适合去哪",
         seo_title="大连出发旅游季节表｜几月去哪最合适-大连逗游旅行网",
         desc="大连出发的四季出行日历：一月到十二月分别适合去哪，海岛、草原、红海滩、雪山、花田的最佳时间窗口。，附各月天气与要避开的时间",
         kw="大连出发几月去哪,旅游季节表,红海滩最佳时间,草原最佳季节,北海道季节",
         blocks=[
             ("p", "很多线路的差别不在行程，在时间。同一条草原线，七月是绿的，十月是黄的；红海滩只有三四周是红的。下面按月份说清楚窗口在哪。"),
             ("h2", "一月到三月：往南走，或者去看雪"),
             ("p", "三亚、东南亚是避寒首选，春节前后房价翻倍，越早订越省。想看清凉一点的东西，北海道雪季、阿拉斯加极光季都在这个区间。极光要连住三晚才有把握，单晚靠运气。"),
             ("h2", "四月到六月：错峰最好的窗口"),
             ("p", "云南、桂林、张家界、青甘环线在这段时间人少价低。青海湖的油菜花七月中才开，但六月的环线已经能走，人少一半。日本樱花在三月下旬到四月初，房价涨幅大，要提前定。"),
             ("h2", "七月到八月：草原、海岛、花田"),
             ("p", "呼伦贝尔、新疆伊犁、北海道富良野都在这个窗口。长海县海岛也是这时候最好，但台风和旺季房价是两个变量。西北和草原昼夜温差大，八月晚上也要外套。"),
             ("h2", "九月到十月：全年最值得出门的两个月"),
             ("p", "盘锦红海滩九月中到十月中，丹东绿江村银杏十月下旬，北疆秋色九月中到十月初，东欧和北欧的秋天也在这一段。这段时间资源紧张，线路要早锁。"),
             ("h2", "十一月到十二月：出境性价比回升"),
             ("p", "东南亚进入干季，越南二月到八月最干爽，泰国十一月到次年二月最舒服。欧洲进入淡季，价格下来但白天短，行程要排室内。三亚从十二月开始进入旺季。"),
             ("p", "具体到某一天能不能走，还要看当年的气温和船班。你给日期，我们按当期的实际情况判断值不值得跑，而不是照着日历硬推。"),
         ]),
    dict(slug="group-vs-diy", title="跟团、半自助、自由行、定制，差在哪",
         seo_title="跟团还是自由行｜半自助与定制旅行区别-大连逗游旅行网",
         desc="跟团游、半自助、自由行与定制旅行的区别：谁带你、钱花在哪、适合什么人，以及怎么判断一条线路值不值。，附花费结构与适合人群",
         kw="跟团还是自由行,半自助游,定制旅行区别,纯玩团,旅游报价分项",
         blocks=[
             ("p", "这四种方式的差别，本质是「谁替你解决麻烦」和「你为此付多少钱」。搞清这一点，就不会被「纯玩」「小团」「私家团」这些词绕晕。"),
             ("h2", "跟团：便宜来自批量，代价是统一节奏"),
             ("p", "机票切位、批量房、包车分摊，人越多单价越低。代价是所有人同一个节奏：有人想多待半小时，车就得等；有人走得快，就得在原地站着。适合不想操心、能接受统一安排的人。"),
             ("p", "判断一个团值不值，看三件事：行程单上每天车程多长、购物点写没写、自费项目列没列。写清楚的才有得比。"),
             ("h2", "半自助：前段有人带，后段自己走"),
             ("p", "常见做法是接送机加两三天带玩，其余时间自由。适合第一次去某个国家、语言不通、又不想全程被安排的人。日本的半自助最典型：前几天有人带着认路，后面自己逛。"),
             ("h2", "自由行：所有决定自己做，所有风险自己扛"),
             ("p", "适合有出行经验、愿意做功课的人。省钱是真的，但要自己处理航班延误、酒店超售、临时改行程。第一次出境不建议从完全自由行开始。"),
             ("h2", "定制：按约束条件排，不是换个名字的跟团"),
             ("p", "定制的第一步是问约束：几个人、几天、预算上限、谁走不动路、孩子多大。约束清楚了，路线自然就出来了。真正的定制会给两版方案对比，报价按机票、酒店、用车、门票、导游分项列，哪项贵一眼能看到。"),
             ("h2", "四个判断标准"),
             ("ul", ["行程单上有没有写每天车程时长。",
                     "购物点、自费项目是否逐条列出。",
                     "报价是不是分项的，还是只有一个总价。",
                     "出问题时谁接电话，签约主体和经营许可证是否一致。"]),
             ("p", "我们主推纯玩线，不含购物点；定制方案和报价不收费，确认成行后才签合同付定金。"),
         ]),
]
try:
    from guides_extra import EXTRA_GUIDES
    GUIDES.extend(EXTRA_GUIDES)
except Exception as _e:
    print("guides_extra 载入失败:", _e)

# 老攻略补相关线路映射
for _g in GUIDES:
    _g.setdefault("lines", {
        "dalian-weekend": ["lvshunkou", "changhai", "dandong", "panjin", "anshan-benzhi"],
        "first-passport-visa": ["japan-kansai", "thailand", "korea", "singapore"],
        "dalian-islands": ["changhai", "lvshunkou", "hainan"],
        "season-calendar": ["hainan", "yunnan", "hokkaido", "thailand"],
        "group-vs-diy": ["europe", "usa-west", "yunnan"],
    }.get(_g["slug"], []))

try:
    from guides_extra import THIN_BOOST
    for _g in GUIDES:
        if _g["slug"] in THIN_BOOST:
            _g["blocks"].extend(THIN_BOOST[_g["slug"]])
except Exception as _e:
    print("THIN_BOOST 载入失败:", _e)



def guide_body(g):
    out = []
    for kind, payload in g["blocks"]:
        if kind == "h2":
            out.append("<h2>%s</h2>" % esc(payload))
        elif kind == "ul":
            out.append("<ul class=\"note-list\">%s</ul>" % "".join("<li>%s</li>" % esc(x) for x in payload))
        elif kind == "table":
            head, rows = payload
            th = "".join("<th>%s</th>" % esc(h) for h in head)
            trs = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % esc(c) for c in r) for r in rows)
            out.append('<div class="table-wrap"><table class="ptable"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
                       % (th, trs))
        elif kind == "faq":
            items = "".join('<div class="faq-item"><h3>%s</h3><p>%s</p></div>' % (esc(q), esc(a)) for q, a in payload)
            out.append('<div class="faq-box"><h2>常见问题</h2>%s</div>' % items)
        elif kind == "raw":
            out.append(payload)
        else:
            out.append("<p>%s</p>" % esc(payload))
    if g.get("faq"):
        items = "".join('<div class="faq-item"><h3>%s</h3><p>%s</p></div>' % (esc(q), esc(a)) for q, a in g["faq"])
        out.append('<div class="faq-box"><h2>常见问题</h2>%s</div>' % items)
    return "\n      ".join(out)


def build_index():
    _dep = os.path.join(ROOT, "..", "site-deploy", "index.html")
    _loc = os.path.join(ROOT, "index.html")
    src = open(_dep if os.path.exists(_dep) else _loc, encoding="utf-8").read()
    # 复用原首页中除 <style> 外的结构，整体重写 head/body 关键部分
    ld = [{
        "@context": "https://schema.org", "@type": "TravelAgency",
        "name": SITE_NAME, "alternateName": "大连逗游", "url": BASE + "/",
        "logo": BASE + "/apple-touch-icon.png", "image": BASE + "/images/hero-dalian.jpg",
        "description": "大连本地旅行社，专注大连出发的周边短途、国内长线与出境游，提供签证代办与定制旅行服务。",
        "telephone": ["+86-" + TEL1, "+86-" + TEL2], "priceRange": "¥¥",
        "address": {"@type": "PostalAddress", "addressCountry": "CN", "addressRegion": "辽宁省",
                    "addressLocality": "大连市", "streetAddress": "中山区远大大厦B座2302", "postalCode": "116001"},
        "areaServed": ["大连", "辽宁", "全国"], "knowsLanguage": ["zh-CN"],
        "openingHoursSpecification": {"@type": "OpeningHoursSpecification",
                                      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                                      "opens": "09:00", "closes": "21:00"}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": "大连周边适合带孩子玩两三天的线路有哪些？",
             "acceptedAnswer": {"@type": "Answer", "text": "旅顺口人文一日或两日、鞍山千山与本溪水洞两日、长海县海岛两日都比较适合亲子，行程节奏可放慢，按孩子年龄调整步行与坐船时间。"}},
            {"@type": "Question", "name": "签证可以代办吗，需要准备什么材料？",
             "acceptedAnswer": {"@type": "Answer", "text": "可以。美国、日本、韩国等签证均可代办，基础材料为护照、照片、身份证与在职或在读证明，不同签证另需财力或在职材料，具体清单以出行目的与领区要求为准。"}},
            {"@type": "Question", "name": "定制行程如何报价？",
             "acceptedAnswer": {"@type": "Answer", "text": "先确认出行人数、日期、目的地与预算区间，再按机票、酒店、用车、门票、导游分项核算，报价逐项列明，不含隐形消费。"}},
            {"@type": "Question", "name": "线路是否纯玩无购物？",
             "acceptedAnswer": {"@type": "Answer", "text": "主推线路均按纯玩无购物安排，行程单中会明确标注自费项目与购物点，签约前可逐条核对。"}}]},
        {"@context": "https://schema.org", "@type": "ItemList", "name": "大连出发精选线路",
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": d["h1"].split("：")[0],
                              "url": BASE + "/lines/" + d["slug"] + ".html"} for i, d in enumerate([x for x in L if x["slug"] not in ("visa", "custom")])]}]

    tiles = []
    for key, name, path, intro in CATS:
        n = len([d for d in L if cat_of(d) == key])
        tiles.append('<a class="tile" href="%s"><b>%s</b><span>%s</span><em>%d 条线路 →</em></a>'
                     % (path, esc(name), esc(intro), n))
    tiles.append('<a class="tile" href="/inbound.html"><b>入境游</b>'
                 '<span>接待外宾来华：长线、私家小团与本地短行程，英文导游、全程专车、可定制。</span><em>看接待方向 →</em></a>')
    tiles.append('<a class="tile svc" href="/custom.html"><b>定制旅行</b>'
                 '<span>一对一排行程：先说人数、日期、预算与体力，再出两版方案。</span><em>看定制流程 →</em></a>')
    tiles.append('<a class="tile svc" href="/visa.html"><b>签证服务</b>'
                 '<span>美签、日签、韩签、申根：材料预审、预约送签、面签辅导。</span><em>看签证说明 →</em></a>')
    tiles.append('<a class="tile svc" href="/guides.html"><b>旅游攻略</b>'
                 '<span>周末去哪、护照签证先后、海岛怎么选、几月走哪条线。</span><em>%d 篇攻略 →</em></a>'
                 % len(GUIDES))
    tiles = "\n".join(tiles)

    picks = "\n".join(card_html(d) for d in L
                      if d["slug"] in ("lvshunkou", "dandong", "yunnan", "qinghai", "japan-kansai", "europe"))
    _grp = [("大连周边", ["大连周边", "辽东山水", "海岛"]), ("国内长线", ["国内长线"]),
            ("亚洲近程", ["亚洲近程"]), ("欧美远途", ["欧美远途"]),
            ("澳新", ["澳新"]), ("非洲", ["非洲"]), ("中东非", ["中东非"])]
    try:
        _extra = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "extra_lines.json"), encoding="utf-8"))
    except Exception:
        _extra = []
    _THD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images", "th")

    def _short(_t):
        _t = re.split(r"｜|\|", _t)[0].strip()
        return _t if len(_t) <= 26 else _t[:25] + "…"

    def _all_li(_slug, _title):
        _title = _short(esc(_title))
        _img = ('<img src="/images/th/%s.jpg" alt="" width="62" height="42" loading="lazy" decoding="async">' % _slug) \
            if os.path.exists(os.path.join(_THD, _slug + ".jpg")) else ""
        return '<li><a href="/lines/%s.html">%s<span>%s</span></a></li>' % (_slug, _img, _title)

    _blocks = []
    _total = 0
    _CAP = {"大连周边": ("/dalian.html", 10), "国内长线": ("/domestic.html", 10),
            "亚洲近程": ("/outbound.html#out-asia", 10), "欧美远途": ("/outbound.html#out-europe", 10),
            "澳新": ("/outbound.html#out-oceania", 10), "非洲": ("/outbound.html#out-africa", 10),
            "中东非": ("/outbound.html#out-middleeast", 10)}
    for _title, _gs in _grp:
        _items = [d for d in L if d.get("group") in _gs and d["slug"] not in ("visa", "custom")]
        _links = [_all_li(d["slug"], esc(d["h1"].split("：")[0])) for d in _items]
        _n = len(_items)
        if _title == "中东非" and _extra:
            _links += [_all_li(re.findall(r"/lines/([^/.]+)", e["href"])[0], esc(e["title"])) for e in _extra]
            _n += len(_extra)
        if not _n:
            continue
        _total += _n
        if _title in _CAP and _n > _CAP[_title][1]:
            _href, _cap = _CAP[_title]
            _links = _links[:_cap] + ['<li class="all-more"><a href="%s">'
                                      '更多 %d 条 %s线路 →</a></li>' % (_href, _n - _cap, _title)]
        _blocks.append('<div class="all-col"><h3>%s<span>%d</span></h3><ul>%s</ul></div>'
                       % (_title, _n, "".join(_links)))
    alllinks = '<div class="all-grid">%s</div>' % "".join(_blocks)
    ALL_COUNT = _total
    groups = tiles

    guides = "".join(
        '<a class="g-card" href="/guides/%s.html"><b>%s</b><span>%s</span></a>'
        % (g["slug"], esc(g["title"]), esc(g["desc"])) for g in GUIDES[:6])

    page = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>大连旅行社｜大连逗游旅行网 · 大连出发国内国外旅游与签证代办</title>
<meta name="description" content="大连逗游旅行网是大连本地旅行社，做大连出发的国内游、出境游、签证代办与定制旅行。周边短途、国内长线、日韩东南亚、欧美拉美，电话13841124431。">
<meta name="keywords" content="大连旅行社,大连逗游旅行网,大连出发旅游,大连周边游,大连海岛,签证代办,定制旅行,大连旅顺">
<meta name="author" content="大连逗游旅行网">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://new.91ly.cn/">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.png" sizes="32x32" type="image/png">
<link rel="shortcut icon" href="/favicon.ico">
<link rel="apple-touch-icon" href="/apple-touch-icon.png" sizes="180x180">
<meta name="theme-color" content="#0F4C5C">
<meta property="og:type" content="website">
<meta property="og:site_name" content="大连逗游旅行网">
<meta property="og:title" content="大连旅行社｜大连逗游旅行网">
<meta property="og:description" content="大连出发的周边短途、国内长线、日韩东南亚、欧美拉美，签证代办与私人定制一站安排。">
<meta property="og:url" content="https://new.91ly.cn/">
<meta property="og:image" content="https://new.91ly.cn/images/lvshunkou.jpg">
<meta property="og:locale" content="zh_CN">
<link rel="stylesheet" href="/site.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>

{nav}

<main id="top">

  <section class="hero" style="padding-bottom:0">
    <div class="wrap hero-in">
      <div class="eyebrow">大连本地旅行社 · 一手资源 · 独立成团</div>
      <h1>大连旅行社 · 从大连出发<br>把假期交给<em>懂海的人</em></h1>
      <p>大连逗游旅行网只做一件事：把一条线路的每个环节都落到实处。周边短途、国内长线、日韩东南亚、澳新与欧美，加上签证代办与私人定制，一趟安排完。</p>
      <div class="hero-cta">
        <a class="btn light" href="#tours">查看精选线路</a>
        <a class="btn on-dark" href="#contact">微信咨询 · 13841124431</a>
      </div>
      <div class="facts">
        <div class="fact"><b>大连</b><span>本地旅行社</span></div>
        <div class="fact"><b>直采</b><span>机票与地接资源</span></div>
        <div class="fact"><b>定制</b><span>一对一行程设计</span></div>
        <div class="fact"><b>20+</b><span>目的地国家与地区</span></div>
      </div>
    </div>
    <svg class="waves" viewBox="0 0 1440 120" preserveAspectRatio="none" aria-hidden="true">
      <path d="M0,64 C180,104 360,24 540,56 C720,88 900,20 1080,52 C1260,84 1350,96 1440,72 L1440,120 L0,120 Z" fill="#F7F2E7"/>
    </svg>
  </section>

  <section id="columns">
    <div class="wrap">
      <div class="sec-head">
        <div>
          <span class="kicker">SIX COLUMNS</span>
          <h2>六个栏目，各看各的</h2>
        </div>
        <p>每个栏目是独立一页，线路、节奏、行前须知都写在自己页里，不用在首页一路翻到底。</p>
      </div>
      <div class="tile-grid">
{tiles}
      </div>
    </div>
  </section>

  <section id="tours">
    <div class="wrap">
      <div class="sec-head">
        <div>
          <span class="kicker">SELECTED JOURNEYS</span>
          <h2>这几天问得最多的几条</h2>
        </div>
        <p>首页只放代表作。全部线路在「大连旅游 / 国内 / 出境」三个栏目页里，按方向分开。</p>
      </div>
      <div class="grid">
{picks}
      </div>
    </div>
  </section>

  <section id="all-lines" class="all-lines">
    <div class="wrap">
      <h2>全部线路一览</h2>
      <p>按方向列出目前在售的 {count} 条线路，点名称进详情页看逐日行程、费用与签证说明。</p>
{alllinks}
    </div>
  </section>

  <section id="why" class="why">
    <div class="wrap">
      <div class="sec-head">
        <div>
          <span class="kicker">WHY US</span>
          <h2>为什么把行程交给我们</h2>
        </div>
        <p>旅行社的差别不在海报，而在出问题时谁接电话。</p>
      </div>
      <div class="why-grid">
        <div class="why-item">
          <span class="num">01</span>
          <b>资质可查</b>
          <p>签约主体与经营许可证一致，可对公付款、可开票；机票、地接资源直采，行中一个电话就能找到人。</p>
        </div>
        <div class="why-item">
          <span class="num">02</span>
          <b>行程写实</b>
          <p>每天几点起、车程多长、酒店什么档次，行程单上写清楚。纯玩线路标注自费项，购物点逐条列出。</p>
        </div>
        <div class="why-item">
          <span class="num">03</span>
          <b>报价分项</b>
          <p>机票、酒店、用车、门票、导游分开算，价差在哪一眼能看到，不做“打包价”糊弄人。</p>
        </div>
        <div class="why-item">
          <span class="num">04</span>
          <b>出行有对接</b>
          <p>出发前建群，落地有人接。航班延误、酒店超售、证件出问题，电话打得通、有人管。</p>
        </div>
      </div>
    </div>
  </section>

  <section id="flow">
    <div class="wrap">
      <div class="sec-head">
        <div>
          <span class="kicker">HOW IT WORKS</span>
          <h2>四步走完，不用来回跑</h2>
        </div>
        <p>先聊清楚要去哪、几个人、什么预算，剩下的我们出方案。</p>
      </div>
      <div class="steps">
        <div class="step"><b>说需求</b><p>目的地、日期、人数、预算区间，微信或电话十分钟能说清。</p></div>
        <div class="step"><b>拿方案</b><p>一到两个工作日出初版行程与分项报价，不合适就改。</p></div>
        <div class="step"><b>签合同</b><p>确认行程后签旅游合同、付定金，签证材料同步递交。</p></div>
        <div class="step"><b>出发</b><p>出行前三天发行前须知，落地对接人全天在线。</p></div>
      </div>
    </div>
  </section>

  <div class="strip">
    <div class="wrap strip-in">
      <span><i class="dot"></i>纯玩无购物</span>
      <span><i class="dot"></i>报价分项列明</span>
      <span><i class="dot"></i>签证材料预审</span>
      <span><i class="dot"></i>对公签约可开票</span>
      <span><i class="dot"></i>出行中有人对接</span>
    </div>
  </div>

  <section id="guides">
    <div class="wrap">
      <div class="sec-head">
        <div>
          <span class="kicker">TRAVEL GUIDES</span>
          <h2>旅游攻略 · 出发前先看这些</h2>
        </div>
        <p><a class="more-link" href="/guides.html">全部攻略 →</a></p>
      </div>
      <div class="guide-grid">
{guides}
      </div>
    </div>
  </section>

  <section id="faq">
    <div class="wrap">
      <div class="sec-head">
        <div>
          <span class="kicker">FAQ</span>
          <h2>常被问到的事</h2>
        </div>
      </div>
      <div class="faq">
        <details class="qa" open>
          <summary>大连周边适合带孩子玩两三天的线路有哪些？</summary>
          <p>旅顺口人文一日或两日、鞍山千山与本溪水洞两日、长海县海岛两日都比较适合亲子。孩子小就把步行和坐船时间压缩，把博物馆和老街的停留拉长，行程单可以按年龄重排。</p>
        </details>
        <details class="qa">
          <summary>签证可以代办吗，需要准备什么材料？</summary>
          <p>可以，美国、日本、韩国等签证都能代办。基础材料是护照、照片、身份证、在职或在读证明，不同签证另需财力或在职材料。我们会按你的出行目的和领区要求列一份清单，逐项核对后再递交。</p>
        </details>
        <details class="qa">
          <summary>定制行程怎么收费？</summary>
          <p>先确认人数、日期、目的地和预算区间，再按机票、酒店、用车、门票、导游分项核算。方案和报价都不收费，确认成行后签合同付定金。</p>
        </details>
        <details class="qa">
          <summary>线路是不是纯玩无购物？</summary>
          <p>主推线路都按纯玩无购物安排。行程单会明确标注自费项目和购物点，签约前可以逐条核对，不接受的项目直接去掉。</p>
        </details>
      </div>
    </div>
  </section>

  <section id="contact" class="contact">
    <div class="wrap">
      <div class="sec-head">
        <div>
          <span class="kicker">CONTACT</span>
          <h2>直接找人，比填表快</h2>
        </div>
      </div>
      <div class="contact-grid">
        <div>
          <div class="tel-list">
            <div class="tel"><small>电话／微信</small><a href="tel:13841124431">13841124431</a></div>
            <div class="tel"><small>备用电话</small><a href="tel:13840984095">13840984095</a></div>
          </div>
          <div class="info">
            <b>办公地址</b>：大连市中山区远大大厦 B 座 2302<br>
            <b>客服时间</b>：每天 09:00—21:00（节假日照常）· 微信 cyts07 / cytswzm<br>
            <b>业务范围</b>：国内游 · 出境游 · 签证代办 · 定制旅行 · 团队与研学
          </div>
        </div>
        <div class="panel">
          <h3>先说这三件事</h3>
          <p>发微信时带上人数、日期、想去哪，回复会快很多。</p>
          <div class="field">
            <a class="row" href="tel:13841124431"><span>打电话</span><span>13841124431</span></a>
            <a class="row" href="/visa.html"><span>签证代办</span><span>日签 · 美签 · 申根</span></a>
            <a class="row" href="#tours"><span>看精选线路</span><span>{count} 条</span></a>
            <button class="row" type="button" data-copy="cyts07"><span>复制微信号</span><span>cyts07</span></button>
          </div>
        </div>
      </div>
    </div>
  </section>
</main>

<footer>
  <div class="wrap">
    <div class="foot">
      <div>
        <b>大连逗游旅行网</b>
        <p>大连市中山区远大大厦 B 座 2302<br>客服时间 09:00—21:00<br>微信：cyts07 · cytswzm</p>
      </div>
      <div>
        <b>联系电话</b>
        <p><a href="tel:13841124431">13841124431</a><br><a href="tel:13840984095">13840984095</a>（微信同号）</p>
      </div>
      <div>
        <b>栏目导航</b>
        <p><a href="/dalian.html">大连旅游</a> · <a href="/domestic.html">国内</a> · <a href="/outbound.html">出境</a> · <a href="/inbound.html">入境游</a><br><a href="/custom.html">定制旅行</a> · <a href="/visa.html">签证服务</a> · <a href="/guides.html">旅游攻略</a> · <a href="/about.html">关于我们</a></p>
      </div>
    </div>
    <div class="copy">
      <span>© 2011—2026 大连逗游旅行网</span>
      <span>大连本地出行 · 内容持续更新</span>
    </div>
  </div>
</footer>

<script>
(function(){{
  var m = location.pathname.match(/^\\/(dalian|domestic|outbound|guides)\\/$/);
  if (m) {{ location.replace("/" + m[1] + ".html"); }}
}})();
</script>
</body>
</html>
""".format(ld=json.dumps(ld, ensure_ascii=False, indent=1), nav=nav_html("home"),
           tiles=tiles, picks=picks, guides=guides, alllinks=alllinks, count=ALL_COUNT)
    _write_channel(os.path.join(ROOT, "index.html"), page)


line(slug="yunnan-xishuangbanna", group="国内长线",
     h1="云南西双版纳五日：冬天也能穿短袖的雨林",
     seo_title="西双版纳五日游｜告庄夜市野象谷植物园-大连逗游旅行网",
     desc="大连出发西双版纳五日：告庄星光夜市、中科院热带植物园、野象谷、傣族园与澜沧江，冬季避寒首选，亲子友好，可小团可定制。电话13841124431。",
     kw="西双版纳五日游,告庄夜市,野象谷,中科院植物园,傣族园,云南冬季避寒,西双版纳亲子游",
     img="images/xishuangbanna.jpg", alt="西双版纳热带雨林与傣族村寨屋顶，版纳五日常规线路",
     lead="云南其他地方冬天要穿棉袄，版纳不用。热带雨林、傣寨和夜市连在一起，五天足够把节奏放慢，还能空出一下午什么都不做。",
     chips=["冬季避寒", "亲子友好", "可小团可定制"],
     rhythm=[("D1", "飞景洪，入住告庄，晚上星光夜市吃傣味烧烤。"),
             ("D2", "中科院热带植物园半日，下午傣族园看泼水与孔雀。"),
             ("D3", "野象谷看雨林与亚洲象，下午返回市区休整。"),
             ("D4", "澜沧江边慢逛，或加一日到基诺山与曼听公园。"),
             ("D5", "返程。")],
     notes=["11 月到次年 3 月是版纳最舒服的季节，白天 25℃ 上下。",
            "雨林蚊虫多，长袖长裤加驱蚊液，别只穿短裤。",
            "野象谷看到野象靠运气，园内有救助象展示，别期待过高。",
            "夜市讲价按六折起，水果按公斤称，先问价再下手。",
            "版纳机场到告庄约 20 分钟，打车即可，不必包车。"],
     faqs=[("西双版纳冬天真的能穿短袖吗？",
            "白天可以，早晚要加一件薄外套。1 月最低夜间 12℃ 上下，室内无暖气，怕冷的人带件抓绒。"),
           ("和昆明大理丽江比，版纳适合哪种人？",
            "版纳适合避寒、带孩子看雨林、喜欢夜市和慢节奏的人。想看雪山古城就去大理丽江，两边飞一次中转就能连起来，九天可以一次走完。")])

line(slug="yunnan-tengchong", group="国内长线",
     h1="云南腾冲瑞丽六日：火山热海与边境小城",
     seo_title="腾冲瑞丽六日游｜和顺古镇热海银杏村-大连逗游旅行网",
     desc="大连出发腾冲瑞丽六日：和顺古镇、热海大滚锅、火山地质公园、银杏村与瑞丽口岸，秋冬最合适，含温泉，可包车可拼团。电话13841124431。",
     kw="腾冲六日游,和顺古镇,腾冲热海,火山公园,银杏村,瑞丽口岸,云南边境游",
     img="images/tengchong.jpg", alt="腾冲和顺古镇老宅与火山台地远景，腾冲瑞丽六日线路",
     lead="腾冲是云南少有的“能泡温泉又能看火山”的地方，和顺古镇住两晚不腻。往西再走一段就是瑞丽，边境的市井气和大城市的商业街完全是两回事。",
     chips=["含温泉", "秋冬最佳", "可包车拼团"],
     rhythm=[("D1", "飞腾冲（经昆明中转），入住和顺古镇。"),
             ("D2", "热海景区大滚锅与温泉，下午回古镇喝茶。"),
             ("D3", "火山地质公园爬小空山，下午北海湿地。"),
             ("D4", "车往瑞丽，一寨两国与姐告口岸，住瑞丽。"),
             ("D5", "返腾冲，11 月可加银杏村，其余季节走滇西抗战纪念馆。"),
             ("D6", "返程。")],
     notes=["腾冲机场直飞城市少，多数经昆明中转，留足衔接时间。",
            "银杏村只有 11 月中下旬到 12 月初黄，其余时间去意义不大。",
            "温泉分公共池与私汤，私汤要提前订，节假日涨价明显。",
            "瑞丽属边境管理区，随身带身份证，部分路段有检查。",
            "腾冲到瑞丽车程约 4 小时，山路弯多，晕车的提前备药。"],
     faqs=[("腾冲和瑞丽能不能只去一个？",
            "可以。只玩腾冲四天足够，古镇、热海、火山、湿地四个点不赶；瑞丽主要看边境风貌，对边境兴趣不大的人可以省掉这段，把时间留给温泉。"),
           ("什么季节去最好？",
            "10 月到次年 4 月最舒服，干爽少雨。11 月中下旬银杏村最黄，也是人最多、房价最高的时候，错峰一周体验差很多。")])

line(slug="xinjiang-kanas", group="国内长线",
     h1="北疆喀纳斯八日：禾木的晨雾与喀纳斯的秋色",
     seo_title="北疆喀纳斯八日游｜禾木村五彩滩魔鬼城-大连逗游旅行网",
     desc="大连出发北疆八日：天山天池、可可托海、禾木村、喀纳斯湖、五彩滩与乌尔禾魔鬼城，6—9 月最佳，全程包车，小团可定制。电话13841124431。",
     kw="北疆八日游,喀纳斯,禾木村,可可托海,五彩滩,魔鬼城,新疆包车,北疆秋色",
     img="images/kanas.jpg", alt="喀纳斯湖湾秋色与白桦林，北疆喀纳斯八日线路",
     lead="北疆的精华不在景点名单里，在路上：一段白桦林、一片晨雾、一次突然出现的转场羊群。八天时间，够把阿勒泰这一圈走完整。",
     chips=["全程包车", "6—9 月最佳", "小团可定制"],
     rhythm=[("D1", "飞乌鲁木齐，市区休整，晚上大巴扎。"),
             ("D2", "天山天池一日，傍晚回市区。"),
             ("D3", "车往可可托海，途经卡拉麦里有蹄类保护区。"),
             ("D4", "可可托海三号矿坑与额尔齐斯大峡谷，夜宿富蕴。"),
             ("D5", "进禾木，傍晚登观景台看村落全景。"),
             ("D6", "清晨看禾木晨雾，午后进喀纳斯，走三湾。"),
             ("D7", "喀纳斯观鱼台或白哈巴，返布尔津，看五彩滩日落。"),
             ("D8", "乌尔禾魔鬼城，返乌鲁木齐送机。")],
     notes=["北疆环线单日车程常在 4—6 小时，行程表上的时间是净玩时间。",
            "9 月中下旬白桦转黄，是一年里最挤也最美的一周，住宿要提前一个月订。",
            "禾木、喀纳斯景区内住宿条件一般，洗澡水压不稳，别按城市酒店标准期待。",
            "昼夜温差大，9 月早晚接近 0℃，冲锋衣或薄羽绒必带。",
            "身份证随身带，沿途检查站多；无人机在边境区域禁飞。"],
     faqs=[("北疆八天够吗？会不会太赶？",
            "八天是这条环线的底线：乌鲁木齐、天池、可可托海、禾木、喀纳斯、魔鬼城，每天都有 3—5 小时车程。想轻松就砍掉可可托海，七天走阿勒泰核心段。"),
           ("包车还是跟团？",
            "北疆最适合包车，4—6 人一车，看到好景能随时停。跟大团会被时间表绑住，喀纳斯的晨雾和五彩滩的日落基本赶不上。")])

line(slug="xinjiang-kashgar", group="国内长线",
     h1="南疆帕米尔七日：喀什老城与慕士塔格",
     seo_title="南疆喀什帕米尔七日游｜白沙湖盘龙古道-大连逗游旅行网",
     desc="大连出发南疆七日：喀什老城、艾提尕尔清真寺、白沙湖、喀拉库勒湖、慕士塔格峰、塔县与盘龙古道，4—10 月可走，包车小团。电话13841124431。",
     kw="南疆七日游,喀什老城,帕米尔高原,白沙湖,喀拉库勒湖,慕士塔格,盘龙古道,塔县",
     img="images/kashgar.jpg", alt="喀什老城土黄色巷道与雕花木门，南疆帕米尔七日线路",
     lead="南疆的看点和北疆完全相反：北疆看自然，南疆看人。喀什老城的巷子、茶馆里的十二木卡姆、帕米尔高原上的柯尔克孜牧民，这些才是这条线的核心。",
     chips=["全程包车", "4—10 月可走", "人文为主"],
     rhythm=[("D1", "飞喀什，入住老城附近，傍晚逛百年老茶馆。"),
             ("D2", "喀什老城、艾提尕尔清真寺、香妃园与职人街。"),
             ("D3", "沿中巴公路上海拔，白沙湖与喀拉库勒湖，住塔县。"),
             ("D4", "石头城与金草滩，下午走盘龙古道。"),
             ("D5", "返喀什，途经慕士塔格观景台。"),
             ("D6", "喀什周边：阿图什天门或英吉沙小刀村，按兴趣选。"),
             ("D7", "返程。")],
     notes=["塔县海拔 3200 米左右，上高原当天别洗澡、别喝酒。",
            "中巴公路部分路段限时通行，出发前问清当天放行时间。",
            "老城拍照先问一声，尤其拍老人和小孩，被拒绝就收相机。",
            "南疆干燥，唇膏、防晒、保湿一个都别省。",
            "边境地区需办边防证，我们代办的行程会提前录入信息。"],
     faqs=[("南疆安全吗？",
            "旅游区治安管理很严，喀什老城与塔县沿线检查站密集，白天正常游览没有问题。尊重当地习俗、不随意拍摄礼拜场景，是基本礼貌。"),
           ("帕米尔高原会不会高反？",
            "喀什 1300 米基本无感，塔县 3200 米、慕士塔格观景台 4000 米以上，敏感的人会有头痛。行程按“先低后高”排，第一天不上高原，多数人两天就适应。")])

line(slug="thailand-chiangmai", group="亚洲近程",
     h1="泰国清迈清莱六日：古城、白庙与金三角",
     seo_title="清迈清莱六日游｜白庙蓝庙金三角-大连逗游旅行网",
     desc="大连出发泰国清迈清莱六日：清迈古城、双龙寺、周日夜市、清莱白庙蓝庙与金三角，免签直飞，慢节奏亲子友好。电话13841124431。",
     kw="清迈六日游,清莱白庙,蓝庙,金三角,双龙寺,清迈夜市,泰国免签,清迈亲子",
     img="images/chiangmai.jpg", alt="清迈寺庙金色佛塔与三角梅，清迈清莱六日线路",
     lead="曼谷是 shopping，清迈是生活。同样六天，清迈的花费更低、节奏更慢，带老人孩子都不累，唯一要忍的是烧芭季的雾霾。",
     chips=["免签直飞", "慢节奏", "亲子友好"],
     rhythm=[("D1", "飞清迈，入住古城或宁曼路，晚上长康路夜市。"),
             ("D2", "古城寺庙巡礼：契迪龙寺、帕辛寺，下午按摩。"),
             ("D3", "素贴山双龙寺与蒲屏皇宫，下午宁曼路咖啡。"),
             ("D4", "车往清莱，白庙与蓝庙，晚上住清莱。"),
             ("D5", "金三角与湄公河，返清迈，周日可赶周日夜市。"),
             ("D6", "返程。")],
     notes=["中泰互免签证，单次停留不超过 30 天，入境可能查返程机票。",
            "2—4 月是烧芭季，空气差，敏感人群避开这段时间。",
            "双条车讲价先谈好价再上车，市区内一般 30—50 泰铢一人。",
            "寺庙着装要求：过膝、不露肩，进殿脱鞋。",
            "清迈到清莱车程约 3.5 小时，也可飞，但飞去反而慢。"],
     faqs=[("清迈和曼谷怎么选？",
            "第一次去泰国、想购物和看大皇宫，选曼谷加芭提雅；带老人孩子、想慢下来、预算有限，选清迈。两边都想要，六天可以曼谷三天加清迈三天，内陆飞一段。" ),
           ("清莱值得专门跑一趟吗？",
            "白庙值。它和泰国传统寺庙完全不是一个风格，拍照效果最好；蓝庙顺路。金三角看的是地理概念，期望别太高。")])

line(slug="vietnam-nhatrang", group="亚洲近程",
     h1="越南芽庄五日：出海四岛与泥浆浴",
     seo_title="越南芽庄五日游｜四岛出海泥浆浴珍珠岛-大连逗游旅行网",
     desc="大连出发越南芽庄五日：四岛出海浮潜、泥浆浴、珍珠岛乐园、婆那加占婆塔与大叻可选，电子签代办，性价比高。电话13841124431。",
     kw="芽庄五日游,越南芽庄,四岛出海,泥浆浴,珍珠岛,婆那加占婆塔,越南电子签,芽庄亲子",
     img="images/nhatrang.jpg", alt="芽庄海湾与远处岛屿，越南芽庄五日线路",
     lead="芽庄是越南最像“度假”的一段海岸：海水清、物价低、出海一天不到两百块。五天不用赶，出海一天、泡泥浆一天，剩下就是躺着。",
     chips=["电子签代办", "出海浮潜", "高性价比"],
     rhythm=[("D1", "飞芽庄（或经河内胡志明中转），入住海滨。"),
             ("D2", "四岛出海一日，浮潜、海钓与船上午餐。"),
             ("D3", "泥浆浴加婆那加占婆塔，下午海滩自由活动。"),
             ("D4", "珍珠岛乐园一日（亲子首选），或加一日去大叻。"),
             ("D5", "返程。")],
     notes=["越南需签证，电子签 3—5 个工作日出，我们代办并核对信息。",
            "出海看天气，风浪大时船班会取消，行程留一天弹性。",
            "珍珠岛门票含缆车，提前买比现场便宜。",
            "海鲜按公斤计价，先确认是活鲜还是冰鲜，再称重。",
            "1—8 月是干季，9—12 月雨季风浪大，出海体验差。"],
     faqs=[("芽庄和岘港哪个更值得去？",
            "想纯度假、带孩子玩乐园，选芽庄；想看古城人文、拍照，选岘港会安。两边飞行距离差不多，时间够可以岘港进芽庄出，走一条纵线。"),
           ("泥浆浴卫生吗？",
            "正规场所的泥浆是一次性调配、用后排放，池子每批客人换一次。皮肤有伤口或过敏体质的人不建议泡。")])


line(slug="spain-portugal", group="欧美远途",
     h1="西葡十三日：马德里进、里斯本出，一路向南到海角",
     seo_title="西班牙葡萄牙十三日游｜马德里阿尔罕布拉宫罗卡角-大连逗游旅行网",
     desc="大连出发西葡十三日：马德里皇宫、托莱多古城、格拉纳达阿尔罕布拉宫、塞维利亚、龙达、巴塞罗那圣家堂、瓦伦西亚、里斯本罗卡角，申根签代办，含全餐。电话13841124431。",
     kw="西班牙葡萄牙十三日游,西葡连线,马德里皇宫,阿尔罕布拉宫,巴塞罗那圣家堂,龙达,罗卡角,里斯本,申根签证",
     img="images/spain-portugal.jpg", alt="西班牙南部白色小镇与橄榄树丘陵，西葡十三日线路",
     lead="西葡是欧洲长线里性价比最高的一段：南欧物价低、日照长、景点密度大，十三天刚好把两国的“必看”走完，不塞购物店也不走回头路。",
     chips=["含全餐", "申根代办", "南欧深度"],
     rhythm=[("D1—D2", "飞马德里，倒时差，市区太阳门与皇宫外观。"),
             ("D3", "马德里皇宫入内，下午托莱多古城半日，住马德里。"),
             ("D4", "南下科尔多瓦，看大清真寺与百花巷。"),
             ("D5", "格拉纳达阿尔罕布拉宫（含纳塞瑞斯宫），需提前订票。"),
             ("D6", "塞维利亚大教堂与西班牙广场，晚看弗拉明戈。"),
             ("D7", "龙达悬崖小镇，白色村落，往太阳海岸住一晚。"),
             ("D8", "飞或高铁转巴塞罗那，奎尔公园与巴特罗之家。"),
             ("D9", "圣家堂入内，下午兰布拉大道与波盖利亚市场。"),
             ("D10", "瓦伦西亚艺术科学城，往马德里方向。"),
             ("D11", "转里斯本，贝伦塔与热罗尼莫斯修道院，吃蛋挞。"),
             ("D12", "辛特拉宫殿与罗卡角，欧洲大陆最西端。"),
             ("D13", "返程。")],
     notes=["申根签证按首入国或停留最久国申请，我们按行程定领区办。",
            "阿尔罕布拉宫、圣家堂都要实名预约，旺季提前一个月抢票，行程顺序可能为票让路。",
            "南欧夏季 7—8 月内陆可达 40℃，5—6 月与 9—10 月最舒服。",
            "西班牙午休时段（14:00—17:00）很多小店关门，晚饭普遍 21 点后。",
            "葡萄牙、西班牙插座为欧标双圆孔，带转换头；酒店多不配烧水壶。"],
     faqs=[("西葡十三天会不会太赶？",
            "这条线已经砍掉了北部圣塞巴斯蒂安与葡萄牙波尔图，只走“马德里—安达卢西亚—巴塞罗那—里斯本”主轴。真正赶的是格拉纳达只住一晚，想看阿尔罕布拉宫的夜景建议加一天。"),
           ("和法瑞意比，西葡适合谁？",
            "西葡适合喜欢人文、建筑、阳光、吃饭便宜的人，购物不如法国意大利集中；带老人也合适，地势平、步行强度低，但夏季要避开 7—8 月的高温。")])

line(slug="uk-ireland", group="欧美远途", kind="uk",
     h1="英国爱尔兰十一日：伦敦进、都柏林出",
     seo_title="英国爱尔兰十一日游｜伦敦爱丁堡都柏林-大连逗游旅行网",
     desc="大连出发英国爱尔兰十一日：伦敦塔桥大英博物馆、牛津剑桥、爱丁堡城堡、湖区、北爱尔兰巨人堤、都柏林圣三一学院，英国签证代办。电话13841124431。",
     kw="英国爱尔兰十一日游,伦敦,爱丁堡,牛津剑桥,湖区,巨人堤,都柏林,英国签证",
     img="images/uk-ireland.jpg", alt="伦敦泰晤士河与塔桥黄昏，英国爱尔兰十一日线路",
     lead="英爱不是“打卡型”目的地，它的好看在于细节：小镇的石墙、雨后的绿地、pub 里的谈话。十一天走完英格兰、苏格兰、北爱和爱尔兰，节奏按火车与渡轮排。",
     chips=["英国签代办", "火车+渡轮", "人文深度"],
     rhythm=[("D1—D2", "飞伦敦，倒时差，泰晤士河畔与塔桥。"),
             ("D3", "大英博物馆与西敏寺、白金汉宫换岗。"),
             ("D4", "牛津与科茨沃尔德乡村，住小镇。"),
             ("D5", "北上约克，看大教堂与古城墙。"),
             ("D6", "爱丁堡城堡与皇家一英里，住两晚。"),
             ("D7", "苏格兰高地一日，或加威士忌酒厂。"),
             ("D8", "渡轮过海到贝尔法斯特，巨人堤海岸。"),
             ("D9", "都柏林：圣三一学院图书馆与健力士酒厂。"),
             ("D10", "莫赫悬崖一日，回都柏林。"),
             ("D11", "返程。")],
     notes=["英国不属于申根，需单独办英国签证，爱尔兰另办或持英签走 BIVS 通道，我们按行程确认。",
            "英国天气一天四季，冲锋衣比雨伞实用，风大时伞基本撑不住。",
            "伦敦地铁刷 contactless 卡最方便，押金卡可以不办。",
            "苏格兰高地单日车程长，跟团多为大巴，包车小团更灵活但成本高。",
            "爱尔兰用欧元，英国用英镑，北爱用英镑，跨境前把零钱理清。"],
     faqs=[("英签和申根签能一起办吗？",
            "不能，英国不在申根区。英签通常给两年多次，材料要财力与在职证明；如果同时去爱尔兰，持有效英签可走 BIVS 免签入境爱尔兰，但要先入境英国。"),
           ("十一日会不会太多雨？",
            "英国全年都可能下雨，6—8 月日照最长、降雨相对少，也是旺季。4—5 月与 9 月人少价低，白天仍够长，性价比更好。")])

line(slug="greece", group="欧美远途",
     h1="希腊九日：雅典卫城与爱琴海两个岛",
     seo_title="希腊九日游｜雅典卫城圣托里尼米克诺斯-大连逗游旅行网",
     desc="大连出发希腊九日：雅典卫城与卫城博物馆、圣托里尼伊亚日落、米克诺斯风车小镇，含岛间渡轮，申根签代办，5—10 月最佳。电话13841124431。",
     kw="希腊九日游,雅典卫城,圣托里尼,伊亚日落,米克诺斯,爱琴海,希腊跳岛,申根签证",
     img="images/greece.jpg", alt="圣托里尼白墙蓝顶教堂与爱琴海，希腊九日线路",
     lead="希腊的玩法是“陆上一半、海上一半”：雅典两天看卫城，剩下时间坐船跳岛。岛不用多，两个刚好——一个看日落，一个逛街。",
     chips=["含岛间渡轮", "申根代办", "5—10 月"],
     rhythm=[("D1—D2", "飞雅典，卫城与卫城博物馆，普拉卡老城。"),
             ("D3", "坐高速船到米克诺斯，小威尼斯与风车。"),
             ("D4", "米克诺斯环岛，或去提洛岛遗址。"),
             ("D5", "船到圣托里尼，伊亚看日落，住悬崖酒店。"),
             ("D6", "圣托里尼环岛：费拉、红沙滩、酒庄品酒。"),
             ("D7", "自由活动或出海火山温泉，傍晚回雅典。"),
             ("D8", "雅典周边：苏尼翁海神庙或德尔斐一日。"),
             ("D9", "返程。")],
     notes=["岛间船班受风浪影响大，行程留一天弹性，别把返程航班排在当天最后一班船后。",
            "圣托里尼悬崖酒店台阶多，行李要人扛，带老人慎选伊亚。",
            "7—8 月岛上人挤、房价翻倍，5—6 月与 9—10 月体验最好。",
            "申根签按希腊入境申请，需覆盖全程的旅行保险。",
            "岛上自来水不建议直饮，买瓶装水；防晒指数拉满。"],
     faqs=[("圣托里尼住伊亚还是费拉？",
            "看日落住伊亚，但贵且吵；费拉交通方便、餐厅多、价格低一档。想安静可以住伊莫洛维里，走路到伊亚二十分钟。"),
           ("希腊九日够两个岛吗？",
            "够。雅典两天、米克诺斯两天、圣托里尼三天是比较稳的配比。想加第三个岛（如纳克索斯）就要十天以上，船程衔接也会变紧。")])

line(slug="switzerland", group="欧美远途",
     h1="瑞士深度八日：少女峰、采尔马特与冰川快车",
     seo_title="瑞士深度八日游｜少女峰采尔马特冰川快车-大连逗游旅行网",
     desc="大连出发瑞士八日：琉森、因特拉肯少女峰、采尔马特马特洪峰、冰川快车与圣莫里茨，含瑞士交通通票，申根签代办，6—9 月与冬季滑雪季皆可。电话13841124431。",
     kw="瑞士八日游,少女峰,采尔马特,马特洪峰,冰川快车,琉森,因特拉肯,瑞士通票,申根签证",
     img="images/switzerland.jpg", alt="瑞士雪山与湖泊间的小镇与登山火车，瑞士深度八日线路",
     lead="瑞士贵，但贵得透明：一张交通通票把火车、船、缆车大半包住，行程全靠准点的铁路串起来，不需要包车。八天只走一条纵线，不折返。",
     chips=["含交通通票", "火车串联", "申根代办"],
     rhythm=[("D1—D2", "飞苏黎世，转琉森，卡佩尔廊桥与湖上游船。"),
             ("D3", "登铁力士或瑞吉山，下午往因特拉肯。"),
             ("D4", "少女峰登顶（欧洲最高火车站），山下小镇住两晚。"),
             ("D5", "劳特布龙嫩与米伦，或图恩湖游船。"),
             ("D6", "转采尔马特，戈尔内格拉特看马特洪峰。"),
             ("D7", "冰川快车到圣莫里茨，全程八小时景观车厢。"),
             ("D8", "返苏黎世，送机。")],
     notes=["瑞士旅行通票（Swiss Travel Pass）按天买，覆盖大部分火车、船与部分缆车，登少女峰另付折扣价。",
            "少女峰顶 3454 米，上去别快走，心肺弱的备氧气或在山下适应一晚。",
            "冰川快车必须提前订座，景观车厢加订座费，冬季部分班次停运。",
            "瑞士自来水可直饮，餐厅点 tap water 一般免费但要开口要。",
            "超市 Coop、Migros 买午餐能省一大笔，餐厅人均 30 瑞郎起。"],
     faqs=[("瑞士八天要换几次酒店？",
            "四次：琉森、因特拉肯、采尔马特、圣莫里茨。已经是能压缩的极限，再合并会变成每天赶火车。"),
           ("冬天去和夏天去差别大吗？",
            "差别很大。6—9 月走徒步与湖泊，缆车全开；12—3 月是滑雪季，少女峰与采尔马特雪况好但小镇很多店铺歇业，冰川快车冬季风景是雪白一片，看个人喜好。")])


CAT_META = {
    "dalian": dict(
        h1="大连旅游：从大连出发的周边短途",
        title="大连旅游｜大连周边短途海岛省内线路-大连逗游旅行网",
        desc="大连旅游线路：旅顺口人文一日两日、长海县海岛两日、丹东鸭绿江边境三日、盘锦红海滩两日、鞍山千山本溪水洞两日，大连出发，含船票与门票。电话13841124431。",
        kw="大连旅游,大连周边游,大连一日游,旅顺口,长海县海岛,丹东鸭绿江,盘锦红海滩,千山本溪水洞"),
    "domestic": dict(
        h1="国内游：按省份选，云南、新疆、湖南、内蒙古、青甘、广西、海南",
        title="国内旅游线路｜按省份选：云南新疆湖南内蒙古青甘广西海南-大连逗游旅行网",
        desc="大连出发国内长线：云南昆明大理丽江、新疆伊犁北疆、张家界凤凰、呼伦贝尔草原、青甘大环线、桂林阳朔、三亚，纯玩可拼团可定制。电话13841124431。",
        kw="大连出发国内游,云南六日游,新疆八日游,张家界五日游,呼伦贝尔草原,青甘大环线,桂林阳朔,三亚"),
    "outbound": dict(
        h1="出境游：按洲选，亚洲、欧洲、美洲、大洋洲、非洲与中东",
        title="出境旅游线路｜按洲选：亚洲欧洲美洲大洋洲非洲中东-大连逗游旅行网",
        desc="大连出发出境游：日本关西关东北海道、韩国首尔、泰国曼谷芭提雅、越南岘港、新马、澳新、美西美东夏威夷阿拉斯加、法瑞意北欧东欧塞尔维亚冰岛、南非花园大道与克鲁格 Safari、摩洛哥突尼斯、土耳其埃及，签证可代办。电话13841124431。",
        kw="大连出境游,日本旅游,韩国首尔,泰国免签,越南岘港,新马旅游,澳新旅游,澳大利亚旅游,新西兰旅游,美国旅游,欧洲旅游,申根签证,南非旅游,摩洛哥旅游,土耳其旅游,埃及旅游"),
}


DALIAN_EDIT = """      <section class="region-block" id="dalian-how">
        <div class="region-head"><h2>从大连出发，周边怎么玩</h2><span class="region-count">本地人视角</span></div>
        <p>大连周边的好，是「两小时能换个景」。往南是旅顺口，一个小时车程，半部近代史加一段海岸线；往东是丹东，高铁四小时，边境线的观感和省内任何地方都不同；往北是鞍山千山与本溪水洞，一高一低，老人孩子都能跟；往西是盘锦红海滩，只在九月中到十月中红那三四周。</p>
        <p>海上还有长海县一串岛。皮口或杏树屯港上船，一小时上下进岛，哈仙岛、广鹿岛配套最成熟，适合第一次带娃上岛。上岛前一定看船务公告和潮汐表：风浪大就停航，这不是能协调的事，只能把行程留出一天弹性。</p>
        <h3>什么时候去最合适</h3>
        <p>五月到十月是主力季：五六月人少，七八月海边最舒服但价格高，九月海水还暖、人开始散，十月看红叶和红海滩。冬天不是不能来，只是海边风硬，室内场馆和温泉更合适。</p>
        <h3>带孩子、带老人怎么排</h3>
        <p>带三岁以下的孩子，选旅顺口，路程最短，走不动随时能撤。带老人，选丹东或千山：丹东高铁直达、江边平路；千山有缆车和电瓶车，能把大部分爬升省掉。海岛适合体力好的，船程和岛上步行都不轻。</p>
        <h3>两天一夜的排法</h3>
        <p>一天半在路上和景点，留半天给「什么都不干」。旅顺口可以第一天走白玉山、东鸡冠山，第二天太阳沟加老铁山灯塔；丹东第一天断桥与虎山长城，第二天江边散步返程。别在两天里塞两个方向，时间是够，人是累的。</p>
        <p class="note-sm">延伸阅读：<a href="/guides/dalian-weekend.html">大连周末去哪儿：五个两小时内能到的方向</a> · <a href="/guides/dalian-islands.html">大连海岛怎么选</a></p>
      </section>"""

def build_cat(key):
    meta = CAT_META[key]
    name, path = CAT_NAME[key], CAT_PATH[key]
    intro = [i for k, n, p, i in CATS if k == key][0]
    items = [d for d in L if cat_of(d) == key]
    if key == "domestic":
        jchips = "".join('<a href="#dom-%s">%s</a>' % (sid, n) for n, sid, _ in DOM_REGIONS)
        jchips += '<a href="#dom-soon">筹备中</a>'
        jump = ('      <div class="region-jump">%s</div>\n' % jchips)
        sections = jump + grouped_sections(items, DOM_REGIONS, DOM_SOON, "dom")
    elif key == "outbound":
        _cov = set()
        for _n, _s, _sl in OUT_REGIONS:
            _cov |= set(_sl)
        for _n, _ss, _ssl in SUBGROUPS.get("europe", []):
            _cov |= set(_ssl)
        _cards = {}
        for _d in items:
            if _d["slug"] in _cov or _d["slug"] in ("visa", "custom"):
                continue
            _s = _d["slug"]
            _k = "out-america" if _s.startswith("canada") else ("eu-ee" if _s.startswith("russia") else "eu-uk")
            _cards.setdefault(_k, []).append(_d)
        secs = grouped_sections(items, OUT_REGIONS, [], "out",
                                extra={"middleeast": _extras()}, extra_cards=_cards)
        soon = "".join('<span class="soon-pill">%s</span>' % esc(x) for x in OUT_SOON)
        jchips = "".join('<a href="#out-%s">%s</a>' % (sid, gname) for gname, sid, slugs in OUT_REGIONS)
        jchips += '<a href="#out-soon">筹备中</a>'
        sections = ('      <div class="region-jump">%s</div>\n' % jchips) + secs + ("""
      <section class="region-block soon" id="out-soon">
        <div class="region-head"><h2>筹备中</h2><span class="region-count">可先定制</span></div>
        <p class="note-sm">中亚双国与南北极邮轮正在谈资源，团期确认后单独上页；现在要去，可以按定制走。</p>
        <div class="soon-wrap">%s</div>
      </section>""" % soon)
    else:
        cards = "\n".join(card_html(d) for d in items)
        sections = ('      <div class="grid">\n%s\n      </div>\n' % cards) + DALIAN_EDIT
    canonical = BASE + path

    others = "".join('<a href="%s">%s（%d 条）</a>' % (p, n, len([x for x in L if cat_of(x) == k]))
                     for k, n, p, _ in CATS if k != key)
    gl = "".join('<a href="/guides/%s.html">%s</a>' % (g["slug"], esc(g["title"])) for g in GUIDES[:4])

    ld = [
        {"@context": "https://schema.org", "@type": "BreadcrumbList",
         "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "首页", "item": BASE + "/"},
             {"@type": "ListItem", "position": 2, "name": name, "item": canonical}]},
        {"@context": "https://schema.org", "@type": "CollectionPage",
         "name": meta["h1"], "url": canonical, "description": meta["desc"],
         "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": BASE + "/"}},
        {"@context": "https://schema.org", "@type": "ItemList", "name": meta["h1"],
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": d["h1"].split("：")[0],
                              "url": BASE + "/lines/" + d["slug"] + ".html"} for i, d in enumerate(items)]},
    ]

    head = HEAD.format(title=esc(meta["title"]), desc=esc(meta["desc"]), kw=esc(meta["kw"]),
                       site=SITE_NAME, base=BASE, path=path,
                       imgname=os.path.basename(items[0]["img"]),
                       ld=json.dumps(ld, ensure_ascii=False, indent=1)).replace(
        '"@type": "article"', '"@type": "website"').replace('property="og:type" content="article"',
                                                            'property="og:type" content="website"')

    body = """<main>
  <section class="cat-hero">
    <div class="wrap">
      <nav class="crumb" aria-label="面包屑"><a href="/">首页</a><span>/</span><span class="crumb-cur">{name}</span></nav>
      <span class="kicker">DALIAN DEPARTURE</span>
      <h1>{h1}</h1>
      <p class="lead">{intro}</p>
      <div class="cat-pills">{others}</div>
    </div>
  </section>

  <section class="cat-list">
    <div class="wrap">
{sections}
    </div>
  </section>

  <section class="cat-guides">
    <div class="wrap">
      <div class="sec-head">
        <div><span class="kicker">GUIDES</span><h2>出发前先看攻略</h2></div>
        <p><a class="more-link" href="/guides.html">全部攻略 →</a></p>
      </div>
      <div class="guide-list">{gl}</div>
      <div class="cta-band">
        <div><b>{count} 条线路，没找到合适的？</b><p>说清人数、日期与预算区间，我们出一版定制方案，不收费。</p></div>
        <div class="cta-actions">
          <a class="btn" href="tel:{tel1}">打电话 {tel1}</a>
          <a class="btn ghost" href="/custom.html">定制旅行</a>
        </div>
      </div>
    </div>
  </section>
</main>""".format(name=esc(name), h1=esc(meta["h1"]), intro=esc(intro), others=others,
                  sections=sections, gl=gl, count=len(items), tel1=TEL1)

    page = head + nav_html(key) + body + FOOT.format(addr=ADDR, tel1=TEL1, tel2=TEL2,
                                                     site=SITE_NAME, catlinks=catlinks_html())
    os.makedirs(os.path.join(ROOT, key), exist_ok=True)
    _write_channel(os.path.join(ROOT, key + ".html"), page)
    # 旧子目录地址（/dalian/ 会落到 OSS 404 首页）改写成跳转页
    open(os.path.join(ROOT, key, "index.html"), "w", encoding="utf-8").write(redirect_page(path, name))
    return len(items)


def redirect_page(target, label):
    return """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>%s - 大连逗游旅行网</title>
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="%s%s">
<meta http-equiv="refresh" content="0;url=%s">
</head>
<body style="font-family:system-ui,sans-serif;padding:40px;color:#33454F">
<p>页面已迁移：<a href="%s" style="color:#0F4C5C">%s</a></p>
<script>location.replace("%s");</script>
</body>
</html>
""" % (label, BASE, target, target, target, label, target)


def guide_rel(g):
    """攻略页底部：相关线路内链"""
    slugs = g.get("lines") or []
    by = {d["slug"]: d for d in L}
    items = []
    for sl in slugs:
        d = by.get(sl)
        if not d:
            continue
        items.append('<a href="/lines/%s.html">%s</a>' % (sl, esc(d["h1"].split("：")[0])))
    if not items:
        return ""
    return ('<div class="rel"><b>相关线路</b><div class="rel-grid">%s</div></div>'
            % "".join(items))


def build_guides():
    os.makedirs(os.path.join(ROOT, "guides"), exist_ok=True)
    for g in GUIDES:
        path = "/guides/%s.html" % g["slug"]
        ld = [
            {"@context": "https://schema.org", "@type": "BreadcrumbList",
             "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": "首页", "item": BASE + "/"},
                 {"@type": "ListItem", "position": 2, "name": "旅游攻略", "item": BASE + "/guides.html"},
                 {"@type": "ListItem", "position": 3, "name": g["title"], "item": BASE + path}]},
            {"@context": "https://schema.org", "@type": "TravelAgency",
             "name": SITE_NAME, "url": BASE + "/", "telephone": ["+86-" + TEL1, "+86-" + TEL2]},
        ]
        if g.get("faq"):
            ld.insert(1, {"@context": "https://schema.org", "@type": "Article",
                          "headline": g["title"], "description": g["desc"],
                          "mainEntityOfPage": BASE + path,
                          "author": {"@type": "Organization", "name": SITE_NAME},
                          "publisher": {"@type": "Organization", "name": SITE_NAME,
                                        "telephone": ["+86-" + TEL1, "+86-" + TEL2]},
                          "inLanguage": "zh-CN"})
            ld.append({"@context": "https://schema.org", "@type": "FAQPage",
                       "mainEntity": [{"@type": "Question", "name": q,
                                       "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]})
        head = HEAD.format(title=esc(g["seo_title"]), desc=esc(g["desc"]), kw=esc(g["kw"]),
                           site=SITE_NAME, base=BASE, path=path, imgname="lvshunkou.jpg",
                           ld=json.dumps(ld, ensure_ascii=False, indent=1))
        body = """<main class="prose-page">
  <div class="wrap">
    <nav class="crumb" aria-label="面包屑"><a href="/">首页</a><span>/</span><a href="/guides.html">旅游攻略</a><span>/</span><span class="crumb-cur">{title}</span></nav>
    <article class="prose">
      <span class="kicker">攻略 · 大连逗游旅行网</span>
      <h1>{title}</h1>
      <p class="lead">{lead}</p>
      {body}
      {rel}
      <div class="cta-band">
        <div><b>看完还想问点具体的？</b><p>报人数、日期和想去的地方，一到两个工作日出方案与分项报价。</p></div>
        <div class="cta-actions">
          <a class="btn" href="tel:{tel1}">打电话 {tel1}</a>
          <a class="btn ghost" href="/guides.html">看更多攻略</a>
        </div>
      </div>
    </article>
  </div>
</main>""".format(title=esc(g["title"]), lead=esc(g["desc"]), body=guide_body(g), tel1=TEL1,
                             rel=guide_rel(g))
        page = head + nav_html("guides") + body + FOOT.format(addr=ADDR, tel1=TEL1, tel2=TEL2,
                                                              site=SITE_NAME, catlinks=catlinks_html())
        open(os.path.join(ROOT, "guides", g["slug"] + ".html"), "w", encoding="utf-8").write(page)

    # 攻略栏目首页
    cards = "".join("""        <a class="guide-card" href="/guides/{slug}.html">
          <b>{title}</b>
          <span>{desc}</span>
          <em>阅读全文 →</em>
        </a>""".format(slug=g["slug"], title=esc(g["title"]), desc=esc(g["desc"])) for g in GUIDES)
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList",
           "itemListElement": [{"@type": "ListItem", "position": 1, "name": "首页", "item": BASE + "/"},
                               {"@type": "ListItem", "position": 2, "name": "旅游攻略", "item": BASE + "/guides.html"}]},
          {"@context": "https://schema.org", "@type": "CollectionPage", "name": "旅游攻略",
           "url": BASE + "/guides.html", "description": "大连出发旅游攻略：周末去哪、签证顺序、海岛选择、四季日历、跟团与定制区别。"}]
    head = HEAD.format(title=esc("旅游攻略｜大连出发出行指南-大连逗游旅行网"),
                       desc=esc("大连出发旅游攻略：周末两天去哪、第一次出境护照签证顺序、大连海岛怎么选、四季出行日历、跟团与定制的区别。"),
                       kw=esc("大连旅游攻略,大连周末去哪,第一次出境,大连海岛选择,旅游季节表,跟团还是自由行"),
                       site=SITE_NAME, base=BASE, path="/guides.html", imgname="lvshunkou.jpg",
                       ld=json.dumps(ld, ensure_ascii=False, indent=1))
    body = """<main>
  <section class="cat-hero">
    <div class="wrap">
      <nav class="crumb" aria-label="面包屑"><a href="/">首页</a><span>/</span><span class="crumb-cur">旅游攻略</span></nav>
      <span class="kicker">TRAVEL GUIDES</span>
      <h1>旅游攻略：出发前先把这几件事搞清楚</h1>
      <p class="lead">不讲虚的。周末两天能去哪、护照和签证谁先办、海岛怎么挑、几月走哪条线，都写在这几篇里。</p>
    </div>
  </section>
  <section class="cat-list">
    <div class="wrap">
      <div class="guide-cards">
{cards}
      </div>
    </div>
  </section>
</main>""".format(cards=cards)
    page = head + nav_html("guides") + body + FOOT.format(addr=ADDR, tel1=TEL1, tel2=TEL2,
                                                          site=SITE_NAME, catlinks=catlinks_html())
    open(os.path.join(ROOT, "guides.html"), "w", encoding="utf-8").write(page)
    open(os.path.join(ROOT, "guides", "index.html"), "w", encoding="utf-8").write(
        redirect_page("/guides.html", "旅游攻略"))
    return len(GUIDES) + 1


def build_404():
    tiles = "\n".join(
        '<a class="tile" href="%s"><b>%s</b><span>%s</span><em>%d 条线路 →</em></a>'
        % (p, esc(n), esc(i), len([x for x in L if cat_of(x) == k])) for k, n, p, i in CATS)
    tiles += ('\n<a class="tile svc" href="/guides.html"><b>旅游攻略</b>'
              '<span>周末去哪、签证顺序、海岛怎么选。</span><em>%d 篇 →</em></a>' % len(GUIDES))
    page = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>页面不存在 - 大连逗游旅行网</title>
<meta name="robots" content="noindex,follow">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/site.css">
<script>
(function(){{
  var m = location.pathname.match(/^\\/(dalian|domestic|outbound|guides)\\/(index\\.html)?$/);
  if (m) {{ location.replace("/" + m[1] + ".html"); }}
}})();
</script>
</head>
<body>
{nav}
<main>
  <section class="cat-hero">
    <div class="wrap">
      <span class="kicker">404</span>
      <h1>这个地址没有内容</h1>
      <p class="lead">链接可能写错了，或者这条线路已经改名。从下面挑一个栏目继续看，或者直接打电话。</p>
    </div>
  </section>
  <section class="cat-list">
    <div class="wrap">
      <div class="tile-grid">
{tiles}
      </div>
      <div class="cta-band">
        <div><b>找不到要的那条线？</b><p>说目的地和日期，我们直接发对应的行程单。</p></div>
        <div class="cta-actions">
          <a class="btn" href="tel:{tel1}">打电话 {tel1}</a>
          <a class="btn ghost" href="/">回首页</a>
        </div>
      </div>
    </div>
  </section>
</main>
{foot}""".format(nav=nav_html(""), tiles=tiles, tel1=TEL1,
                 foot=FOOT.format(addr=ADDR, tel1=TEL1, tel2=TEL2, site=SITE_NAME,
                                  catlinks=catlinks_html()))
    open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(page)


SVC_LD = {"@context": "https://schema.org", "@type": "TravelAgency",
          "name": SITE_NAME, "url": BASE + "/", "telephone": ["+86-" + TEL1, "+86-" + TEL2],
          "logo": BASE + "/apple-touch-icon.png", "image": BASE + "/images/hero-dalian.jpg",
          "openingHours": "Mo-Su 09:00-21:00",
          "address": {"@type": "PostalAddress", "addressCountry": "CN", "addressRegion": "辽宁省",
                      "addressLocality": "大连市", "streetAddress": "中山区远大大厦B座2302"}}


def svc_page(path, title, desc, kw, kicker, h1, lead, body, faqs):
    faq_html = "".join(
        '<details class="qa"%s><summary>%s</summary><p>%s</p></details>'
        % (" open" if i == 0 else "", esc(q), esc(a)) for i, (q, a) in enumerate(faqs))
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList",
           "itemListElement": [
               {"@type": "ListItem", "position": 1, "name": "首页", "item": BASE + "/"},
               {"@type": "ListItem", "position": 2, "name": h1, "item": BASE + path}]},
          SVC_LD,
          {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q,
                           "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}]
    act = "visa" if path == "/visa.html" else ("custom" if path == "/custom.html" else "")
    page = HEAD.format(title=title, desc=desc, kw=kw, site=SITE_NAME, base=BASE, path=path,
                       imgname="hero-dalian.jpg",
                       ld=json.dumps(ld, ensure_ascii=False, indent=1)) \
        + nav_html(act) + """
<main class="prose-page">
  <div class="wrap">
    <nav class="crumb" aria-label="面包屑"><a href="/">首页</a><span>/</span><span class="crumb-cur">%s</span></nav>
    <article class="prose">
      <span class="kicker">%s</span>
      <h1>%s</h1>
      <p class="lead">%s</p>
      %s
      <h2>常见问题</h2>
      <div class="faq">%s</div>
      <div class="cta-band">
        <div><b>不确定怎么准备？直接把情况说清楚</b>
        <p>电话 %s / %s（微信同号），客服 09:00—21:00，说清时间和人数，我们给一份可执行的清单。</p></div>
        <div class="cta-actions"><a class="btn" href="tel:%s">打 %s 咨询</a></div>
      </div>
    </article>
  </div>
</main>
""" % (esc(h1), esc(kicker), esc(h1), esc(lead), body, faq_html, TEL1, TEL2, TEL1, TEL1) \
        + FOOT.format(addr=ADDR, tel1=TEL1, tel2=TEL2, site=SITE_NAME, catlinks=catlinks_html())
    open(os.path.join(ROOT, path.lstrip("/")), "w", encoding="utf-8").write(page)


def _inbound_head(lang, title, desc, kw, path, ld):
    hlang = "en" if lang == "en" else "zh-CN"
    locale = "en_US" if lang == "en" else "zh_CN"
    return """<!DOCTYPE html>
<html lang="%s">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>%s</title>
<meta name="description" content="%s">
<meta name="keywords" content="%s">
<meta name="author" content="%s">
<meta name="robots" content="index,follow">
<link rel="canonical" href="%s%s">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.png" sizes="32x32" type="image/png">
<link rel="shortcut icon" href="/favicon.ico">
<link rel="apple-touch-icon" href="/apple-touch-icon.png" sizes="180x180">
<meta name="theme-color" content="#0F4C5C">
<meta property="og:type" content="website">
<meta property="og:site_name" content="%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s%s">
<meta property="og:image" content="%s/images/mountain.jpg">
<meta property="og:locale" content="%s">
<link rel="stylesheet" href="/site.css">
<script type="application/ld+json">
%s
</script>
</head>
<body>
""" % (hlang, esc(title), esc(desc), esc(kw), SITE_NAME, BASE, path, SITE_NAME,
       esc(title), esc(desc), BASE, path, BASE, locale,
       json.dumps(ld, ensure_ascii=False, indent=1))


# 入境游双语产品库（标题/天数/目的地按公开专题整理，价格与团期以电话确认为准）
# 每条: (group, cn标题, en标题, 天数中, 天数英, 路线中, 路线英, 图片)
INBOUND_PRODUCTS = [
    ("inb-long", "京津冀晋蒙华北全景深度9日7晚", "North China In-depth Panoramic 9 Days/7 Nights", "9天7晚", "9 Days / 7 Nights",
     "北京 · 大同 · 呼和浩特，长城与草原一线串联", "Beijing · Datong · Hohhot, the Great Wall and grassland", "section-1-1.webp"),
    ("inb-long", "西北五省深度全景12日9晚之旅", "Northwest China In-depth Panoramic 12 Days/9 Nights", "12天9晚", "12 Days / 9 Nights",
     "西安 · 兰州 · 宁夏 · 青海，丝路一路向西", "Xi'an · Lanzhou · Ningxia · Qinghai along the Silk Road", "section-1-2.webp"),
    ("inb-long", "甘青新丝路全景深度13日10晚之旅", "Silk Road In-depth Panoramic 13 Days/10 Nights", "13天10晚", "13 Days / 10 Nights",
     "兰州 · 张掖 · 敦煌 · 乌鲁木齐，河西走廊全程", "Lanzhou · Zhangye · Dunhuang · Urumqi along the Hexi Corridor", "section-1-3.webp"),
    ("inb-long", "川渝云贵西南环线深度10日8晚之旅", "Southwest China Loop In-depth 10 Days/8 Nights", "10天8晚", "10 Days / 8 Nights",
     "成都 · 重庆 · 贵阳 · 昆明，山水与山城连线", "Chengdu · Chongqing · Guiyang · Kunming, landscapes and mountain cities", "section-1-4.webp"),
    ("inb-lux", "中国世遗轻奢巡礼12日10晚", "Luxury Tour of China's World Heritage Sites", "12天10晚", "12 Days / 10 Nights",
     "故宫、兵马俑、桂林、苏州等世界遗产点串联", "Palace, Terracotta Army, Guilin and Suzhou heritage sites lined up", "section-2-1.webp"),
    ("inb-lux", "川滇藏轻奢秘境之旅11日9晚", "Luxury Adventure to the Secret Lands of Sichuan, Yunnan & Tibet", "11天9晚", "11 Days / 9 Nights",
     "川西、滇西北与藏东南，雪山与寺院", "West Sichuan, northwest Yunnan and southeast Tibet, mountains and monasteries", "section-2-2.webp"),
    ("inb-lux", "彩云之南·轻奢深度9日8晚", "Luxury In-depth Tour of Colorful Yunnan", "9天8晚", "9 Days / 8 Nights",
     "昆明 · 大理 · 丽江 · 腾冲，洱海与古镇", "Kunming · Dali · Lijiang · Tengchong, lakes and old towns", "section-2-3.webp"),
    ("inb-lux", "闽粤客家·轻奢文化之旅8日7晚", "Luxury Cultural Tour of Fujian & Guangdong", "8天7晚", "8 Days / 7 Nights",
     "土楼、客家文化与滨海城市", "Tulou tulou, Hakka culture and coastal cities", "section-2-4.webp"),
    ("inb-private", "中国世遗尊享私家团12日10晚", "China World Heritage Premium Private Tour 12 Days/10 Nights", "12天10晚", "12 Days / 10 Nights",
     "全程私家用车，节奏按客人调整", "Private vehicle throughout, pace set to the group", "section-3-1.webp"),
    ("inb-private", "琼岛海岸臻选私家团8日6晚", "Hainan Coast Premium Private Tour 8 Days/6 Nights", "8天6晚", "8 Days / 6 Nights",
     "三亚海湾与雨林，适合外宾休闲度假", "Sanya bays and rainforest, relaxed for inbound guests", "section-3-2.webp"),
    ("inb-private", "桂黔喀斯特奢享私家团8日7晚", "Guangxi-Guizhou Karst Luxury Private Tour 8 Days/7 Nights", "8天7晚", "8 Days / 7 Nights",
     "桂林阳朔、黔东南山水与村寨", "Yangshuo and southeast Guizhou landscapes and villages", "section-3-3.webp"),
    ("inb-private", "山水中国·臻选私家全景团10日8晚", "China's Mountains and Waters · Premium Private Panoramic Tour 10 Days/8 Nights", "10天8晚", "10 Days / 8 Nights",
     "江河、山水与古城连线私家全景", "Rivers, landscapes and ancient towns on a private panoramic tour", "section-3-4.webp"),
    ("inb-local", "故宫长城水镇·非遗京味文化深度体验之旅", "A Cultural Tour of the Palace Museum, Great Wall & Beijing Heritage", "北京本地短线", "Beijing · Day Trip",
     "故宫、长城、古北水镇与京味非遗体验", "Palace Museum, Great Wall, Gubei Water Town and Beijing heritage", "section-5-1.webp"),
    ("inb-local", "故宫古韵邂逅国贸三里屯·非遗潮玩美食全景之旅", "Palace & Sanlitun: Heritage, Pop Mart & Urban Cuisine Tour", "北京本地短线", "Beijing · Day Trip",
     "故宫、三里屯潮流与北京美食文化", "Forbidden City, Sanlitun scene and Beijing food culture", "section-5-2.webp"),
    ("inb-local", "司马台长城古北水镇·都市潮玩非遗美食之旅", "Simatai & Water Town: Culture, Pop Mart & City Delicacies Tour", "北京本地短线", "Beijing · Day Trip",
     "司马台长城、古北水镇与非遗美食", "Simatai Great Wall, Gubei Water Town and local delicacies", "section-5-3.webp"),
]

# 外宾口碑案例: (cn文案, en文案, 图片)
INBOUND_STORIES = [
    ("斯洛文尼亚朋友在故宫合影", "Slovenian friends at the Forbidden City", "section-4-1.webp"),
    ("英国家庭游长城", "British family visits the Great Wall", "section-4-2.webp"),
    ("匈牙利客人品味地道北京菜", "Hungarian guests savor Beijing cuisine", "section-4-3.webp"),
    ("英国爱尔兰游客在苏州园林", "British and Irish tourists in Suzhou gardens", "section-4-4.webp"),
]

INBOUND_GROUPS = [
    ("inb-long", "长线全景", "Long Panorama Tours"),
    ("inb-lux", "轻奢秘境", "Scenic & Leisure"),
    ("inb-private", "尊享私家团", "Premium Private Tours"),
    ("inb-local", "北京本地短线", "Beijing City Tours"),
    ("inb-stories", "外宾口碑", "Guest Stories"),
]

INBOUND_DATA = {
    "zh": dict(
        path="/inbound.html",
        kicker="INBOUND TO CHINA",
        h1="入境游：接待外宾来中国的长线、私家团与本地短行程",
        lead="面向外国访客与在华外籍人士，提供北京、西安、西北、西南、云南、丝路等方向的接待行程；私家小团、全程专车，团期与报价单独核算。电话 13841124431。",
        title="入境游｜外宾来华长线·私家团·北京本地短线路接待-大连逗游旅行网",
        desc="接待外国访客来华：北京长城故宫、丝路、西南山水、云南、世遗线路与私家小团，英文导游、全程专车、行程可定制。电话13841124431。",
        kw="入境游,外宾来华旅游,中国旅游接待,英文导游,私家团,北京长城,西安兵马俑,桂林,云南,丝路旅游",
        meta_tags=["私家小团", "英文接待"],
        adv_head="接待优势",
        adv=[
            ("英文导游", "按客人语言安排导游与讲解。"),
            ("全程专车", "独立用车，不拼外团，行李与行程可控。"),
            ("私家小团", "人数、节奏、住宿标准按需求调整。"),
            ("接待适配", "餐食禁忌、无障碍与老人儿童需求提前沟通。"),
        ],
        faqs=[
            ("可以接待外国访客吗？", "可以。行程与导游语言按客人安排，支持英文接待；小语种可提前沟通协调。"),
            ("外宾来华需要签证吗？", "多数国家公民需提前办理中国签证，我们可协助说明材料清单与流程，具体以驻华使领馆要求为准。"),
            ("可以定制私家团吗？", "可以。按人数、出行日期、兴趣与预算排行程，不走固定拼团路线。"),
            ("团期和价格怎么算？", "入境线路的成团团期与报价单独核算，欢迎电话或微信咨询。"),
        ],
        cta="没看到合适的方向？",
        cta_p="说清人数、日期与兴趣，我们出一版接待方案，不收费。",
        pills=[("/domestic.html", "国内"), ("/outbound.html", "出境"), ("/dalian.html", "大连旅游"), ("/visa.html", "签证服务")],
    ),
    "en": dict(
        path="/en/inbound.html",
        kicker="INBOUND TO CHINA",
        h1="China Tours for International Visitors",
        lead="English-speaking private tours across Beijing, the Silk Road, Southwest China, Yunnan and China's World Heritage sites. Customized by group size, travel dates and budget. Call +86-13841124431.",
        title="China Tours for Foreign Visitors | Private Tours, Beijing Day Trips - Dalian Douyou Travel",
        desc="Inbound China tours for international guests: Beijing, the Great Wall, the Silk Road, Guilin, Yunnan and heritage private tours. English-speaking guides, private vehicles and tailor-made itineraries. Call +86-13841124431.",
        kw="China tour, Beijing tour, Great Wall tour, Silk Road tour, Yunnan, private tour, English guide, inbound tourism China",
        meta_tags=["Private Group", "English Guide"],
        adv_head="Why Travel With Us",
        adv=[
            ("English-speaking guide", "Guide and commentary matched to the guests' language."),
            ("Private vehicle", "Dedicated car throughout, no joining other groups."),
            ("Private group", "Pace, hotels and schedule tailored to your group."),
            ("Adapted service", "Dietary, mobility and senior/child needs arranged in advance."),
        ],
        faqs=[
            ("Do you arrange tours for international visitors?", "Yes. Guides and commentary are arranged in the guests' language; English-speaking tours are available, and other languages can be requested in advance."),
            ("Do foreign visitors need a Chinese visa?", "Most nationalities need a Chinese visa in advance. We can help explain the document checklist; requirements follow the Chinese embassy or consulate."),
            ("Can we book a private tour?", "Yes. The route, pace and hotels are tailored to group size, dates, interests and budget, not a fixed group departure."),
            ("What about dates and pricing?", "Departure dates and quotes are arranged separately; please call or message us."),
        ],
        cta="Don't see a fit for your group?",
        cta_p="Share headcount, dates and interests, and we'll prepare a proposal at no charge.",
        pills=[("/en/inbound.html", "China Tours"), ("/custom.html", "Tailor-Made"), ("/visa.html", "Visa")],
    ),
}


def build_inbound():
    for lang, d in INBOUND_DATA.items():
        en = lang == "en"
        home_name = "Home" if en else "首页"
        ld = [
            {"@context": "https://schema.org", "@type": "BreadcrumbList",
             "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": home_name, "item": BASE + "/"},
                 {"@type": "ListItem", "position": 2, "name": d["h1"], "item": BASE + d["path"]}]},
            {"@context": "https://schema.org", "@type": "CollectionPage",
             "name": d["h1"], "url": BASE + d["path"], "description": d["desc"],
             "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": BASE + "/"}}]
        head = _inbound_head(lang, d["title"], d["desc"], d["kw"], d["path"], ld)

        jump = "".join(
            '<a href="#%s">%s</a>' % (sid, gname_en if en else gname_zh)
            for sid, gname_zh, gname_en in INBOUND_GROUPS)

        blocks = []
        for sid, gname_zh, gname_en in INBOUND_GROUPS:
            gname = gname_en if en else gname_zh
            if sid == "inb-stories":
                cells = []
                for cn, en_txt, img in INBOUND_STORIES:
                    caption = en_txt if en else cn
                    cells.append("""        <article class="card story-card">
          <div class="card-img"><img src="/images/inbound/%s" alt="%s" width="1200" height="800" loading="lazy"></div>
          <h3>%s</h3>
        </article>""" % (img, esc(caption), esc(caption)))
            else:
                cells = []
                for grp, cn, en_txt, days_cn, days_en, route_cn, route_en, img in INBOUND_PRODUCTS:
                    if grp != sid:
                        continue
                    title = en_txt if en else cn
                    days = days_en if en else days_cn
                    route = route_en if en else route_cn
                    metas = "".join("<span>%s</span>" % esc(t) for t in d["meta_tags"])
                    cells.append("""        <article class="card">
          <a class="card-img" href="tel:%s"><img src="/images/inbound/%s" alt="%s" width="1200" height="800" loading="lazy"></a>
          <span class="tag">%s</span>
          <h3>%s</h3>
          <div class="meta">%s</div>
          <ul><li>%s</li></ul>
          <a class="go" href="tel:%s">%s</a>
        </article>""" % (TEL1, img, esc(title), esc(days), esc(title), metas, esc(route), TEL1,
                           "Enquire by phone" if en else "电话咨询"))
            if not cells:
                continue
            blocks.append("""      <section class="region-block" id="%s">
        <div class="region-head"><h2>%s</h2></div>
        <div class="grid">
%s
        </div>
      </section>""" % (sid, esc(gname), "\n".join(cells)))

        adv = "".join('<div class="step"><b>%s</b><p>%s</p></div>' % (esc(a), esc(b)) for a, b in d["adv"])
        blocks.append("""      <section class="region-block" id="inb-why">
        <div class="region-head"><h2>%s</h2></div>
        <div class="steps">%s</div>
      </section>""" % (esc(d["adv_head"]), adv))

        faq_html = "".join(
            '<details class="qa"%s><summary>%s</summary><p>%s</p></details>'
            % (" open" if i == 0 else "", esc(q), esc(a)) for i, (q, a) in enumerate(d["faqs"]))
        pills = "".join('<a href="%s">%s</a>' % (p, n) for p, n in d["pills"])

        body = """<main>
  <section class="cat-hero">
    <div class="wrap">
      <nav class="crumb" aria-label="breadcrumb"><a href="/">%s</a><span>/</span><span class="crumb-cur">%s</span></nav>
      <span class="kicker">%s</span>
      <h1>%s</h1>
      <p class="lead">%s</p>
      <div class="cat-pills">%s</div>
    </div>
  </section>

  <section class="cat-list">
    <div class="wrap">
      <div class="region-jump">%s</div>
%s
    </div>
  </section>

  <section class="cat-guides">
    <div class="wrap">
      <div class="cta-band">
        <div><b>%s</b><p>%s</p></div>
        <div class="cta-actions">
          <a class="btn" href="tel:%s">%s %s</a>
          <a class="btn ghost" href="/custom.html">%s</a>
        </div>
      </div>
      <div class="faq">%s</div>
    </div>
  </section>
</main>""" % (home_name, esc(d["h1"]), esc(d["kicker"]), esc(d["h1"]),
              esc(d["lead"]), pills, jump, "\n".join(blocks),
              esc(d["cta"]), esc(d["cta_p"]), TEL1,
              "Call" if en else "打", TEL1,
              "Tailor-Made" if en else "定制旅行", faq_html)

        page = head + nav_html("inbound", lang) + body + \
            FOOT.format(addr=ADDR, tel1=TEL1, tel2=TEL2, site=SITE_NAME, catlinks=catlinks_html(lang))
        if en:
            page = (page.replace('<div class="brand-name">大连逗游旅行网</div>', '<div class="brand-name">Dalian Douyou Travel</div>')
                        .replace("<b>大连逗游旅行网</b>", "<b>Dalian Douyou Travel</b>")
                        .replace(ADDR, "Room 2302, Block B, Yuanda Mansion, Zhongshan District, Dalian")
                        .replace("<b>联系电话</b>", "<b>Contact</b>")
                        .replace("<b>栏目导航</b>", "<b>Explore</b>")
                        .replace("营业时间 09:00—21:00", "Open 09:00–21:00")
                        .replace("（微信同号）", "(WeChat same number)")
                        .replace("大连本地出行 · 内容持续更新", "Local travel in Dalian · Content updated regularly")
                        .replace(SITE_NAME, "Dalian Douyou Travel")
                        .replace("已复制", "Copied")
                        .replace("请手动复制", "Please copy manually"))
        out_dir = os.path.join(ROOT, "en" if en else ".")
        os.makedirs(out_dir, exist_ok=True)
        open(os.path.join(out_dir, "inbound.html"), "w", encoding="utf-8").write(page)




def build_visa():
    steps = [("签证咨询", "说明目的地、出行日期、人数与户籍地，先确认走哪个领区、需要哪类签证。"),
             ("准备资料", "按清单准备护照、照片、在职或在读证明、财力流水、行程与住宿订单。"),
             ("客服审核", "资料先过一遍再送。缺件、日期不一致、流水不足这类常见退回原因提前改掉。"),
             ("递交资料", "按领区预约送签或代送；需要面签的（美国、部分申根）安排面签培训。"),
             ("等待下签", "出签后第一时间通知，护照可自取或顺丰寄回。")]
    step_html = "".join('<div class="step"><b>%s</b><p>%s</p></div>' % (esc(a), esc(b)) for a, b in steps)

    region_blocks = []
    for name, sid, rows in VISA_REGIONS:
        def _row(r):
            a, bb, cc = r[0], r[1], r[2]
            s = r[3] if len(r) > 3 else ""
            nm = '<a href="/lines/%s.html">%s</a>' % (s, esc(a)) if s else esc(a)
            return '<tr><td>%s</td><td class="n">%s</td><td>%s</td></tr>' % (nm, esc(bb), esc(cc))
        tr = "".join(_row(r) for r in rows)
        region_blocks.append("""      <section class="region-block vreg" id="%s">
        <div class="region-head"><h2>%s签证</h2><span class="region-count">%d 项</span></div>
        <div class="table-wrap"><table class="ptable">
          <thead><tr><th>签证类型</th><th>参考价（元 / 人）</th><th>领区与说明</th></tr></thead>
          <tbody>%s</tbody>
        </table></div>
      </section>""" % (sid, esc(name), len(rows), tr))
    blocks = "\n".join(region_blocks)

    body = """
      <h2>办理流程</h2>
      <div class="steps">%s</div>

      <h2>按洲看签证</h2>
      <p>常办签证按洲归到下面几组，标“询价”的项目没有统一定价，按领区、户籍与出行日期现核。所有价格含资料预审与代送服务，签证费与领区杂费另计。</p>
%s

      <h2>材料清单（通用）</h2>
      <ul class="plain">
        <li>护照原件：有效期需超出回程日期 6 个月以上，至少两页空白签证页。</li>
        <li>证件照：近 6 个月内白底彩照，规格按目的地要求（日本 4.5×4.5，申根 3.5×4.5）。</li>
        <li>身份与关系材料：身份证、户口本、结婚证；未成年人需出生证明与父母同意书。</li>
        <li>在职或在读证明：盖公章的在职证明、营业执照复印件；退休提供退休证。</li>
        <li>财力证明：近 6 个月银行流水，余额与收入匹配；房产、车产作为辅助。</li>
        <li>行程材料：机票与酒店预订单、行程单；申根需覆盖全程的保险。</li>
      </ul>

      <h2>容易被退回的几种情况</h2>
      <ul class="plain">
        <li>流水临时大额存入，看不出稳定收入。</li>
        <li>行程日期与机票、酒店订单对不上。</li>
        <li>在职证明电话打不通，或单位信息与实际不符。</li>
        <li>白本护照首次申请美签、加签，面签回答与材料不一致。</li>
      </ul>
""" % (step_html, blocks)
    faqs = [("签证一定要本人去吗？",
             "送签由我们代送，本人需要到场的情况只有两种：录指纹（申根、英国、加拿大）和面签（美国）。这两项我们负责预约和时间提醒。"),
            ("多久能出签？",
             "日本通常 5—7 个工作日，东南亚 3—5 个工作日，申根 10—15 个工作日，美签面签后一般 5—10 个工作日拿到护照。旺季领区会慢，建议出行前 45 天启动。"),
            ("被拒签了怎么办？",
             "先看拒签信上的理由再决定是否重申。材料问题可以修复，补齐隔一段时间再送；如果是移民倾向判断，换国家或换签证类型更划算。"),
            ("能只做材料审核，我自己去送吗？",
             "可以。单做材料预审按份收费，我们出清单、改材料、核日期，你自己预约送签。")]
    svc_page("/visa.html",
             "全球签证代办｜日本·美国·申根·英国·加拿大·澳新-大连逗游旅行网",
             "大连签证代办：日本单次/三年/五年多次、美国B1/B2、加拿大多次、申根、英国、澳大利亚。材料预审、领区匹配、面签辅导，客服09:00-21:00，电话13841124431。",
             "大连签证代办,日本签证,美国签证,申根签证,英国签证,加拿大多次签证,澳大利亚签证,沈阳领区日本签证,大连出国签证",
             "签证服务 · 大连本地送签", "全球签证：材料预审、领区匹配、面签辅导",
             "签证的难点从来不是填表，是材料逻辑对不对、该走哪个领区、被退回一次要耽误多少天。这三件事我们先做掉。",
             body, faqs)


def build_custom():
    steps = [("说需求", "出行时间、人数与年龄结构、预算区间、想去哪、能接受多长的飞行和每天几点起床。"),
             ("出方案", "48 小时内给两版路线：一版贴着预算走，一版留出升级空间，标清每一项的取舍。"),
             ("核算报价", "机票、酒店、用车、门票、导游分项列出，哪项能省、哪项不建议省写明白。"),
             ("落地对接", "确认后订资源、发行程手册、建服务群，出行期间有人接电话。")]
    step_html = "".join('<div class="step"><b>%s</b><p>%s</p></div>' % (esc(a), esc(b)) for a, b in steps)

    tpl = [("亲子家庭", "孩子 6—12 岁为主：每天只安排一个主项目，留出午休和自由活动；酒店优先选有泳池或近地铁的。"),
           ("带父母出行", "节奏放慢，景点少而精，避免长时间步行与多次换酒店；医疗与保险提前备案。"),
           ("朋友小团", "4—8 人成团，住宿和餐厅按口味选，行程留半天自由活动，不排购物点。"),
           ("公司团队", "团建、奖励旅游、客户答谢：按人数与预算做分档方案，含会务、用车、餐标与发票。")]
    tpl_html = "".join('<div><h3>%s</h3><p>%s</p></div>' % (esc(a), esc(b)) for a, b in tpl)

    body = """
      <h2>定制流程</h2>
      <div class="steps">%s</div>

      <h2>四类常见定制</h2>
      <div class="mtpl">%s</div>

      <h2>报价怎么算</h2>
      <ul class="plain">
        <li>按人核算，机票与酒店按出行日期实时价，报价单标注有效期。</li>
        <li>用车按天计，含油费、过路费与司机食宿，不含超时费。</li>
        <li>导游分中文导游与当地持证导游，小团可选司兼导。</li>
        <li>定制服务费单独列出，不与机票酒店打包，方便你比价。</li>
        <li>签合同、对公对私均可，行程变更按合同条款处理。</li>
      </ul>

      <h2>不做的事</h2>
      <ul class="plain">
        <li>不排购物店，不拿返点补团费。</li>
        <li>不把自由活动写成“推荐自费项目”。</li>
        <li>不隐瞒机票退改规则和酒店取消政策。</li>
      </ul>
""" % (step_html, tpl_html)
    faqs = [("定制比跟团贵多少？",
             "同样天数和档次，定制通常比大团贵 15%—30%，贵在人数少、用车独立、酒店位置好。预算紧可以只定制其中一段，其余走现成线路。"),
            ("多久能出方案？",
             "国内线 24 小时内，出境线 48 小时内。研学、会奖这类需要对接资源的多给两天。"),
            ("可以先看方案再决定吗？",
             "可以。方案和报价免费，确认后再付定金锁资源。"),
            ("几个人才能定制？",
             "2 人起就能做，4—8 人最划算；单人出行也能安排，只是用车成本摊不开。")]
    svc_page("/custom.html",
             "一对一定制旅行｜亲子·带父母·朋友小团·公司团队-大连逗游旅行网",
             "大连定制旅行：亲子家庭、带父母出行、朋友小团、公司团队四类定制。48小时出两版方案，机票酒店用车分项报价，不排购物店。电话13841124431。",
             "大连定制旅行,私人定制旅游,亲子定制游,带父母旅游,小团定制,公司团建定制,大连旅行社定制",
             "定制旅行 · 先预算后路线", "一对一定制：先说预算，再排路线",
             "定制的价值不在“专属”两个字，在于把你不想忍的部分去掉——少换一次酒店、少坐两小时车、少进一个店。",
             body, faqs)


def build_about():
    body = """
      <h2>我们做什么</h2>
      <p>大连逗游旅行网（91ly.cn）从 2011 年开始做大连出发的国内长线与出境游，主线是日韩、东南亚、欧洲、美洲与国内西南西北。团队不大，做的是熟客生意：线路自己走过，报价分项列清楚，出问题有人接电话。</p>

      <h2>服务承诺</h2>
      <ul class="plain">
        <li>报价分项：机票、酒店、用车、门票、导游逐项列出，不打包模糊价。</li>
        <li>不排购物店，不设隐形自费；需要自费的项目提前写明价格。</li>
        <li>签证材料先审后送，缺件与日期冲突在送签前改掉。</li>
        <li>出行期间保持电话畅通，客服时间 09:00—21:00。</li>
        <li>合同、发票齐全，对公对私均可结算。</li>
      </ul>

      <h2>联系与地址</h2>
      <p>电话：<a href="tel:%s">%s</a> / <a href="tel:%s">%s</a>（微信同号）<br>
      微信客服：cyts07 · cytswzm<br>
      客服时间：09:00—21:00<br>
      地址：%s<br>
      网站：new.91ly.cn（本站）· 91ly.cn（主站）</p>

      <h2>关于本站</h2>
      <p>本站是独立运营的线路与攻略站，按目的地整理长尾线路页，与主站互补。线路信息随季节与团期更新，页面价格均为参考价，实际以签合同时的当期报价为准。</p>
""" % (TEL1, TEL1, TEL2, TEL2, ADDR)
    faqs = [("你们是旅行社还是平台？",
             "自己做出境与国内线路的组团社，签证由本地送签团队处理，不转手给第三方平台。"),
            ("可以先加微信问吗？",
             "可以。13841124431、13840984095 都是微信同号，加上直接发需求就行。"),
            ("发票怎么开？",
             "旅游服务费发票，出团前或回团后开均可，需要专票请提前说明。")]
    svc_page("/about.html",
             "关于我们｜大连逗游旅行网 · 2011年起做大连出发的国内与出境游",
             "大连逗游旅行网简介：2011年起运营，主做日韩、东南亚、欧美与国内长线，报价分项、不排购物店、签证先审后送。电话13841124431，地址大连中山区远大大厦B座2302。",
             "大连逗游旅行网,大连旅行社,关于我们,大连出境游,大连签证代办,91ly.cn",
             "关于我们 · 大连", "大连逗游旅行网：线路自己走过，报价分项列清",
             "做了十几年，靠的不是话术，是把该说清楚的事说清楚：多少钱、住哪、走多久、哪些不含。",
             body, faqs)


def build_sitemap():
    urls = [(BASE + "/", "1.0")]
    for key, name, path, _ in CATS:
        urls.append((BASE + path, "0.9"))
    l_slugs = set()
    for d in L:
        if d["slug"] in ("visa", "custom"):
            continue
        l_slugs.add(d["slug"])
        urls.append((BASE + "/lines/%s.html" % d["slug"], "0.8"))
    for _slug, _title in _extras():
        if _slug not in l_slugs and _slug not in ("visa", "custom"):
            urls.append((BASE + "/lines/%s.html" % _slug, "0.8"))
    urls.append((BASE + "/custom.html", "0.8"))
    urls.append((BASE + "/visa.html", "0.9"))
    urls.append((BASE + "/inbound.html", "0.7"))
    urls.append((BASE + "/en/inbound.html", "0.7"))
    urls.append((BASE + "/about.html", "0.6"))
    urls.append((BASE + "/guides.html", "0.8"))
    for g in GUIDES:
        urls.append((BASE + "/guides/%s.html" % g["slug"], "0.7"))
    items = "\n".join(
        "  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>%s</priority>\n  </url>"
        % (u, TODAY, p) for u, p in urls)
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' % items
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(xml)
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(
        "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % BASE)
    return len(urls)


DAYS = {
"switzerland": [
 ("D1","大连—中转—苏黎世","大连出发经北京/上海或中东中转飞苏黎世，全程约 15 小时。","机上","飞机"),
 ("D2","苏黎世","抵达后市区：班霍夫大街、苏黎世老城、林登霍夫山丘、苏黎世湖游船（约 1.5 小时）。","午","苏黎世"),
 ("D3","苏黎世—卢塞恩","驱车约 1 小时到卢塞恩：卡佩尔廊桥、狮子纪念碑、天鹅广场；下午瑞吉山或皮拉图斯山上下（齿轨/缆车）。","早·晚","卢塞恩"),
 ("D4","卢塞恩—因特拉肯","上午铁力士山（360° 旋转缆车、冰川乐园）；下午驱车约 1.5 小时到因特拉肯，何维克街散步。","早·晚","因特拉肯"),
 ("D5","因特拉肯","全天少女峰：齿轨火车到欧洲海拔最高车站，冰宫、斯芬克斯观景台；或改 First 悬崖步道，强度更低。","早","因特拉肯"),
 ("D6","因特拉肯—伯尔尼—蒙特勒","驱车经伯尔尼看老城钟楼与熊苑；午后到蒙特勒：西庸城堡（入内）、拉沃葡萄园梯田。","早·午","蒙特勒/洛桑"),
 ("D7","蒙特勒—采尔马特","上午转车到采尔马特（无燃油车小镇），下午戈尔内格拉特观景台看马特洪峰。","早·晚","采尔马特"),
 ("D8","采尔马特—苏黎世—返程","上午返回苏黎世，视航班时间市区自由活动后送机。","早","飞机")],
"spain-portugal": [
 ("D1","大连—中转—马德里","经北京/上海或中东中转飞马德里，全程约 17—20 小时。","机上","飞机"),
 ("D2","马德里","皇宫（入内）、西班牙广场、格兰维亚大街、伯纳乌球场外观，傍晚太阳门广场。","午·晚","马德里"),
 ("D3","马德里—托莱多—马德里","古城托莱多：大教堂、圣胡安皇家修道院、观景台看全城；返回马德里。","早·午","马德里"),
 ("D4","马德里—塞哥维亚—萨拉曼卡","塞哥维亚罗马水道、阿尔卡萨尔城堡；午后到萨拉曼卡：大学门面、马约尔广场。","早·午","萨拉曼卡"),
 ("D5","萨拉曼卡—波尔图","过境葡萄牙到波尔图：路易一世大桥、杜罗河游船、波特酒窖品酒。","早·晚","波尔图"),
 ("D6","波尔图—里斯本","驱车约 3 小时，途中罗卡角（欧亚大陆最西端）；里斯本贝伦塔、热罗尼莫斯修道院、百年蛋挞店。","早·午","里斯本"),
 ("D7","里斯本—辛特拉—里斯本","辛特拉佩纳宫（入内）、雷加莱拉庄园；下午回里斯本自由逛拜萨区。","早·午","里斯本"),
 ("D8","里斯本—塞维利亚","驱车约 4.5 小时过境西班牙，塞维利亚大教堂、希拉尔达塔、西班牙广场、圣十字区。","早·晚","塞维利亚"),
 ("D9","塞维利亚—龙达—格拉纳达","悬崖小镇龙达：新桥、斗牛场外观；傍晚到格拉纳达。","早·午","格拉纳达"),
 ("D10","格拉纳达","上午阿尔罕布拉宫（含纳塞瑞斯宫，需提前实名预约）；下午阿尔拜辛区看全景。","早","格拉纳达"),
 ("D11","格拉纳达—科尔多瓦—马德里","科尔多瓦清真寺大教堂、百花巷；午后高铁约 2 小时回马德里。","早·午","马德里"),
 ("D12","马德里—返程","上午 Las Rozas 购物村，午后送机、办退税。","早","飞机"),
 ("D13","抵达大连","经中转返回大连。","机上","—")],
"uk-ireland": [
 ("D1","大连—中转—伦敦","经北京/上海或中东中转飞伦敦，全程约 15—17 小时。","机上","飞机"),
 ("D2","伦敦","大英博物馆（含中文讲解器）、白金汉宫卫兵换岗、特拉法加广场、唐人街。","午","伦敦"),
 ("D3","伦敦","伦敦塔与塔桥、泰晤士河游船到格林尼治、本初子午线；傍晚牛津街。","早·午","伦敦"),
 ("D4","伦敦—温莎—牛津","温莎城堡（含国事厅）；午后牛津：基督堂学院、博德利图书馆、叹息桥。","早·午","牛津"),
 ("D5","牛津—科茨沃尔德—曼彻斯特","水上伯顿、拜伯里（阿灵顿排屋）；傍晚到曼彻斯特：老特拉福德外观。","早·晚","曼彻斯特"),
 ("D6","曼彻斯特—湖区—格拉斯哥","温德米尔湖游船、彼得兔博物馆；过境苏格兰到格拉斯哥。","早·午","格拉斯哥"),
 ("D7","格拉斯哥—爱丁堡","爱丁堡城堡（入内）、皇家一英里、王子街、卡尔顿山看落日。","早·午","爱丁堡"),
 ("D8","爱丁堡—渡轮—贝尔法斯特","渡轮过北海峡（约 2.5 小时），巨人之路、卡里克索桥（视天气）。","早·晚","贝尔法斯特"),
 ("D9","贝尔法斯特—都柏林","都柏林城堡、圣三一学院（凯尔经）、健力士酒厂、坦普尔酒吧区。","早·午","都柏林"),
 ("D10","都柏林—返程","宝尔势格庄园、威克洛山地；午后送机。","早","飞机"),
 ("D11","抵达大连","经中转返回大连。","机上","—")],
"greece": [
 ("D1","大连—中转—雅典","经中东或欧洲中转飞雅典，全程约 16 小时。","机上","飞机"),
 ("D2","雅典","卫城（帕特农神庙、伊瑞克提翁少女柱）、卫城博物馆、宪法广场换岗、普拉卡老城。","午·晚","雅典"),
 ("D3","雅典—米克诺斯","早班快船约 3 小时；小威尼斯、卡托米利风车、天堂海滩。","早·晚","米克诺斯"),
 ("D4","米克诺斯—圣托里尼","快船约 2.5 小时；下午伊亚看日落（世界著名日落点，需早占位）。","早","圣托里尼"),
 ("D5","圣托里尼","费拉悬崖步道、红沙滩、皮尔戈斯中世纪村、Santo Wines 酒庄品酒。","早","圣托里尼"),
 ("D6","圣托里尼—雅典","上午自由活动，午后飞回雅典（约 45 分钟）。","早","雅典"),
 ("D7","雅典—德尔斐—雅典","德尔斐阿波罗神庙、雅典娜圣域、考古博物馆，往返约 5 小时车程。","早·午","雅典"),
 ("D8","雅典—返程","上午布拉卡区购物、无名战士纪念碑；午后送机。","早","飞机"),
 ("D9","抵达大连","经中转返回大连。","机上","—")],
"europe-east": [
 ("D1","大连—中转—布拉格","经中东或欧洲中转飞布拉格，全程约 16—18 小时。","机上","飞机"),
 ("D2","布拉格","布拉格城堡、圣维特大教堂、黄金巷；查理大桥、老城广场、天文钟整点报时。","午·晚","布拉格"),
 ("D3","布拉格—卡罗维发利—布拉格","温泉小镇：磨坊温泉长廊、喝温泉、贝赫洛夫卡酒；傍晚返回。","早·午","布拉格"),
 ("D4","布拉格—克鲁姆洛夫","驱车约 3 小时到 CK 小镇：城堡、彩绘塔、伏尔塔瓦河湾观景台。","早·晚","克鲁姆洛夫"),
 ("D5","克鲁姆洛夫—维也纳","驱车约 3 小时，美泉宫（含花园）、国家歌剧院外观、克恩顿大街。","早·午","维也纳"),
 ("D6","维也纳","霍夫堡皇宫、圣斯蒂芬大教堂、百水公寓、普拉特摩天轮。","早·午","维也纳"),
 ("D7","维也纳—布拉迪斯拉发—布达佩斯","斯洛伐克老城、蓝色教堂；傍晚到布达佩斯，多瑙河夜游船。","早·午","布达佩斯"),
 ("D8","布达佩斯","国会大厦（外观或入内含预约）、渔人堡、马加什教堂、英雄广场、塞切尼温泉。","早·午","布达佩斯"),
 ("D9","布达佩斯—萨尔茨堡","驱车约 5 小时（可中途停潘多夫购物村）；萨尔茨堡老城、米拉贝尔花园、莫扎特故居。","早·晚","萨尔茨堡"),
 ("D10","萨尔茨堡—慕尼黑","驱车约 1.5 小时；玛丽恩广场、新市政厅木偶钟、宝马世界、HB 啤酒馆。","早·午","慕尼黑"),
 ("D11","慕尼黑—返程","宁芬堡宫或市区购物；午后送机、办退税。","早","飞机"),
 ("D12","抵达大连","经中转返回大连。","机上","—")],
"nordic": [
 ("D1","大连—中转—哥本哈根","经欧洲中转飞哥本哈根，全程约 15—18 小时。","机上","飞机"),
 ("D2","哥本哈根","小美人鱼、吉菲昂喷泉、新港、阿美琳堡宫换岗、市政厅广场与步行街。","午·晚","哥本哈根"),
 ("D3","哥本哈根—哥德堡—奥斯陆","经厄勒海峡大桥到瑞典哥德堡，午后继续北上到奥斯陆（全天车程较长）。","早·晚","奥斯陆"),
 ("D4","奥斯陆","维格兰雕塑公园、皇宫、阿克斯胡斯城堡、卡尔约翰大街、蒙克美术馆（可选）。","早·午","奥斯陆"),
 ("D5","奥斯陆—峡湾—弗洛姆","驱车到居德旺恩，松恩峡湾游船（纳柔依峡湾段，约 2 小时），转弗洛姆铁路。","早·晚","弗洛姆/峡湾小镇"),
 ("D6","峡湾—卑尔根","上午继续峡湾观景，午后到卑尔根：布吕根木屋群、鱼市、弗洛伊山缆车。","早·午","卑尔根"),
 ("D7","卑尔根—奥斯陆","上午自由活动，午后火车或航班回奥斯陆。","早","奥斯陆"),
 ("D8","奥斯陆—斯德哥尔摩","火车约 5 小时或航班；斯德哥尔摩老城、王宫外观、大广场。","早·晚","斯德哥尔摩"),
 ("D9","斯德哥尔摩—赫尔辛基","瓦萨沉船博物馆、市政厅（诺贝尔晚宴厅）；夜宿诗丽雅/维京游轮，波罗的海过夜。","早·午·晚","游轮"),
 ("D10","赫尔辛基","岩石教堂、西贝柳斯公园、白教堂与参议院广场、南码头市集。","早·午","赫尔辛基"),
 ("D11","赫尔辛基—返程","上午自由活动，午后送机。","早","飞机")],
"serbia": [
 ("D1","大连—中转—贝尔格莱德","经中东或欧洲中转飞贝尔格莱德（塞尔维亚对中国免签，持护照即可）。","机上","飞机"),
 ("D2","贝尔格莱德","卡莱梅格丹城堡、米哈伊洛大公街、共和国广场、圣萨瓦教堂、斯卡达利亚老街晚餐。","午·晚","贝尔格莱德"),
 ("D3","贝尔格莱德—诺维萨德","驱车约 1.5 小时：彼得罗瓦拉丁要塞、自由广场、犹太会堂；傍晚回贝尔格莱德或住诺维萨德。","早·午","诺维萨德"),
 ("D4","诺维萨德—萨拉热窝","驱车约 5 小时过境波黑；萨拉热窝老城巴什查尔希亚、拉丁桥、鸽子广场。","早·晚","萨拉热窝"),
 ("D5","萨拉热窝—莫斯塔尔","上午黄堡看全城；午后到莫斯塔尔：老桥、老城铜匠街、跳桥表演。","早·午","莫斯塔尔"),
 ("D6","莫斯塔尔—杜布罗夫尼克","驱车约 2.5 小时到克罗地亚：杜布罗夫尼克城墙（约 2 公里环走）、老城、缆车看全景。","早·晚","杜布罗夫尼克"),
 ("D7","杜布罗夫尼克—科托尔","过境黑山，科托尔湾峡湾公路、科托尔古城、圣特里芬大教堂。","早·午","科托尔"),
 ("D8","科托尔—贝尔格莱德—返程","上午返回贝尔格莱德（或经蒂瓦特机场），视航班送机。","早","飞机"),
 ("D9","抵达大连","经中转返回大连。","机上","—")],
}

line(slug="aus-nz-cairns-12", group="澳新",
     h1="澳新凯墨十二日：绿岛大堡礁、蓝山与大洋路",
     seo_title="澳新凯墨12日游｜绿岛大堡礁大洋路蓝山-大连逗游旅行网",
     desc="北京集散、大连联运澳新凯墨十二日：凯恩斯绿岛大堡礁出海（玻璃底船或浮潜二选一）、墨尔本大洋路十二使徒岩、悉尼蓝山国家公园与歌剧院、悉尼塔登塔、黄金海岸天堂农庄、罗托鲁瓦怀欧塔普地热世界与爱歌顿牧场，CA 国航一价全含无购物。电话13841124431。",
     kw="澳新凯墨12日游,绿岛大堡礁,大洋路十二使徒岩,蓝山国家公园,天堂农庄,罗托鲁瓦地热,澳新连线",
     img="images/aus-nz-reef.jpg", alt="大堡礁绿岛外礁航拍，澳新凯墨十二日绿岛大堡礁线路",
     lead="这条线走的是“北京进出、中间四段飞机”的澳新环线：悉尼进，奥克兰—布里斯班—凯恩斯—墨尔本一路内陆飞，地面车程被压到最长单程 3 小时，十二天里真正值钱的是三段——绿岛大堡礁出海、大洋路十二使徒岩、罗托鲁瓦的地热与牧场。想一次把澳洲东岸和新西兰北岛都看一遍，又不想天天坐车，这条最合适。",
     chips=["CA 国航北京集散", "大连联运", "绿岛大堡礁出海", "纯玩无购物"],
     days=[],
     notes=["全程四段飞行（悉尼—奥克兰、奥克兰—布里斯班/黄金海岸、布里斯班/黄金海岸—凯恩斯、凯恩斯—墨尔本），跨海与内陆段航班待告，遇季节调整可能改变城市顺序，以出团通知为准。",
            "出海日请自备浴巾、防晒霜、太阳镜与泳衣；浮潜与潜水属高危项目，不在旅行社责任险与赠送意外险承保范围内，请按自身状况谨慎选择。",
            "绿岛遇天气或船公司停航，退还船票款并协商替代方案；船上自助午餐餐品以船公司当日供应为准。",
            "澳洲为 ADS 另纸团签、新西兰为 NZeTA 电子授权，两套材料需分别准备；有澳新拒签史须报名时如实告知。",
            "旺季（春节、暑期）酒店可能调整到邻近城市入住，星级不变；南岛与凯恩斯部分酒店无电梯。",
            "报价含签证费、国际与内陆机票、行程标注门票、全程正餐与司导服务费；不含护照费、单房差、自费项目与个人消费。"],
     faqs=[("十二天跑四个城市会不会太赶？",
            "靠四段飞机压掉长途车程，地面最长一段是墨尔本—大洋路单程约 3 小时，其余都在 2.5 小时内，节奏中等。"),
           ("大堡礁那天必须下水吗？",
            "玻璃底船与浮潜二选一，不下水也能看清珊瑚和热带鱼；船上自助午餐已含，浮潜装备船上提供。"),
           ("大连怎么衔接？",
            "北京集散、可配大连—北京联运：去程当天转 CA173，回程 05:15 落地北京后转联运回大连，联运航班以出票为准。"),
           ("签证要提前多久准备？",
            "ADS 团签加 NZeTA，建议出团前 45 天交齐材料；2027 年 2 月 21 日这班的送签截止以出团通知为准。")])

line(slug="aus-nz-south-north-16", group="澳新",
     h1="澳新凯墨南北岛十六日：米佛峡湾与绿岛大堡礁",
     seo_title="澳新南北岛16日游｜米佛峡湾绿岛大堡礁-大连逗游旅行网",
     desc="北京集散、大连联运澳新凯墨南北岛十六日：悉尼歌剧院入内中文讲解、悉尼塔登塔、蓝山三姊妹峰、凯恩斯绿岛大堡礁出海、黄金海岸天堂农庄与直升飞机、布里斯班城市渡轮、墨尔本大洋路十二使徒岩、新西兰南岛库克山与四大雪山湖泊、米佛峡湾游船、罗托鲁瓦怀欧塔普地热与爱歌顿牧场，CA 国航一价全含无购物。电话13841124431。",
     kw="澳新南北岛16日游,米佛峡湾,绿岛大堡礁,库克山,瓦纳卡湖,罗托鲁瓦地热,澳新连线",
     img="images/aus-nz-queenstown.jpg", alt="皇后镇瓦卡蒂普湖与南阿尔卑斯山，澳新凯墨南北岛十六日线路",
     lead="十六天是澳新的“全景版”：澳洲东岸四城（墨尔本、布里斯班/黄金海岸、凯恩斯、悉尼）串完，再飞新西兰，南岛从基督城一路到皇后镇，米佛峡湾单独留一整天。比十二日多了南岛雪山湖泊那一段和悉尼歌剧院入内讲解，节奏最松的一段是瓦纳卡到皇后镇。",
     chips=["CA 国航北京集散", "大连联运", "米佛峡湾游船", "含 2 晚五星"],
     days=[],
     notes=["全程六段飞行（墨尔本—布里斯班/黄金海岸、黄金海岸—凯恩斯、凯恩斯—悉尼、悉尼—基督城、皇后镇—奥克兰），内陆与跨海段航班待告，可能调整城市顺序。",
            "出海日自备浴巾、防晒霜、太阳镜与泳衣；浮潜与潜水属高危项目，不在旅行社责任险与赠送意外险承保范围。",
            "米佛峡湾遇天气取消游船，退还船票与当日午晚餐共 800 元/人；绿岛停航退还船票款。",
            "南岛第 10 晚住暗夜保护区内三星酒店或公寓，房型偏小、无电梯，属当地常态；升级的 2 晚五星在南岛与北岛各一晚。",
            "澳洲 ADS 另纸团签 + 新西兰 NZeTA，两套材料分别准备；有澳新拒签史须报名时如实告知。",
            "报价含签证费、国际与内陆机票、行程标注门票、全程正餐与司导服务费；不含护照费、单房差、自费项目与个人消费。"],
     faqs=[("十六天和十二日版差在哪？",
            "多了新西兰南岛整段：蒂卡普、库克山、瓦纳卡、皇后镇、米佛峡湾，还把悉尼歌剧院改成入内讲解、黄金海岸加了直升飞机和萤火虫洞。"),
           ("哪几天最累？",
            "第 3 天大洋路单程约 4 小时、第 12 天米佛峡湾往返约 8 小时车程，其余都在 2.5 小时内；两段长途中间都留了休息站。"),
           ("老人小孩合适吗？",
            "合适，全程巴士直达观景台、不安排徒步；直升飞机、浮潜、蹦极属自费且有名额与健康限制，现场预约。"),
           ("大连怎么衔接？",
            "北京集散、可配大连—北京联运：去程当晚集合搭红眼航班，回程 05:00 落地北京后转联运回大连，联运航班以出票为准。")])

line(slug="aus-nz-dolphin-12", group="澳新",
     h1="澳新海豚岛十二日：喂野生海豚、蓝山与大洋路",
     seo_title="澳新海豚岛12日游｜天阁露玛喂海豚-蓝山-大洋路-大连逗游旅行网",
     desc="北京集散、大连联运澳新十二日：天阁露玛海豚岛连住两晚亲手喂野生海豚、墨尔本大洋路十二使徒岩、黄金海岸天堂农庄与5分钟直升飞机、奥克兰罗托鲁瓦爱歌顿牧场与华卡毛利村、悉尼歌剧院与蓝山三姊妹峰、悉尼塔登塔，CA 国航一价全含无购物。电话13841124431。",
     kw="澳新海豚岛12日游,天阁露玛海豚岛,喂野生海豚,墨尔本大洋路,蓝山国家公园,爱歌顿牧场,澳新跟团",
     img="images/aus-nz-dolphin.jpg", alt="天阁露玛海豚岛沙滩游客喂食野生海豚，澳新海豚岛十二日线路",
     lead="这条线的重心不在城市，而在两段“能上手”的体验：天阁露玛海豚岛连住两晚，傍晚在工作人员引领下亲手喂野生海豚；黄金海岸天堂农庄喂袋鼠配 5 分钟直升飞机。中间串墨尔本大洋路、新西兰罗托鲁瓦牧场与地热、悉尼蓝山与悉尼塔，一价全含、不进购物店，十二天不赶。",
     chips=["连住2晚海豚岛", "亲手喂野生海豚", "悉尼塔登塔", "纯玩无购物", "CA 国航北京集散"],
     days=[],
     notes=["天阁露玛海豚岛连住两晚，第 5 天全天自由活动（午晚餐自理），岛上免费项目含网球、沙滩排球、浅海游泳与泳池。",
            "喂食野生海豚受海豚出没与季节影响，多在日落之后进行，时间以度假村当日安排为准；活动可能弄湿膝盖以下衣物，请备毛巾。",
            "跨海与内陆段航班（墨尔本—布里斯班/黄金海岸、布里斯班/黄金海岸—奥克兰、罗托鲁瓦—悉尼）航班待告，遇季节调整可能改变城市顺序，以出团通知为准。",
            "出海与浮潜属高危项目，不在旅行社责任险与赠送意外险承保范围内；自费项目（沙地自行车、直升飞机环岛、四驱车、丛林探险）现场预约。",
            "澳洲为 ADS 另纸团签、新西兰为 NZeTA 电子授权，两套材料需分别准备；有澳新拒签史须报名时如实告知。",
            "报价含签证费、国际与内陆机票、行程标注门票、全程正餐与司导服务费；不含护照费、单房差、自费项目与个人消费。"],
     faqs=[("海豚岛真的能摸到海豚吗？",
            "是喂食不是抚摸：傍晚在栈桥边由工作人员引导投喂野生海豚，海豚自己游过来，不保证数量与时长，但这是天阁露玛的固定项目。"),
           ("自由活动那天会不会无聊？",
            "岛上免费项目够玩一天：网球、羽毛球、沙滩排球、篮球、浅海游泳与泳池；想加项目可自费沙地自行车、直升飞机环岛或四驱车。"),
           ("十二天会不会天天坐车？",
            "靠三段飞行压掉长途：墨尔本—布里斯班、布里斯班—奥克兰、罗托鲁瓦—悉尼，地面最长一段是墨尔本—大洋路单程 200 余公里。"),
           ("大连怎么衔接？",
            "北京集散、可配大连—北京联运：去程当天转 CA165，回程 19:40 落地北京后转联运回大连，联运航班以出票为准。")])

line(slug="tahiti-spirit-12", group="澳新",
     h1="大溪地全景巡游十二日：诺唯真之勇号邮轮",
     seo_title="大溪地邮轮12日｜诺唯真之勇号-波拉波拉-大连逗游旅行网",
     desc="上海起止大溪地十二日邮轮：诺唯真之勇号 9 天 8 夜，巡游帕皮提、茉莉雅岛、库克群岛拉罗汤加、赖阿特阿岛古神庙、波拉波拉岛泻湖并过夜停靠，含全部岸上观光、法属大溪地签证与中文领队。电话13841124431。",
     kw="大溪地邮轮12日,诺唯真之勇号,波拉波拉岛,茉莉雅岛,赖阿特阿岛,南太平洋邮轮,大溪地跟团",
     img="images/tahiti-spirit.jpg", alt="诺唯真之勇号邮轮航行于南太平洋，大溪地全景巡游十二日",
     lead="九天八夜住在船上，把南太平洋最出名的几座岛一次走完：茉莉雅岛的库克湾与奥普诺胡湾、库克群岛的拉罗汤加、波利尼西亚古神庙所在的赖阿特阿，最后在波拉波拉泻湖里过夜停靠，第二天再环岛一圈才走。岸上观光全含，中文领队随船，不用自己排船票和接驳。",
     chips=["9天8夜邮轮", "波拉波拉过夜停靠", "岸上观光全含", "上海起止", "中文领队"],
     days=[],
     notes=["含诺唯真之勇号 9 天 8 夜船票（双人间）、法属大溪地签证、上海—东京—帕皮提往返国际机票、全部岸上观光、中文领队与邮轮服务费。",
            "邮轮岸上观光由船方组织拼团，可能与不同国家游客同车，领队提供有限翻译；到港离港时间受天气影响，以邮轮每日公布为准。",
            "波拉波拉为过夜停靠（D9 07:00 靠港、D10 17:00 离港），泻湖游船与环岛游分两天安排，行程顺序以船方当日通知为准。",
            "预订即交 25000 元/人订金保留舱位，出发前 121 日付清全款；出发前 120—61 日取消按阳台舱 25000 元/人、内舱 21500 元/人计损失。",
            "不接受未满 12 个月婴儿与孕期满 24 周孕妇；70 岁以上需 3 个月内三甲医院健康证明并有家属陪同；单人报名需补单房差、不拼房。",
            "报价不含护照费、邮轮收费餐厅与付费娱乐、洗衣通讯等私人消费、单房差与个人消费。"],
     faqs=[("这条线为什么从上海走东京转机？",
            "大溪地只有经东京（TN87/TN88）或奥克兰中转的常规航线，上海—东京段用 MU523/MU522，转机时间留在白天，去程当天到帕皮提是上午。"),
           ("不会游泳能玩泻湖吗？",
            "能。波拉波拉与茉莉雅的岸上观光都是坐船看泻湖加浅滩戏水，浮潜安排在合适海域、可不下水；船上备有救生衣。"),
           ("九天八夜在船上会不会闷？",
            "靠港日占 4 天（茉莉雅、拉罗汤加、赖阿特阿、波拉波拉两天），海上巡游只有 2 天，其余是登船日与离船日；船上餐食与剧场演出免费。"),
           ("签证怎么办？",
            "法属大溪地签证由我社统一送，需提供护照、照片、在职与资产材料；持有效申根多次签证可简化，具体以出团通知的材料清单为准。")])

line(slug="aus-nz-tasmania-25", group="澳新",
     h1="澳新南北岛+塔斯马尼亚二十五日：大堡礁、摇篮山与米佛峡湾",
     seo_title="澳新塔斯马尼亚25日游｜大堡礁-摇篮山-米佛峡湾-大连逗游旅行网",
     desc="北京集散、大连联运澳新二十五日全景：悉尼歌剧院入内中文讲解、蓝山缆车、凯恩斯绿岛大堡礁、黄金海岸天堂农庄与直升飞机、塔斯马尼亚霍巴特摇篮山亚瑟港出海、墨尔本大洋路、新西兰南岛冰川米佛峡湾、北岛萤火虫洞与霍比屯，网评4-5星含全餐。电话13841124431。",
     kw="澳新25日游,塔斯马尼亚旅游,摇篮山国家公园,绿岛大堡礁,米佛峡湾,霍比屯,亚瑟港,澳新全景",
     img="images/aus-nz-tasmania.jpg", alt="惠灵顿山日落俯瞰霍巴特与德文特河口，澳新塔斯马尼亚二十五日线路",
     lead="二十五天是澳新的“全都要”版本：澳洲东岸四城加塔斯马尼亚环岛，再飞新西兰从南岛冰川一路到北岛萤火虫洞。真正拉开差距的是塔州那四天——霍巴特出城看四大奇观与亚瑟港、坐船出海看海崖海豹，再上摇篮山看鸽子湖倒影。全程网评 4—5 星、含全餐，最长的一段车程是墨尔本到大洋路单程 4 小时。",
     chips=["25日全景", "塔斯马尼亚环岛", "绿岛大堡礁+米佛峡湾", "歌剧院入内", "含全餐"],
     days=[],
     notes=["全程九段飞行（悉尼—凯恩斯、凯恩斯—布里斯班/黄金海岸、布里斯班/黄金海岸—霍巴特、朗塞斯顿—墨尔本、墨尔本—基督城、基督城—奥克兰、奥克兰—北京等），内陆与跨海段航班待告，可能调整城市顺序。",
            "塔斯马尼亚出海游船每日航线视天气与海况调整；海豹、海豚、企鹅等野生动物出没无固定规律，能否看到有概率。",
            "米佛峡湾遇天气取消游船，退还船票与当日午晚餐共 800 元/人；冰川探索只在冰川边沿步行，不上冰面。",
            "第 20 晚住蒂卡普暗夜保护区内三星酒店或公寓，房型偏小、多无电梯，属当地常态；澳东海岸城市升级 5 星。",
            "澳洲 ADS 另纸团签 + 新西兰 NZeTA，两套材料分别准备；有澳新拒签史须报名时如实告知。",
            "报价含签证费、国际与内陆机票、行程标注门票、全程正餐与司导服务费；不含护照费、单房差、自费项目与个人消费。"],
     faqs=[("二十五天是不是太长？",
            "长在塔州和新西兰南岛：澳洲东岸 7 天、塔州 4 天、墨尔本 2 天、新西兰南岛 8 天、北岛 3 天，中间靠飞行衔接，不是天天赶路。"),
           ("塔斯马尼亚那几天累不累？",
            "第 9 天最满：四大奇观加亚瑟港再加 3 小时出海，其余每天 2—4 小时车程；摇篮山与鸽子湖都是下车即到的观景步道。"),
           ("和十六日版差在哪？",
            "多了塔斯马尼亚整段（霍巴特、亚瑟港、比舍诺、摇篮山、朗塞斯顿）、米佛峡湾、冰川与暗夜保护区，还把歌剧院改成入内讲解、黄金海岸含直升飞机。"),
           ("老人小孩合适吗？",
            "合适，全程巴士直达观景台、不安排长徒步；直升飞机、出海、观星属自费或受天气限制，现场预约，按自身状况选择。")])

line(slug="aus-east-five-cities-12", group="澳新",
     h1="澳洲东部五城十二日：悉尼歌剧院・绿岛大堡礁・大洋路",
     seo_title="澳洲东部五城12日游｜悉尼歌剧院入内-绿岛大堡礁-大洋路-大连逗游旅行网",
     desc="广州起止澳洲东部五城十二日：布里斯班、黄金海岸、凯恩斯、墨尔本、悉尼一线串起，悉尼歌剧院入内中文讲解、绿岛大堡礁出海、大洋路十二门徒、蓝山国家公园、天堂农庄抱考拉，CZ 南航直飞、网评四星、含全餐。电话13841124431。",
     kw="澳洲东部五城12日,悉尼歌剧院入内,绿岛大堡礁,大洋路十二门徒,蓝山国家公园,黄金海岸,凯恩斯跟团",
     img="images/australia-apollo.jpg", alt="大洋路阿波罗湾海岸线，澳洲东部五城十二日线路",
     lead="十二天走东部五城，顺序是布里斯班落地、黄金海岸住两晚、飞凯恩斯看大堡礁、再飞墨尔本走大洋路、最后悉尼收尾。这条线的价值在于把“城市”和“自然”各占一半：歌剧院是入内讲解、不是门口拍照；大堡礁上绿岛、坐玻璃底船看珊瑚；大洋路走完整段十二门徒。南航直飞，不用中途转机折腾。",
     chips=["悉尼歌剧院入内", "绿岛大堡礁出海", "大洋路十二门徒", "纯玩无购物", "CZ 南航广州起止"],
     days=MIG["aus-east-five-cities-12"]["days"],
     notes=["广州起止，CZ 南航直飞；可配联运，联运段以出票为准，需自行预留中转时间。",
            "悉尼歌剧院为入内参观含中文讲解，入内时段由场馆统一安排，遇演出或维护可能调整。",
            "绿岛大堡礁出海受风浪影响，船公司有权调整或取消；浮潜、深潜属自费高危项目，不在赠送保险承保范围内。",
            "大洋路当天往返车程较长（单程约 200 余公里），晕车者请提前备药。",
            "澳洲 ADS 团体另纸签证，需整团进出；有拒签史须报名时如实告知。",
            "报价含国际与内陆机票、签证费、行程门票、全程正餐与酒店；不含司导服务费、单房差、自费项目与个人消费。"],
     faqs=[("十二天走五城会不会太赶？",
            "不会跑回头路：布里斯班进、悉尼出，中间两段内陆飞行压掉长途，单日最长车程是大洋路单程 200 余公里。"),
           ("歌剧院是入内还是只看外观？",
            "入内，含中文讲解，走大厅与音乐厅外围；遇演出封场会改为外观加讲解，差额现退。"),
           ("大堡礁一定看得到珊瑚吗？",
            "绿岛是内堡礁岛屿，玻璃底船与栈桥浮潜都能看到珊瑚和鱼群；出海受风浪影响时以船公司安排为准。"),
           ("签证和机票怎么算？",
            "报价含 ADS 团体另纸签证与全程机票；自备有效澳签可退签证费，具体金额以出团通知为准。")])

line(slug="aus-cairns-melbourne-sydney-12", group="澳新",
     h1="澳洲凯恩斯・墨尔本・悉尼十二日：大堡礁与蓝山",
     seo_title="澳洲凯恩斯墨尔本悉尼12日游｜绿岛大堡礁-大洋路-蓝山-大连逗游旅行网",
     desc="北京集散、国航直飞澳洲十二日：凯恩斯绿岛大堡礁出海、库兰达热带雨林、墨尔本大洋路十二门徒、悉尼歌剧院与悉尼大学、蓝山国家公园三姊妹峰，网评四至五星酒店、含全餐，可配各地联运。电话13841124431。",
     kw="澳洲凯恩斯12日,绿岛大堡礁,库兰达雨林,大洋路十二门徒,蓝山国家公园,悉尼大学,澳洲跟团",
     img="images/aus-nz-reef.jpg", alt="绿岛大堡礁外礁航拍，澳洲凯恩斯墨尔本悉尼十二日线路",
     lead="这条是三城十二天，节奏偏慢：凯恩斯住三晚把大堡礁和库兰达雨林都做透，墨尔本两晚走大洋路，悉尼四晚含蓝山与市区。国航北京直飞，含各地联运，适合不想频繁换酒店、又想一次看全大堡礁和歌剧院的人。",
     chips=["绿岛大堡礁", "库兰达雨林", "蓝山三姊妹峰", "国航北京集散", "含各地联运"],
     days=MIG["aus-cairns-melbourne-sydney-12"]["days"],
     notes=["北京集散，CA 国航直飞；含各地联运，联运航班与衔接时间以出票为准。",
            "绿岛大堡礁出海受天气影响，遇风浪取消按船公司政策退费；浮潜等水上项目为自费，需签免责声明。",
            "库兰达雨林缆车与观光火车按当日班次安排，遇检修改为巴士接驳。",
            "蓝山国家公园以观景台俯瞰三姊妹峰为主，步道湿滑时请穿防滑鞋。",
            "澳洲 ADS 团体另纸签证，需整团进出；有拒签史须报名时如实告知。",
            "报价含国际与内陆机票、签证费、行程门票、全程正餐与酒店；不含司乘服务费、单房差、自费项目与个人消费。"],
     faqs=[("凯恩斯住三晚是不是多了？",
            "不多。大堡礁出海一整天、库兰达雨林半天到一天，剩下半天缓冲天气，比住两晚更稳。"),
           ("这条线含大洋路吗？",
            "含，墨尔本段安排大洋路十二使徒岩，单程约 200 余公里，当天往返。"),
           ("蓝山要走路吗？",
            "以观景台俯瞰为主，不安排长徒步；三姊妹峰观景台步行 5 分钟即到。"),
           ("联运怎么衔接？",
            "各地—北京联运由我社统一出票，去程当日转国际段，回程落地北京后转联运；具体航班以出票短信为准。")])


for _s, _v in list(VISAV7.items()) + list(VISAV6.items()):
    line(slug=_s, group="签证服务",
         h1=_v["h1"], seo_title=_v["seo"], desc=_v["desc"], kw=_v["kw"],
         img="images/visa.jpg", alt=_v["h1"] + "办理说明",
         lead=_v["lead"], chips=_v["chips"], days=[], rhythm=_v["rows"],
         notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in VISAV5.items():
    line(slug=_s, group="签证服务",
         h1=_v["h1"], seo_title=_v["seo"], desc=_v["desc"], kw=_v["kw"],
         img="images/visa.jpg", alt=_v["h1"] + "办理说明",
         lead=_v["lead"], chips=_v["chips"], days=[], rhythm=_v["rows"],
         notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in VISAV4.items():
    line(slug=_s, group="签证服务",
         h1=_v["h1"], seo_title=_v["seo"], desc=_v["desc"], kw=_v["kw"],
         img="images/visa.jpg", alt=_v["h1"] + "办理说明",
         lead=_v["lead"], chips=_v["chips"], days=[], rhythm=_v["rows"],
         notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in VISAV3.items():
    line(slug=_s, group="签证服务",
         h1=_v["h1"], seo_title=_v["seo"], desc=_v["desc"], kw=_v["kw"],
         img="images/visa.jpg", alt=_v["h1"] + "办理说明",
         lead=_v["lead"], chips=_v["chips"], days=[], rhythm=_v["rows"],
         notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in VISAV2.items():
    line(slug=_s, group="签证服务",
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=[], rhythm=_v["rhythm"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG4.items():
    line(slug=_s, group="签证服务",
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=[], rhythm=_v["rhythm"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG3.items():
    line(slug=_s, group="澳新",
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=[], rhythm=_v["rhythm"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG23.items():
    line(slug=_s, group=_v["grp"], kind=_v.get("kind", "europe"),
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG24.items():
    line(slug=_s, group=_v["grp"], kind=_v.get("kind", "europe"),
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG25.items():
    line(slug=_s, group=_v["grp"], kind=_v.get("kind", "europe"),
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG26.items():
    line(slug=_s, group=_v["grp"], kind=_v.get("kind", "europe"),
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIGAM.items():
    line(slug=_s, group=_v["grp"], kind=_v.get("kind", "america"),
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG22.items():
    line(slug=_s, group=_v["grp"], kind=_v.get("kind", "europe"),
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG20.items():
    line(slug=_s, group=_v["grp"], kind=_v.get("kind", "europe"),
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG19.items():
    line(slug=_s, group=_v["grp"], kind=_v.get("kind", "asia"),
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG18.items():
    line(slug=_s, group=_v["grp"], kind=_v.get("kind", "asia"),
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG17.items():
    line(slug=_s, group=_v["grp"], kind=_v.get("kind", "europe"),
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG16.items():
    line(slug=_s, group=_v["grp"], kind=_v.get("kind", "europe"),
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG15.items():
    line(slug=_s, group=_v["grp"], kind=_v.get("kind", "europe"),
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG14.items():
    line(slug=_s, group=_v["grp"], kind=_v.get("kind", "europe"),
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG13.items():
    line(slug=_s, group=_v["grp"], kind=_v.get("kind", "europe"),
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG12.items():
    line(slug=_s, group=_v["grp"], kind=_v.get("kind", "europe"),
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG11.items():
    line(slug=_s, group=_v["grp"], kind=_v.get("kind", "europe"),
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG10.items():
    line(slug=_s, group=_v["grp"], kind="europe",
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG9.items():
    line(slug=_s, group=_v["grp"],
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG8.items():
    line(slug=_s, group=_v["grp"],
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG7.items():
    line(slug=_s, group=_v["grp"],
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG6.items():
    line(slug=_s, group="欧美远途",
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _s, _v in MIG5.items():
    line(slug=_s, group="澳新",
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"], **({"kind": _v["kind"]} if "kind" in _v else {}))

for _s, _v in MIG2.items():
    line(slug=_s, group="澳新",
         h1=_v["h1"], seo_title=_v["seo_title"], desc=_v["desc"], kw=_v["kw"],
         img=_v["img"], alt=_v["alt"], lead=_v["lead"], chips=_v["chips"],
         days=_v["days"], notes=_v["notes"], faqs=_v["faqs"])

for _d in L:
    if _d["slug"] in DAYS:
        _d["days"] = DAYS[_d["slug"]]


# ---------------- 大连联运口径统一 ----------------
# 对外出发地统一口径：标签/导语写「大连起止」，真实集合城市与航班保留在行程正文
_DEP_CARRIER = (r'(?:国航|东航MU|东航|加航AC|加航|大韩航空|大韩|海航HU|海航|海南航空|'
                r'埃塞俄比亚航空|塞俄比亚航空|比亚航空ET|比亚ET|吉祥HO|吉祥|NZ新西兰航空|'
                r'新西兰航空|川航|MU|CA|HO|AC|ET|HU|NZ)?')
_DEP_CITY = r'(北京|上海浦东|上海|成都天府|成都|深圳宝安|深圳|广州|武汉|长沙|大连)'
_DEP_SUFF = r'(集散|出境|直飞往返|直飞|往返|出发|起止|联运(?:（[^）]*）)?)'
_DEP_TAIL = r'(?:[^\s，。；｜（）]{0,6}(?:往返|直飞))?'
_DEP_RE = re.compile(_DEP_CARRIER + _DEP_CITY + _DEP_SUFF + _DEP_TAIL)


def _dep_norm(s):
    """把导语里的外地集散短语归一为「大连起止」，航班编号与目的地不动。"""
    if not s:
        return s
    # 多城市连写集散（如「全国联运广州长沙集散」「广州长沙集散」）整体归一
    s = re.sub(r'全国联运?(?:北京|上海|成都|深圳|广州|武汉|长沙){2,4}集散', '大连起止', s)
    s = _DEP_RE.sub('大连起止', s)
    # 合并连续重复的「大连起止」（同一句被两个规则各命中一次）
    while re.search(r'大连起止[\s·，、]*大连起止', s):
        s = re.sub(r'大连起止[\s·，、]*大连起止', '大连起止', s)
    # 去掉大连起止前残留的孤立航司字母（如 ET大连起止 → 大连起止）
    s = re.sub(r'[A-Z]{2,4}大连起止', '大连起止', s)
    # 清掉「X经大连起止」残留的城市经（如 上海经大连起止 → 大连起止）
    s = re.sub(r'(?:北京|上海|成都|深圳|广州|武汉)经大连起止', '大连起止', s)
    # 导语里的全国联运碎片（团期表/正文不走此函数）
    s = s.replace('含全国联运与', '含')
    s = re.sub(r'(?:支持|含)全国(?:城市)?联运', '', s)
    # 清掉句尾孤立的航司残片（如 「，MU 东航。」）
    s = re.sub(r'，\s*(?:[A-Z]{2}\s*)?(?:东航|国航|海航|加航|大韩航空|大韩|海南航空|新西兰航空|埃塞俄比亚航空|吉祥|川航|新西兰)。', '。', s)
    # 「大连起止飞旧金山」读起来生硬，补顿号断开
    s = s.replace('大连起止飞', '大连起止，飞')
    # 清理空括号与多余标点
    s = re.sub(r'（\s*）', '', s)
    s = re.sub(r'（\s*，', '（', s)
    s = re.sub(r'，\s*）', '）', s)
    s = re.sub(r'[，,、]\s*[，,、]', '，', s)
    s = re.sub(r'[，,、]\s*：', '：', s)
    return s


def _fix_chip(c):
    c = (c or "").strip()
    if "（" in c and c.count("（") > c.count("）"):
        c = c[:c.rfind("（")].rstrip(" ·，、")
    c = c.rstrip(" ·，、")
    return c


def _dep_chip(c):
    """标签 chip：含集散/联运的直接归一为「大连起止」。"""
    c = _fix_chip(c)
    if not c:
        return c
    if "集散" in c or "联运" in c or "中转" in c or ("出境" in c and any(x in c for x in ("北京", "上海", "成都", "深圳", "广州", "武汉"))):
        return "大连起止"
    return _dep_norm(c)


def apply_lianyun():
    """对外出发地统一「大连起止」；行程正文保留原始单城市与航班，不插中转段。"""
    for d in L:
        if d["slug"] in ("visa", "custom"):
            continue
        d["lead"] = _dep_norm(d.get("lead"))
        d["desc"] = _dep_norm(d.get("desc"))
        d["kw"] = _dep_norm(d.get("kw"))
        seen, out = set(), []
        for c in d.get("chips", []):
            x = _dep_chip(c)
            if x and x not in seen:
                seen.add(x)
                out.append(x)
        d["chips"] = out


if __name__ == "__main__":
    apply_lianyun()
    for d in L:
        build_line(d)
    build_index()
    for key, name, path, _ in CATS:
        build_cat(key)
    build_guides()
    build_inbound()
    build_visa()
    build_custom()
    build_about()
    build_404()
    n = build_sitemap()
    print("lines:", len(L), "cats:", len(CATS), "guides:", len(GUIDES), "sitemap urls:", n)
