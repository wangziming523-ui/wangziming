# -*- coding: utf-8 -*-
"""读 pool_data.json，清洗标题并组装成 build_line 需要的 d 字典，输出 pool_data.py。"""
import os, re, json, html
from extra_pool import EXTRA

BASE = "/home/user/Doubao/chats/38454935084128770/repo"
rows = json.load(open(os.path.join(BASE, "pool_work/pool_data.json"), encoding="utf-8"))

# 去掉的 UTS 层级 / 营销系列名（保留目的地、天数与真实卖点如“一价全含”“纯玩”）
STRIP = ["纯享无忧", "优享德", "优享", "尊品", "金牌", "巅峰荣耀", "巅峰世遗", "大航海荣光",
         "博物馆巡游", "博物馆巡礼", "星辰瑞历", "特惠", "超值", "达人带队", "达人",
         "阳光花海", "优严选星耀之旅", "星耀之旅", "星耀", "五晚五星",
         "Parador古堡酒店", "古堡酒店", "八大入内", "十大入内", "7大入内", "八入内", "三城连住",
         "两大名校", "两大传奇公路", "帝国荣耀", "初见美利坚", "东游西逛",
         "一生必游八大名城", "一生必游", "独家入住", "三大世遗国家公园", "八大名城", "8大名城",
         "秋季赏枫", "25人团", "人团", "世遗国家公园", "深度跟团游"]

def clean_text(t):
    t = html.unescape(re.sub(r"<[^>]+>", "", t or "")).strip()
    t = re.sub(r"^大连联运", "", t)
    for w in STRIP:
        t = t.replace(w, "")
    t = re.sub(r"[·•]{2,}", "·", t).strip(" ·｜")
    t = t.replace("｜·", "｜").replace("· ", "·")
    t = re.sub(r"\s+", " ", t).strip()
    return t
# 目的地关键词（清洗时受保护，不被误删）
DEST = ["德国", "法国", "意大利", "瑞士", "西班牙", "葡萄牙", "英国", "爱尔兰", "荷兰", "比利时",
        "俄罗斯", "希腊", "土耳其", "加拿大", "美国", "巴西", "阿根廷", "智利", "秘鲁", "乌拉圭",
        "墨西哥", "古巴", "巴拿马", "哥斯达黎加", "巴尔干", "克罗地亚", "斯洛文尼亚", "波黑", "黑山",
        "奥捷匈", "捷克", "奥地利", "匈牙利", "东欧", "西葡", "法瑞意", "德法瑞意", "东欧五国",
        "南美", "中美", "加勒比", "非洲", "冰岛", "北欧"]

def clean_title(t):
    return clean_text(t)

def eu_sub_for(slug, title):
    s = slug + title
    if "sp-port" in slug: return "sp"
    if "uk" in slug: return "uk"
    if "russia" in slug or "europe-east" in slug or "serbia" in slug or "balkan" in slug or "czech" in slug: return "ee"
    if "greece" in slug or "sicily" in slug or "malta" in slug or "italy" in slug: return "south"
    if "nordic" in slug or "iceland" in slug: return "nordic"
    return "fir"

def img_for(slug, title, kind):
    if kind == "canada": return "images/canada-rockies.jpg"
    if kind == "russia": return "images/russia.jpg"
    if kind == "uk": return "images/uk-ireland.jpg"
    if kind == "caucasus": return "images/mountain.jpg"
    s = slug + title
    if kind == "america":
        if "hawaii" in slug: return "images/hawaii.jpg"
        if "alaska" in slug: return "images/alaska.jpg"
        if slug.startswith("southamerica") or slug.startswith("brazil"): return "images/south-america.jpg"
        if slug.startswith("centralamerica") or slug.startswith("mexico") or slug.startswith("caribbean") \
                or slug.startswith("us-mexico") or slug.startswith("usca-mexico"): return "images/caribbean.jpg"
        if "yellowstone" in slug: return "images/usa-parks.jpg"
        if "east" in slug: return "images/usa-east.jpg"
        return "images/usa-west.jpg"
    if "sp-port" in slug or "spain" in slug: return "images/spain-portugal.jpg"
    if "uk" in slug: return "images/uk-ireland.jpg"
    if "sicily" in slug or "malta" in slug: return "images/sicily-malta.jpg"
    if "balkan" in slug: return "images/balkan.jpg"
    if slug == "germany-15": return "images/germany.jpg"
    if slug == "france-10": return "images/france.jpg"
    if slug == "nl-be-de-12": return "images/benelux.jpg"
    if slug in ("italy-north-10", "museum-it-13"): return "images/italy.jpg"
    if any(k in s for k in ["serbia", "czech", "east-europe", "奥捷匈", "东欧"]):
        return "images/europe-east.jpg"
    if "greece" in slug: return "images/greece.jpg"
    if "turkey" in slug: return "images/turkey-egypt.jpg"
    if kind == "africa": return "images/south-africa.jpg"
    if kind == "middleeast": return "images/turkey-egypt.jpg"
    return "images/alps-europe.jpg"

def split_meta(meta):
    meals = drive = ""
    if "用餐：" in meta:
        m = re.search(r"用餐：(.*?)(?:　|交通：|$)", meta)
        if m: meals = m.group(1).strip()
    if "交通：" in meta:
        d = re.search(r"交通：(.*)$", meta)
        if d: drive = d.group(1).strip()
    return meals, drive

