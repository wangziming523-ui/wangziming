# -*- coding: utf-8 -*-
"""大连逗游旅行网 · 站点生成器（首页 + 线路独立页 + sitemap）"""
import os, json, html

BASE = "https://new.91ly.cn"
ROOT = os.path.dirname(os.path.abspath(__file__))
SITE_NAME = "大连逗游旅行网"
TEL1, TEL2 = "13841124431", "13840984095"
ADDR = "大连市中山区远大大厦 B 座 2302"

L = []

def line(**kw):
    L.append(kw)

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
     img="images/west.jpg", alt="西南高原古城与远山，云南六日游线路",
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
     img="images/mountain.jpg", alt="石英砂岩峰林，张家界国家森林公园",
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
     img="images/asia.jpg", alt="东亚都市夜景与街巷，首尔五日游",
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
     img="images/asia.jpg", alt="日本关西古寺与街景，六日游线路",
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
     rhythm=[("D1—D3", "大连飞巴黎，倒时差；卢浮宫、塞纳河、左岸，节奏放缓。"),
             ("D4—D5", "巴黎到瑞士，卢塞恩或因特拉肯，少女峰或铁力士二选一。"),
             ("D6—D7", "瑞士到米兰，转威尼斯，住主岛外更安静。"),
             ("D8—D10", "佛罗伦萨与罗马，乌菲兹与斗兽场提前预约。"),
             ("D11—D12", "罗马返程，落地大连。")],
     notes=["申根签证需录指纹，提前 45 天准备更稳。",
            "欧洲酒店房间小、电梯窄，大件行李注意。",
            "博物馆预约制，热门馆要提前锁时段。",
            "小费不是强制，餐厅服务费通常已含。",
            "退税在离境机场办，留足两小时。"],
     faqs=[("法瑞意十二日会不会太赶？",
            "三个国家、五个城市，平均每地两天以上，属于中等节奏。如果带老人，建议砍掉一个城市或改成十四日。"),
           ("申根签证好办吗？",
            "按主要停留国送签，材料齐全的情况下通过率较高。白本护照建议先走日韩或东南亚，再办申根更稳。")])

