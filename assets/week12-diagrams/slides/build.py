#!/usr/bin/env python3
"""第十二週投影片：每頁產生一份 HTML，再以 Chrome 無頭模式輸出 1600×900 的 PNG（2 倍解析度）。

用法：python3 assets/week12-diagrams/slides/build.py [頁碼 ...]
內容依 drafts/34-week12-slides.md。版面沿用第十一週：以實際畫面與示意圖為主，文字留在備註。
實際畫面取自 assets/week12-shots/（assets/week12-diagrams/shots.py 產生；hypo.png 取自業務資料整理中舊定位程式結果視窗的截圖），
含真實資料，不進 git，只供課堂投影。示意圖的數值與波形為虛構。
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W11 = HERE.parents[1] / "week11-diagrams/slides/build.py"
_spec = importlib.util.spec_from_file_location("w11build", W11)
w11 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(w11)
w8, w9 = w11.w8, w11.w9

INK, MUTED, LINE, BG, ACCENT, ACCENT_BG, BLUE, BLUE_BG = w8.INK, w8.MUTED, w8.LINE, w8.BG, w8.ACCENT, w8.ACCENT_BG, w8.BLUE, w8.BLUE_BG
ACCENT_D, BLUE_D, GOOD = w8.ACCENT_D, w8.BLUE_D, w8.GOOD
CSS, ic, badge, arrow, wave, shot = w8.CSS, w8.ic, w8.badge, w8.arrow, w8.wave, w8.shot
icard, legend, keycap, mark, marked = w9.icard, w11.legend, w11.keycap, w11.mark, w11.marked
w8.ICONS.update({
    "undo": '<path d="M9 14 4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/>',
    "palette": '<circle cx="13.5" cy="6.5" r="1.5"/><circle cx="17.5" cy="10.5" r="1.5"/><circle cx="8.5" cy="7.5" r="1.5"/><circle cx="6.5" cy="12.5" r="1.5"/><path d="M12 2a10 10 0 0 0 0 20c1.1 0 2-.9 2-2 0-.5-.2-1-.5-1.3-.3-.4-.5-.8-.5-1.3 0-1.1.9-2 2-2h2.3A5.6 5.6 0 0 0 22 10c0-4.4-4.5-8-10-8Z"/>',
    "bell": '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.9 1.9 0 0 0 3.4 0"/>',
    "chat": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    "database": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14c0 1.7 4 3 9 3s9-1.3 9-3V5M3 12c0 1.7 4 3 9 3s9-1.3 9-3"/>',
})

SLIDES = {}
FIG = False  # True 時輸出網頁文章用的圖，不含實際畫面
SHOTS = HERE.parents[1] / "week12-shots"
REAL = "開發中的工作台畫面（app 0.261130.1），課堂投影用"
FOOT = "第十二週｜Agent 時代的知識工作"


def slide(no, name, sec, title, msg):
    def deco(fn):
        SLIDES[no] = (name, sec, title, msg, fn)
        return fn
    return deco


def img(name, w, style=""):
    return f'<img src="{(SHOTS / name).as_uri()}" style="width:{w}px;display:block;border-radius:10px;border:1.5px solid {LINE};{style}">'


def crop(name, sx, sy, sw, sh, W):
    """以截圖的 CSS 座標（寬 1600）裁切一塊，寬度縮放為 W。"""
    k = W / sw
    return (f'<div style="width:{W}px;height:{sh * k:.0f}px;overflow:hidden;border-radius:10px;border:1.5px solid {LINE};position:relative;background:#fff">'
            f'<img src="{(SHOTS / name).as_uri()}" style="position:absolute;width:{1600 * k:.0f}px;left:{-sx * k:.0f}px;top:{-sy * k:.0f}px"></div>')


def realnote(t=REAL):
    return f'<div class="note">{t}</div>'


def head(t, i, color=BLUE_D):
    return f'<div class="row" style="gap:10px;font-size:24px;font-weight:700">{ic(i, 28, color)}{t}</div>'


def step(i, t, d, kind="", w=210):
    col = ACCENT_D if kind == "a" else BLUE_D
    return (f'<div class="card {kind} col" style="gap:4px;padding:12px 14px;align-items:center;text-align:center;width:{w}px">{ic(i, 34, col)}'
            f'<div style="font-size:22px;font-weight:700">{t}</div><div style="font-size:18px;color:{MUTED};line-height:1.4">{d}</div></div>')


def bullets(items, icon="check", color=GOOD, fs=21):
    return "".join(f'<div class="row" style="gap:10px;font-size:{fs}px;padding:3px 0;align-items:flex-start">{ic(icon, fs + 3, color)}<span>{t}</span></div>' for t in items)


# ---------------- 第 1 頁
@slide(1, "cover", "", "", "")
def s1():
    w = wave(1600, 260, 41, onset=.38, amp=.9, noise=.04, color=BLUE, sw=1.5)
    four = [("undo", "可以退回"), ("palette", "整理配色"), ("bell", "警示的位置"), ("search", "實測提問")]
    chain = arrow(30).join(f'<div class="row" style="gap:8px;font-size:28px;font-weight:600">{ic(i, 34, BLUE_D)}{t}</div>' for i, t in four)
    return (f'<div class="abs" style="left:-70px;top:360px;opacity:.45">{w}</div>'
            f'<div class="abs" style="left:0;top:-20px"><div style="font-size:26px;color:{ACCENT_D};font-weight:600">{FOOT}</div>'
            f'<div style="font-size:84px;font-weight:700;line-height:1.25;margin-top:14px">版本控制與維運：<br>試用意見的處理</div>'
            f'<div style="font-size:32px;color:{MUTED};margin-top:12px">同仁實際試用之後，意見如何整理、確認與處理</div></div>'
            f'<div class="abs row" style="left:0;bottom:30px;gap:14px">{chain}</div>')


# ---------------- 第 2 頁
VERS = ["1124.2", "1124.3", "1124.4", "1124.5", "1124.6", "1124.7", "1125.1", "1125.2", "1127.1", "1130.1"]


@slide(2, "start", "開場", "本週的起點", "同仁開始試用，一週之內發布十個版本")
def s2():
    chips = "".join(f'<span class="tag" style="font-size:18px;font-family:monospace">{v}</span>' for v in VERS)
    left = (f'<div class="card col" style="width:520px;gap:14px;padding:26px">'
            f'<div class="row" style="gap:18px;justify-content:center">{badge("user", "b", 54)}{arrow(40, MUTED, True)}{badge("users", "a", 54)}</div>'
            f'<div class="t" style="text-align:center;font-size:30px">11/24 交給同仁試用</div>'
            f'<div class="s" style="text-align:center">改版之後第一次由開發者以外的人操作</div>'
            f'<div class="row" style="gap:8px;flex-wrap:wrap;justify-content:center;margin-top:6px">{chips}</div>'
            f'<div class="row" style="gap:30px;justify-content:center;margin-top:8px"><div class="col" style="align-items:center"><span class="big" style="font-size:52px;color:{ACCENT_D}">60</span><span class="note">commit</span></div>'
            f'<div class="col" style="align-items:center"><span class="big" style="font-size:52px;color:{ACCENT_D}">10</span><span class="note">個版本</span></div></div></div>')
    pre = [("undo", "每次更新都能退回", "同仁才敢安裝新版"), ("file", "意見先寫成紀錄", "註明是建議或已處理，再決定處理方式")]
    pc = "".join(icard(i, "b", t, d, "padding:14px 18px", 32) for i, t, d in pre)
    flow = [("undo", "退版"), ("palette", "配色"), ("bell", "警示"), ("search", "提問"), ("chat", "討論")]
    fl = arrow(24).join(f'<div class="col" style="gap:4px;align-items:center;font-size:22px;font-weight:600">{ic(i, 32, ACCENT_D)}{t}</div>' for i, t in flow)
    kinds = [("整理成整套規則", "配色"), ("移到做決定的位置", "警示"), ("查明之後改程式", "提問")]
    kl = "".join(f'<div class="row" style="gap:10px;font-size:21px;padding:2px 0"><span class="tag a">{b}</span>{a}</div>' for a, b in kinds)
    right = (f'<div class="col" style="flex:1;gap:14px"><div class="t">修正頻繁時的兩項前提</div>{pc}'
             f'<div class="card col" style="gap:6px;padding:14px 18px"><div style="font-size:22px;font-weight:700">三則意見，三種處理方式</div>{kl}</div>'
             f'<div class="row" style="gap:12px;margin-top:auto;justify-content:center">{fl}</div></div>')
    return f'<div class="row" style="gap:30px;height:100%;align-items:stretch">{left}{right}</div>'


# ---------------- 第 3 頁
@slide(3, "news", "讓修正可以退回", "更新說明與退版", "同仁敢安裝新版，前提是能自行退回")
def s3():
    shot_ = crop("set-news.png", 330, 80, 1160, 520, 880)
    items = [("更新說明", "版本旁的按鈕列出上次看過之後每一版的重點；設定頁列出最近十版"),
             ("退回這一版", "每張卡片連到退版清單：已安裝的版本與線上的舊版"),
             ("核對雜湊值與簽章", "從網路取回舊版，同樣驗證之後才安裝")]
    keep = (f'<div class="card b col" style="gap:4px;padding:14px 18px;margin-top:auto"><div style="font-size:22px;font-weight:700">線上保留的舊版</div>'
            f'<div style="font-size:20px;line-height:1.5">最近 10 版 ＋ 30 天內每天一版 ＋ 更早的每月一版</div>'
            f'<div class="note">看過的版本依使用者分開記錄，輪班的同仁各自看到一次</div></div>')
    return (f'<div class="row" style="gap:24px;height:100%;align-items:flex-start"><div class="col" style="gap:6px">{shot_}{realnote()}</div>'
            f'<div class="col" style="flex:1;gap:14px;height:100%">{legend(items, 23)}{keep}</div></div>')


# ---------------- 第 4 頁
@slide(4, "rollback", "讓修正可以退回", "發布前測試退版", "退版的路徑平時用不到，因此列入每次發布的測試")
def s4():
    a = (f'<div class="row" style="gap:8px">{step("package", "開啟新版", "Windows 測試機")}{arrow(20)}{step("undo", "換回上一版", "同一個瀏覽器")}{arrow(20)}'
         f'{step("check", "檢查", "頁面錯誤、設定讀不出來即停止發布", "a")}</div>')
    found = (f'<div class="card a col" style="gap:4px;padding:14px 18px"><div class="row" style="gap:10px;font-size:23px;font-weight:700">{ic("warn", 28, ACCENT_D)}第一次執行就重現的問題</div>'
             f'<div style="font-size:20px;line-height:1.5">換回舊版之後，瀏覽器沿用快取中新版的程式，配上舊版的伺服器而讀不出設定；修正之後才發布</div></div>')
    b = (f'<div class="row" style="gap:8px">{step("folder", "複製資料", "到暫存的資料夾，原本的不動")}{arrow(20)}{step("database", "新版寫入", "建立專案、存一個事件")}{arrow(20)}'
         f'{step("undo", "上一版讀取", "專案、時間窗、事件數相同", "a")}</div>')
    ro = (f'<div class="card b col" style="gap:4px;padding:14px 18px"><div class="row" style="gap:10px;font-size:23px;font-weight:700">{ic("shield", 28, BLUE_D)}資料格式較新時只能讀取</div>'
          f'<div style="font-size:20px;line-height:1.5">資料庫記錄格式的版本；舊版遇到較新的格式只讀不寫，左下角標出「資料只能看」</div></div>')
    return (f'<div class="row" style="gap:30px;height:100%;align-items:flex-start">'
            f'<div class="col" style="gap:14px;flex:1"><span class="tag b" style="align-self:flex-start">程式</span>{a}{found}</div>'
            f'<div class="col" style="gap:14px;flex:1"><span class="tag a" style="align-self:flex-start">資料（{"開發者" if FIG else "使用者"}提出）</span>{b}{ro}</div></div>')


# ---------------- 第 5 頁
@slide(5, "colormap", "從一則意見整理整套配色", "功能色一覽", "一處撞色，先把全部的顏色排在一起")
def s5():
    shot_ = crop("set-looks-tall.png", 340, 722, 762, 290, 980)
    start = (f'<div class="card a col" style="gap:4px;padding:14px 18px"><div class="row" style="gap:10px;font-size:23px;font-weight:700">{ic("chat", 28, ACCENT_D)}起點：同仁的意見</div>'
             f'<div style="font-size:20px;line-height:1.5">發震時間線（深紅）與 P 到時（純紅）分不出來</div>'
             f'<div style="font-size:20px;line-height:1.5">→ 改為深青色，時間刻度加上「發震」，不只靠顏色</div></div>')
    found = ["同一種紫色：AI 的挑選、起始分析的曲線", "同一種綠色：一種儀器的波形、自己切的時間窗", "部分顏色寫在程式裡，無法統一調整 → 全部改為變數"]
    fc = f'<div class="card col" style="gap:4px;padding:14px 18px"><div style="font-size:22px;font-weight:700;margin-bottom:4px">排在一起之後才看出</div>{bullets(found, "warn", ACCENT_D, 20)}</div>'
    return (f'<div class="row" style="gap:22px;height:100%;align-items:flex-start"><div class="col" style="gap:6px"><span class="note">設定頁「外觀」：情境圖標上編號，下方的色票分為十組</span>{shot_}{realnote()}</div>'
            f'<div class="col" style="flex:1;gap:14px">{start}{fc}</div></div>')


# ---------------- 第 6 頁
@slide(6, "layers", "從一則意見整理整套配色", "分層的配色規則", "同仁習慣的顏色不改變，新加的標記依語意上色")
def s6():
    rows = [("1", "原檔色", "波形、P、S、測站清單", "照原檔並附出處，不為新功能讓步", "a"),
            ("2", "語意角色", "事件、機器產生、工作範圍、輔助、資料、狀態", "一個角色一種色相，角色內以線型、實心與空心區分", "b"),
            ("3", "配色組", "預設、工作台、個別調整、日後的深色模式", "只替換變數，程式不寫色碼", "")]
    tr = "".join(f'<div class="card {k} row" style="gap:18px;padding:14px 20px;align-items:center"><span style="font-size:40px;font-weight:700;color:{ACCENT};width:36px">{n}</span>'
                 f'<div style="width:150px;font-size:26px;font-weight:700">{t}</div><div class="col" style="flex:1"><div style="font-size:21px">{a}</div><div style="font-size:19px;color:{MUTED}">{b}</div></div></div>'
                 for n, t, a, b, k in rows)
    pal = crop("set-looks-tall.png", 340, 350, 515, 98, 560)
    adj = (f'<div class="card b col" style="gap:6px;padding:14px 18px"><div style="font-size:22px;font-weight:700">個別調整：按 ✎</div>'
           f'{bullets(["約 40 個取色器 → 依角色挑選色系", "候選色系事先排除與原檔相近的色相", "強度三級：原色、柔和、較柔和（與白色混合，只變淡）"], "check", GOOD, 19)}</div>')
    return (f'<div class="row" style="gap:24px;height:100%;align-items:flex-start"><div class="col" style="gap:12px;width:880px">{tr}</div>'
            f'<div class="col" style="flex:1;gap:12px">{"" if FIG else pal + realnote()}{adj}</div></div>')


# ---------------- 第 7 頁
@slide(7, "residual", "從一則意見整理整套配色", "殘差的底色與經典樣式", "簡化之後仍保留原本的樣子供人選擇")
def s7():
    pf = crop("pick.png", 1056, 575, 536, 200, 640)
    lv = [("一般", "1 秒以內", f'<span style="font-family:monospace;font-size:20px">-.16</span>'),
          ("提醒", "超過 1 秒", f'<span style="font-family:monospace;font-size:20px;color:#c00;font-weight:700">1.95</span>'),
          ("警告", "超過規則庫的上限", f'<span style="font-family:monospace;font-size:20px;background:#c62828;color:#fff;padding:0 6px">-3.60</span>')]
    ll = "".join(f'<div class="row" style="gap:12px;font-size:21px;padding:2px 0"><span style="width:70px;font-weight:700">{a}</span><span style="width:70px">{c}</span><span style="color:{MUTED}">{b}</span></div>' for a, b, c in lv)
    three = f'<div class="card col" style="gap:4px;padding:12px 16px"><div style="font-size:21px;font-weight:700">相位檔與測站清單：三級，不分正負</div>{ll}<div class="note">地圖保留藍紅色階：三級看不出早到或晚到</div></div>'
    left = f'<div class="col" style="gap:10px;width:640px">{pf}{realnote()}{three}</div>'
    hy = img("hypo.png", 760)
    st = crop("set-looks-tall.png", 340, 511, 515, 146, 760)
    right = (f'<div class="col" style="flex:1;gap:8px"><span class="tag" style="align-self:flex-start">舊定位程式的結果視窗：約十二種底色（agent 實際執行並截圖）</span>{hy}'
             f'<div class="row" style="justify-content:center">{arrow(30, ACCENT_D, True)}</div>'
             f'<span class="tag a" style="align-self:flex-start">設定頁「相位檔的樣式」：簡潔（預設）或經典</span>{st}'
             f'<div class="note">經典只把過於刺眼的亮綠與純紅調淡，其餘照原檔的色碼</div></div>')
    return f'<div class="row" style="gap:24px;height:100%;align-items:flex-start">{left}{right}</div>'


# ---------------- 第 8 頁
@slide(8, "warning", "警示放在做決定的位置", "定位摘要的警示", "同仁決定存檔時看的是定位摘要，警示就放在這裡")
def s8():
    case = (f'<div class="card a col" style="gap:6px;padding:16px 20px"><div class="row" style="gap:10px;font-size:23px;font-weight:700">{ic("chat", 28, ACCENT_D)}同仁試用的外海地震</div>'
            f'{bullets(["一維模型沒有收斂，深度變成 0", "三維模型收斂，但多站殘差超過 3 秒", "要回到事件列表才看得到 QC 的提示"], "warn", ACCENT_D, 21)}</div>')
    bad = "background:#fdecea;color:#c62828;font-weight:700;padding:2px 10px;border-radius:6px"
    mock = (f'<div class="card col" style="gap:10px;padding:18px 22px;font-size:22px">'
            f'<div class="row" style="gap:22px;flex-wrap:wrap"><span>規模 <b>2.4</b></span><span>深度 <b>0.0</b> km</span><span>站數 <b>14</b></span><span>ERH <b>3.1</b></span><span>ERZ <b>8.7</b></span><span>RMS <b>1.12</b></span><span>GAP <b>238°</b></span></div>'
            f'<div class="row" style="gap:12px"><span style="{bad}">未收斂</span><span style="{bad}">殘差過大 3 站（P＞3 秒、S＞5 秒）</span></div>'
            f'<div class="note">示意，數值為虛構；滑鼠移上去列出測站與殘差</div></div>')
    rule = (f'<div class="card b col" style="gap:6px;padding:14px 18px"><div class="row" style="gap:10px;font-size:22px;font-weight:700">{ic("book", 26, BLUE_D)}門檻讀取規則庫</div>'
            f'<div style="font-size:20px;line-height:1.5">與 QC 的檢查一致；相位檔、測站清單的三級殘差採用同一個門檻，規則修改時各處一起更新</div></div>')
    fix = (f'<div class="card col" style="gap:6px;padding:14px 18px"><div class="row" style="gap:10px;font-size:22px;font-weight:700">{ic("pencil", 26, ACCENT_D)}更正自己的說明</div>'
           f'<div style="font-size:20px;line-height:1.5">摘要的順序依同仁建議調整：ERH、ERZ 移到 RMS 前面。當時寫「規則庫沒有檢查 RMS」，核對後發現有一條待確認的規則，紀錄與註解一併更正</div></div>')
    return (f'<div class="row" style="gap:24px;height:100%;align-items:flex-start"><div class="col" style="gap:14px;width:820px">{case}{mock}</div>'
            f'<div class="col" style="flex:1;gap:14px">{rule}{fix}</div></div>')


# ---------------- 第 9 頁
@slide(9, "question", "以實測確認提問的原因", "一則提問與實測", "先依同仁描述的步驟實際操作，再判斷是教學還是程式的問題")
def s9():
    q = (f'<div class="card a col" style="gap:6px;padding:16px 20px"><div class="row" style="gap:10px;font-size:23px;font-weight:700">{ic("chat", 28, ACCENT_D)}同仁的提問</div>'
         f'<div style="font-size:21px;line-height:1.5">沒有每日的時間窗清單、也沒有相位檔，能否直接從連續波形開始切事件？</div>'
         f'<div class="note">{"開發者" if FIG else "使用者"}原本認為：教學沒有寫清楚</div></div>')
    steps = (f'<div class="row" style="gap:8px">{step("folder", "開啟空資料夾", "只設定連續波形的來源", "", 200)}{arrow(26)}{step("check", "列出日期", "沒有問題", "", 180)}{arrow(26)}'
             f'{step("cross", "選了日期", "只提示「尚未打開時間窗」", "a", 220)}</div>')
    lv = ["專案", "日", "連續波形", "時間窗", "事件"]
    chain = arrow(20).join(f'<span class="tag {"a" if t == "時間窗" else ""}" style="font-size:21px">{t}</span>' for t in lv)
    cause = (f'<div class="card b col" style="gap:10px;padding:16px 20px"><div class="row" style="gap:10px;font-size:23px;font-weight:700">{ic("search", 28, BLUE_D)}原因在設計</div>'
             f'<div class="row" style="gap:8px;flex-wrap:wrap">{chain}</div>'
             f'<div style="font-size:20px;line-height:1.5">第十週的層級中，連續波形層級以一個時間窗為中心；沒有時間窗的日子，就沒有進入的入口</div>'
             f'<div style="font-size:20px;line-height:1.5">原有的切事件程式從連續波形開始切 → 工作台偏離了原本的作業流程</div></div>')
    return (f'<div class="col" style="gap:16px;height:100%"><div class="row" style="gap:24px;align-items:stretch"><div style="width:560px">{q}</div>'
            f'<div class="col" style="flex:1;gap:6px"><span class="tag b" style="align-self:flex-start">Agent 依步驟實際操作</span>{steps}</div></div>{cause}</div>')


# ---------------- 第 10 頁
@slide(10, "anchor", "以實測確認提問的原因", "先改程式，再改教學", "同仁的感覺正確，問題在設計")
def s10():
    W = 960
    shot_ = marked(img("cut-anchor.png", W), [(5, 33), (70, 52), (68, 82)], W)
    items = [("還沒有時間窗", "以連續波形檔的起點作為進入的位置"), ("這一天 0 個時間窗", "切出時間窗之後照原流程進行"), ("時間軸", "連續波形檔 360／360，時間窗 0")]
    only = (f'<div class="card a col" style="gap:4px;padding:12px 16px"><div style="font-size:22px;font-weight:700">這個位置只供瀏覽</div>'
            f'<div style="font-size:20px;line-height:1.5">不加入專案、不匯出、不保存挑選；不能進入時間窗與事件層級</div></div>')
    re = (f'<div class="card b col" style="gap:4px;padding:12px 16px"><div style="font-size:22px;font-weight:700">修改之後再操作一次</div>'
          f'<div style="font-size:20px;line-height:1.5">同一個空資料夾：切出時間窗、進入定位、輸出清單；教學的步驟同步改寫</div>'
          f'<div class="note">Windows 與署內電腦尚未實測</div></div>')
    return (f'<div class="row" style="gap:22px;height:100%;align-items:flex-start"><div class="col" style="gap:6px">{shot_}{realnote("開發中的工作台畫面（app 0.261130.1，沒有時間窗的一天），課堂投影用")}</div>'
            f'<div class="col" style="flex:1;gap:12px">{legend(items, 22)}{only}{re}</div></div>')


# ---------------- 第 11 頁
@slide(11, "others", "以實測確認提問的原因", "其他的調整", "同週的其他修正，依同仁的操作習慣與原程式補齊")
def s11():
    cards = [("pencil", "相位檔每一格都能修改", "確定之後一律重新定位"),
             ("cross", "P 或 S 單獨不參與定位", "點選那一相的到時，再點一次恢復"),
             ("keyboard", "挑波權重照舊程式", "左鍵等選了初動才存，右鍵只存權重"),
             ("cube", "三維也能排除規模的測站", "依定位程式原始碼的寫法，不另訂規則"),
             ("layers", "Tab 切換分頁", "滑鼠所在那一組循環切換"),
             ("trash", "刪除不再使用的程式", "被面板取代的舊區塊、舊的預檢網頁")]
    cc = "".join(f'<div class="card col" style="gap:8px;padding:20px 22px;width:440px">{ic(i, 40, BLUE_D)}<div style="font-size:25px;font-weight:700">{t}</div><div style="font-size:20px;color:{MUTED}">{d}</div></div>' for i, t, d in cards)
    return f'<div class="row" style="gap:20px;flex-wrap:wrap;align-content:flex-start;height:100%">{cc}</div>'


# ---------------- 第 12 頁
@slide(12, "practice", "練習", "練習：整理一則意見", "意見先寫成紀錄，再決定處理方式")
def s12():
    fields = [("chat", "原話的轉述", "誰提出、在什麼情況下、說了什麼"), ("search", "實際確認的結果", "依描述的步驟操作一次，記下看到的情形"),
              ("target", "症狀還是原因", "同類的東西是否都有相同的問題"), ("pencil", "處理方式與待整理", "已處理的寫明做了什麼，未處理的寫明原因")]
    fc = "".join(f'<div class="card row" style="gap:16px;padding:14px 20px"><span style="font-size:36px;font-weight:700;color:{ACCENT};width:40px">{n + 1}</span>{ic(i, 36, BLUE_D)}'
                 f'<div><div class="t">{t}</div><div class="s" style="font-size:20px">{d}</div></div></div>' for n, (i, t, d) in enumerate(fields))
    way = (f'<div class="card b col" style="gap:8px;padding:18px 20px"><div style="font-size:23px;font-weight:700">進行方式</div>'
           f'{bullets(["選一則自己收到的意見或提問", "向 agent 說明背景，請它提出可能的原因與確認方法", "由自己決定處理方式", "整理成一份 Markdown 紀錄，區分建議與決策"], "check", GOOD, 20)}</div>')
    ref = (f'<div class="card a col" style="gap:6px;padding:16px 20px"><div style="font-size:22px;font-weight:700">本週的三種處理方式</div>'
           f'<div style="font-size:20px;line-height:1.6">整理成整套規則<br>移到做決定的位置<br>查明之後改程式</div></div>')
    return (f'<div class="row" style="gap:24px;height:100%;align-items:flex-start"><div class="col" style="gap:12px;width:860px">{fc}</div>'
            f'<div class="col" style="flex:1;gap:14px">{way}{ref}</div></div>')


# ---------------- 第 13 頁
@slide(13, "closing", "結語", "討論", "Agent 實作與重現問題，意見的取捨由人決定")
def s13():
    hu = ["先盤點全部的顏色，不只修改一處", "原檔的顏色不改變", "地圖保留藍紅色階", "保留經典樣式供同仁選擇", "警示的門檻沿用規則庫", "先改程式，再改教學"]
    hl = "".join(f'<div class="row" style="gap:10px;font-size:22px;font-weight:600;padding:3px 0">{ic("user", 22, ACCENT_D)}{t}</div>' for t in hu)
    ag = ["更新說明、網路退版與退版的測試", "在測試機重現快取與資料格式的問題", "功能色一覽，寫死的顏色改為變數", "執行舊程式，整理原本的配色", "依規則庫補上摘要的警示", "以空資料夾重現同仁的提問"]
    al = "".join(f'<div class="row" style="gap:10px;font-size:22px;padding:3px 0">{ic("bot", 22, BLUE_D)}{t}</div>' for t in ag)
    qs = ["學員的工作交給他人試用之後，意見由誰收集、記在哪裡？", "由誰決定是否處理？", "改版之後如何回到上一版，有沒有實際試過？"]
    ql = "".join(f'<div class="row" style="gap:10px;font-size:22px;padding:4px 0;align-items:flex-start">{ic("help", 24, ACCENT_D)}{t}</div>' for t in qs)
    return (f'<div class="col" style="gap:16px;height:100%"><div class="row" style="gap:18px;flex:1;align-items:stretch">'
            f'<div class="card a col" style="flex:1;padding:16px 20px"><div class="t" style="margin-bottom:6px">由人決定的取捨</div>{hl}<div class="note" style="margin-top:auto">撞色、殘差的底色、摘要的警示與切事件的提問都來自同仁</div></div>'
            f'<div class="card b col" style="flex:1;padding:16px 20px"><div class="t" style="margin-bottom:6px">Agent 分擔的工作</div>{al}</div>'
            f'<div class="card col" style="flex:1;padding:16px 20px"><div class="t" style="margin-bottom:6px">討論</div>{ql}</div></div>'
            f'<div class="note">下一步：殘差提醒的門檻與配色系統的待決定項目提交討論；沒有時間窗時進入連續波形的做法在署內電腦實測</div></div>')


SECTIONS = [("一", "讓修正可以退回", "更新附說明，舊版可以取回，發布前先測試退版", "undo"),
            ("二", "從一則意見整理整套配色", "先盤點全部的顏色，再分層訂出規則", "palette"),
            ("三", "警示放在做決定的位置", "在定位摘要直接標出，門檻沿用規則庫", "bell"),
            ("四", "以實測確認提問的原因", "先實際操作，再決定改教學還是改程式", "search")]
SEC_AT = {3: 1, 5: 2, 8: 3, 9: 4}   # 段落頁放在這一頁之前


def figures():
    """網頁文章用的圖：只留各頁的主體，不含標題、頁碼與實際畫面，輸出到 assets/week12-figs/。"""
    global FIG
    FIG = True
    out = HERE.parents[1] / "week12-figs"
    out.mkdir(exist_ok=True)
    w8.TMP = HERE / ".html"
    w8.TMP.mkdir(exist_ok=True)
    for no in (2, 4, 6, 8, 9, 13):   # 其餘各頁含實際畫面，不放進文章
        html = (f'<!doctype html><meta charset="utf-8"><style>{CSS}html,body{{width:1500px;height:665px;background:#fff}}.body{{left:20px;right:20px;top:20px;bottom:20px}}</style>'
                f'<body><div class="body">{SLIDES[no][4]()}</div>')
        src = w8.TMP / f"fig-{no:02d}.html"
        src.write_text(html, encoding="utf-8")
        w8.subprocess.run([w8.CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1.5",
                           "--window-size=1500,665", f"--screenshot={out / f'w12-{no:02d}.png'}", src.as_uri()],
                          check=True, capture_output=True, timeout=90)
        print(f"w12-{no:02d}.png")


def main():
    if sys.argv[1:] == ["figs"]:
        return figures()
    w8.TMP = HERE / ".html"
    w8.TMP.mkdir(exist_ok=True)
    want = [int(a) for a in sys.argv[1:]] or sorted(SLIDES)
    if not sys.argv[1:]:
        for k, sec in enumerate(SECTIONS, 1):
            src = w8.TMP / f"w12-sec{k}.html"
            src.write_text(w8.section_html(*sec), encoding="utf-8")
            shot(src, HERE / f"w12-sec{k}.png")
    for no in want:
        name, sec, title, msg, fn = SLIDES[no]
        hd = f'<div class="sec">{sec}</div><h1>{title}</h1><div class="msg">{msg}</div>' if title else ""
        html = (f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body>{hd}'
                f'<div class="body">{fn()}</div><div class="foot"><span>{FOOT}</span><span>{no}</span></div>')
        src = w8.TMP / f"w12-{no:02d}.html"
        src.write_text(html, encoding="utf-8")
        out = HERE / f"w12-{no:02d}-{name}.png"
        shot(src, out)
        print(out.name)


if __name__ == "__main__":
    main()
