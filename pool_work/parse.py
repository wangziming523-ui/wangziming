# -*- coding: utf-8 -*-
"""把 4470 行程单池（snippet.html + SEO.json）解析成结构化数据，先出核对报告，不直接改线上。"""
import os, re, json, html, glob

D = "/home/user/Doubao/chats/4470295767270914"
OUT = "/home/user/Doubao/chats/38454935084128770/repo/pool_work/pool_data.json"

# 关键词 -> (slug, group, kind)  顺序敏感：先判美洲/细分，再欧洲
AMER = ["美国", "美东", "美西", "美墨", "美加", "加拿大", "温哥华", "黄刀", "班夫", "落基",
        "魁北克", "蒙特利尔", "多伦多", "冰原", "贾斯珀", "优鹤", "库特尼", "汤卜朗", "登山者",
        "黄石", "大峡谷", "羚羊", "马蹄湾", "加州", "一号公路", "纽约", "洛杉矶", "旧金山",
        "华盛顿", "费城", "波士顿", "圣地亚哥", "拉斯维加斯", "大瀑布", "尼亚加拉", "锡安",
        "布莱斯", "拱门", "峡谷地", "纪念碑谷", "大提顿", "大棱镜", "夏威夷", "阿拉斯加",
        "墨西哥", "古巴", "巴拿马", "哥斯达黎加", "中美", "加勒比", "牙买加", "多米尼加",
        "巴哈马", "伯利兹", "洪都拉斯", "库拉索", "阿鲁巴", "巴西", "阿根廷", "智利", "秘鲁",
        "乌拉圭", "马丘比丘", "伊瓜苏", "复活节岛", "莫雷诺", "火地岛", "纳斯卡", "百内",
        "的的喀喀", "亚马逊", "耶稣山", "南美"]
EURO = ["法瑞意", "法国", "意大利", "瑞士", "德国", "德法瑞意", "新天鹅堡", "少女峰", "贡多拉",
        "米兰", "罗马", "威尼斯", "佛罗伦萨", "巴黎", "摩纳哥", "尼斯", "戛纳", "普罗旺斯",
        "科尔马", "五渔村", "西西里", "马耳他", "西葡", "西班牙", "葡萄牙", "马德里", "巴塞罗那",
        "里斯本", "波尔图", "罗卡角", "龙达", "塞维利亚", "阿尔罕布拉", "圣家堂", "奎尔", "巴特罗",
        "弗拉明戈", "佛拉明戈", "达利", "托莱多", "埃武拉", "东欧", "奥捷匈", "奥地利", "捷克",
        "匈牙利", "布拉格", "布达佩斯", "维也纳", "萨尔茨堡", "哈尔施塔特", "克鲁姆洛夫",
        "塞尔维亚", "巴尔干", "克罗地亚", "斯洛文尼亚", "波黑", "黑山", "希腊", "圣托里尼",
        "雅典", "俄罗斯", "莫斯科", "圣彼得堡", "贝加尔湖", "北欧", "挪威", "瑞典", "芬兰",
        "冰岛", "峡湾", "英国", "英伦", "伦敦", "爱丁堡", "温莎", "牛津", "剑桥", "巨石阵",
        "大英博物馆", "都柏林", "爱尔兰", "威尔士", "苏格兰", "高地", "尼斯湖", "巨人堤", "莫赫",
        "古堡", "城堡"]
AFR = ["南非", "克鲁格", "摩洛哥", "突尼斯", "肯尼亚", "非洲"]
ME = ["土耳其", "埃及", "中东"]
CAUC = ["高加索", "格鲁吉亚", "亚美尼亚", "阿塞拜疆", "第比利斯", "埃里温", "巴库",
        "舍基", "西格纳吉", "卡兹别吉", "塞凡湖", "姆茨赫塔", "戈布斯坦"]

def group_of(name, title):
    s = name + title
    if any(k in s for k in AMER): return "欧美远途", "america"
    if any(k in s for k in AFR): return "非洲", "africa"
    if "希腊" in s: return "欧美远途", "europe"
    if any(k in s for k in CAUC): return "高加索", "caucasus"
    me_hit = [k for k in ME if k in s and not (k == "土耳其" and "土耳其航空" in s)]
    if me_hit: return "中东非", "middleeast"
    if any(k in s for k in EURO): return "欧美远途", "europe"
    return "待定", "dalian"

