# -*- coding: utf-8 -*-
"""解析纯 txt/pdf 行程单正文（DAY n / Day 0n / 第X天 / 第 0X 天 四种标记），切块提取每日行程。
仅做结构切块，TDK 由 build_pool 兜底或 extra 手工补齐。"""
import os, re, json, html, glob

D = "/home/user/Doubao/chats/4470295767270914"
OUT = "/home/user/Doubao/chats/38454935084128770/repo/pool_work/txt_data.json"

CN = {"一":1,"二":2,"三":3,"四":4,"五":5,"六":6,"七":7,"八":8,"九":9,"十":10}
def cn2int(s):
    if s.isdigit(): return int(s)
    if s == "十": return 10
    if s.startswith("十"): return 10 + CN[s[1]]
    if "十" in s: return CN[s[0]]*10 + CN[s[2]]
    return CN.get(s, 0)

MARK = re.compile(r'(DAY\s?(\d+)|Day\.?\s?0?(\d+)|第\s?([0-9]+)\s?天|第([一二三四五六七八九十]+)天)')

def clean(t):
    return html.unescape(re.sub(r"\s+", " ", t or "")).strip()

META = re.compile(r'^(Day\.?\s?0?\d+|DAY\s?\d+|[（(][A-Z0-9 /.\-]+[）)]|\d{1,2}\s?月\s?\d{1,2}\s?日|\d{1,2}\.\d{1,2}|餐食|酒店[:：]|早餐[:：]|午餐[:：]|晚餐[:：]|参考航班|航班号|2023\s?年?|温馨提示|注[:：]|酒店:|用餐:|交通:)')
CITY_LINE = re.compile(r'(✈|[-—–]|/|CA[0-9]|CZ[0-9])')

def parse_block(blk):
    lines = [ln.strip() for ln in blk.splitlines() if ln.strip()]
    city, meals, hotel, body = "", "", "", []
    for ln in lines:
        if META.match(ln):
            m = re.search(r'(酒店[:：]|用餐[:：]|交通[:：]|早餐[:：]|午餐[:：]|晚餐[:：])\s*(.+)', ln)
            if m:
                if "酒店" in m.group(1): hotel = clean(m.group(2))
                elif "用餐" in m.group(1) or "餐" in m.group(1): meals = clean(m.group(2))
            continue
        # 城市行：含地名分隔符/航班码，短且无句号
        if not city and CITY_LINE.search(ln) and len(ln) < 40 and "。" not in ln:
            city = clean(ln); continue
        body.append(ln)
    desc = clean(" ".join(body))
    return {"city": city, "meals": meals, "hotel": hotel, "desc": desc}

def parse_txt(path):
    t = open(path, encoding="utf-8", errors="ignore").read()
    # 定位正文起点：第一次出现日标记的位置（跳过目录/特色段）
    ms = list(MARK.finditer(t))
    if not ms: return [], []
    start = ms[0].start()
    body = t[start:]
    parts = re.split(r'(?=DAY\s?\d+|Day\s?0?\d+|第\s?[0-9]+\s?天|第[一二三四五六七八九十]+天)', body)
    days = []
    for blk in parts:
        m = MARK.match(blk)
        if not m: continue
        raw = m.group(2) or m.group(3) or m.group(4)
        if raw is None: raw = cn2int(m.group(5))
        no = int(raw)
        b = parse_block(blk)
        # 过滤尾部说明/销签误切块：无城市且正文过短或不含行程要素
        if not b["city"] and (len(b["desc"]) < 25 or not re.search(r'【|游览|参观|入住|乘车|抵达|早餐', b["desc"])):
            continue
        days.append({"no": "D%d" % no, "city": b["city"], "meals": b["meals"],
                     "hotel": b["hotel"], "desc": b["desc"]})
    return t, days

rows = []
for d in sorted(glob.glob(D + "/行程单_*")):
    name = os.path.basename(d).replace("行程单_", "")
    txts = sorted(glob.glob(d + "/*.txt"))
    if not txts: continue
    # 已成品（snippet/body_final）跳过
    if (os.path.exists(os.path.join(d, "snippet.html")) or os.path.exists(os.path.join(d, "body_final.html"))):
        continue
    # 选最长 txt 作为正文（多航司取第一份）
    path = txts[0]
    t, days = parse_txt(path)
    if days:
        rows.append({"name": name, "txt": os.path.basename(path), "days": days,
                     "raw_head": clean(t[:400])})

json.dump(rows, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for r in rows:
    print("###", r["name"], "| 天数", len(r["days"]), "|", r["txt"])
    for x in r["days"][:3]:
        print("   ", x["no"], x["city"], "|", x["meals"], "|", x["desc"][:40])
