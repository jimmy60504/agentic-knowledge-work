#!/usr/bin/env python3
"""第十一週投影片：每頁產生一份 HTML，再以 Chrome 無頭模式輸出 1600×900 的 PNG（2 倍解析度）。

用法：python3 assets/week11-diagrams/slides/build.py [頁碼 ...]
內容依 drafts/32-week11-slides.md。版面以整頁的實際畫面與示意圖為主（使用者 11-24 決定），文字留在備註。
實際畫面取自 assets/week11-shots/（assets/week11-diagrams/shots.py 產生，含真實資料，不進 git，只供課堂投影）；示意圖的波形為虛構。
配色、icon 與共用元件沿用第八至十週的 build.py。
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W10 = HERE.parents[1] / "week10-diagrams/slides/build.py"
_spec = importlib.util.spec_from_file_location("w10build", W10)
w10 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(w10)
w8, w9 = w10.w8, w10.w9

INK, MUTED, LINE, BG, ACCENT, ACCENT_BG, BLUE, BLUE_BG = w8.INK, w8.MUTED, w8.LINE, w8.BG, w8.ACCENT, w8.ACCENT_BG, w8.BLUE, w8.BLUE_BG
ACCENT_D, BLUE_D, GOOD = w8.ACCENT_D, w8.BLUE_D, w8.GOOD
CSS, ic, badge, arrow, wave, shot = w8.CSS, w8.ic, w8.badge, w8.arrow, w8.wave, w8.shot
icard = w9.icard
w8.ICONS.update({
    "key": '<circle cx="7.5" cy="15.5" r="5.5"/><path d="m21 2-9.6 9.6M15.5 7.5l3 3L22 7l-3-3"/>',
    "magnet": '<path d="m6 15-4-4 6.75-6.77a7.79 7.79 0 0 1 11 11L13 22l-4-4 6.39-6.36a2.14 2.14 0 0 0-3-3Z"/><path d="m5 8 4 4M12 15l4 4"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/>',
    "package": '<path d="m7.5 4.3 9 5.2M21 8a2 2 0 0 0-1-1.7l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.7l7 4a2 2 0 0 0 2 0l7-4a2 2 0 0 0 1-1.7Z"/><path d="M3.3 7 12 12l8.7-5M12 22V12"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
    "download": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M7 10l5 5 5-5M12 15V3"/>',
    "copy": '<rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>',
    "cpu": '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 1v3M15 1v3M9 20v3M15 20v3M20 9h3M20 14h3M1 9h3M1 14h3"/>',
    "book": '<path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20"/>',
    "cube": '<path d="M21 16V8a2 2 0 0 0-1-1.7l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.7l7 4a2 2 0 0 0 2 0l7-4a2 2 0 0 0 1-1.7Z"/><path d="M3.3 7 12 12l8.7-5M12 22V12"/>',
})

SLIDES = {}
FIG = False  # True 時輸出網頁文章用的圖，不含實際畫面
SHOTS = HERE.parents[1] / "week11-shots"
REAL = "開發中的工作台畫面（app 0.261124.1），課堂投影用"
FOOT = "第十一週｜Agentic 開發與維運"


def slide(no, name, sec, title, msg):
    def deco(fn):
        SLIDES[no] = (name, sec, title, msg, fn)
        return fn
    return deco


def img(name, w, style=""):
    return f'<img src="{(SHOTS / name).as_uri()}" style="width:{w}px;display:block;border-radius:10px;border:1.5px solid {LINE};{style}">'


def crop(name, sx, sy, sw, sh, W):
    """以截圖的 CSS 座標（1600×900）裁切一塊，寬度縮放為 W。"""
    k = W / sw
    return (f'<div style="width:{W}px;height:{sh * k:.0f}px;overflow:hidden;border-radius:10px;border:1.5px solid {LINE};position:relative;background:#fff">'
            f'<img src="{(SHOTS / name).as_uri()}" style="position:absolute;width:{1600 * k:.0f}px;left:{-sx * k:.0f}px;top:{-sy * k:.0f}px"></div>')


def mark(n, x, y):
    return w8.marker(n, x, y)


def marked(inner, marks, w):
    return f'<div style="position:relative;width:{w}px">{inner}{"".join(mark(i + 1, x, y) for i, (x, y) in enumerate(marks))}</div>'


def legend(items, fs=24):
    return "".join(f'<div class="row" style="gap:12px;align-items:flex-start"><span class="row" style="width:36px;height:36px;border-radius:50%;background:{ACCENT_D};color:#fff;font-size:21px;font-weight:700;justify-content:center;flex:none">{i + 1}</span>'
                   f'<div><div style="font-size:{fs}px;font-weight:700;line-height:1.3">{t}</div><div style="font-size:{fs - 4}px;color:{MUTED};line-height:1.4">{d}</div></div></div>' for i, (t, d) in enumerate(items))


def keycap(t):
    return f'<span style="display:inline-block;padding:2px 10px;border:1.5px solid {LINE};border-bottom-width:3px;border-radius:7px;background:#fff;font-size:20px;font-weight:700;font-family:monospace">{t}</span>'


def realnote():
    return f'<div class="note">{REAL}</div>'


# ---------------- 第 1 頁
@slide(1, "cover", "", "", "")
def s1():
    w = wave(1600, 260, 31, onset=.42, amp=.9, noise=.04, color=BLUE, sw=1.5)
    four = [("target", "核心問題"), ("user", "由人決定"), ("book", "依實際作業"), ("shield", "更新與資安")]
    chain = arrow(30).join(f'<div class="row" style="gap:8px;font-size:28px;font-weight:600">{ic(i, 34, BLUE_D)}{t}</div>' for i, t in four)
    return (f'<div class="abs" style="left:-70px;top:360px;opacity:.45">{w}</div>'
            f'<div class="abs" style="left:0;top:-20px"><div style="font-size:26px;color:{ACCENT_D};font-weight:600">{FOOT}</div>'
            f'<div style="font-size:84px;font-weight:700;line-height:1.25;margin-top:14px">DevOps 與 CI/CD：<br>交付試用前的準備</div>'
            f'<div style="font-size:32px;color:{MUTED};margin-top:12px">介面已經整併，交給同仁之前還要完成的事</div></div>'
            f'<div class="abs row" style="left:0;bottom:30px;gap:14px">{chain}</div>')


# ---------------- 第 2 頁
@slide(2, "start", "開場", "本週的起點", "介面已經整併，但只有開發者用過")
def s2():
    left = (f'<div class="card col" style="width:440px;gap:14px;align-items:center;justify-content:center;padding:30px">'
            f'<div class="row" style="gap:18px">{badge("user", "b", 54)}{arrow(40, MUTED, True)}{badge("users", "a", 54)}</div>'
            f'<div class="t" style="text-align:center;font-size:32px">開發者 → 同仁</div>'
            f'<div class="s" style="text-align:center">第十週把各步驟併成同一個工作台<br>本週同仁以隨身碟重新安裝，第一次試用</div>'
            f'<span class="tag a" style="margin-top:8px">app 0.261124.1</span></div>')
    qs = [("target", "1", "功能與情境是否必要", "以核心問題檢視，合併重複的情境"),
          ("user", "2", "建議與決定如何區分", "模型的挑選、QC 的通過，由人確認"),
          ("book", "3", "如何學會操作、回報問題", "教學、預設值、回報與使用紀錄"),
          ("shield", "4", "修正如何安全送達", "線上更新" if FIG else "線上更新與依架構規劃資安")]
    rows = "".join(f'<div class="card row" style="gap:18px;padding:16px 22px"><span style="font-size:40px;font-weight:700;color:{ACCENT};width:48px">{n}</span>{ic(i, 40, BLUE_D)}'
                   f'<div><div class="t">{t}</div><div class="s" style="font-size:22px">{d}</div></div></div>' for i, n, t, d in qs)
    return f'<div class="row" style="gap:30px;height:100%;align-items:stretch">{left}<div class="col" style="flex:1;gap:12px;justify-content:center">{rows}</div></div>'


# ---------------- 第 3 頁
SCEN = [("bot", "AI 掃描", "這個候選為什麼是地震"), ("scissors", "切事件", "這段為什麼要切，起訖為什麼在這裡"), ("pin", "定位", "這個到時為什麼在這裡，震央為什麼在這裡"),
        ("shield", "QC", "這筆為什麼可以通過，或為什麼退回"), ("inbox", "入庫", "這筆為什麼送往這個去處")]


@slide(3, "core", "以核心問題檢視功能與情境", "各情境的核心問題", "每個功能都應該協助人回答這個情境的核心問題")
def s3():
    rows = "".join(f'<div class="row" style="gap:16px;padding:13px 20px;border-bottom:1.5px solid {LINE}">{ic(i, 34, BLUE_D)}<span style="font-size:27px;font-weight:700;width:130px">{t}</span>'
                   f'<span style="font-size:27px">{q}</span></div>' for i, t, q in SCEN)
    table = f'<div class="card col" style="width:860px;padding:6px 0">{rows}</div>'
    roles = [("eye", "提供證據", "單站的初動、多站的走時、地圖上的殘差"), ("list", "前往下一筆", "時間軸、事件列表、檢查清單"), ("pencil", "記錄決定", "保留、刪除、切時間窗、存檔、退回")]
    rc = "".join(icard(i, "b", t, d, "padding:14px 18px", 30) for i, t, d in roles)
    out = (f'<div class="card a row" style="gap:14px;padding:14px 18px">{ic("trash", 30, ACCENT_D)}<div><div style="font-size:24px;font-weight:700">三種都說不上</div>'
           f'<div style="font-size:20px">即為移除或合併的候選</div></div></div>')
    prob = (f'<div class="note" style="margin-top:6px">檢視自動挑波：到時旁只有模型的機率。原則：「為什麼在這裡」要用物理證據回答</div>')
    return (f'<div class="row" style="gap:26px;height:100%;align-items:stretch"><div class="col" style="gap:10px">{table}{prob}</div>'
            f'<div class="col" style="flex:1;gap:12px"><div class="row" style="gap:10px;font-size:24px;font-weight:700">{ic("layers", 28, ACCENT_D)}功能的三種角色</div>{rc}{out}</div></div>')


# ---------------- 第 4 頁
@slide(4, "merge", "以核心問題檢視功能與情境", "合併情境", "核心問題相同的情境合併，沒有內容可看的面板改為指令")
def s4():
    def chip(t, kind="", strike=False):
        st = f"text-decoration:line-through;color:{MUTED};" if strike else ""
        return f'<span class="tag {kind}" style="font-size:21px;{st}">{t}</span>'
    before = f'<div class="row" style="gap:6px;flex-wrap:wrap;width:330px">{chip("專案")}{chip("切地震")}{chip("AI 掃描", "", True)}{chip("定地震")}{chip("QC", "", True)}{chip("入庫", "", True)}</div>'
    after = f'<div class="row" style="gap:6px;flex-wrap:wrap">{chip("專案（含 QC 與入庫）", "a")}{chip("切地震（含 AI 掃描）", "b")}{chip("定地震")}</div>'
    head = f'<div class="row" style="gap:14px;margin-bottom:12px"><span class="note">情境</span>{before}{arrow(40, ACCENT_D)}{after}</div>'
    a = marked(crop("cut-ai.png", 1050, 370, 550, 530, 440), [(31, 13), (78, 27), (50, 71)], 440)
    b = marked(crop("qc.png", 180, 100, 1420, 800, 820), [(18, 11), (40, 11), (67, 75)], 820)
    ca = f'<div class="col" style="gap:6px"><div class="row" style="gap:10px"><span class="tag b">切事件</span><span class="note">① AI 候選　② 接受即成為時間窗　③ 標出掃過的範圍</span></div>{a}</div>'
    cb = f'<div class="col" style="gap:6px"><div class="row" style="gap:10px"><span class="tag a">專案</span><span class="note">① 分頁決定能做什麼　② 一次通過　③ 在檢查面板審核，不換層級</span></div>{b}</div>'
    return f'<div class="col" style="height:100%">{head}<div class="row" style="gap:30px;align-items:flex-start;white-space:nowrap">{ca}{cb}</div><div style="margin-top:auto">{realnote()}</div></div>'


# ---------------- 第 5 頁
def picktrace(label, seed, picks, w=900, h=70, onset=.4):
    """示意的單站波形，picks：[(位置 0–1, 相位, 待檢查)]。"""
    ws = wave(w, h, seed, onset=onset, amp=.85, noise=.05, color=INK, sw=1.3)
    ms = ""
    for x, ph, pend in picks:
        col = ACCENT_D if ph == "P" else BLUE_D
        line = f"border-left:3px {'dashed' if pend else 'solid'} {col};"
        lab = (f'<span style="position:absolute;top:-2px;left:6px;font-size:17px;font-weight:700;color:{col};'
               f'{"background:#fff;border:2px dashed " + col + ";border-radius:5px;padding:0 5px" if pend else ""}">{ph}{"?" if pend else ""}</span>')
        ms += f'<div style="position:absolute;left:{x * 100}%;top:0;bottom:0;{line}">{lab}</div>'
    return (f'<div class="row" style="gap:12px"><span style="width:70px;font-size:20px;font-weight:700;font-family:monospace">{label}</span>'
            f'<div style="position:relative;width:{w}px;height:{h}px">{ws}{ms}</div></div>')


@slide(5, "check", "建議由程式提出，決定由人做出", "模型挑選的檢查", "模型的挑選經人檢查之後才算數")
def s5():
    tr = (picktrace("ST01", 3, [(.40, "P", False), (.62, "S", False)], onset=.4)
          + picktrace("ST02", 5, [(.45, "P", True), (.70, "S", True)], onset=.45)
          + picktrace("ST03", 8, [(.49, "P", True)], onset=.49)
          + picktrace("ST04", 11, [(.52, "P", False), (.78, "S", True)], onset=.52))
    lg = (f'<div class="row" style="gap:26px;font-size:21px;margin-top:6px"><span class="row" style="gap:8px"><span style="width:30px;border-top:3px solid {ACCENT_D}"></span>人挑的</span>'
          f'<span class="row" style="gap:8px"><span style="width:30px;border-top:3px dashed {ACCENT_D}"></span>模型挑的，待檢查</span><span class="note">示意，波形為虛構</span></div>')
    left = f'<div class="card col" style="gap:10px;padding:20px 22px">{tr}{lg}</div>'
    keys = [(keycap("↓") + keycap("↑"), "下一筆、上一筆，單站隨之換站"), (keycap("Enter"), "保留"), (keycap("Delete"), "刪除"), (keycap("Shift") + "＋" + keycap("Enter"), "保留全部")]
    kl = "".join(f'<div class="row" style="gap:12px;font-size:23px;padding:4px 0"><span class="row" style="gap:4px;width:200px">{k}</span>{t}</div>' for k, t in keys)
    rules = [("cross", "不參與定位", "以不計算的權重送進定位；保留的不夠時才試算並標明"), ("file", "不寫進存檔與輸出", "存檔、輸出相位檔時移除"), ("warn", "存檔前提醒", "事件列表另列待檢查的數量")]
    rc = "".join(icard(i, "", t, d, "padding:10px 14px", 26) for i, t, d in rules)
    right = (f'<div class="col" style="flex:1;gap:10px"><div class="card b col" style="padding:14px 18px"><div class="row" style="gap:10px;font-size:24px;font-weight:700;margin-bottom:4px">{ic("keyboard", 28, BLUE_D)}檢查清單</div>{kl}</div>{rc}</div>')
    return f'<div class="row" style="gap:24px;height:100%;align-items:flex-start">{left}{right}</div>'


# ---------------- 第 6 頁
@slide(6, "qc", "建議由程式提出，決定由人做出", "QC 通過才能入庫", "程式挑出沒有疑問的事件，通過仍由人按下")
def s6():
    W = 1000
    shot_ = marked(img("qc.png", W), [(28, 21), (47, 21), (78, 78), (68, 95)], W)
    items = [("待 QC 分頁", "只有 QC 通過的事件才算可入庫"), ("沒有問題的全部通過", "規則庫沒有擋下也沒有提示的事件"), ("在檢查面板審核", "確認、退回或異常，有提示的逐筆處理"), ("修改歷史", "記下按下的人與「一次通過」")]
    num = (f'<div class="card a col" style="gap:4px;padding:14px 18px;margin-top:auto"><div class="row" style="gap:10px;align-items:baseline"><span class="big" style="color:{ACCENT_D};font-size:54px">52</span><span style="font-size:24px">/ 130 筆沒有任何提示</span></div>'
           f'<div style="font-size:20px;line-height:1.45">不做成存檔時自動通過：入庫的檔案會出現沒有人確認過的事件，修改歷史也找不到負責的人</div></div>')
    return (f'<div class="row" style="gap:22px;height:100%;align-items:flex-start"><div class="col" style="gap:6px">{shot_}{realnote()}</div>'
            f'<div class="col" style="flex:1;gap:14px;height:100%">{legend(items, 23)}{num}</div></div>')


# ---------------- 第 7 頁
@slide(7, "assist", "建議由程式提出，決定由人做出", "輔助挑波", "程式只負責吸附，相位由人選擇")
def s7():
    W, H = 900, 230
    ws = wave(W, H, 17, onset=.56, amp=.9, noise=.05, color=INK, sw=1.5)
    band = f'<div style="position:absolute;left:{W * .33}px;width:{W * .34}px;top:0;bottom:0;background:{BLUE_BG};opacity:.8;border-left:2px dashed {BLUE};border-right:2px dashed {BLUE}"></div>'
    cur = f'<div style="position:absolute;left:{W * .50}px;top:-10px;bottom:-10px;border-left:2px solid {MUTED}"></div><div style="position:absolute;left:{W * .50 - 14}px;top:-40px">{ic("cursor", 30, INK)}</div>'
    snap = f'<div style="position:absolute;left:{W * .56}px;top:0;bottom:0;border-left:3px dashed {ACCENT_D}"></div>'
    lab = (f'<div style="position:absolute;left:{W * .335}px;bottom:-34px;font-size:19px;color:{BLUE_D}">游標前後各 1.5 秒做起始分析</div>'
           f'<div class="row" style="position:absolute;left:{W * .505}px;top:10px;gap:4px;font-size:19px;color:{ACCENT_D};font-weight:700">{arrow(36, ACCENT_D)}吸附到起始點</div>')
    fig = f'<div class="card" style="padding:50px 26px 46px"><div style="position:relative;width:{W}px;height:{H}px">{band}{ws}{cur}{snap}{lab}</div><div class="note" style="margin-top:44px">示意，波形為虛構</div></div>'
    keys = [(keycap("P") + keycap("S"), "按鍵挑波", "在游標的位置挑選，接著選擇權重"), (keycap("Shift") + "＋" + keycap("P"), "輔助挑波", "找到清楚的起始點才吸附；沒有時寫出原因"),
            (ic("bot", 28, BLUE_D), "AI 預測的那一列", "改為吸附到模型機率的頂點")]
    kc = "".join(f'<div class="card col" style="gap:6px;padding:12px 16px"><div class="row" style="gap:10px">{k}<span style="font-size:24px;font-weight:700">{t}</span></div><div style="font-size:20px;color:{MUTED}">{d}</div></div>' for k, t, d in keys)
    no = (f'<div class="card a col" style="gap:4px;padding:12px 16px"><div class="row" style="gap:10px">{ic("cross", 28, ACCENT_D)}<span style="font-size:24px;font-weight:700;text-decoration:line-through">由程式判斷相位</span></div>'
          f'<div style="font-size:20px">試過又移除：偏振的提醒誤報偏多。兩者都可能時一併列出，由同仁選擇</div></div>')
    return f'<div class="row" style="gap:24px;height:100%;align-items:flex-start">{fig}<div class="col" style="flex:1;gap:10px">{kc}{no}</div></div>'


# ---------------- 第 8 頁
@slide(8, "tutorial", "依實際作業調整", "以工作為單位的教學", "撰寫教學本身就是一次驗收")
def s8():
    shot_ = marked(crop("help-qc.png", 226, 60, 1066, 840, 720), [(19, 14), (20, 26)], 720)
    flows = [("play", "開始使用"), ("scissors", "切事件"), ("pin", "定位"), ("shield", "QC 與入庫")]
    fl = "".join(f'<div class="row" style="gap:8px;font-size:23px;font-weight:600">{ic(i if i in w8.ICONS else "flag", 26, BLUE_D)}{t}</div>' for i, t in flows)
    flc = f'<div class="card b col" style="gap:8px;padding:14px 18px"><div style="font-size:22px;font-weight:700">① 四條流程：完成的判斷與交出的檔案</div><div class="row" style="gap:18px;flex-wrap:wrap">{fl}</div></div>'
    fix = ["存檔的按鈕被擠出畫面", "資料來源設錯時看不出原因", "切時間窗的按鍵沒有列出"]
    fx = "".join(f'<div class="row" style="gap:10px;font-size:22px;padding:3px 0">{ic("wrench", 24, ACCENT_D)}{t}</div>' for t in fix)
    fixc = f'<div class="card a col" style="gap:4px;padding:14px 18px"><div style="font-size:22px;font-weight:700">先實際操作：記下八項問題，三項先修正再撰寫</div>{fx}</div>'
    auto = (f'<div class="card col" style="gap:4px;padding:14px 18px"><div style="font-size:22px;font-weight:700">② 截圖由程式產生</div>'
            f'<div style="font-size:20px;color:{MUTED};line-height:1.45">步驟的編號標在截圖上。五天後情境合併，重新執行程式即全部更新；按鍵從按鍵登記讀取</div></div>')
    return (f'<div class="row" style="gap:22px;height:100%;align-items:flex-start"><div class="col" style="gap:6px">{shot_}{realnote()}</div>'
            f'<div class="col" style="flex:1;gap:12px">{flc}{fixc}{auto}</div></div>')


# ---------------- 第 9 頁
@slide(9, "defaults", "依實際作業調整", "預設值依實際作業", "預設值依實際作業的資料而定，例外的判斷取自規則庫")
def s9():
    data = [("三維", 77, ACCENT_D), ("全臺一維", 13, BLUE_D), ("其他一維", 11, BLUE), ("無法判斷", 27, LINE)]
    bars = "".join(f'<div class="row" style="gap:10px"><span style="width:110px;font-size:21px;text-align:right">{t}</span><div style="width:{n * 4.2}px;height:30px;background:{c};border-radius:4px"></div><span style="font-size:22px;font-weight:700">{n}</span></div>' for t, n, c in data)
    chart = f'<div class="card col" style="gap:8px;padding:16px 20px"><div style="font-size:22px;font-weight:700">九月一日的原檔使用的模型（128 個）</div>{bars}</div>'
    flow = (f'<div class="card b col" style="gap:8px;padding:14px 18px"><div class="row" style="gap:10px;font-size:22px;font-weight:700">{ic("cube", 26, BLUE_D)}三維定位{arrow(30)}品質不好？{arrow(30)}全臺一維重跑，兩個結果並列</div>'
            f'<div style="font-size:20px;line-height:1.5">退回：深度小於 0、誤差大於 2 公里、沒有收斂<br>不退回：方位角空隙或殘差過大（換模型無助於改善）<br>一維也不好：採用三維，提示人工檢查</div>'
            f'<div class="note">「沒有收斂即退回」與退回的模型為先行決定，規則庫待開會定案</div></div>')
    folder = (f'<div class="card col" style="gap:4px;padding:12px 18px"><div class="row" style="gap:10px;font-size:22px;font-weight:700">{ic("folder", 26, ACCENT_D)}直接開啟下載的資料夾</div>'
              f'<div style="font-size:20px;color:{MUTED}">資料夾本身為讀取來源，輸出寫到其中的子資料夾，原檔一律保留</div></div>')
    if FIG:
        return f'<div class="row" style="gap:24px;height:100%;align-items:flex-start">{chart}<div class="col" style="gap:12px;flex:1">{flow}{folder}</div></div>'
    shot_ = marked(crop("pick-bad.png", 1056, 520, 544, 380, 600), [(8, 7), (50, 82)], 600)
    return (f'<div class="row" style="gap:24px;height:100%;align-items:flex-start"><div class="col" style="gap:12px;width:780px">{chart}{flow}{folder}</div>'
            f'<div class="col" style="gap:6px"><div class="row" style="gap:10px"><span class="tag b">相位檔面板</span><span class="note">① 模型　② 退回的原因</span></div>{shot_}{realnote()}</div></div>')


# ---------------- 第 10 頁
@slide(10, "update", "回報、更新與資安", "回報與線上更新", "試用的問題要回得來，修正要送得到")
def s10():
    usage = crop("set-usage.png", 435, 70, 900, 360, 640)
    fb = (f'<div class="card row" style="gap:14px;padding:12px 16px">{ic("copy", 30, BLUE_D)}<div><div style="font-size:23px;font-weight:700">問題與建議：複製回報範本</div>'
          f'<div style="font-size:19px;color:{MUTED}">附上版本等資訊；署內電腦未必設定郵件軟體，因此不直接開啟</div></div></div>')
    left = (f'<div class="col" style="gap:10px;width:640px"><span class="tag b" style="align-self:flex-start">使用紀錄：預設關閉，先說明記錄的內容</span>{usage}{fb}{realnote()}</div>')

    def node(i, t, d, kind=""):
        return f'<div class="card {kind} col" style="gap:4px;padding:12px 14px;align-items:center;text-align:center;width:220px">{ic(i, 34, ACCENT_D if kind == "a" else BLUE_D)}<div style="font-size:22px;font-weight:700">{t}</div><div style="font-size:18px;color:{MUTED}">{d}</div></div>'
    chain = (f'<div class="row" style="gap:8px">{node("key", "開發端", "私鑰簽署版本資訊", "a")}{arrow(30)}{node("package", "公開的位置", "更新檔加密，不透露是什麼程式")}{arrow(30)}{node("monitor", "同仁的電腦", "公鑰驗證、核對雜湊", "b")}</div>')
    pts = ["第一次安裝以隨身碟帶入公鑰；之後只信任簽章，不信任下載的管道", "版本序號遞增，拒絕舊版", "背景下載，由同仁按下「更新」與「重新啟動」", "鎖定套件的版本；發布前列出與上一版不同的檔案"]
    pl = "".join(f'<div class="row" style="gap:10px;font-size:21px;padding:3px 0;align-items:flex-start">{ic("check", 24, GOOD)}{t}</div>' for t in pts)
    right = f'<div class="col" style="flex:1;gap:14px"><span class="tag a" style="align-self:flex-start">線上更新</span>{chain}<div class="card col" style="padding:14px 18px">{pl}</div></div>'
    return f'<div class="row" style="gap:26px;height:100%;align-items:flex-start">{left}{right}</div>'


# ---------------- 第 11 頁
@slide(11, "security", "回報、更新與資安", "依架構規劃資安", "先列出自己的攻擊面，再決定補強、掃描與取捨")
def s11():
    def box(i, t, kind="", w=200):
        return f'<div class="card {kind} row" style="gap:10px;padding:16px 16px;width:{w}px">{ic(i, 32, ACCENT_D if kind == "a" else BLUE_D)}<span style="font-size:24px;font-weight:700">{t}</span></div>'
    pc = (f'<div style="position:relative;border:2.5px dashed {BLUE};border-radius:18px;padding:56px 26px 34px;background:{BLUE_BG}">'
          f'<span class="tag b" style="position:absolute;top:-16px;left:20px;background:#fff">同仁的電腦</span>'
          f'<div class="row" style="gap:10px">{box("globe", "瀏覽器", "", 170)}{arrow(30)}<div style="position:relative">{box("cpu", "本機伺服器", "", 210)}{mark(1, 96, 0)}</div>{arrow(30)}<div style="position:relative">{box("target", "定位服務", "", 190)}{mark(2, 96, 0)}</div>{arrow(30)}{box("wrench", "定位程式", "", 200)}</div>'
          f'<div class="row" style="gap:10px;margin-top:30px"><div style="position:relative">{box("package", "模型包、更新檔", "", 260)}{mark(3, 96, 0)}</div>{box("folder", "輸出資料夾與紀錄", "", 280)}</div></div>')
    threats = (f'<div class="col" style="gap:14px;width:330px">'
               f'<div class="card a col" style="gap:2px;padding:14px 16px"><div style="font-size:23px;font-weight:700">其他網站對本機送出請求</div><div style="font-size:20px">→ ① 只接受指向本機的請求</div></div>'
               f'<div class="card a col" style="gap:2px;padding:14px 16px"><div style="font-size:23px;font-weight:700">任何網頁觸發定位程式</div><div style="font-size:20px">→ ② 拒絕所有來自瀏覽器的請求</div></div>'
               f'<div class="card a col" style="gap:2px;padding:14px 16px"><div style="font-size:23px;font-weight:700">檔案遭到替換</div><div style="font-size:20px">→ ③ 一律驗證簽章</div></div></div>')
    top = f'<div class="row" style="gap:20px;align-items:center">{pc}{arrow(36, ACCENT_D)}{threats}</div>'
    found = f'<div class="note">① 舊的預檢網頁原本就有這項檢查，第十週併入工作台時沒有沿用。每項補強都附上測試，以實際的連線與竄改過的檔案確認會被拒絕</div>'
    bottom = [("search", "發布前自動掃描", "已知漏洞與危險的寫法，未通過即停止發布；誤判由人逐項確認"), ("list", "元件來源的盤點", "每個套件的維護組織、授權與來源"),
              ("clock", "暫不處理的風險", "同一台電腦的其他程式本來就能讀寫資料，寫明理由與重新評估的時機")]
    bc = "".join(icard(i, "", t, d, "padding:10px 14px;flex:1", 26) for i, t, d in bottom)
    return f'<div class="col" style="gap:16px;height:100%">{top}{found}<div class="row" style="gap:12px;align-items:stretch;margin-top:auto">{bc}</div></div>'


# ---------------- 第 12 頁
@slide(12, "closing", "結語", "討論", "意圖與取捨由人提出，agent 實作、測試並實際走過流程")
def s12():
    hu = ["以核心問題檢視功能與情境", "模型的機率不能作為理由", "QC 通過才能入庫，不自動通過", "程式不判斷相位", "教學依工作撰寫，先修正再寫", "退回一維的條件與模型", "使用紀錄預設關閉"] + ([] if FIG else ["哪一項風險暫不處理"])
    hl = "".join(f'<div class="row" style="gap:10px;font-size:22px;font-weight:600;padding:3px 0">{ic("user", 22, ACCENT_D)}{t}</div>' for t in hu)
    ag = ["檢查清單、輔助挑波、情境的合併", "推算原檔的模型，實測未收斂的事件", "依步驟實際操作，以程式產生截圖", ("簽章與加密的發布流程" if FIG else "簽章、加密與發布前的掃描")] + ([] if FIG else ["列出攻擊面、補強缺口、查證授權"])
    al = "".join(f'<div class="row" style="gap:10px;font-size:22px;padding:3px 0">{ic("bot", 22, BLUE_D)}{t}</div>' for t in ag)
    qs = ["自己的工作中，每個步驟的核心問題是什麼？", "哪些「沒有問題就自動通過」的環節，出了問題找得到負責的人？", "工作交給他人使用之前，需要先準備哪些事？"]
    ql = "".join(f'<div class="row" style="gap:10px;font-size:22px;padding:4px 0;align-items:flex-start">{ic("help", 24, ACCENT_D)}{t}</div>' for t in qs)
    nums = [("190", "11/17 課後至今天上課前的 commit"), ("80", "11/18"), ("76", "今天清晨")]
    nl = "".join(f'<div class="col" style="gap:0"><span class="big" style="font-size:46px;color:{ACCENT_D}">{n}</span><span class="note">{d}</span></div>' for n, d in nums)
    return (f'<div class="col" style="gap:16px;height:100%"><div class="row" style="gap:18px;flex:1;align-items:stretch">'
            f'<div class="card a col" style="flex:1;padding:16px 20px"><div class="t" style="margin-bottom:6px">由人提出的取捨</div>{hl}</div>'
            f'<div class="card b col" style="flex:1;padding:16px 20px"><div class="t" style="margin-bottom:6px">Agent 分擔的工作</div>{al}<div class="row" style="gap:28px;margin-top:auto">{nl}</div></div>'
            f'<div class="card col" style="flex:1;padding:16px 20px"><div class="t" style="margin-bottom:6px">討論</div>{ql}</div></div>'
            f'<div class="note">下一步：同仁重新安裝並開始試用，收集回報與使用紀錄；退回一維的條件與「QC 通過才能入庫」提交開會定案</div></div>')


SECTIONS = [("一", "以核心問題檢視功能與情境", "每個功能都應該協助人回答這個情境的核心問題", "target"),
            ("二", "建議由程式提出，決定由人做出", "模型的挑選與 QC 的通過，人沒有看過的不算數", "user"),
            ("三", "依實際作業調整", "教學、預設值與回報，都從同仁實際的作業出發", "book"),
            ("四", "回報、更新與資安", "試用的問題要回得來，修正要送得到", "shield")]


def figures():
    """網頁文章用的圖：只留各頁的主體，不含標題、頁碼與實際畫面，輸出到 assets/week11-figs/。"""
    global FIG
    FIG = True
    out = HERE.parents[1] / "week11-figs"
    out.mkdir(exist_ok=True)
    w8.TMP = HERE / ".html"
    w8.TMP.mkdir(exist_ok=True)
    for no in (2, 3, 5, 7, 9, 12):   # 第 11 頁（資安）不公開（使用者 11-24）
        if no == 10:   # 第 10 頁左半為實際畫面，文章只用右半的更新流程
            continue
        html = (f'<!doctype html><meta charset="utf-8"><style>{CSS}html,body{{width:1500px;height:665px;background:#fff}}.body{{left:20px;right:20px;top:20px;bottom:20px}}</style>'
                f'<body><div class="body">{SLIDES[no][4]()}</div>')
        src = w8.TMP / f"fig-{no:02d}.html"
        src.write_text(html, encoding="utf-8")
        w8.subprocess.run([w8.CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1.5",
                           "--window-size=1500,665", f"--screenshot={out / f'w11-{no:02d}.png'}", src.as_uri()],
                          check=True, capture_output=True, timeout=90)
        print(f"w11-{no:02d}.png")


def main():
    if sys.argv[1:] == ["figs"]:
        return figures()
    w8.TMP = HERE / ".html"
    w8.TMP.mkdir(exist_ok=True)
    want = [int(a) for a in sys.argv[1:]] or sorted(SLIDES)
    if not sys.argv[1:]:
        for k, sec in enumerate(SECTIONS, 1):
            src = w8.TMP / f"w11-sec{k}.html"
            src.write_text(w8.section_html(*sec), encoding="utf-8")
            shot(src, HERE / f"w11-sec{k}.png")
    for no in want:
        name, sec, title, msg, fn = SLIDES[no]
        head = f'<div class="sec">{sec}</div><h1>{title}</h1><div class="msg">{msg}</div>' if title else ""
        html = (f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body>{head}'
                f'<div class="body">{fn()}</div><div class="foot"><span>{FOOT}</span><span>{no}</span></div>')
        src = w8.TMP / f"w11-{no:02d}.html"
        src.write_text(html, encoding="utf-8")
        out = HERE / f"w11-{no:02d}-{name}.png"
        shot(src, out)
        print(out.name)


if __name__ == "__main__":
    main()