# 手工 slug 映射（目录名 -> slug）
SLUG = {
    "一生必游八大名城14": "usa-famous-14", "东游西逛14": "usa-park-14", "初见美利坚16": "usa-coast-16",
    "十全十美黄石17": "usa-yellowstone-17", "夏威夷三岛8日": "hawaii-three-island-8",
    "纯正东部魅力10日": "usa-east-10", "经典名城13日CA": "usa-famous-13", "经典名城13日CX": "usa-famous-13",
    "经典名城13日MU": "usa-famous-13", "经典名城14日": "usa-famous-14", "美东13日": "usa-east-13",
    "黄石七大公园17": "usa-yellowstone-parks-17", "黄石五大公园18日": "usa-yellowstone-18",
    "加拿大东西海岸12日": "canada-12", "加拿大东西海岸13日": "canada-13", "加拿大五大公园16日": "canada-parks-16",
    "加拿大冰川巡礼15日": "canada-glacier-15", "加拿大四大公园13日": "canada-parks-13",
    "加拿大登山者号列车16日": "canada-train-16", "加拿大赏枫13日": "canada-fall-13", "温哥华落基山9日": "canada-vancouver-9",
    "美加墨三国20日": "usca-mexico-20", "美加深度27日": "usca-27", "黄刀镇极光9日": "canada-yellowknife-9",
    "中美八国24日": "centralamerica-24", "加勒比邮轮26天": "caribbean-cruise-26", "墨西哥中美四国17日": "mexico-central-17",
    "美墨双国19日": "us-mexico-19", "南美五国17日": "southamerica-17", "南美五国24日": "southamerica-24",
    "南美五国27日": "southamerica-27", "南美五国30日": "southamerica-30", "巴西一地12天": "brazil-12",
    "巴西阿根廷12天": "brazil-argentina-12",
    "优享德法瑞意12日": "de-fr-ch-it-12", "博物馆巡游德法瑞意13日": "museum-fr-ch-it-13",
    "博物馆巡游意深13日": "museum-it-13", "巅峰荣耀德法瑞意13日": "fr-ch-it-13", "德国全境15日": "germany-15",
    "星辰瑞历法瑞意13日": "switzerland-fr-it-13", "法国一地10日": "france-10", "法瑞意13日": "fr-ch-it-13b",
    "法瑞意14日五星": "fr-ch-it-14", "南意西西里马耳他15日": "italy-sicily-malta-15", "南意西西里马耳他16日": "italy-sicily-malta-16",
    "尊品意大利西西里16日": "italy-sicily-16", "意北情书10日": "italy-north-10",
    "优享西葡12日": "sp-port-12", "优享西葡13日": "sp-port-13", "尊品西葡12日": "sp-port-12b",
    "尊品西葡13日": "sp-port-13b", "弗拉明戈14日": "sp-port-flamenco-14", "弗拉明戈西葡13日": "sp-port-flamenco-13",
    "摩西葡14日": "sp-port-morocco-14", "摩西葡摩洛哥15日": "sp-port-morocco-15", "西班牙一地10日": "spain-10",
    "西葡16日": "sp-port-16", "西葡深度16天": "sp-port-deep-16", "超值西葡12日": "sp-port-12c",
    "达人西葡13日": "sp-port-13c", "阳光花海西葡12日": "sp-port-12d",
    "东欧12日": "europe-east-12", "尊品奥捷匈10日": "czech-at-hu-10", "巴尔干五国14日": "balkan-14",
    "春节超值奥捷匈10日": "czech-at-hu-10b", "特惠东欧五国10日": "east-europe-10", "金牌东欧奥捷匈12日": "czech-at-hu-12",
    "金牌东欧温泉五国12日": "east-europe-spa-12", "俄罗斯13日": "russia-13",
    "星耀英国12日": "uk-12", "璀璨英伦英国10日": "uk-10", "英国博物馆巡礼12日": "uk-museum-12",
    "英伦欧陆16日": "uk-europe-16", "英爱威尔士高地16日": "uk-ireland-wales-16",
    "古堡12日": "castle-12", "古堡13日": "castle-13", "繁花13日": "fanhua-13",
    "希腊土耳其15日": "greece-turkey-15", "法瑞12日": "france-swiss-12", "荷比德12日": "nl-be-de-12",
    "土耳其环线10日": "turkey-10", "摩尔曼斯克极光8日": "russia-murmansk-8",
    "高加索三国14日": "caucasus-3-11",
}

