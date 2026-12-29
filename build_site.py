#!/usr/bin/env python3
"""長青樂齡補助王 靜態網站產生器。
資料取自補助王資料庫（/workspace/butzwang/data.json）已核實紀錄，以及教育部樂齡學習網公開頁面；
補助王沒有獨立詳情頁的法規資料庫項目，只附官方來源連結，不連到不存在的頁面。不放任何 .pdf 連結。"""
import json, html, os

HERE = os.path.dirname(os.path.abspath(__file__))
HOST = open(os.path.join(HERE, "CNAME"), encoding="utf-8").read().strip()
SITE = f"https://{HOST}/"
NAME = "長青樂齡補助王"
FULL = "長青樂齡補助王｜綠色照顧、銀髮健身、長青學苑、關懷據點、樂齡學習補助總整理"
DESC = ("整理針對長青、樂齡與高齡族群的政府補助：農村社區綠色照顧、銀髮健身俱樂部、長青學苑、社區照顧關懷據點及巷弄長照站、"
        "樂齡學習中心、樂齡大學、高齡自主學習團體、伯公照護站、文化健康站等，附補助對象、額度、申請時程與官方來源，可依主題、部會與申請身分篩選。")
UPDATED = "2026-12-28"
esc = lambda s: html.escape(str(s), quote=True)
SRC = json.load(open(os.path.join(HERE, "source_records.json"), encoding="utf-8"))

BK = "https://www.subsidyking.tw/p/{}.html"
SENIOR = "https://web33.subsidyking.tw/"
GUIDE = "https://www.subsidyking.tw/p/900009.html"
LAW_MOE = "https://edu.law.moe.gov.tw/LawContent.aspx?id=GL000962"

def rec(i):
    return SRC[str(i)]

def king(i):
    r = rec(i)
    return BK.format(i) if r["page"] else None

GENERIC = "依法規規定"

def clean_target(t):
    t = (t or "").strip()
    if not t or t == GENERIC or t.startswith("（一）補助對象：１、直轄市"):
        return None
    return t

# ---------- 收錄項目 ----------
# theme: 主題；who: 申請身分；focus: 是否為焦點精選
ITEMS = []

def add(**kw):
    ITEMS.append(kw)

add(id="green", src=48829, focus="農村社區綠色照顧計畫", theme="綠色照顧",
    who=["社區發展協會", "人民團體"],
    points=["以綠場域、綠飲食、綠療育、綠陪伴四個面向照顧農村高齡者，促進健康老化。",
            "依115年研提原則：綠場域每年最高10萬元；綠飲食資材每年最高10萬元，供餐依長者人數每年最高20萬至40萬元。",
            "綠療育課程依固定班員人數每年最高20萬、33萬、45萬元；綠陪伴的綠照員薪俸最高45萬元、臨時人力每年最高25萬元、志工相關費用每年最高5萬元。"],
    when="每年分梯次徵件。115年度曾於114年10月27日、115年3月13日截止；下一梯依農村水保署最新徵件公告。")

add(id="fitness", src=48824, focus="銀髮健身俱樂部", theme="銀髮健身與健康促進",
    who=["地方政府"],
    points=["補助既有銀髮健身俱樂部持續營運，提供長者運動健身與健康促進服務。",
            "對象為110年至114年經國民健康署核定建置且尚在營運的據點，每處補助以20萬元為上限。",
            "申請單位備妥申請補助總表、補助申請表、補助經費編列表及原核定建置核定函影本，由所屬地方政府函送國民健康署。"],
    when="116年計畫由地方政府於115年10月16日前函送，本梯次已截止。每年公告後續營運計畫（115年於115年4月27日公告、116年於115年10月2日發布），117年計畫時程依國健署公告。")

add(id="academy", src=48823, focus="長青學苑", theme="長青學苑",
    who=["人民團體", "基金會與福利機構"],
    points=["辦理長青學苑課程及各項老人福利活動。長青學苑每班課程須達24小時以上並滿12週，且收滿20位65歲以上老人。",
            "長青學苑每班最高獎助6萬元，獎助項目為訓練及活動費；課程以健康促進、預防保健、財產安全防詐、生涯規劃、數位產品使用、AI技術運用、網路安全等為優先，講師以65歲以上高齡者為優先。",
            "各項老人福利活動：老人福利機構、基金會及社會福利團體每案最高15萬元，社區型活動每案最高5萬元。以上依115年度基準。"],
    when="申請單位於當年度1月底前向地方政府申請整體計畫；地方政府獲配額度有賸餘時，得於6月底前提報當年度7月1日起辦理的計畫。地方政府期限可能較早，請洽所在地社會局（處）。")

add(id="care", src=48822, focus="社區照顧關懷據點及巷弄長照站", theme="社區照顧關懷據點與巷弄長照站",
    who=["社區發展協會", "人民團體", "農漁會", "地方政府"],
    points=["社區照顧關懷據點業務費分三級：第一級每月最高1萬5,000元、第二級每月最高3萬元、第三級每月最高4萬元（原住民族、離島及長照偏遠地區分別為1萬6,000元、3萬2,000元、4萬3,000元）。",
            "設置巷弄長照站另加值：第一級每月最高1萬2,500元、第二級2萬5,000元、第三級4萬元。",
            "據點應至少辦理關懷訪視、電話問安、餐飲服務、健康促進活動其中三項。獎助對象為地方政府，民間單位向地方政府申請。以上金額依115年度基準。"],
    when="每年約12月前由地方政府彙整提報次年度計畫（依115年度申請時間表）。請向所在地直轄市、縣市政府社會局（處）洽詢。")

