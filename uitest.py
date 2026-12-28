import sys, json
from playwright.sync_api import sync_playwright
url = sys.argv[1]
tag = sys.argv[2] if len(sys.argv) > 2 else "local"
res = {}
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for name, vp in (("pc", {"width": 1440, "height": 900}), ("mobile", {"width": 390, "height": 844})):
        pg = b.new_page(viewport=vp)
        errs, fails = [], []
        pg.on("console", lambda m: errs.append("console:" + m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append("pageerror:" + str(e)))
        pg.on("requestfailed", lambda r: fails.append(r.url + " " + str(r.failure)))
        pg.on("response", lambda r: fails.append(f"{r.status} {r.url}") if r.status >= 400 else None)
        resp = pg.goto(url, wait_until="networkidle", timeout=60000)
        out = {"status": resp.status, "title": pg.title()}
        vis = lambda: pg.locator(".grant:visible").count()
        out["total"] = pg.locator(".grant").count()
        out["visible_all"] = vis()
        out["count_text"] = pg.locator("#count").inner_text()
        pg.select_option("#f-theme", "樂齡學習")
        out["theme_樂齡學習"] = vis()
        pg.select_option("#f-theme", "")
        pg.select_option("#f-min", "農業部")
        out["min_農業部"] = vis()
        pg.select_option("#f-min", "")
        pg.select_option("#f-who", "農漁會")
        out["who_農漁會"] = vis()
        pg.select_option("#f-who", "企業雇主")
        out["who_企業雇主"] = vis()
        pg.select_option("#f-who", "")
        pg.fill("#f-q", "共餐")
        out["search_共餐"] = vis()
        pg.fill("#f-q", "zzzzqqq")
        out["search_none"] = vis()
        out["empty_shown"] = pg.locator("#empty").is_visible()
        pg.click("#f-reset")
        out["after_reset"] = vis()
        pg.fill("#hero-q", "綠色照顧")
        pg.click("#hero-search button")
        pg.wait_for_timeout(600)
        out["hero_search_綠色照顧"] = vis()
        pg.click("#f-reset")
        base = pg.evaluate("getComputedStyle(document.body).fontSize")
        pg.click("#fontbtn")
        big = pg.evaluate("getComputedStyle(document.body).fontSize")
        label_big = pg.locator("#fontbtn").inner_text()
        pg.click("#fontbtn")
        back = pg.evaluate("getComputedStyle(document.body).fontSize")
        out["font"] = [base, big, label_big, back, pg.locator("#fontbtn").inner_text()]
        pg.locator("#focus a.focus").nth(3).click()
        pg.wait_for_timeout(800)
        out["focus_jump_hash"] = pg.evaluate("location.hash")
        out["focus_target_visible"] = pg.locator("#care").is_visible()
        pg.locator("details").first.locator("summary").click()
        out["faq_open"] = pg.locator("details").first.get_attribute("open") is not None
        out["hscroll"] = pg.evaluate("document.documentElement.scrollWidth > document.documentElement.clientWidth + 1")
        out["scrollWidth"] = pg.evaluate("document.documentElement.scrollWidth")
        out["ad"] = pg.locator(".ad").inner_text()
        out["stat_n"] = pg.locator("#stat-n").inner_text()
        out["errors"] = errs
        out["failed_requests"] = fails
        pg.evaluate("window.scrollTo(0,0)")
        pg.screenshot(path=f"shot_{tag}_{name}.png", full_page=False)
        pg.screenshot(path=f"shot_{tag}_{name}_full.png", full_page=True)
        res[name] = out
    b.close()
print(json.dumps(res, ensure_ascii=False, indent=1))
