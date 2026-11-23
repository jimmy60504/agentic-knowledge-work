#!/usr/bin/env python3
"""第十一週投影片用的工作台畫面：以 Playwright 開啟執行中的工作台（8952 埠），截取整個視窗或指定區塊，存到 assets/week11-shots/。

做法沿用工作台的 app/tools/help_shots.py：打開測試資料夾（0901-測試），不選使用者，不寫入任何人的版面與個人設定；
只切換情境、打開時間窗或事件、點選分頁，不按會寫入資料的按鈕。截圖含真實的測站與波形，只供課堂投影，不進 git。

用法（工作台在 8952 埠執行時）：~/cwa/venv-shots/bin/python assets/week11-diagrams/shots.py [代號 ...]
"""
from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

OUT = Path(__file__).resolve().parents[1] / "week11-shots"
BASE = "http://localhost:8952"
LSK_PROJECT, LSK_USER = "proto-v2-project", "proto-v2-user"
FOLDER = "Jimmy-workspace"   # 這台電腦沒有 0901-測試；只切換與點選，不寫入
WINDOW, EVENT = "21010001.A26", "21010001.P26"


def ov(page):
    return page.locator('iframe[src^="/overview.html"]').first.content_frame


def wins(page):
    return page.locator('iframe[src*="p=wins"]').first.content_frame


def go(page, scen, open_=None, wait=3000):
    page.evaluate("(k) => window.grpScenario(k)", scen)
    page.wait_for_timeout(800)
    if open_:
        page.evaluate("(n) => { if (location.hash !== '#' + n) location.hash = n; }", open_)
    page.wait_for_timeout(wait)


def s_project(page):
    go(page, "project")


def s_qc(page):
    go(page, "qc")
    f = ov(page)
    f.locator("#ov-table tr[data-i]").first.click()
    page.wait_for_timeout(2500)


def s_catalog(page):
    go(page, "catalog")


def s_cut_ai(page):
    go(page, "cut", None, 5000)   # 打開時間窗會進入時間窗層級（定地震），切地震停在連續資料層級
    try:
        wins(page).locator('#wn-tab button[data-t="ai"]').click()
    except Exception as e:  # noqa: BLE001
        print("  AI 候選的切換：", e)
    page.wait_for_timeout(1500)


def s_cut_iii(page):
    go(page, "cut", None, 3000)
    wins(page).locator('#wn-tab button[data-t="wins"]').click()
    page.wait_for_timeout(1000)


def s_pick(page):
    go(page, "pick", EVENT, 6000)


def s_pick_bad(page):
    go(page, "pick", "21010139.P26", 9000)


def s_pickwin(page):
    go(page, "pickWin", WINDOW, 4000)


SHOTS = {
    "project": (s_project, None),
    "qc": (s_qc, None),
    "catalog": (s_catalog, None),
    "cut-ai": (s_cut_ai, None),
    "cut-wins": (s_cut_iii, None),
    "pick": (s_pick, None),
    "pick-bad": (s_pick_bad, None),
    "pickwin": (s_pickwin, None),
}
PAGES = {   # 獨立的頁面：網址
    "help-scen": "/help.html#scen",
    "help-tut": "/help.html",
    "help-qc": "/help.html#qc",
    "help-cut": "/help.html#cut",
    "set-feedback": "/settings.html#feedback",
    "set-usage": "/settings.html#usage",
    "set-env": "/settings.html#env",
    "set-mlparam": "/settings.html#mlparam",
    "set-keys": "/settings.html#keys",
}


def main():
    want = sys.argv[1:] or [*SHOTS, *PAGES]
    with urllib.request.urlopen(BASE + "/api/projects", timeout=10) as r:
        proj = next(p for p in json.load(r)["projects"] if p.get("name") == FOLDER and p.get("out_dir"))
    OUT.mkdir(exist_ok=True)
    with sync_playwright() as pw:
        try:
            br = pw.chromium.launch(channel="chrome")
        except Exception:  # noqa: BLE001
            br = pw.chromium.launch()
        ctx = br.new_context(viewport={"width": 1600, "height": 900}, device_scale_factor=2, locale="zh-TW")
        ctx.add_init_script(f"try {{ localStorage.setItem({json.dumps(LSK_PROJECT)}, {json.dumps(proj['id'])}); localStorage.removeItem({json.dumps(LSK_USER)}); }} catch (e) {{}}")
        page = ctx.new_page()
        page.goto(f"{BASE}/pick.html?level=window", wait_until="load")
        page.wait_for_function("typeof window.grpScenario === 'function'")
        page.wait_for_timeout(2500)
        for k in want:
            if k in SHOTS:
                SHOTS[k][0](page)
                page.screenshot(path=str(OUT / f"{k}.png"))
            elif k in PAGES:
                p2 = ctx.new_page()
                p2.goto(BASE + PAGES[k], wait_until="load")
                p2.wait_for_timeout(2500)
                p2.screenshot(path=str(OUT / f"{k}.png"))
                p2.close()
            print(k)
        br.close()


if __name__ == "__main__":
    main()