add(id="senior-center", focus="樂齡學習", theme="樂齡學習", title="教育部樂齡學習中心（補助及獎勵辦理樂齡學習活動及業務）",
    org="教育部", level="中央", region="全國", status="常態性/依公告",
    who=["地方政府", "人民團體", "學校／大專"],
    target="直轄市、縣（市）政府；地方政府結合在地組織及民間團體辦理樂齡學習中心",
    points=["教育部自97年起與各地方政府合作，結合在地組織及民間團體，在各鄉鎮市區建構樂齡學習中心，學習對象以55歲以上國民為主。",
            "課程分核心課程、自主規劃課程及貢獻服務課程；並推動村里拓點，每一點至少辦理6小時以上的活動。",
            "依「教育部補助及獎勵辦理樂齡學習活動及業務實施要點」，社會教育機構、學校、機關、非營利機構及團體辦理樂齡學習活動，分兩階段受理。"],
    when="樂齡學習活動分兩階段受理：每年1月至6月辦理的活動，於前一年11月1日至11月30日受理；每年7月至12月辦理的活動，於當年5月1日至5月31日受理。",
    official=[("教育部樂齡學習網：樂齡學習中心簡介", "https://moe.senioredu.moe.gov.tw/Home/Senior?side_nav=ContentSeniorCenter_1"),
              ("教育部主管法規共用系統：教育部補助及獎勵辦理樂齡學習活動及業務實施要點", LAW_MOE)],
    king=[], king_note="補助王資料庫收錄此要點（法規資料庫項目，無獨立詳情頁）", verified="2026-12-28")

add(id="senior-univ", focus="樂齡學習", theme="樂齡學習", title="教育部補助大專校院辦理樂齡大學實施計畫",
    org="教育部", level="中央", region="全國", status="常態性/依公告",
    who=["學校／大專"],
    target="國內大專校院",
    points=["教育部結合大學校院的教學資源與環境，辦理學期制的樂齡學習計畫，讓55歲以上樂齡者有機會進入大學校園和大學生共同學習。",
            "課程採學年制，每學期12至18週，每學年合計216小時；以高齡相關、健康休閒、學校特色、生活新知等課程為主軸。",
            "自106年起於原計畫中增列樂齡活力營，由各校自行申請。"],
    when="依教育部每學年度實施計畫公告；116學年度實施計畫已公告於教育部樂齡學習網。",
    official=[("教育部樂齡學習網：樂齡大學計畫簡介", "https://moe.senioredu.moe.gov.tw/Home/Senior?side_nav=ContentUniversity_1"),
              ("教育部樂齡學習網：樂齡大學實施計畫", "https://moe.senioredu.moe.gov.tw/Home/Senior?side_nav=ContentUniversity_2")],
    king=[], verified="2026-12-28")

add(id="self-group", focus="樂齡學習", theme="樂齡學習", title="教育部補助辦理高齡自主學習團體實施計畫",
    org="教育部", level="中央", region="全國", status="常態性/依公告",
    who=["帶領人（個人）"],
    target="取得教育部高齡自主學習團體帶領人合格證明書者，向辦理地點所在縣市政府申請",
    points=["由合格帶領人組成高齡自主學習團體，陪55歲以上學員自主學習。每計畫申請及核定補助金額最高為新臺幣8萬元，屬部分補助。",
            "一般地區學員應達15人以上，離島或偏遠地區應達10人以上，每計畫以不超過25人為原則；每計畫16次、約4個月，共48小時。",
            "帶領人須完成基礎課程及專業課程培訓共84小時並通過評核，由教育部發給合格證明書。"],
    when="依教育部及各縣市政府公告。116年度第一次申請為115年10月1日至10月31日，第2次徵件為115年12月14日至12月24日。每年5月、11月可先查看有無新公告，但這兩個月不是本計畫已查證的固定收件期。",
    official=[("教育部樂齡學習網", "https://moe.senioredu.moe.gov.tw/")],
    king=[(900009, "補助王：高齡自主學習團體申請指南")],
    extra=[(SENIOR, "高齡自主學習補助網：案例與帶領人培訓")], verified="2026-12-28")

add(id="hakka-bogong", src=48826, theme="原住民族與客庄照顧",
    who=["地方政府", "人民團體"],
    points=["以健康促進、老幼同樂為目標，在客庄推動伯公照護站，導入客家文化元素照顧客庄長者。",
            "文化加值：客家文化重點發展區僅辦理客家文化活動者，依開站天數每站最高2萬、2.5萬、3萬元；兼辦老幼同樂活動者每站最高6萬、9萬、12萬元；非客家文化重點發展區每站最高2萬至3萬元。",
            "對象為已納入長照十年計畫3.0且有意願加入的C級巷弄長照站，由地方政府整合提案。"],
    when="116年度提案受理至115年9月30日，本梯次已截止；執行期程116年1月1日至116年11月20日。下一年度由地方政府彙整提案，時程依客委會公告。")

add(id="indigenous", src=48828, theme="原住民族與客庄照顧",
    who=["人民團體", "社區發展協會", "學校／大專", "基金會與福利機構"],
    points=["補助部落文化健康站提供原住民族長者簡易健康照顧、文化健康及預防延緩失能、營養餐食、關懷訪視等服務。",
            "新設置文健站開辦費每站最高10萬元；賡續設置滿3年者充實設施設備費每站每年最高5萬元。",
            "基本業務費依服務級距：原住民族地區第1級（20至29人）每年90萬4,000元至第3級（40人以上）114萬6,400元；非原住民族地區第1級66萬1,600元至第3級90萬4,000元；另補助計畫負責人及照服員工作人員服務費。"],
    when="新設置文健站由提案單位於每年12月底前向所在地地方政府或公立大專校院提出；賡續設置由地方政府於每年10月底前彙整。地方政府另訂收件期限者，依地方政府公告。")

add(id="hakka-culture", src=48827, theme="文化參與與社區",
    who=["人民團體", "基金會與福利機構", "學校／大專", "地方政府"],
    points=["鼓勵傳承與創新客家文化藝術，補助客家文藝研習（如客家民謠、八音研習課程，以客語教學為原則）、客家文藝展演、客家節慶活動等，可供客庄團體辦理長者與社區文化學習。",
            "民間團體、法人及學校每案最高補助30萬元為原則，最高補助80%，應編列自籌款，每一年度補助以不超過2案為原則。"],
    when="一般性補助原則每年受理一次，受理時間為前一年度10月1日至11月30日，透過客委會獎補助線上申辦系統申請。")

add(id="mohw-social", src=48821, theme="社區與老人福利服務",
    who=["社區發展協會", "人民團體", "基金會與福利機構"],
    points=["結合民間力量推展社區發展、志願服務、社會救助等社會福利。",
            "社區發展項下：福利社區化旗艦型計畫每案最高補助100萬元（每直轄市、縣市限提1案，社區數500個以上得增提1案）；辦理社區人力資源培訓地方性研習最高補助20萬元。",
            "志願服務項下：志工教育訓練全國性活動每場次最高補助20萬元、直轄市縣市活動每場次最高10萬元。資本支出至少應編列30%以上自籌款。"],
    when="116年度一般性案件開放中，至2027年1月31日截止為原則；政策性案件得隨時提出申請。福利社區化旗艦型計畫由地方政府於前一年度10月31日前輔導社區提出。")

