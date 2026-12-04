#!/usr/bin/env python3
"""第十週投影片：每頁產生一份 HTML，再以 Chrome 無頭模式輸出 1600×900 的 PNG（2 倍解析度）。

用法：python3 assets/week10-diagrams/slides/build.py [頁碼 ...]；加 figs 輸出網頁文章用的圖
內容依 drafts/30-week10-slides.md。示意圖為虛構；實際畫面取自 assets/week10-shots/（開發中的工作台，含真實資料，不進 git，只供課堂投影）。
配色、icon 與共用元件沿用第八、九週的 build.py。
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W9 = HERE.parents[1] / "week9-diagrams/slides/build.py"
_spec = importlib.util.spec_from_file_location("w9build", W9)
w9 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(w9)
w8 = w9.w8
if not Path(w8.CHROME).exists():  # 沒有 Chrome 的電腦改用 Edge（同為 Chromium）
    _edge = "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"
    if Path(_edge).exists():
        w8.CHROME = _edge

INK, MUTED, LINE, BG, ACCENT, ACCENT_BG, BLUE, BLUE_BG = w8.INK, w8.MUTED, w8.LINE, w8.BG, w8.ACCENT, w8.ACCENT_BG, w8.BLUE, w8.BLUE_BG
ACCENT_D, BLUE_D, GOOD = w8.ACCENT_D, w8.BLUE_D, w8.GOOD
CSS, ic, badge, arrow, wave, shot = w8.CSS, w8.ic, w8.badge, w8.arrow, w8.wave, w8.shot
icard, node = w9.icard, w9.node
w8.ICONS.update({
    "window": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18"/>',
    "monitor": '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>',
    "keyboard": '<rect x="2" y="6" width="20" height="12" rx="2"/><path d="M6 10h.01M10 10h.01M14 10h.01M18 10h.01M7 14h10"/>',
    "palette": '<circle cx="13.5" cy="6.5" r="1"/><circle cx="17.5" cy="10.5" r="1"/><circle cx="8.5" cy="7.5" r="1"/><circle cx="6.5" cy="12.5" r="1"/><path d="M12 2a10 10 0 0 0 0 20c1 0 2-1 2-2 0-.6-.3-1-.6-1.4-.3-.4-.5-.8-.5-1.3 0-1 .8-1.8 1.8-1.8H17a5 5 0 0 0 5-5c0-4.9-4.5-8.5-10-8.5Z"/>',
    "layout": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M9 21V9"/>',
    "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
    "folder": '<path d="M4 20h16a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.7-.9l-.8-1.2A2 2 0 0 0 7.9 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"/>',
    "star": '<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1Z"/>',
    "bracket": '<path d="M8 3H5v18h3M16 3h3v18h-3"/><path d="M12 8v8"/>',
    "zap": '<path d="M13 2 3 14h9l-1 8 10-12h-9l1-8z"/>',
    "hand": '<path d="M18 11V6a2 2 0 0 0-4 0v5M14 10V4a2 2 0 0 0-4 0v6M10 10.5V6a2 2 0 0 0-4 0v8"/><path d="M18 8a2 2 0 1 1 4 0v6a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.9-6-2.4l-3.6-3.6a2 2 0 0 1 2.8-2.8L7 15"/>',
    "inbox": '<path d="M22 12h-6l-2 3h-4l-2-3H2"/><path d="M5.5 5.1 2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.5-6.9A2 2 0 0 0 16.8 4H7.2a2 2 0 0 0-1.7 1.1z"/>',
    "help": '<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3M12 17h.01"/>',
    "toggle": '<rect x="1" y="5" width="22" height="14" rx="7"/><circle cx="16" cy="12" r="3"/>',
    "merge": '<path d="m8 6 4-4 4 4M12 2v10.3a4 4 0 0 1-1.2 2.9L4 22M20 22l-5-5"/>',
})

SLIDES = {}
FIG = False  # True 時輸出網頁文章用的圖，不含實際畫面
SHOTS = HERE.parents[1] / "week10-shots"
REAL = "開發中的工作台畫面，課堂投影用"
FOOT = "第十週｜Agent 時代的知識工作"


def slide(no, name, sec, title, msg):
    def deco(fn):
        SLIDES[no] = (name, sec, title, msg, fn)
        return fn
    return deco


def img(name, w, h=None, pos="top left", style=""):
    st = f"width:{w}px;" + (f"height:{h}px;object-fit:cover;object-position:{pos};" if h else "")
    return f'<img src="{(SHOTS / name).as_uri()}" style="{st}display:block;border-radius:10px;border:1.5px solid {LINE};{style}">'


def crop(name, sx, sy, sw, sh, W, iw=1920):
    """以原圖的像素座標裁切一塊，寬度縮放為 W。"""
    k = W / sw
    return (f'<div style="width:{W}px;height:{sh * k:.0f}px;overflow:hidden;border-radius:10px;border:1.5px solid {LINE};position:relative">'
            f'<img src="{(SHOTS / name).as_uri()}" style="position:absolute;width:{iw * k:.0f}px;left:{-sx * k:.0f}px;top:{-sy * k:.0f}px"></div>')


def mark(n, x, y):
    return w8.marker(n, x, y)


def legend(items):
    return "".join(f'<div class="row" style="gap:12px;align-items:flex-start"><span class="row" style="width:38px;height:38px;border-radius:50%;background:{ACCENT_D};color:#fff;font-size:22px;font-weight:700;justify-content:center;flex:none">{i + 1}</span>'
                   f'<div><div style="font-size:25px;font-weight:700;line-height:1.3">{t}</div><div style="font-size:21px;color:{MUTED};line-height:1.4">{d}</div></div></div>' for i, (t, d) in enumerate(items))


def mini_page(icon, t, kind=""):
    """縮小的獨立頁面。"""
    col = {"a": ACCENT_D, "b": BLUE_D}.get(kind, MUTED)
    return (f'<div style="width:150px;background:#fff;border:1.5px solid {LINE};border-radius:10px;overflow:hidden">'
            f'<div class="row" style="gap:6px;padding:4px 8px;background:{BG};border-bottom:1.5px solid {LINE}"><span style="width:8px;height:8px;border-radius:50%;background:{LINE}"></span><span style="width:8px;height:8px;border-radius:50%;background:{LINE}"></span></div>'
            f'<div class="col" style="align-items:center;gap:6px;padding:14px 6px">{ic(icon, 34, col)}<span style="font-size:21px;font-weight:600">{t}</span></div></div>')


LEVELS = [("folder", "專案", "進度、事件列表、匯出"), ("calendar", "日", "一天的時間窗與事件"), ("wave", "連續波形", "瀏覽、切時間窗、AI 掃描"),
          ("bracket", "時間窗", "挑波池、候選事件"), ("star", "事件", "挑波、定位、檢查"), ("pin", "測站", "單站波形、頻譜、初動")]


# ---------------- 第 1 頁
@slide(1, "cover", "", "", "")
def s1():
    w = wave(1600, 260, 21, onset=.5, amp=.9, noise=.04, color=BLUE, sw=1.5)
    chain = arrow(30).join(f'<div class="row" style="gap:8px;font-size:26px;font-weight:600">{ic(i, 32, BLUE_D)}{t}</div>' for i, t, _ in LEVELS)
    return (f'<div class="abs" style="left:-70px;top:360px;opacity:.45">{w}</div>'
            f'<div class="abs" style="left:0;top:-20px"><div style="font-size:26px;color:{ACCENT_D};font-weight:600">{FOOT}</div>'
            f'<div style="font-size:84px;font-weight:700;line-height:1.25;margin-top:14px">重構、除錯與優化：<br>工作台的整合</div>'
            f'<div style="font-size:32px;color:{MUTED};margin-top:12px">各步驟原本各自一頁，本週併成同一個工作台</div></div>'
            f'<div class="abs row" style="left:0;bottom:30px;gap:14px">{chain}</div>')


# ---------------- 第 2 頁
@slide(2, "start", "開場", "本週的起點", "各步驟原本各自一頁，訪問又帶來新的條件")
def s2():
    pages = [("scissors", "切事件"), ("bot", "AI 掃描"), ("pin", "定位"), ("chart", "事件總覽"), ("shield", "QC")]
    before = f'<div class="row" style="gap:10px">{"".join(mini_page(i, t) for i, t in pages)}</div>'
    hops = (f'<div class="row" style="gap:10px;font-size:22px;color:{ACCENT_D};font-weight:600;margin-top:10px">{ic("refresh", 26, ACCENT_D)}每換一個步驟就換一個視窗，重新找到同一個時間窗</div>')
    after = (f'<div class="card b row" style="gap:16px;padding:16px 20px">{ic("layout", 44, BLUE_D)}<div><div class="t">同一個工作台</div>'
             f'<div class="s" style="color:{INK}">上下移動層級，不換視窗</div></div></div>')
    left = (f'<div class="col" style="gap:14px;width:830px"><span class="tag" style="align-self:flex-start">改版前</span>{before}{hops}'
            f'<div class="row" style="justify-content:center;margin:6px 0">{ic("down", 40, MUTED)}</div><span class="tag b" style="align-self:flex-start">本週</span>{after}</div>')
    conds = [("monitor", "多螢幕", "把不同的資訊並列在兩個螢幕"), ("merge", "步驟的邊界模糊", "切事件、定位、檢查看的資訊高度重疊"),
             ("search", "QC 可改為抽查", "程式的防呆夠完善時"), ("sliders", "排除規模過小的測站", "QC 本來也會篩除")]
    right = "".join(icard(i, "", t, d, "padding:14px 18px", 28) for i, t, d in conds)
    return (f'<div class="row" style="gap:30px;height:100%;align-items:stretch">{left}'
            f'<div class="col" style="flex:1;gap:12px"><div class="row" style="gap:10px;font-size:24px;font-weight:700">{ic("users", 30, ACCENT_D)}訪問帶來的條件</div>{right}</div></div>')


# ---------------- 第 3 頁
@slide(3, "principle", "設計理念", "操作習慣沿用，版面重新設計", "按鍵是長年的習慣，版面看一次就能理解")
def s3():
    keep = [("keyboard", "按鍵與滑鼠"), ("palette", "P、S 與測站的配色"), ("file", "檔案格式"), ("list", "流程的順序"), ("wave", "濾波的選項")]
    new = [("layout", "面板的排列"), ("grid", "各階段的版面"), ("eye", "資訊呈現的方式"), ("monitor", "多螢幕")]

    def col(kind, title, icon, items, cost):
        rows = "".join(f'<div class="row" style="gap:14px;font-size:28px;font-weight:600;padding:10px 0">{ic(i, 34, ACCENT_D if kind == "a" else BLUE_D)}{t}</div>' for i, t in items)
        return (f'<div class="card {kind} col" style="flex:1;gap:4px;padding:26px 30px"><div class="row" style="gap:14px;margin-bottom:6px">{badge(icon, kind, 34)}<span class="t" style="font-size:34px">{title}</span></div>{rows}'
                f'<div style="margin-top:auto;font-size:22px;line-height:1.45">{cost}</div></div>')
    old = (f'<div class="card col" style="width:330px;gap:10px;padding:20px 22px"><span class="tag">開發初期的原則</span>'
           f'<div style="font-size:24px;font-weight:600">① 操作流程與鍵位不變</div><div style="font-size:24px;font-weight:600;text-decoration:line-through;color:{MUTED}">② 版面的相對位置不變</div>'
           f'<div class="s" style="font-size:20px;margin-top:6px">取得新的資訊之後重新檢視，保留原文並寫明取代的範圍</div></div>')
    return (f'<div class="row" style="gap:22px;height:100%;align-items:stretch">{old}{arrow(44, ACCENT_D)}'
            + col("a", "沿用", "lock", keep, "更動之後，每一次操作都要重新適應")
            + col("b", "重新設計", "pencil", new, "看一次就能理解，舊程式藏在步驟後面的資訊改為常駐")
            + '</div>')


# ---------------- 第 4 頁
@slide(4, "levels", "設計理念", "一條層級", "所在的層級決定能做的事，原本的模組改為入口")
def s4():
    olds = ["首頁、事件總覽", "事件總覽", "切事件、AI 掃描", "定位", "定位、QC", "定位"]
    rows = ""
    for k, ((i, t, d), o) in enumerate(zip(LEVELS, olds)):
        hot = k in (3, 4)
        rows += (f'<div class="row" style="gap:0;margin-left:{k * 34}px">'
                 f'<div class="card {"a" if hot else ""} row" style="gap:16px;padding:10px 18px;width:600px">{ic(i, 34, ACCENT_D if hot else BLUE_D)}'
                 f'<span style="font-size:28px;font-weight:700;width:130px">{t}</span><span style="font-size:22px;color:{MUTED}">{d}</span></div>'
                 f'<div class="row" style="gap:8px;margin-left:16px;font-size:20px;color:{MUTED}">{arrow(28, LINE)}原為 {o}</div></div>')
    crumb = "".join(f'<span class="row" style="gap:6px;padding:6px 12px;border-radius:8px;{"background:" + ACCENT_BG + ";border:2px solid " + ACCENT_D if t == "時間窗" else ""}">{ic(i, 22, MUTED)}{t}</span>' + ("<span style='color:#bbb'>›</span>" if t != "測站" else "") for i, t, _ in LEVELS)
    return (f'<div class="col" style="gap:9px;height:100%">{rows}'
            f'<div class="row" style="gap:16px;margin-top:auto"><span class="tag b">路徑列</span><div class="card row" style="gap:6px;padding:8px 12px;font-size:21px">{crumb}</div>'
            f'<span class="note">每一段都可以點選，彈出同一層的其他選項</span></div></div>')


# ---------------- 第 5 頁
@slide(5, "levels-real", "新介面", "各層級的畫面", "同一個工作台，換層級時換上那一層的預設版面")
def s5():
    shots = [("L1-day.png", "日", "事件列表與地圖"), ("L2-cont.png", "連續波形", "多站波形、時間軸、測站"), ("L4-event.png", "事件", "多站、單站、地圖、測站")]
    cells = "".join(f'<div class="col" style="gap:8px;flex:1"><div class="row" style="gap:10px"><span class="tag b">{t}</span><span class="note">{d}</span></div>{img(n, 470)}</div>' for n, t, d in shots)
    return (f'<div class="col" style="gap:14px;height:100%"><div class="row" style="gap:20px;align-items:flex-start">{cells}</div>'
            f'<div class="row" style="gap:20px;margin-top:6px">{crop("L4-event.png", 0, 210, 230, 340, 150)}{crop("C-calendar.png", 230, 200, 340, 320, 215)}'
            f'<div class="col" style="gap:8px"><div class="t" style="font-size:26px">時間窗層級：挑波池與候選事件</div><div class="s">挑波池一站一行，P、S 可以分開刪除；點選候選事件，多站波形平移並標出到時。<br>候選事件改為模型挑選的檢查清單，經人檢查之後才算數。</div></div></div>'
            f'<div class="note" style="margin-top:auto">{REAL}</div></div>')


# ---------------- 第 6 頁
@slide(6, "panels", "新介面", "面板與版面", "同一類的資訊只做成一個面板，依層級組合")
def s6():
    def pane(t, icon, w, h, kind="", tabs=None):
        k = {"a": ACCENT, "b": BLUE}.get(kind, LINE)
        tb = "".join(f'<span style="padding:3px 10px;font-size:18px;{"background:#fff;border-radius:6px 6px 0 0;font-weight:700" if j == 0 else "color:" + MUTED}">{x}</span>' for j, x in enumerate(tabs or [t]))
        return (f'<div style="width:{w}px;height:{h}px;border:2px solid {k};border-radius:10px;background:#fff;overflow:hidden">'
                f'<div class="row" style="gap:2px;background:{BG};padding:4px 6px 0">{tb}</div><div class="row" style="justify-content:center;height:{h - 34}px">{ic(icon, 40, LINE)}</div></div>')
    main = (f'<div class="col" style="gap:6px"><span class="tag">主視窗</span><div class="row" style="gap:8px;padding:10px;border:2px solid {LINE};border-radius:14px;background:{BG};align-items:stretch">'
            f'<div class="col" style="gap:8px">{pane("多站", "wave", 430, 200, "b", ["多站", "時間軸"])}{pane("單站", "wave", 430, 180)}</div>'
            f'<div class="col" style="gap:8px">{pane("測站", "pin", 230, 200, "", ["測站", "檢查"])}{pane("相位檔定位", "list", 230, 180)}</div></div></div>')
    second = (f'<div class="col" style="gap:6px"><span class="tag a">第二個視窗（另一個螢幕）</span><div class="row" style="padding:10px;border:2px dashed {ACCENT};border-radius:14px;background:{ACCENT_BG}">'
              f'{pane("地圖", "map" if "map" in w8.ICONS else "target", 300, 388, "a")}</div></div>')
    ops = [("layout", "分頁與分割", "拖曳標題合併成分頁，拖到邊緣分割成兩組"), ("monitor", "第二個視窗", "拖出視窗之外即移到另一個螢幕，主視窗不再保留原位"),
           ("layers", "依層級顯示", "左側欄只列出這一層能操作的面板"), ("refresh", "恢復預設版面", "收回第二個視窗的面板")]
    oc = "".join(icard(i, "", t, d, "padding:12px 16px", 26) for i, t, d in ops)
    return (f'<div class="row" style="gap:26px;height:100%;align-items:flex-start"><div class="col" style="gap:14px">'
            f'<div class="row" style="gap:18px;align-items:flex-start">{main}<div style="margin-top:190px">{arrow(40, ACCENT_D, True)}</div>{second}</div>'
            f'<div class="note">比照常見的程式編輯器。地圖、多站、測站原本每一頁各有一份，改成同一個面板之後差異自然消失</div></div>'
            f'<div class="col" style="flex:1;gap:10px">{oc}</div></div>')


# ---------------- 第 7 頁
@slide(7, "interview", "新介面", "依訪問調整的功能", "能以規則判斷的，預設依規則處理，保留手動還原")
def s7():
    W = 1000
    ms = mark(1, 93, 6) + mark(2, 93, 80)
    shot_ = f'<div style="position:relative;width:{W}px">{img("E-pfile.png", W)}{ms}</div>'
    items = [("相位檔定位面板", "定位排除、規模排除、刪除整站、速度模型集中一處，直接點選相位檔的各行"),
             ("規模過小的測站預設不計入", "以灰色顯示，想保留的再手動還原，輸出保留原值"),
             ]
    return (f'<div class="row" style="gap:22px;height:100%;align-items:flex-start"><div class="col" style="gap:6px">{shot_}<div class="note">{REAL}</div></div>'
            f'<div class="col" style="flex:1;gap:16px">{legend(items)}<div class="card row" style="gap:12px;padding:12px 16px">{ic("cube", 30, ACCENT_D)}<div><div style="font-size:24px;font-weight:700">三維定位連續執行</div><div style="font-size:21px;color:{MUTED}">自動重複到收斂，顯示次數與移動的路徑</div></div></div>'
            f'<div class="card b" style="margin-top:auto;padding:12px 16px;font-size:21px;line-height:1.45">重複的地震要彙整全部的相位檔才看得出來，這類檢查放在專案層級的事件列表</div></div></div>')


# ---------------- 第 8 頁
@slide(8, "commands", "整理與收斂", "面板與指令的分界", "需要觀看、比較或決定的做成面板，其餘做成指令")
def s8():
    q = (f'<div class="card col" style="width:360px;gap:12px;align-items:center;padding:22px">{ic("help", 46, ACCENT_D)}'
         f'<div class="t" style="text-align:center;font-size:28px">使用者是否需要<br>觀看、比較或決定？</div></div>')
    yes = (f'<div class="card b col" style="gap:8px;padding:18px 22px"><div class="row" style="gap:12px">{ic("layout", 34, BLUE_D)}<span class="t">面板</span></div>'
           f'<div class="s" style="color:{INK};font-size:22px">AI 掃描的參數與評估、相位檔定位的前後比較、時間窗的逐筆審核</div></div>')
    modes = [("zap", "自動執行", "快速、不改資料", "開檔時的檔頭檢查"), ("hand", "手動執行", "需要等待或改動資料", "挑波、關聯、定位、輸出"), ("inbox", "自動後確認", "背景先完成，由人接受", "AI 掃描的候選事件")]
    mc = "".join(f'<div class="card col" style="flex:1;gap:4px;padding:12px 14px">{ic(i, 30, ACCENT_D)}<div style="font-size:23px;font-weight:700">{t}</div><div style="font-size:19px;color:{MUTED}">{d}</div><div style="font-size:19px">例：{e}</div></div>' for i, t, d, e in modes)
    no = (f'<div class="card a col" style="gap:10px;padding:18px 22px"><div class="row" style="gap:12px">{ic("cursor", 34, ACCENT_D)}<span class="t">指令</span><span class="s" style="font-size:21px;color:{INK}">按鈕放在作用的對象所在的面板</span></div>'
          f'<div class="row" style="gap:10px;align-items:stretch">{mc}</div></div>')
    conv = (f'<div class="row" style="gap:18px;margin-top:4px"><div class="big" style="color:{MUTED}">14</div>{arrow(46, ACCENT_D)}<div class="big" style="color:{ACCENT_D}">10</div>'
            f'<div class="s" style="font-size:21px;color:{INK}"><b>已完成：</b>檔案狀態拆進測站與路徑列、自動挑波改為多站的按鈕、相位檔定位與檢查合成「相位檔」面板。<br><span style="color:{MUTED}"><b>尚待決定：</b>關聯另成指令、測站表移到工具區、指令的登記表。放在同一處不算整合。</span></div></div>')
    return (f'<div class="col" style="gap:16px;height:100%"><div class="row" style="gap:22px;align-items:center">{q}'
            f'<div class="col" style="gap:10px;flex:1"><div class="row" style="gap:12px"><span class="tag b">需要</span>{arrow(30)}<div style="flex:1">{yes}</div></div>'
            f'<div class="row" style="gap:12px"><span class="tag a">不需要</span>{arrow(30)}<div style="flex:1">{no}</div></div></div></div>{conv}</div>')


# ---------------- 第 9 頁
@slide(9, "requirements", "整理與收斂", "情境、需求與功能", "依情境盤點需求，才看得出缺少什麼、多了什麼")
def s9():
    layers = [("users", "情境", "切事件、定位、QC 等五個情境"), ("list", "需求", "附來源與狀態：已做、部分、未做、構想、暫緩"),
              ("layout", "功能", "面板與指令，各一份登記表"), ("toggle", "開關", "顯示與否、自動或手動，由登記表產生")]
    stack = ""
    for k, (i, t, d) in enumerate(layers):
        stack += (f'<div class="card {"a" if k == 1 else ""} row" style="gap:14px;padding:12px 18px">{ic(i, 32, ACCENT_D if k == 1 else BLUE_D)}<span style="font-size:27px;font-weight:700;width:80px">{t}</span><span style="font-size:21px;color:{MUTED}">{d}</span></div>'
                  + (f'<div class="row" style="justify-content:center">{ic("down", 26, MUTED)}</div>' if k < 3 else ""))
    src = (f'<div class="row" style="gap:8px;font-size:21px;margin-top:6px"><span class="tag">需求的來源</span>原本的程式與作業說明 {arrow(26)} 訪問紀錄 {arrow(26)} 已定案的規劃</div>')
    gap = (f'<div class="card b col" style="gap:6px;padding:14px 18px"><div class="t" style="font-size:24px">盤點才發現的落差</div>'
           f'<div style="font-size:21px;line-height:1.45">QC 的自動修正與重跑在併頁時一併移除。測試只驗證現有的程式能否執行，無法發現這類落差。</div>'
           f'<div class="s" style="font-size:20px">需求代號延後再做：需求仍在變動，現在寫進程式會拖慢探索</div></div>')
    if FIG:
        return (f'<div class="row" style="gap:24px;height:100%;align-items:stretch"><div class="col" style="gap:10px;width:760px;justify-content:center">{stack}</div>'
                f'<div class="col" style="flex:1;gap:16px;justify-content:center">{src}{gap}</div></div>')
    return (f'<div class="row" style="gap:24px;height:100%;align-items:stretch"><div class="col" style="gap:6px;width:740px">{stack}{src}<div style="margin-top:10px">{gap}</div></div>'
            f'<div class="col" style="flex:1;gap:6px"><span class="tag b" style="align-self:flex-start">說明視窗</span>{crop("H-help.png", 440, 60, 950, 440, 690, 1600)}<div class="note">列出各情境與面板的核心目的，以及規則庫與來源表</div></div></div>')


# ---------------- 第 10 頁
@slide(10, "folder", "整理與收斂", "以資料夾為單位", "概念變得繁雜時，退回較簡單的模型")
def s10():
    old = ["使用者", "長期專案", "專案清單", "伺服器上的個人設定", "本機資料庫（正本）"]
    ol = "".join(f'<div style="font-size:23px;padding:7px 14px;border:1.5px solid {LINE};border-radius:8px;background:#fff;color:{MUTED};text-decoration:line-through">{t}</div>' for t in old)
    left = (f'<div class="card col" style="width:330px;gap:10px;padding:18px 20px"><span class="tag">改版前</span>{ol}'
            f'<div class="s" style="font-size:19px;margin-top:4px">功能逐項累加，資料夾本身帶不走</div></div>')
    tree = [(0, "folder", "輸出資料夾", "開啟的就是它"), (1, "folder", "_workbench/", "工作台的設定與紀錄"), (2, "file", "folder.json", "讀取來源、輸出的排法"),
            (2, "user", "users/", "每個人一份個人設定"), (2, "list", "records/", "每個時間窗一份紀錄，含修改歷史"), (2, "lock", "locks/", "正在編輯的時間窗"),
            (1, "folder", "2026/SEP/0901/", "相位檔與目錄，與原本相同")]
    tl = "".join(f'<div class="row" style="gap:10px;padding:5px 0 5px {d * 34}px">{ic(i, 26, ACCENT_D if d else BLUE_D)}<span style="font-size:23px;font-weight:700;font-family:monospace">{t}</span><span style="font-size:19px;color:{MUTED}">{x}</span></div>' for d, i, t, x in tree)
    right = f'<div class="card b col" style="flex:1;padding:16px 22px"><span class="tag b" style="align-self:flex-start;margin-bottom:6px">改版後</span>{tl}</div>'
    layers = [("預設", "程式內建"), ("這台電腦", "路徑、定位服務、禁止寫入的位置"), ("資料夾", "讀取來源、輸出的排法"), ("個人", "偏好、版面、濾波組合")]
    ll = arrow(26, MUTED).join(f'<div class="card col" style="flex:1;gap:2px;padding:10px 14px"><div style="font-size:23px;font-weight:700">{t}</div><div style="font-size:18px;color:{MUTED}">{d}</div></div>' for t, d in layers)
    return (f'<div class="col" style="gap:16px;height:100%"><div class="row" style="gap:20px;align-items:stretch">{left}<div class="row">{arrow(44, ACCENT_D)}</div>{right}</div>'
            f'<div class="row" style="gap:10px;align-items:center"><span class="tag a">設定四層</span>{ll}</div>'
            f'<div class="note">後面的蓋過前面的；資料夾不能覆寫屬於這台電腦的設定。複製資料夾即可換一台電腦接手</div></div>')


# ---------------- 第 11 頁
@slide(11, "closing", "結語", "討論", "意圖與取捨由人提出，agent 在共同的結構之內大量修改")
def s10():
    steps = [("pencil", "先寫草稿", "記下由誰提出、哪一天決定"), ("grid", "先重構再合併", "元件、層級、圖層各登記一次"),
             ("check", "每一步都驗證", "測試、實際操作、交叉審查"), ("search", "回頭盤點需求", "找出測試無法發現的落差")]
    chain = arrow(30, ACCENT_D).join(f'<div class="card col" style="width:300px;gap:6px;padding:14px 16px">{ic(i, 32, BLUE_D)}<div style="font-size:24px;font-weight:700">{t}</div><div style="font-size:19px;color:{MUTED}">{d}</div></div>' for i, t, d in steps)
    hu = ["切換時沒有中斷的感覺", "操作習慣沿用，版面重新設計", "時間窗與事件分成兩層", "放在同一處不算整合", "需求代號延後再做", "不再管理使用者與專案"]
    hl = "".join(f'<div class="row" style="gap:10px;font-size:23px;font-weight:600;padding:5px 0">{ic("user", 24, ACCENT_D)}{t}</div>' for t in hu)
    qs = ["同仁提出的習慣，哪些適合做成預設，哪些留給個人判斷？", "尚未收斂的面板與指令該如何處理？", "自己的工作中，有沒有分成好幾個步驟、其實可以在同一處完成的事？"]
    ql = "".join(f'<div class="row" style="gap:10px;font-size:22px;padding:5px 0;align-items:flex-start">{ic("help", 24, BLUE_D)}{t}</div>' for t in qs)
    return (f'<div class="col" style="gap:20px;height:100%"><div class="row" style="gap:10px">{chain}</div>'
            f'<div class="row" style="gap:22px;flex:1;align-items:stretch"><div class="card a col" style="flex:1;padding:18px 22px"><div class="t" style="margin-bottom:6px">由人提出的取捨</div>{hl}</div>'
            f'<div class="card b col" style="flex:1;padding:18px 22px"><div class="t" style="margin-bottom:6px">討論</div>{ql}</div></div>'
            f'<div class="note">11/11 至上課前共 263 個 commit，11/15 起的三天約占七成五</div></div>')


SECTIONS = [("", "設計理念", "訪問帶來的條件，如何改變介面的原則", "bulb"),
            ("", "新介面", "實際操作：層級、面板與依訪問調整的功能", "layout"),
            ("", "整理與收斂", "併頁之後，回頭整理面板與需求", "search")]
SEC_BEFORE = {3: 1, 5: 2, 8: 3}


def figures():
    """網頁文章用的圖：只留各頁的主體，不含標題、頁碼與實際畫面，輸出到 assets/week10-figs/。"""
    global FIG
    FIG = True
    out = HERE.parents[1] / "week10-figs"
    out.mkdir(exist_ok=True)
    w8.TMP = HERE / ".html"
    w8.TMP.mkdir(exist_ok=True)
    for no in (2, 3, 4, 6, 8, 9, 10, 11):
        html = (f'<!doctype html><meta charset="utf-8"><style>{CSS}html,body{{width:1500px;height:665px;background:#fff}}.body{{left:20px;right:20px;top:20px;bottom:20px}}</style>'
                f'<body><div class="body">{SLIDES[no][4]()}</div>')
        src = w8.TMP / f"fig-{no:02d}.html"
        src.write_text(html, encoding="utf-8")
        w8.subprocess.run([w8.CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1.5",
                           "--window-size=1500,665", f"--screenshot={out / f'w10-{no:02d}.png'}", src.as_uri()],
                          check=True, capture_output=True, timeout=90)
        print(f"w10-{no:02d}.png")


def main():
    if sys.argv[1:] == ["figs"]:
        return figures()
    w8.TMP = HERE / ".html"
    w8.TMP.mkdir(exist_ok=True)
    want = [int(a) for a in sys.argv[1:]] or sorted(SLIDES)
    if not sys.argv[1:]:
        for k, sec in enumerate(SECTIONS, 1):
            src = w8.TMP / f"w10-sec{k}.html"
            src.write_text(w8.section_html(*sec), encoding="utf-8")
            shot(src, HERE / f"w10-sec{k}.png")
    for no in want:
        name, sec, title, msg, fn = SLIDES[no]
        head = f'<div class="sec">{sec}</div><h1>{title}</h1><div class="msg">{msg}</div>' if title else ""
        html = (f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body>{head}'
                f'<div class="body">{fn()}</div><div class="foot"><span>{FOOT}</span><span>{no}</span></div>')
        src = w8.TMP / f"w10-{no:02d}.html"
        src.write_text(html, encoding="utf-8")
        out = HERE / f"w10-{no:02d}-{name}.png"
        shot(src, out)
        print(out.name)


if __name__ == "__main__":
    main()
