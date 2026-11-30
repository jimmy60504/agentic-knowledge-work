#!/usr/bin/env python3
"""第十二週投影片用的工作台畫面：做法同第十一週的 shots.py，存到 assets/week12-shots/。

只切換情境、打開事件與設定頁，不按會寫入資料的按鈕。截圖含真實的測站與波形，只供課堂投影，不進 git。
用法（工作台在 8952 埠執行時）：~/cwa/venv-shots/bin/python assets/week12-diagrams/shots.py [代號 ...]
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("w11shots", HERE.parent / "week11-diagrams/shots.py")
w11 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(w11)
w11.OUT = HERE.parent / "week12-shots"
go = w11.go


def s_pick(page):
    go(page, "pick", "21010001.P26", 7000)


def s_pick_bad(page):
    go(page, "pick", "21010139.P26", 9000)


def s_cut_anchor(page):
    go(page, "cut", None, 2000)
    page.evaluate("() => window.crGotoSlot('2026-09-02', 30)")   # 9/02 沒有時間窗：以 C file 的錨點進入連續資料
    page.wait_for_timeout(8000)


w11.SHOTS.clear()
w11.SHOTS.update({"pick": (s_pick, None), "pick-bad": (s_pick_bad, None), "cut-anchor": (s_cut_anchor, None)})
w11.PAGES.clear()
w11.PAGES.update({"set-news": "/settings.html#news", "set-env": "/settings.html#env", "set-looks": "/settings.html#looks"})



def looks_tall():
    """設定頁「外觀」整頁（功能色一覽在下方）：另開 1600×1700 的視窗截取。"""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        ctx = br.new_context(viewport={"width": 1600, "height": 1700}, device_scale_factor=2, locale="zh-TW")
        p = ctx.new_page()
        p.goto(w11.BASE + "/settings.html#looks", wait_until="load")
        p.wait_for_timeout(3000)
        p.screenshot(path=str(w11.OUT / "set-looks-tall.png"))
        br.close()


if __name__ == "__main__":
    if sys.argv[1:] == ["looks-tall"]:
        looks_tall()
    else:
        w11.main()