add(id="moc-equity", src=48825, theme="文化參與與社區",
    who=["人民團體", "基金會與福利機構", "學校／大專", "地方政府", "帶領人（個人）"],
    target="依法設立登記或立案之法人、公私立學校、民間團體及自然人；直轄市及縣市政府",
    points=["推動保障公眾平等文化參與及文化近用權，支持不因年齡、身心狀況、地域、族群等產生差異的文化平權示範計畫，可用於高齡者文化近用與參與活動。",
            "補助辦理文化平權理念宣導、文化近用權促進及推廣相關活動；申請者須編列自籌款，補助金額以不超過50萬元為原則。"],
    when="116年度民間團體及個人線上申請期間為115年12月21日至116年1月20日23時59分，開放申請中。")

add(id="doc", src=48830, theme="文化參與與社區",
    who=["學校／大專", "地方政府", "人民團體"],
    points=["補助偏鄉數位機會中心營運，提供社區民眾（含高齡者）數位學習課程與資訊服務。",
            "部分補助，教育部補助上限基礎型60萬元、創新型100萬元，各縣市政府應籌措經費推動。"],
    when="116年營運計畫申請至115年8月14日截止，本梯次已截止；計畫期程116年1月1日至116年12月31日。117年營運計畫申請時間依教育部公告。")

add(id="lifelong", src=48693, theme="樂齡學習",
    who=["人民團體"],
    points=["補助全國性法人及團體辦理終身學習或社區教育研討、培訓、特色學習等活動。",
            "補助不超過50%、每年最高30萬元、至多2案，須於終身學習資源平臺上傳申請。"],
    when="每年分上半年、下半年活動受理（11月、5月）。116年1月至6月活動於115年11月1日至11月30日受理，已截止；下半年活動預計2027年5月受理，依教育部公告。")

add(id="elder-service-law", src=234, theme="社區與老人福利服務",
    title="補助或委託辦理老人服務及照顧辦法（原內政部訂定，現由衛生福利部主管）",
    who=["基金會與福利機構", "人民團體"],
    target="財團法人老人福利機構、附設老人福利機構的財團法人、捐助章程明定辦理社會福利服務的財團法人基金會、章程明定辦理社會福利事項的立案社會團體",
    points=["規範政府補助或委託民間單位辦理老人服務及照顧的對象與方式。",
            "補助項目、金額與受理期間依主管機關年度公告及各地方政府規定。"],
    when="法規常設；實際受理期間依主管機關年度公告。")

add(id="keep-employed", src=92, theme="中高齡與高齡就業",
    who=["企業雇主"],
    points=["補助繼續僱用65歲以上員工的雇主。", "依留用比率、連續受僱滿6個月且薪資不低於原薪等條件補助；修正後全年皆可向就業服務機構申請。"],
    when="隨時受理，向當地就業服務機構申請。")

add(id="employ-reward", src=382, theme="中高齡與高齡就業",
    who=["企業雇主", "人民團體"],
    target="依法登記或取得設立許可的民營事業單位、非營利組織及民間團體；從事促進中高齡者及高齡者就業事項的相關人員（政府機關與公營事業不適用）",
    points=["勞動部獎勵促進中高齡者及高齡者就業的事業單位、團體與相關人員。", "獎勵項目、金額與申請方式依辦法及勞動部公告。"],
    when="法規常設；實際受理期間依主管機關年度公告。")

add(id="silver-talent", src=381, theme="中高齡與高齡就業",
    who=["地方政府"],
    target="地方政府",
    points=["規範勞動部補助地方政府成立銀髮人才服務據點，協助高齡者就業。", "地方政府提報的實施計畫應包括計畫目標、轄區勞動力現況及供需分析、辦理方式、服務項目、預定進度、預期績效及經費概算表。"],
    when="法規常設；實際受理期間依主管機關年度公告。")

# ---------- 地方政府 ----------
LOCAL_NOTE = "補助王收錄的地方法規。資格、金額與受理期間依法規條文及縣市政府公告，申請前請洽承辦單位。"
def local(id_, src, theme, who, points=None, target=None, when=None):
    add(id=id_, src=src, theme=theme, who=who, target=target, points=points or [LOCAL_NOTE],
        when=when or "依法規常設；實際受理期間依縣市政府年度公告。")

local("km-care", 609, "社區照顧關懷據點與巷弄長照站", ["社區發展協會", "人民團體"],
      points=["依據衛生福利部當年度長照服務發展基金一般性獎助計畫申請獎助項目及基準等規定辦理。", LOCAL_NOTE])
local("km-meal", 610, "社區照顧關懷據點與巷弄長照站", ["人民團體", "社區發展協會"],
      points=["補助對象為金門縣獲同意設立的社區照顧關懷據點。", LOCAL_NOTE])
local("km-club", 680, "社區與老人福利服務", ["社區發展協會"],
      points=["對象包含金門縣立案且附設社區長壽俱樂部的社區發展協會，用於充實老人休閒活動中心內部設施設備。", LOCAL_NOTE])
local("ch-care", 1542, "社區照顧關懷據點與巷弄長照站", ["人民團體", "社區發展協會"],
      points=["對象為依衛生福利部社會及家庭署規定成立的社區照顧關懷據點，補助據點活動、充實設施設備及修繕。", LOCAL_NOTE])
local("ch-academy", 1548, "長青學苑", ["地方政府", "人民團體"])
local("ch-univ", 1549, "長青學苑", ["人民團體", "地方政府"],
      points=["每案至少須辦理一班長青生活資訊類課程，可分為基礎班或進階班。",
              "優先補助長青生活資訊課程，包含手機平板、電腦操作、網路運用、軟體操作、數位應用、生活資訊及網路安全等。", LOCAL_NOTE])