line(slug="usa-west", group="欧美远途",
     h1="美西十日：一号公路与峡谷，自驾或包车",
     seo_title="美西十日游｜一号公路洛杉矶旧金山-大连逗游旅行网",
     desc="大连出发美西十日游：洛杉矶、一号公路、旧金山、拉斯维加斯与峡谷，含接送机，美签代办，可自驾可包车。电话13841124431。",
     kw="美西十日游,一号公路,洛杉矶,旧金山,拉斯维加斯,美国签证",
     img="images/america.jpg", alt="美国西部公路与峡谷地貌，美西十日线路",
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
     img="images/america.jpg", alt="极光下的雪原与针叶林，阿拉斯加八日线路",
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
     img="images/america.jpg", alt="美国南方城市街区与河岸，新奥尔良至纳什维尔线路",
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
     img="images/asia.jpg", alt="日本都市街巷与海岸，东京箱根镰仓七日线路",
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

NAV = """<header>
  <div class="wrap nav">
    <a class="brand" href="/">
      <div class="seal">逗<br>游</div>
      <div>
        <div class="brand-name">大连逗游旅行网</div>
        <div class="brand-sub">DALIAN · CHINA</div>
      </div>
    </a>
    <nav>
      <ul>
        <li><a href="/">首页</a></li>
        <li><a href="/lines/visa.html">签证代办</a></li>
        <li><a href="/lines/custom.html">定制旅行</a></li>
        <li><a href="/#faq">常见问题</a></li>
        <li><a href="/#contact">联系我们</a></li>
      </ul>
    </nav>
    <a class="btn" href="tel:{tel1}">打电话咨询</a>
  </div>
</header>
"""

FOOT = """<footer>
  <div class="wrap">
    <div class="foot">
      <div>
        <b>大连逗游旅行网</b>
        <p>{addr}<br>营业时间 09:00—18:00</p>
      </div>
      <div>
        <b>联系电话</b>
        <p><a href="tel:{tel1}">{tel1}</a><br><a href="tel:{tel2}">{tel2}</a>（微信同号）</p>
      </div>
      <div>
        <b>热门线路</b>
        <p>{hotlinks}</p>
      </div>
    </div>
    <div class="copy">
      <span>© 2026 {site}</span>
      <span>旅行社业务经营许可证号：待补充</span>
    </div>
  </div>
</footer>
</body>
</html>
"""


def esc(s):
    return html.escape(s, quote=True)


def build_line(d):
    path = "/lines/%s.html" % d["slug"]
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
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faqs"]]}]

    chips = "".join('<span class="chip">%s</span>' % esc(c) for c in d["chips"])
    rhythm = "".join('<li><b>%s</b><p>%s</p></li>' % (esc(b), esc(p)) for b, p in d["rhythm"])
    notes = "".join("<li>%s</li>" % esc(n) for n in d["notes"])
    faqs = "".join(
        '<details class="qa"%s><summary>%s</summary><p>%s</p></details>'
        % (" open" if i == 0 else "", esc(q), esc(a)) for i, (q, a) in enumerate(d["faqs"]))

    body = """<main class="prose-page">
  <div class="wrap">
    <nav class="crumb" aria-label="面包屑">
      <a href="/">首页</a><span>/</span><span class="crumb-cur">%s</span>
    </nav>

    <article class="prose">
      <span class="kicker">%s · 大连出发</span>
      <h1>%s</h1>
      <p class="lead">%s</p>
      <div class="chips">%s</div>

      <figure class="hero-fig">
        <img src="/%s" alt="%s" width="1200" height="800" loading="eager">
      </figure>

      <h2>行程怎么走</h2>
      <ol class="rhythm">%s</ol>

      <h2>行前须知</h2>
      <ul class="note-list">%s</ul>

      <h2>常被问到</h2>
      <div class="faq">%s</div>

      <div class="cta-band">
        <div>
          <b>这条线路想走哪天？</b>
          <p>报人数、日期和预算区间，一到两个工作日出方案与分项报价。</p>
        </div>
        <div class="cta-actions">
          <a class="btn" href="tel:%s">打电话 %s</a>
          <a class="btn ghost" href="/">看其他线路</a>
        </div>
      </div>
    </article>
  </div>
</main>
""" % (esc(d["group"]), esc(d["group"]), esc(d["h1"]), esc(d["lead"]), chips,
       d["img"], esc(d["alt"]), rhythm, notes, faqs, TEL1, TEL1)

    hot = " · ".join('<a href="/lines/%s.html">%s</a>' % (x["slug"], esc(x["h1"].split("：")[0].split("｜")[0][:14]))
                     for x in L[:4])
    page = (HEAD.format(title=esc(d["seo_title"]), desc=esc(d["desc"]), kw=esc(d["kw"]), site=SITE_NAME,
                        base=BASE, path=path, imgname=os.path.basename(d["img"]),
                        ld=json.dumps(ld, ensure_ascii=False, indent=1))
            + NAV.format(tel1=TEL1) + body + FOOT.format(addr=ADDR, tel1=TEL1, tel2=TEL2, site=SITE_NAME, hotlinks=hot))
    open(os.path.join(ROOT, "lines", d["slug"] + ".html"), "w", encoding="utf-8").write(page)


def build_index():
    cards = []
    for d in L:
        cards.append("""        <article class="card">
          <a class="card-img" href="/lines/{slug}.html"><img src="/{img}" alt="{alt}" width="1200" height="800" loading="lazy"></a>
          <span class="tag">{group} · 大连出发</span>
          <h3><a href="/lines/{slug}.html">{card_title}</a></h3>
          <div class="meta">{chips}</div>
          <ul>{points}</ul>
          <a class="go" href="/lines/{slug}.html">查看线路详情</a>
        </article>""".format(
            slug=d["slug"], img=d["img"], alt=esc(d["alt"]), group=esc(d["group"]),
            card_title=esc(d["h1"].split("：")[0]),
            chips="".join("<span>%s</span>" % esc(c) for c in d["chips"][:2]),
            points="".join("<li>%s</li>" % esc(p) for _, p in d["rhythm"][:3])))

    src = open(os.path.join(ROOT, "..", "site-deploy", "index.html"), encoding="utf-8").read()
    # 复用原首页中除 <style> 外的结构，整体重写 head/body 关键部分
    ld = [{
        "@context": "https://schema.org", "@type": "TravelAgency",
        "name": SITE_NAME, "alternateName": "大连逗游", "url": BASE + "/",
        "description": "大连本地旅行社，专注大连出发的周边短途、国内长线与出境游，提供签证代办与定制旅行服务。",
        "telephone": ["+86-" + TEL1, "+86-" + TEL2], "priceRange": "¥¥",
        "address": {"@type": "PostalAddress", "addressCountry": "CN", "addressRegion": "辽宁省",
                    "addressLocality": "大连市", "streetAddress": "中山区远大大厦B座2302", "postalCode": "116001"},
        "areaServed": ["大连", "辽宁", "全国"], "knowsLanguage": ["zh-CN"],
        "openingHoursSpecification": {"@type": "OpeningHoursSpecification",
                                      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                                      "opens": "09:00", "closes": "18:00"}},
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
                              "url": BASE + "/lines/" + d["slug"] + ".html"} for i, d in enumerate(L)]}]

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