# 新站已有、直接去重跳过
SKIP = {"冰岛一地10日": "iceland", "希腊12日": "greece"}

def clean(x):
    return html.unescape(re.sub(r"<[^>]+>", " ", x or "")).strip()

def parse_snippet(t):
    h2 = re.search(r"<h2>(.*?)</h2>", t, re.S)
    sub = re.search(r'<div class="sub">(.*?)</div>', t, re.S)
    price = re.search(r'<span class="p">(.*?)</span>', t, re.S)
    info = {}
    for m in re.finditer(r"<div>([^：:]+)：<b>(.*?)</b></div>", t, re.S):
        info[clean(m.group(1))] = clean(m.group(2))
    rec = [clean(x) for x in re.findall(r"<li>(.*?)</li>", t.split('dy-rec')[1], re.S)] if 'dy-rec' in t else []
    days = []
    for blk in re.split(r'(?=<div class="dy-day">)', t):
        if 'class="dy-day"' not in blk: continue
        no = re.search(r'class="d">(.*?)</span>', blk)
        ttl = re.search(r'class="ttl">(.*?)</div>', blk)
        meta = re.search(r'class="meta">(.*?)</div>', blk)
        desc = re.search(r'class="desc">(.*?)</div>', blk)
        if no and desc:
            days.append({"no": clean(no.group(1)), "city": clean(ttl.group(1)) if ttl else "",
                         "meta": clean(meta.group(1)) if meta else "", "desc": clean(desc.group(1))})
    inc = [clean(x) for x in re.findall(r"<li>(.*?)</li>", re.search(r'panel inc">(.*?)</div>\s*(?=<div class="panel|$)', t, re.S).group(1), re.S)] if re.search(r'panel inc">', t) else []
    exc = [clean(x) for x in re.findall(r"<li>(.*?)</li>", re.search(r'panel exc">(.*?)</div>\s*(?=<div class="dy-notes|$)', t, re.S).group(1), re.S)] if re.search(r'panel exc">', t) else []
    return {"h2": clean(h2.group(1)) if h2 else "", "sub": clean(sub.group(1)) if sub else "",
            "price": clean(price.group(1)) if price else "", "info": info, "rec": rec,
            "days": days, "inc": inc, "exc": exc}

rows = []
for d in sorted(glob.glob(D + "/行程单_*")):
    name = os.path.basename(d).replace("行程单_", "")
    sp = os.path.join(d, "snippet.html")
    if not (os.path.exists(sp) and os.path.getsize(sp) > 100):
        bf = os.path.join(d, "body_final.html")
        if os.path.exists(bf) and os.path.getsize(bf) > 100:
            sp = bf
    ep = os.path.join(d, "SEO.json")
    sn_ok = os.path.exists(sp) and os.path.getsize(sp) > 100
    seo = {}
    if os.path.exists(ep):
        try: seo = json.load(open(ep, encoding="utf-8"))
        except Exception: pass
    if not sn_ok:
        rows.append({"name": name, "status": "缺snippet", "slug": SLUG.get(name, ""),
                     "group": "", "kind": "", "title": "", "days": 0, "seo": bool(seo)})
        continue
    snip = parse_snippet(open(sp, encoding="utf-8").read())
    g, kind = group_of(name, snip["h2"] + snip["sub"])
    slug = SLUG.get(name, "")
    if name in SKIP:
        rows.append({"name": name, "status": "skip", "slug": SKIP[name], "group": g, "kind": kind,
                     "title": snip["h2"], "days": len(snip["days"]), "seo": bool(seo)})
        continue
    if not slug: g = "待定"
    rows.append({"name": name, "status": "ok" if seo else "缺TDK", "slug": slug, "group": g, "kind": kind,
                 "title": snip["h2"], "days": len(snip["days"]), "seo": bool(seo),
                 "seo_title": seo.get("title", ""), "kw": seo.get("keywords", ""), "desc": seo.get("description", ""),
                 "info": snip["info"], "rec": snip["rec"], "snip": snip})

json.dump(rows, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

from collections import Counter
print("总目录:", len(rows))
print("状态:", Counter(r["status"] for r in rows))
print("片区:", Counter(r["group"] for r in rows))
print("\n--- 待定/缺slug ---")
for r in rows:
    if r["group"] == "待定" or not r["slug"]:
        print("  ", r["status"], r["name"], "| days", r["days"])
print("\n--- 缺snippet ---")
for r in rows:
    if r["status"] == "缺snippet": print("  ", r["name"])