local("tn-care", 2321, "社區照顧關懷據點與巷弄長照站", ["人民團體", "社區發展協會"])
local("tp-care", 2603, "社區照顧關懷據點與巷弄長照站", ["人民團體", "社區發展協會"])
local("tp-academy", 2605, "長青學苑", ["人民團體", "基金會與福利機構"])
local("tp-alone", 2501, "社區與老人福利服務", ["人民團體", "基金會與福利機構"])
local("kl-care", 48478, "社區照顧關懷據點與巷弄長照站", ["人民團體", "社區發展協會"])
local("kl-plan", 48651, "社區照顧關懷據點與巷弄長照站", ["人民團體"],
      points=["基隆市政府社會處公告布建社區照顧關懷據點及巷弄長照站，補助期間115年1月1日至12月31日。"],
      when="公告申請時間114年12月1日至115年12月31日。")
local("kl-elder", 48460, "社區與老人福利服務", ["人民團體", "基金會與福利機構"])
local("hl-care", 48578, "社區照顧關懷據點與巷弄長照站", ["人民團體", "社區發展協會"])
local("hl-eval", 48626, "社區照顧關懷據點與巷弄長照站", ["人民團體", "社區發展協會"],
      points=["花蓮縣政府辦理社區照顧關懷據點評鑑與獎勵的規定。", LOCAL_NOTE])
local("kh-elder", 497, "社區與老人福利服務", ["人民團體"],
      points=["為加強推展老人福利服務，補助民間辦理老人福利業務，依老人福利法訂定。", LOCAL_NOTE])
local("ml-elder", 1636, "社區與老人福利服務", ["基金會與福利機構", "人民團體"],
      points=["結合民間團體及相關機構，建立苗栗縣老人服務網絡。", LOCAL_NOTE])
local("cy-elder", 2248, "社區與老人福利服務", ["社區發展協會", "人民團體"])
local("nt-senior", 1152, "樂齡學習", ["人民團體", "學校／大專", "地方政府"],
      points=["鼓勵南投縣所轄各級機關（構）、學校、法人及團體辦理樂齡學習中心，依終身學習法辦理訪視評鑑獎勵。", LOCAL_NOTE])
local("tc-reuse", 2079, "中高齡與高齡就業", ["企業雇主", "人民團體"])
local("tc-health", 1995, "中高齡與高齡就業", ["企業雇主", "帶領人（個人）"],
      target="中高齡及高齡勞工（依臺中市政府勞工局要點）")

# fill from source records
for it in ITEMS:
    if "src" in it:
        r = rec(it["src"])
        it.setdefault("title", r["name"])
        it.setdefault("org", r["org"])
        it.setdefault("level", r["level"] or "中央")
        it.setdefault("region", r["region"] or "全國")
        it.setdefault("status", r["status"])
        if not it.get("target"):
            it["target"] = clean_target(r["target"]) or "依主管機關公告與法規條文"
        it.setdefault("official", [])
        if not it["official"]:
            it["official"] = [("官方來源：" + r["org"], r["url"])]
        it.setdefault("king", [])
        if r["page"] and not it["king"]:
            it["king"] = [(it["src"], "補助王專頁")]
        elif not r["page"] and not it["king"]:
            it["king"] = []
            it["king_note"] = "補助王資料庫收錄此法規（法規資料庫項目，無獨立詳情頁）"
        it["verified"] = r["verified"]
    it.setdefault("extra", [])
    it.setdefault("king_note", "")

THEMES = ["綠色照顧", "銀髮健身與健康促進", "長青學苑", "社區照顧關懷據點與巷弄長照站", "樂齡學習",
          "原住民族與客庄照顧", "文化參與與社區", "社區與老人福利服務", "中高齡與高齡就業"]
WHOS = ["社區發展協會", "人民團體", "農漁會", "學校／大專", "基金會與福利機構", "地方政府", "企業雇主", "帶領人（個人）"]

def ministry(org):
    for key, label in [("農業部", "農業部"), ("國民健康署", "衛生福利部"), ("社會及家庭署", "衛生福利部"), ("衛生福利部", "衛生福利部"),
                       ("教育部", "教育部"), ("客家", "客家委員會"), ("原住民族", "原住民族委員會"), ("文化部", "文化部"),
                       ("勞動部", "勞動部"), ("國家發展", "國家發展委員會")]:
        if key in org:
            return label
    return "地方政府"

for it in ITEMS:
    it["ministry"] = ministry(it["org"])
    it["scope"] = "中央" if it["ministry"] != "地方政府" else "地方"

MINISTRIES = []
for it in ITEMS:
    if it["ministry"] not in MINISTRIES:
        MINISTRIES.append(it["ministry"])

N = len(ITEMS)
N_MIN = len([m for m in MINISTRIES if m != "地方政府"])
N_LOCAL = len([it for it in ITEMS if it["scope"] == "地方"])
N_CENTRAL = N - N_LOCAL

def status_class(s):
    if s == "開放中": return "open"
    if s == "已截止": return "closed"
    return "rolling"

def card(it):
    search = " ".join([it["title"], it["org"], it["target"], it["theme"], it["region"], " ".join(it["who"]), " ".join(it["points"]), it["when"]])
    h = []
    h.append(f'<article class="grant" id="{esc(it["id"])}" data-theme="{esc(it["theme"])}" data-min="{esc(it["ministry"])}" data-who="{esc("|".join(it["who"]))}" data-scope="{esc(it["scope"])}" data-search="{esc(search)}">')
    h.append('<div class="tags">' + f'<span class="tag theme">{esc(it["theme"])}</span>' + f'<span class="tag scope">{esc(it["region"])}</span>' + f'<span class="status {status_class(it["status"])}">{esc(it["status"])}</span></div>')
    h.append(f'<h3>{esc(it["title"])}</h3>')
    h.append('<dl>')
    h.append(f'<dt>主辦機關</dt><dd>{esc(it["org"])}</dd>')
    h.append(f'<dt>補助對象</dt><dd>{esc(it["target"])}</dd>')
    h.append('<dt>補助重點與額度</dt><dd><ul>' + "".join(f"<li>{esc(p)}</li>" for p in it["points"]) + '</ul></dd>')
    h.append(f'<dt>申請時程提醒</dt><dd>{esc(it["when"])}</dd>')
    h.append('<dt>申請身分</dt><dd>' + "、".join(esc(w) for w in it["who"]) + '</dd>')
    h.append('</dl>')
    links = []
    for pid, label in it["king"]:
        links.append(f'<a class="btn king" href="{BK.format(pid)}" target="_blank" rel="noopener">{esc(label)}</a>')
    for url, label in it["extra"]:
        links.append(f'<a class="btn sister" href="{esc(url)}" target="_blank" rel="noopener">{esc(label)}</a>')
    for label, url in it["official"]:
        links.append(f'<a class="btn official" href="{esc(url)}" target="_blank" rel="noopener">{esc(label)}</a>')
    h.append('<div class="links">' + "".join(links) + '</div>')
    if it["king_note"]:
        h.append(f'<p class="note">{esc(it["king_note"])}</p>')
    h.append(f'<p class="note">資料核實日期：{esc(it["verified"])}</p>')
    h.append('</article>')
    return "\n".join(h)