<header>
  <div class="wrap nav">
    <a class="brand" href="/">
      <div class="seal">逗<br>游</div>
      <div>
        <div class="brand-name">大连逗游旅行网</div>
        <div class="brand-sub">DALIAN · CHINA</div>
      </div>
    </a>
    <nav>
      <ul>
        <li><a href="#tours">精选线路</a></li>
        <li><a href="/lines/visa.html">签证代办</a></li>
        <li><a href="/lines/custom.html">定制旅行</a></li>
        <li><a href="#why">为什么选我们</a></li>
        <li><a href="#faq">常见问题</a></li>
        <li><a href="#contact">联系我们</a></li>
      </ul>
    </nav>
    <a class="btn" href="tel:13841124431">打电话咨询</a>
  </div>
</header>

<main id="top">

  <section class="hero" style="padding-bottom:0">
    <div class="wrap hero-in">
      <div class="eyebrow">大连本地旅行社 · 一手资源 · 独立成团</div>
      <h1>大连旅行社 · 从大连出发<br>把假期交给<em>懂海的人</em></h1>
      <p>大连逗游旅行网只做一件事：把一条线路的每个环节都落到实处。周边短途、国内长线、日韩东南亚、欧美拉美，加上签证代办与私人定制，一趟安排完。</p>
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

  <section id="tours">
    <div class="wrap">
      <div class="sec-head">
        <div>
          <span class="kicker">SELECTED JOURNEYS</span>
          <h2>大连出发 · 精选线路</h2>
        </div>
        <p>每条都有独立页面，写清了行程节奏、行前须知和常见问题。具体日期、航班与酒店以当期行程单为准。</p>
      </div>
      <div class="grid">
{cards}
      </div>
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
            <b>营业时间</b>：每天 09:00—18:00（节假日照常）<br>
            <b>业务范围</b>：国内游 · 出境游 · 签证代办 · 定制旅行 · 团队与研学
          </div>
        </div>
        <div class="panel">
          <h3>先说这三件事</h3>
          <p>发微信时带上人数、日期、想去哪，回复会快很多。</p>
          <div class="field">
            <a class="row" href="tel:13841124431"><span>打电话</span><span>13841124431</span></a>
            <a class="row" href="/lines/visa.html"><span>签证代办</span><span>美签 · 日签 · 韩签</span></a>
            <a class="row" href="#tours"><span>看精选线路</span><span>{count} 条</span></a>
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
        <p>大连市中山区远大大厦 B 座 2302<br>营业时间 09:00—18:00</p>
      </div>
      <div>
        <b>联系电话</b>
        <p><a href="tel:13841124431">13841124431</a><br><a href="tel:13840984095">13840984095</a>（微信同号）</p>
      </div>
      <div>
        <b>快速导航</b>
        <p><a href="#tours">精选线路</a> · <a href="/lines/visa.html">签证代办</a><br><a href="/lines/custom.html">定制旅行</a> · <a href="#contact">联系我们</a></p>
      </div>
    </div>
    <div class="copy">
      <span>© 2026 大连逗游旅行网</span>
      <span>旅行社业务经营许可证号：待补充</span>
    </div>
  </div>
</footer>

</body>
</html>
""".format(ld=json.dumps(ld, ensure_ascii=False, indent=1), cards="\n".join(cards), count=len(L))
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page)


def build_sitemap():
    urls = [(BASE + "/", "1.0")]
    for d in L:
        urls.append((BASE + "/lines/%s.html" % d["slug"], "0.8"))
    items = "\n".join(
        "  <url>\n    <loc>%s</loc>\n    <lastmod>2026-12-16</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>%s</priority>\n  </url>"
        % (u, p) for u, p in urls)
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' % items
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(xml)
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(
        "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % BASE)
    return len(urls)


if __name__ == "__main__":
    for d in L:
        build_line(d)
    build_index()
    n = build_sitemap()
    print("pages:", len(L), "sitemap urls:", n)