POOL = []
skipped = []
for r in rows:
    if r["status"] == "缺snippet":
        skipped.append((r["name"], "缺成品代码")); continue
    if r["status"] == "skip":
        skipped.append((r["name"], "新站已有")); continue
    sn = r["snip"]
    h1 = clean_title(sn["h2"])
    if not h1: h1 = clean_title(r["seo_title"])
    # 逐日行程 -> itin_html 5 元组 (天, 城市, 行程, 用餐, 住宿)
    days = []
    for d in sn["days"]:
        meals, drive = split_meta(d["meta"])
        txt = d["desc"]
        if drive:
            txt = txt + "（交通：" + drive + "）"
        days.append([d["no"], d["city"], txt, meals, ""])
    info = sn["info"]
    chips = []
    for k in ("成团方式", "签证类型", "住宿标准"):
        if info.get(k):
            chips.append(clean_text(info[k].split("；")[0].split("，")[0][:14]))
    if not chips: chips = ["跟团游", "大连出发"]
    lead = clean_text(sn["sub"][:90]) if sn["sub"] else h1
    seo_title = clean_text(r["seo_title"]) or h1 + "-大连逗游旅行网"
    desc = clean_text(r["desc"]) or ("大连出发" + h1 + "，电话13841124431。")
    kw = clean_text(r["kw"])
    # 注意事项（通用口径 + 提炼）
    notes = [
        "行程、航班时刻、酒店与景点顺序以出团通知单和当期行程单为准。",
        "报价含行程标注项目；自费项目在行程中单独列明，不强制消费。",
        "签证结果由领馆决定，我们负责材料预审与代送，不承诺出签。",
        "单房差、儿童不占床政策按当期报价单执行。",
        "国家公园门票、小费、内陆段行李托运费按当地标准另计。",
    ]
    kind = r["kind"]
    # 非申根 / 非美签目的地细分，避免套用美签 B1/B2 或申根模板
    if r["slug"].startswith("canada"): kind = "canada"
    elif r["slug"].startswith("russia"): kind = "russia"
    elif r["slug"].startswith("uk"): kind = "uk"
    elif r["slug"] == "turkey-10": kind = "turkey"
    elif r["slug"] == "greece-turkey-15": kind = "europe_turkey"
    if kind == "america":
        faqs = [("这个国家签证怎么办，需要本人面签吗？",
                 "美国、加拿大等需本人到使领馆录指纹/面签，我们先做材料预审与行程核对，再陪同或指导预约；出签后核对签证页信息。"),
                ("报价里含机票和酒店吗？", "报价含国际及行程标注境内段往返机票、行程所列含早酒店与标注餐食；自费、单房差、行李托运费不含，分项以报价单为准。")]
    elif kind == "europe":
        faqs = [("申根签证需要哪些材料，提前多久办？",
                 "一般需护照、照片、在职或在校证明、财力证明、行程与酒店订单；建议提前 6—8 周启动，按主要停留国送签并录指纹。"),
                ("跟团行程里有自由活动时间吗？", "核心景点统一游览，部分傍晚或市区留有自由活动时段；自费项目单独列明，不强制参加。")]
    elif kind in ("africa", "middleeast", "turkey", "caucasus"):
        faqs = [("非洲/中东线路签证怎么办？", "部分国家对中国免签、电子签或落地签，团队材料由我们代办；护照有效期需 6 个月以上、留足空白页，具体按线路要求准备。"),
                ("当地气候和装备要注意什么？", "热带与沙漠地区日照强，备防晒、墨镜与合适鞋服；冬季高原与山区早晚偏凉，需加外套。")]
    else:
        faqs = [("报名需要提前多久？", "长线建议提前 6—8 周锁定团期与机位，签证预留充足时间；临近出发视余位情况安排。"),
                ("费用包含哪些？", "含行程标注的机票、酒店、餐食、用车与首道门票；自费、单房差及个人消费不含。")]
    img = img_for(r["slug"], h1, kind)
    alt = h1.split("：")[0].split("｜")[0][:24] + "线路"
    POOL.append({
        "slug": r["slug"], "group": r["group"], "kind": kind,
        "eu_sub": eu_sub_for(r["slug"], h1),
        "h1": h1, "seo_title": seo_title,
        "desc": desc,
        "kw": kw, "img": img, "alt": alt, "lead": lead,
        "chips": chips[:3], "notes": notes, "faqs": faqs, "days": days,
    })

# 并入人工精读的 txt 补充条目
POOL += EXTRA

# 去重 slug（同 slug 合并，保留第一条）
seen = {}
uniq = []
for p in POOL:
    if p["slug"] in seen: continue
    seen[p["slug"]] = True; uniq.append(p)
POOL = uniq

with open(os.path.join(BASE, "pool_work/pool_data.py"), "w", encoding="utf-8") as f:
    f.write("# -*- coding: utf-8 -*-\n# 自动生成：池内未上线线路，勿手改；改 parse/build_pool\nPOOL = ")
    json.dump(POOL, f, ensure_ascii=False, indent=1)

print("生成 POOL 条数:", len(POOL))
print("跳过:", skipped)
print("\n--- 抽查 h1 ---")
for p in POOL[:25]:
    print(" ", p["kind"], p["slug"], "|", p["h1"][:60])