by_id = {it["id"]: it for it in ITEMS}

FOCUS = [
    ("green", "農村社區綠色照顧計畫", "農業部農村水保署", "以綠場域、綠飲食、綠療育、綠陪伴照顧農村高齡者。"),
    ("fitness", "銀髮健身俱樂部", "衛福部國民健康署", "補助既有銀髮健身俱樂部持續營運，提供長者運動健身。"),
    ("academy", "長青學苑", "衛福部社會及家庭署", "社區式多元預防性課程，每班最高獎助6萬元（依115年度基準）。"),
    ("care", "社區照顧關懷據點及巷弄長照站", "衛福部社會及家庭署", "關懷訪視、電話問安、餐飲服務、健康促進，巷弄長照站另加值。"),
    ("senior-center", "樂齡學習", "教育部", "樂齡學習中心、樂齡大學與高齡自主學習團體三種學習管道。"),
]

WHO_TABLE = [
    ("社區發展協會", ["green", "care", "indigenous", "mohw-social", "km-care", "km-club", "cy-elder"]),
    ("人民團體（協會、學會、合作社等）", ["care", "academy", "green", "indigenous", "mohw-social", "moc-equity", "lifelong", "hakka-culture", "employ-reward"]),
    ("農漁會", ["care"]),
    ("學校／大專校院", ["senior-univ", "senior-center", "indigenous", "doc", "moc-equity"]),
    ("原住民族、客家社團與據點", ["indigenous", "hakka-bogong", "hakka-culture"]),
    ("基金會與老人福利機構", ["academy", "elder-service-law", "mohw-social", "tp-academy"]),
    ("地方政府與公所", ["fitness", "senior-center", "hakka-bogong", "silver-talent", "doc"]),
    ("企業雇主", ["keep-employed", "employ-reward", "tc-reuse"]),
    ("合格帶領人（個人）", ["self-group", "moc-equity"]),
]

FAQ = [
    ("社區照顧關懷據點和巷弄長照站有什麼不同？",
     "兩者都由衛生福利部社會及家庭署的計畫支持。社區照顧關懷據點辦理關懷訪視、電話問安、餐飲服務、健康促進活動；設置巷弄長照站可在據點業務費之外另獲加值經費。民間單位向所在地直轄市、縣市政府社會局（處）申請。"),
    ("長青學苑和樂齡學習中心是同一個計畫嗎？",
     "不是。長青學苑由衛生福利部社會及家庭署獎助，財團法人老人福利機構、基金會與立案社會福利團體向地方政府申請；樂齡學習中心由教育部與各地方政府合作，結合在地組織及民間團體辦理，學習對象以55歲以上國民為主。"),
    ("高齡自主學習團體是每年5月、11月申請嗎？",
     "依教育部要點，高齡自主學習團體是在教育部公告期限內申請，近年多在前一年10月至12月受理。每年5月、11月兩階段受理是其他樂齡學習活動的規定。詳細說明請看高齡自主學習補助網與補助王申請指南。"),
    ("同一個活動可以同時申請兩個機關的補助嗎？",
     "多數補助規定已獲其他機關補助的項目不得重複申請，例如高齡自主學習團體實施計畫即有此規定。申請前請逐一確認各計畫的規定，並在申請書中揭露其他補助來源。"),
    ("為什麼有些補助沒有補助王專頁連結？",
     "補助王的法規資料庫項目目前沒有獨立詳情頁，本站改附全國法規資料庫或地方法規查詢系統的官方條文連結，避免連到不存在的頁面。"),
    ("補助金額可以直接當作申請依據嗎？",
     "不可以。本站金額依補助王已核實的年度基準整理，各年度可能調整；實際資格、額度與期限請以主辦機關及地方政府最新公告為準。"),
]

CHECKLIST = [
    "確認申請單位資格：立案證明、章程或捐助章程是否符合該計畫的補助對象。",
    "確認服務對象與人數：例如長青學苑每班須收滿20位65歲以上老人，高齡自主學習團體學員須年滿55歲。",
    "確認受理窗口與期限：多數據點、學苑類補助由地方政府受理或彙整，地方政府期限可能早於中央。",
    "準備計畫書、經費概算表與自籌款規劃；部分補助的資本支出須編列自籌款。",
    "檢查是否已獲其他機關補助同一項目，避免重複申請。",
    "記下核銷與成果填報規定，活動結束後依限辦理結案。",
]

def options(values):
    return "".join(f'<option value="{esc(v)}">{esc(v)}</option>' for v in values)

focus_html = []
for fid, fname, forg, fdesc in FOCUS:
    extra = ""
    if fid == "senior-center":
        extra = '<p class="small"><a href="#senior-univ">樂齡大學</a>　<a href="#self-group">高齡自主學習團體</a>　<a href="' + SENIOR + '">高齡自主學習補助網</a></p>'
    focus_html.append(f'<a class="focus" href="#{fid}"><span class="forg">{esc(forg)}</span><strong>{esc(fname)}</strong><span>{esc(fdesc)}</span></a>{extra and ""}')
    if extra:
        focus_html[-1] = focus_html[-1].replace("</a>", "</a>", 1)
# add 樂齡 links under focus grid separately

who_rows = []
for label, ids in WHO_TABLE:
    links = "、".join(f'<a href="#{i}">{esc(by_id[i]["title"])}</a>' for i in ids)
    who_rows.append(f"<tr><th scope=\"row\">{esc(label)}</th><td>{links}</td></tr>")

faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in FAQ)
cards_html = "\n".join(card(it) for it in ITEMS)

item_list = [{"@type": "ListItem", "position": n + 1, "name": it["title"], "url": f"{SITE}#{it['id']}"} for n, it in enumerate(ITEMS)]
ld = {
  "@context": "https://schema.org",
  "@graph": [
    {"@type": "WebSite", "@id": SITE + "#site", "name": NAME, "alternateName": FULL, "url": SITE, "inLanguage": "zh-Hant-TW",
     "description": DESC, "publisher": {"@id": SITE + "#org"}, "dateModified": UPDATED},
    {"@type": "Organization", "@id": SITE + "#org", "name": "仁禾資訊管理", "url": SITE, "email": "tommyliu2009@gmail.com"},
    {"@type": "CollectionPage", "@id": SITE + "#page", "url": SITE, "name": FULL, "isPartOf": {"@id": SITE + "#site"}, "inLanguage": "zh-Hant-TW",
     "mainEntity": {"@type": "ItemList", "numberOfItems": N, "itemListElement": item_list}},
    {"@type": "FAQPage", "@id": SITE + "#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
  ]
}

page = f"""<!DOCTYPE html>
<html lang="zh-Hant-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(FULL)}</title>
<meta name="description" content="{esc(DESC)}">
<link rel="canonical" href="{SITE}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(FULL)}">
<meta property="og:description" content="{esc(DESC)}">
<meta property="og:url" content="{SITE}">
<meta property="og:locale" content="zh_TW">
<meta property="og:site_name" content="{NAME}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{esc(FULL)}">
<meta name="twitter:description" content="{esc(DESC)}">
<meta name="robots" content="index,follow">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-7374EDFKBH"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-7374EDFKBH');</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>
:root{{--brand:#1f5a3a;--brand2:#143d27;--gold:#b8741a;--bg:#fbf8f1;--ink:#1d241d;--muted:#4d564d;--line:#d9d2c1;--card:#ffffff}}
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth}}
body{{margin:0;font-family:"Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif;font-size:19px;line-height:1.75;color:var(--ink);background:var(--bg)}}
body.large{{font-size:23px}}
a{{color:#0f4c81}}
.wrap{{max-width:1180px;margin:0 auto;padding:0 18px}}
header.top{{background:var(--brand2);color:#fff;position:sticky;top:0;z-index:20;box-shadow:0 2px 6px rgba(0,0,0,.15)}}
header.top .wrap{{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;padding-top:10px;padding-bottom:10px}}
.brand{{font-size:1.5rem;font-weight:800;color:#fff;text-decoration:none}}
.brand small{{display:block;font-size:.75rem;font-weight:500;opacity:.95}}
nav.main{{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center}}
nav.main a{{color:#fff;text-decoration:none;font-weight:600;border-bottom:2px solid transparent}}
nav.main a:hover,nav.main a:focus{{border-bottom-color:#f2c46d}}
.fontbtn{{font:inherit;font-size:.9rem;font-weight:700;padding:6px 12px;border-radius:999px;border:2px solid #f2c46d;background:#f2c46d;color:#2b2208;cursor:pointer}}
.hero{{background:linear-gradient(135deg,#1f5a3a,#2f7a4f 60%,#6b8f3a);color:#fff;padding:38px 0 30px}}
.hero h1{{font-size:2.2rem;line-height:1.3;margin:0 0 10px}}
.hero p{{font-size:1.08rem;margin:0 0 18px;max-width:920px}}
.stats{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:18px}}
.stat{{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.35);border-radius:12px;padding:10px 14px}}
.stat b{{display:block;font-size:1.7rem;line-height:1.2}}
.stat span{{font-size:.9rem}}
.hero form{{display:flex;gap:8px;flex-wrap:wrap}}
.hero input[type=search]{{flex:1 1 320px;font:inherit;padding:12px 14px;border-radius:10px;border:2px solid #fff}}
.hero button{{font:inherit;font-weight:800;padding:12px 20px;border-radius:10px;border:2px solid #f2c46d;background:#f2c46d;color:#2b2208;cursor:pointer}}
section{{padding:34px 0}}
section.alt{{background:#f2ecdf}}
h2{{font-size:1.7rem;color:var(--brand2);margin:0 0 14px;border-left:8px solid var(--gold);padding-left:12px;line-height:1.35}}
.lead{{margin:0 0 16px}}
.focus-grid{{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}}
a.focus{{display:flex;flex-direction:column;gap:6px;background:#fff;border:2px solid var(--line);border-top:8px solid var(--brand);border-radius:14px;padding:14px;text-decoration:none;color:var(--ink);box-shadow:0 2px 6px rgba(0,0,0,.05)}}
a.focus:hover,a.focus:focus{{border-color:var(--brand)}}
a.focus strong{{font-size:1.15rem;color:var(--brand2);line-height:1.4}}
a.focus .forg{{font-size:.85rem;color:var(--muted);font-weight:700}}
.filters{{display:grid;grid-template-columns:repeat(4,1fr) auto;gap:12px;align-items:end;background:#fff;border:2px solid var(--line);border-radius:14px;padding:14px;margin-bottom:12px}}
.filters label{{display:flex;flex-direction:column;font-weight:700;gap:4px;font-size:.95rem}}
select,input[type=search]{{font:inherit;padding:9px 10px;border:2px solid #8c9a8c;border-radius:8px;background:#fff;width:100%}}
button.reset{{font:inherit;font-weight:700;padding:9px 14px;border-radius:8px;border:2px solid var(--brand);background:#fff;color:var(--brand);cursor:pointer;white-space:nowrap}}
#count{{font-weight:700;margin:6px 0 12px}}
.grid{{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}}
.grant{{background:var(--card);border:2px solid var(--line);border-radius:14px;padding:16px 18px;scroll-margin-top:90px}}
.grant:target{{border-color:var(--gold);box-shadow:0 0 0 4px rgba(184,116,26,.25)}}
.grant h3{{font-size:1.22rem;line-height:1.45;margin:6px 0 10px;color:var(--brand2)}}
.tags{{display:flex;flex-wrap:wrap;gap:6px}}
.tag{{display:inline-block;border-radius:999px;padding:1px 12px;font-size:.85rem;font-weight:700}}
.tag.theme{{background:#e3efe4;color:#143d27}}
.tag.scope{{background:#f6ecd8;color:#5a3a08}}
.status{{display:inline-block;border-radius:999px;padding:1px 12px;font-size:.85rem;font-weight:800;color:#fff}}
.status.open{{background:#1d7a3a}}
.status.closed{{background:#8a3b2e}}
.status.rolling{{background:#3d5a80}}
dl{{display:grid;grid-template-columns:7.5em 1fr;gap:6px 10px;margin:0}}
dt{{font-weight:800;color:var(--muted)}}
dd{{margin:0}}
dd ul{{margin:0;padding-left:1.2em}}
.links{{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}}
a.btn{{display:inline-block;padding:6px 12px;border-radius:8px;text-decoration:none;font-weight:700;font-size:.92rem;border:2px solid}}
a.btn.king{{background:var(--brand);border-color:var(--brand);color:#fff}}
a.btn.sister{{background:#fff;border-color:var(--gold);color:#7a4a08}}
a.btn.official{{background:#fff;border-color:#3d5a80;color:#23395b}}
.note{{font-size:.85rem;color:var(--muted);margin:8px 0 0}}
#empty{{display:none;background:#fff;border:2px dashed var(--line);border-radius:12px;padding:18px;text-align:center;font-weight:700}}
.tablewrap{{overflow-x:auto}}
table{{width:100%;border-collapse:collapse;background:#fff}}
th,td{{border:1px solid var(--line);padding:10px 12px;text-align:left;vertical-align:top}}
thead th{{background:#e3efe4;color:#143d27}}
tbody th{{width:14em;background:#faf6ec}}
ol.check{{padding-left:1.4em}}
ol.check li{{margin:6px 0}}
details{{background:#fff;border:2px solid var(--line);border-radius:12px;padding:10px 14px;margin:10px 0}}
summary{{font-weight:800;cursor:pointer;color:var(--brand2)}}
.sisters{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}}
.sisters a{{display:block;background:#fff;border:2px solid var(--line);border-radius:14px;padding:14px;text-decoration:none;color:var(--ink)}}
.sisters strong{{display:block;color:var(--brand2);font-size:1.1rem}}
.small{{font-size:.9rem;color:var(--muted)}}
footer{{background:var(--brand2);color:#fff;padding:24px 0;margin-top:10px}}
footer a{{color:#fff}}
.ad{{margin-top:10px;display:inline-block;background:#fff;color:#1d241d;border-radius:10px;padding:10px 16px;line-height:1.7;font-weight:600}}
@media (max-width:980px){{.focus-grid{{grid-template-columns:repeat(2,1fr)}}.stats{{grid-template-columns:repeat(2,1fr)}}.filters{{grid-template-columns:repeat(2,1fr)}}.grid{{grid-template-columns:1fr}}.sisters{{grid-template-columns:repeat(2,1fr)}}}}
@media (max-width:560px){{body{{font-size:18px}}body.large{{font-size:21px}}.hero h1{{font-size:1.7rem}}.focus-grid{{grid-template-columns:1fr}}.filters{{grid-template-columns:1fr}}dl{{grid-template-columns:1fr}}dt{{margin-top:4px}}.sisters{{grid-template-columns:1fr}}tbody th{{width:auto}}}}
</style>
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="#top">{NAME}<small>長青・樂齡・高齡族群補助總整理</small></a>
<nav class="main" aria-label="主選單">
<a href="#focus">焦點計畫</a><a href="#list">補助查詢</a><a href="#who">對象速查</a><a href="#checklist">申請準備</a><a href="#faq">常見問題</a><a href="#sisters">姐妹站</a>
<button type="button" class="fontbtn" id="fontbtn" aria-pressed="false">字體放大</button>
</nav>
</div></header>

<main id="top">
<div class="hero"><div class="wrap">
<h1>{NAME}</h1>
<p>把綠色照顧、銀髮健身俱樂部、長青學苑、社區照顧關懷據點及巷弄長照站、樂齡學習，以及伯公照護站、文化健康站、中高齡就業等針對長青樂齡族群的補助整理在一起，方便長青團體與承辦人員比較資格、額度與申請時程。</p>
<div class="stats">
<div class="stat"><b id="stat-n">{N}</b><span>收錄補助（筆）</span></div>
<div class="stat"><b>{N_MIN}</b><span>中央部會</span></div>
<div class="stat"><b>{N_LOCAL}</b><span>地方政府補助（筆）</span></div>
<div class="stat"><b>55歲以上</b><span>主要服務對象（各計畫規定不同）</span></div>
</div>
<form id="hero-search" role="search">
<label for="hero-q" style="position:absolute;left:-9999px">搜尋補助</label>
<input type="search" id="hero-q" placeholder="輸入關鍵字，例如：綠色照顧、共餐、客家、就業">
<button type="submit">搜尋</button>
</form>
</div></div>

<section id="focus"><div class="wrap">
<h2>焦點精選：五大核心計畫</h2>
<p class="lead">點選卡片可直接跳到該補助的詳細說明。</p>
<div class="focus-grid">
{"".join(focus_html)}
</div>
<p class="small" style="margin-top:12px">樂齡學習包含三種管道：<a href="#senior-center">樂齡學習中心</a>、<a href="#senior-univ">樂齡大學</a>、<a href="#self-group">高齡自主學習團體</a>；案例與帶領人培訓請看 <a href="{SENIOR}">高齡自主學習補助網</a>。</p>
</div></section>

<section id="list" class="alt"><div class="wrap">
<h2>補助查詢</h2>
<div class="filters">
<label for="f-theme">補助主題<select id="f-theme"><option value="">全部主題</option>{options(THEMES)}</select></label>
<label for="f-min">主辦部會<select id="f-min"><option value="">全部部會</option>{options(MINISTRIES)}</select></label>
<label for="f-who">申請身分<select id="f-who"><option value="">全部身分</option>{options(WHOS)}</select></label>
<label for="f-q">關鍵字<input type="search" id="f-q" placeholder="計畫名稱、對象、地區"></label>
<button type="button" class="reset" id="f-reset">重設篩選</button>
</div>
<p id="count" aria-live="polite"></p>
<div class="grid" id="grant-list">
{cards_html}
</div>
<p id="empty">找不到符合條件的補助，請改用其他關鍵字或按「重設篩選」。</p>
<p class="small">本站內容整理自補助王資料庫與各主管機關公開資料，最後核對日：2026 年 12 月 28 日。規定可能調整，申請前請以主辦機關及地方政府最新公告為準。本網站僅供參考，非政府官方網站。</p>
</div></section>

<section id="who"><div class="wrap">
<h2>我們適合申請哪一種？</h2>
<p class="lead">依申請單位的身分類型，快速找出可以優先了解的補助。實際資格仍以各計畫規定為準。</p>
<div class="tablewrap"><table>
<thead><tr><th scope="col">申請身分</th><th scope="col">可優先了解的補助</th></tr></thead>
<tbody>
{"".join(who_rows)}
</tbody></table></div>
</div></section>

<section id="checklist" class="alt"><div class="wrap">
<h2>申請準備清單</h2>
<ol class="check">
{"".join(f"<li>{esc(c)}</li>" for c in CHECKLIST)}
</ol>
</div></section>

<section id="faq"><div class="wrap">
<h2>常見問題</h2>
{faq_html}
</div></section>

<section id="sisters" class="alt"><div class="wrap">
<h2>姐妹站導覽</h2>
<div class="sisters">
<a href="https://www.subsidyking.tw/"><strong>補助王</strong><span>中央與地方補助總查詢</span></a>
<a href="{SENIOR}"><strong>高齡自主學習補助網</strong><span>高齡自主學習團體、案例與帶領人培訓</span></a>
<a href="https://ltc.subsidyking.tw/"><strong>長照補助網</strong><span>長照服務申請流程與給付額度</span></a>
<a href="https://home.subsidyking.tw/"><strong>網站總覽</strong><span>仁禾資訊管理網站一覽</span></a>
</div>
</div></section>
</main>

<footer><div class="wrap">
<div>維護：仁禾資訊管理</div>
<div class="ad">仁禾資訊管理<br><a href="mailto:tommyliu2009@gmail.com">tommyliu2009@gmail.com</a><br>Line 帳號: tommyliu2009</div>
</div></footer>

<script>
(function(){{
  var cards = Array.prototype.slice.call(document.querySelectorAll('.grant'));
  var ft = document.getElementById('f-theme'), fm = document.getElementById('f-min'), fw = document.getElementById('f-who'), fq = document.getElementById('f-q');
  var count = document.getElementById('count'), empty = document.getElementById('empty');
  function apply(){{
    var t = ft.value, m = fm.value, w = fw.value, q = fq.value.trim().toLowerCase();
    var shown = 0;
    cards.forEach(function(c){{
      var ok = (!t || c.dataset.theme === t) && (!m || c.dataset.min === m) && (!w || c.dataset.who.split('|').indexOf(w) >= 0) && (!q || c.dataset.search.toLowerCase().indexOf(q) >= 0);
      c.hidden = !ok;
      if (ok) shown++;
    }});
    count.textContent = '符合條件：' + shown + ' 筆（共 ' + cards.length + ' 筆）';
    empty.style.display = shown ? 'none' : 'block';
  }}
  [ft, fm, fw].forEach(function(el){{ el.addEventListener('change', apply); }});
  fq.addEventListener('input', apply);
  document.getElementById('f-reset').addEventListener('click', function(){{ ft.value = ''; fm.value = ''; fw.value = ''; fq.value = ''; document.getElementById('hero-q').value = ''; apply(); }});
  document.getElementById('hero-search').addEventListener('submit', function(e){{
    e.preventDefault();
    ft.value = ''; fm.value = ''; fw.value = '';
    fq.value = document.getElementById('hero-q').value;
    apply();
    document.getElementById('list').scrollIntoView();
  }});
  document.querySelectorAll('a[href^="#"]').forEach(function(a){{
    a.addEventListener('click', function(){{
      var id = a.getAttribute('href').slice(1);
      var el = document.getElementById(id);
      if (el && el.classList.contains('grant') && el.hidden) {{ ft.value = ''; fm.value = ''; fw.value = ''; fq.value = ''; apply(); }}
    }});
  }});
  var fb = document.getElementById('fontbtn');
  function setLarge(on){{
    document.body.classList.toggle('large', on);
    fb.textContent = on ? '標準字體' : '字體放大';
    fb.setAttribute('aria-pressed', on ? 'true' : 'false');
    try {{ localStorage.setItem('evergreen-large', on ? '1' : '0'); }} catch (e) {{}}
  }}
  var saved = false;
  try {{ saved = localStorage.getItem('evergreen-large') === '1'; }} catch (e) {{}}
  setLarge(saved);
  fb.addEventListener('click', function(){{ setLarge(!document.body.classList.contains('large')); }});
  apply();
}})();
</script>
</body>
</html>
"""

open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
open(os.path.join(HERE, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
open(os.path.join(HERE, "sitemap.xml"), "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    f'  <url><loc>{SITE}</loc><lastmod>{UPDATED}</lastmod></url>\n</urlset>\n')
lines = [f"# {NAME}", "", f"> {DESC}", "",
         f"- 收錄補助：{N} 筆（中央 {N_CENTRAL} 筆、地方政府 {N_LOCAL} 筆）",
         "- 焦點計畫：農村社區綠色照顧計畫、銀髮健身俱樂部、長青學苑、社區照顧關懷據點及巷弄長照站、樂齡學習（樂齡學習中心、樂齡大學、高齡自主學習團體）",
         "", "## 頁面", f"- [首頁]({SITE})：焦點計畫、補助查詢與篩選、對象速查、申請準備清單、常見問題", "", "## 收錄補助"]
for it in ITEMS:
    lines.append(f"- {it['title']}（{it['org']}）")
lines += ["", "## 姐妹站", "- [補助王](https://www.subsidyking.tw/)", f"- [高齡自主學習補助網]({SENIOR})",
          "- [長照補助網](https://ltc.subsidyking.tw/)", "- [網站總覽](https://home.subsidyking.tw/)", "", "維護：仁禾資訊管理", ""]
open(os.path.join(HERE, "llms.txt"), "w", encoding="utf-8").write("\n".join(lines))
open(os.path.join(HERE, "favicon.svg"), "w", encoding="utf-8").write(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#1f5a3a"/>'
    '<circle cx="32" cy="22" r="9" fill="#f2c46d"/><path d="M14 52c3-12 10-18 18-18s15 6 18 18z" fill="#ffffff"/>'
    '<path d="M44 14c6 1 9 5 8 11-6-1-9-5-8-11z" fill="#9fd18b"/></svg>\n')
print("built", HOST, "items", N, "central", N_CENTRAL, "local", N_LOCAL, "ministries", MINISTRIES)
