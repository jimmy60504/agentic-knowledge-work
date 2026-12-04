#!/usr/bin/env python3
"""第十三週投影片：每頁產生一份 HTML，再以 Chrome 無頭模式輸出 1600×900 的 PNG（2 倍解析度）。

用法：python3 assets/week13-diagrams/slides/build.py [頁碼 ...]
內容依 drafts/38-week13-slides.md。版型沿用第八至十二週；本週全部使用示意圖，不放實際畫面。
圖中的數值取自 drafts/37-week13-eew-maintenance-demo.md，波形為合成的示意。
12/08 不實際授課，投影片供自行閱讀，每頁的圖須能獨立看懂。
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W12 = HERE.parents[1] / "week12-diagrams/slides/build.py"
_spec = importlib.util.spec_from_file_location("w12build", W12)
w12 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(w12)
w8, w9, w11 = w12.w8, w12.w9, w12.w11

INK, MUTED, LINE, BG, ACCENT, ACCENT_BG, BLUE, BLUE_BG = w8.INK, w8.MUTED, w8.LINE, w8.BG, w8.ACCENT, w8.ACCENT_BG, w8.BLUE, w8.BLUE_BG
ACCENT_D, BLUE_D, GOOD = w8.ACCENT_D, w8.BLUE_D, w8.GOOD
CSS, ic, badge, arrow, wave, shot = w8.CSS, w8.ic, w8.badge, w8.arrow, w8.wave, w8.shot
icard, legend = w9.icard, w11.legend
step, bullets = w12.step, w12.bullets
w8.ICONS.update({
    "git": '<circle cx="6" cy="6" r="2.5"/><circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="9" r="2.5"/><path d="M6 8.5v7M18 11.5c0 3-3 4-9.5 5.5"/>',
    "server": '<rect x="3" y="3" width="18" height="7" rx="1.5"/><rect x="3" y="14" width="18" height="7" rx="1.5"/><path d="M7 6.5h.01M7 17.5h.01"/>',
    "container": '<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>',
    "code": '<path d="m8 6-6 6 6 6M16 6l6 6-6 6"/>',
    "quote": '<path d="M4 15c0-5 2-8 6-9M14 15c0-5 2-8 6-9"/><circle cx="7" cy="16" r="3"/><circle cx="17" cy="16" r="3"/>',
    "monitor": '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>',
})

SLIDES = {}
FOOT = "第十三週｜Agentic 開發與維運"
TITLE = "舊專案實戰：預警系統的測試、重構與容器化"


def slide(no, name, sec, title, msg):
    def deco(fn):
        SLIDES[no] = (name, sec, title, msg, fn)
        return fn
    return deco


def quote(t, w=None):
    st = f"width:{w}px;" if w else ""
    return (f'<div class="card row" style="{st}gap:14px;padding:14px 18px;align-items:flex-start;background:#fff">{ic("quote", 26, ACCENT_D)}'
            f'<div style="font-size:20px;line-height:1.5;color:{INK}">{t}<div class="note" style="margin-top:4px">開發者的原話</div></div></div>')


def box(t, d="", kind="", w=None, i=None, fs=22):
    st = f"width:{w}px;" if w else ""
    col = {"a": ACCENT_D, "b": BLUE_D}.get(kind, INK)
    icon = ic(i, 30, col) if i else ""
    dd = f'<div style="font-size:{fs - 3}px;color:{MUTED};line-height:1.4">{d}</div>' if d else ""
    return (f'<div class="card {kind} col" style="{st}gap:4px;padding:12px 16px;align-items:center;text-align:center">{icon}'
            f'<div style="font-size:{fs}px;font-weight:700;line-height:1.3">{t}</div>{dd}</div>')


def vline(h=28):
    return f'<svg width="24" height="{h}" viewBox="0 0 24 {h}" fill="none" stroke="{MUTED}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2V{h - 3}"/><path d="M4 {h - 12}l8 9 8-9"/></svg>'


# ---------------- 第 1 頁
@slide(1, "cover", "", "", "")
def s1():
    w = wave(1600, 260, 53, onset=.42, amp=.95, noise=.04, color=BLUE, sw=1.5)
    items = [("book", "設計意圖"), ("check", "測試"), ("gauge", "量測"), ("refresh", "重構"), ("git", "持續整合"), ("container", "容器化")]
    chain = arrow(26).join(f'<div class="row" style="gap:8px;font-size:26px;font-weight:600">{ic(i, 32, BLUE_D)}{t}</div>' for i, t in items)
    return (f'<div class="abs" style="left:-70px;top:360px;opacity:.45">{w}</div>'
            f'<div class="abs" style="left:0;top:-20px"><div style="font-size:26px;color:{ACCENT_D};font-weight:600">{FOOT}</div>'
            f'<div style="font-size:72px;font-weight:700;line-height:1.25;margin-top:14px">舊專案實戰：<br>預警系統的測試、重構與容器化</div>'
            f'<div style="font-size:30px;color:{MUTED};margin-top:12px">以一套已經上線的地震預警網頁系統，完整走一次維運</div></div>'
            f'<div class="abs row" style="left:0;bottom:30px;gap:12px">{chain}</div>')


# ---------------- 第 2 頁
@slide(2, "scenario", "引言", "本週的情境", "一套去年交付的系統，一年後要繼續維護並加入 AI 挑波")
def s2():
    tl = [("2025-11", "第一版開發", "約 520 個 commit", ""),
          ("2026-02", "測試與知識庫", "重構前先建立護欄", "b"),
          ("2026-06", "AI 挑波與關聯", "目錄改用資料庫", ""),
          ("2026-10", "原檔對照與重構", "四天 132 個 commit", "a"),
          ("2026-11", "交付", "標籤、文件、離線展示版", "b")]
    pts = ""
    for k, (d, t, s, kind) in enumerate(tl):
        col = {"a": ACCENT_D, "b": BLUE_D}.get(kind, MUTED)
        pts += (f'<div class="col" style="width:270px;align-items:center;text-align:center;gap:6px">'
                f'<div style="font-size:22px;font-weight:700;color:{col}">{d}</div>'
                f'<div style="width:26px;height:26px;border-radius:50%;background:#fff;border:5px solid {col}"></div>'
                f'<div style="font-size:25px;font-weight:700">{t}</div><div class="note">{s}</div></div>')
    line = f'<div class="abs" style="left:60px;right:60px;top:47px;height:4px;background:{LINE}"></div>'
    sys_ = [("wave", "全臺測站的即時波形"), ("bell", "Earthworm 與預警模型發布預警"), ("monitor", "波形牆、地圖、報告與震度")]
    sl = "".join(f'<div class="row" style="gap:12px;font-size:22px">{ic(i, 28, BLUE_D)}{t}</div>' for i, t in sys_)
    return (f'<div class="col" style="gap:34px;height:100%"><div style="position:relative"><div class="row" style="justify-content:space-between;position:relative">{line}{pts}</div></div>'
            f'<div class="row" style="gap:24px;align-items:stretch;margin-top:auto">'
            f'<div class="card b col" style="flex:1;gap:10px"><div class="t">這套系統</div>{sl}</div>'
            f'<div class="col" style="flex:1.2;gap:12px;justify-content:center">{quote("我有點忘記現在 webui 的 auto pick 進度到哪")}'
            f'<div style="font-size:21px;color:{MUTED};line-height:1.5">開發者是原作者，但距離上一次大改已有數月。從維護者的角度，與接手別人的系統差別不大：程式還在，當初為什麼這樣寫，需要重新找回來。</div></div></div></div>')


# ---------------- 第 3 頁
@slide(3, "kb", "一、找回設計意圖", "知識庫是唯一的開發依據", "換一台電腦、開新的對話，Agent 從同一份文件接續")
def s3():
    kb = (f'<div class="card a col" style="width:330px;align-items:center;gap:8px;padding:22px">{badge("book", "a", 56)}'
          f'<div class="t">知識庫</div><div class="s" style="text-align:center">計畫、決定、量測結果、<br>設計意圖</div></div>')
    outs = (f'<div class="col" style="gap:22px">'
            f'<div class="row" style="gap:12px">{arrow(70)}{box("程式", "依知識庫實作", "b", 260, "code")}</div>'
            f'<div class="row" style="gap:12px">{arrow(70)}{box("對外說明文件", "由知識庫同步產生，CI 檢查", "b", 260, "file")}</div></div>')
    rule = bullets(["開發與重構的決定，以知識庫為唯一依據", "對外的說明文件由知識庫同步，不另外維護", "行為改變時，先更新知識庫，再修改程式"], fs=22)
    q = quote("我剛剛從 mbp 轉過來要繼續做 webui 的進度，你幫我看一下<br>→「好，照 kb 的修法開始改」")
    return (f'<div class="row" style="gap:40px;height:100%;align-items:center">'
            f'<div class="row" style="gap:12px">{kb}{outs}</div>'
            f'<div class="col" style="flex:1;gap:18px"><div class="card col" style="gap:4px"><div class="t" style="margin-bottom:4px">2026 年 2 月定下的三條規則</div>{rule}</div>{q}</div></div>')


# ---------------- 第 4 頁
@slide(4, "intent", "一、找回設計意圖", "寫不進程式碼的意圖", "程式碼記錄做法，原因要另外寫下來")
def s4():
    # 地圖投影：測站的緯度與波形牆的列對齊
    ys = [60, 110, 175, 230, 300]
    rows = "".join(f'<line x1="150" y1="{y}" x2="400" y2="{y}" stroke="{LINE}" stroke-width="1.5" stroke-dasharray="5 5"/>'
                   f'<path d="M190 {y} q 8 -10 16 0 t 16 0 t 16 0 q 10 -22 20 0 t 20 0 t 20 0 t 16 0 t 16 0 t 16 0" fill="none" stroke="{BLUE}" stroke-width="2"/>' for y in ys)
    tw = (f'<path d="M95 40 C 120 60 125 120 120 170 C 115 230 95 290 70 330 C 55 300 45 230 55 160 C 62 100 70 60 95 40 Z" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="2"/>'
          + "".join(f'<path d="M{x - 7} {y + 6}l7 -12 7 12z" fill="{ACCENT_D}"/>' for x, y in [(98, 60), (110, 110), (100, 175), (85, 230), (68, 300)]))
    svg = f'<svg width="420" height="350" viewBox="0 0 420 350">{tw}{rows}</svg>'
    c1 = (f'<div class="card col" style="width:470px;gap:8px;align-items:center">{svg}<div class="t" style="font-size:24px">波形牆保留地圖投影</div>'
          f'<div class="s" style="font-size:19px;text-align:center">每一列波形與地圖上測站的緯度對齊</div></div>')
    q = quote("我原本設計要地圖投影就是為了同步地圖的緯度，不然平面座標一定會對不齊", 440)
    c2 = icard("x", "", "不採用最大最小值降採樣", "以前做過，畫面不好看而放棄；寫進知識庫後不再被提出", "padding:14px 18px", 30)
    c3 = icard("flag", "b", "決策紀錄", "交付範圍只到能定出地震；地震學的做法以原檔為準", "padding:14px 18px", 30)
    c4 = icard("file", "a", "說明文件改寫", "程式細節交給 Agent 讀原始碼，文件寫設計意圖與功能", "padding:14px 18px", 30)
    return (f'<div class="row" style="gap:28px;height:100%;align-items:stretch">{c1}'
            f'<div class="col" style="flex:1;gap:14px">{q}{c2}{c3}{c4}</div></div>')


# ---------------- 第 5 頁
@slide(5, "originals", "一、找回設計意圖", "以原檔對照外顯行為", "畫面上看不出問題，逐項比對原檔才知道算得不對")
def s5():
    rows = [("intensity", "震度", "以公式分級，只用垂直分量", "依速度分級時低一級；原檔取三分量的最大值"),
            ("pin", "測站座標", "同一測站有多個時段時，取第一列", "879 站中 410 站取到已結束的舊時段，最大差約 9 公里"),
            ("wave", "關聯用的速度模型", "常數速度", "150 公里外 S 波慢 3 到 12.5 秒，造成遠處的假事件"),
            ("scale", "規模", "沒有計算", "依原檔實作，61 站與官方數值的中位數差 0.003")]
    w8.ICONS.setdefault("intensity", w8.ICONS["chart"])
    head = (f'<div class="row" style="font-size:20px;font-weight:700;color:{MUTED};padding:0 18px">'
            f'<span style="width:290px">項目</span><span style="width:440px">原本的做法</span><span style="width:70px"></span><span>對照原檔之後</span></div>')
    body = "".join(f'<div class="card row" style="padding:24px 22px;gap:0">'
                   f'<span class="row" style="width:290px;gap:12px;font-size:27px;font-weight:700">{ic(i, 34, BLUE_D)}{t}</span>'
                   f'<span style="width:440px;font-size:23px;color:{MUTED}">{a}</span><span style="width:70px">{arrow(46)}</span>'
                   f'<span style="flex:1;font-size:24px;font-weight:600;color:{ACCENT_D};line-height:1.4">{b}</span></div>' for i, t, a, b in rows)
    st = "".join(f'<span class="tag {k}" style="font-size:19px">{t}</span>' + (arrow(26) if n < 2 else "") for n, (t, k) in enumerate([("待查", ""), ("已對照", "b"), ("完成", "a")]))
    foot = (f'<div class="row" style="gap:18px;margin-top:auto"><div class="row" style="gap:8px">{st}</div>'
            f'<div class="note">由 Agent 平行對照各項，每項附一支檢查程式；早期以論文與網路資料補齊的做法，逐項改為原檔的做法</div></div>')
    return f'<div class="col" style="gap:16px;height:100%">{head}{body}{foot}</div>'


# ---------------- 第 6 頁
@slide(6, "reproduce", "一、找回設計意圖", "先重現，再判斷原因", "「規模低估」的原因不在規模的算法")
def s6():
    def ev(t, m, kind, sub=""):
        col = {"a": ACCENT_D, "b": BLUE_D}.get(kind, MUTED)
        return (f'<div class="col" style="align-items:center;gap:6px"><div class="row" style="width:150px;height:150px;border-radius:50%;border:5px solid {col};justify-content:center;background:#fff">'
                f'<span style="font-size:36px;font-weight:700;color:{col}">{m}</span></div><div style="font-size:22px;color:{MUTED};text-align:center">{t}{sub}</div></div>')
    before = (f'<div class="card col" style="gap:14px;align-items:center;flex:1"><span class="tag">重播時看到的</span>'
              f'{ev("主震？", "ML 5.5", "")}<div class="s" style="text-align:center;font-size:20px">看起來像是規模算錯</div></div>')
    mid = (f'<div class="card a col" style="gap:14px;align-items:center;flex:1.5"><span class="tag a">追查之後</span>'
           f'<div class="row" style="gap:14px">{ev("事件 1", "7.46", "a")}{ev("事件 2", "7.35", "a")}{ev("事件 3", "7.01", "a")}</div>'
           f'<div class="s" style="text-align:center;font-size:20px;color:{INK}">關聯程式把主震拆成三個事件；5.5 是約兩分鐘後的另一個事件</div></div>')
    after = (f'<div class="card b col" style="gap:14px;align-items:center;flex:1"><span class="tag b">修正拆分之後</span>'
             f'{ev("主震", "ML 7.2", "b")}<div class="s" style="text-align:center;font-size:20px;color:{INK}">規模的算法不必修改</div></div>')
    q = quote("先處理主震規模低估")
    return (f'<div class="col" style="gap:20px;height:100%;justify-content:space-around"><div class="row" style="gap:14px;align-items:stretch;height:400px">{before}{arrow(40)}{mid}{arrow(40)}{after}</div>'
            f'<div class="row" style="gap:20px">{q}<div style="flex:1;font-size:23px;line-height:1.5;color:{MUTED}">若一開始就修改規模的公式，反而會把正確的部分改錯。先在同樣的條件下重現，確認原因之後才修改。</div></div></div>')


# ---------------- 第 7 頁
@slide(7, "test-layers", "二、測試與量測", "測試的四層", "大幅修改之前，先把目前能運作的流程固定下來")
def s7():
    L = [("L3", "完整整合", "所有服務完整啟動，少數關鍵情境", "每晚或發布前", 760, ""),
         ("L2", "回放測試", "不啟動 Earthworm，以錄好的資料依時間回放", "每次提交", 900, "b"),
         ("L1", "契約測試", "服務之間交換的資料格式：波形、挑波、預警的欄位", "每次提交", 1040, "b"),
         ("L0", "靜態檢查", "前端的語法檢查與建置、後端的語法編譯", "每次提交", 1180, "a")]
    rows = ""
    for code, t, d, when, w, kind in L:
        rows += (f'<div class="card {kind} row" style="width:{w}px;gap:16px;padding:22px 20px;justify-content:center;white-space:nowrap">'
                 f'<span style="font-size:30px;font-weight:700;color:{ACCENT_D if kind == "a" else BLUE_D}">{code}</span>'
                 f'<span style="font-size:25px;font-weight:700">{t}</span><span style="font-size:19px;color:{MUTED}">{d}</span>'
                 f'<span class="tag" style="font-size:17px;background:#fff">{when}</span></div>')
    side = (f'<div class="col" style="gap:8px;align-items:center;font-size:19px;color:{MUTED}">'
            f'<span>較慢、較少執行</span><svg width="24" height="400" viewBox="0 0 24 400" fill="none" stroke="{MUTED}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4V396M4 385l8 11 8-11"/></svg><span>較快、每次執行</span></div>')
    note = (f'<div class="note" style="max-width:1300px">L1 讓內部可以大改，交換的格式一改變就會顯示；L2 把開整套系統、用眼睛看畫面的檢查，改成可以自動執行的程序（2026 年 2 月的測試計畫）</div>')
    return (f'<div class="col" style="gap:14px;height:100%"><div class="row" style="gap:30px;justify-content:center">{side}'
            f'<div class="col" style="gap:18px;align-items:center">{rows}</div></div><div style="margin-top:auto">{note}</div></div>')


# ---------------- 第 8 頁
@slide(8, "expect", "二、測試與量測", "先寫下預期，再修改", "預先寫好的預期值，就是交給 Agent 的驗收標準")
def s8():
    flow = (f'<div class="row" style="gap:12px;justify-content:center">'
            f'{step("book", "原檔的數值", "門檻表、官方觀測值", "a", 230)}{arrow(36)}'
            f'{step("check", "檢查程式", "先寫下正確的結果", "a", 230)}{arrow(36)}'
            f'{step("bot", "Agent 修改程式", "可以很快寫出很多版", "", 230)}{arrow(36)}'
            f'{step("ok", "通過才算完成", "不通過就繼續修改", "", 230)}</div>')
    loop = (f'<div class="row" style="gap:10px;justify-content:center;font-size:21px;color:{BLUE_D};font-weight:600">{ic("repeat", 28, BLUE_D)}'
            f'檢查程式留在專案中，日後任何人修改，同樣要通過</div>')
    ex = [("震度", "列出新制的門檻表，PGA 與 PGV 各自的分界"), ("規模", "以官方的觀測值比對，61 站的中位數差 0.003"), ("測站座標", "依日期挑選有效時段，與原檔的差距由 9 公里降為 770 公尺")]
    exl = "".join(f'<div class="row" style="gap:12px;font-size:21px;padding:4px 0"><span class="tag b">{a}</span>{b}</div>' for a, b in ex)
    why = (f'<div class="card a col" style="flex:1;gap:6px"><div class="row" style="gap:10px;font-size:24px;font-weight:700">{ic("warn", 28, ACCENT_D)}為什麼先寫預期</div>'
           f'<div style="font-size:21px;line-height:1.5">Agent 能很快寫出程式，但它自己無法判斷結果是否符合業務；預期值由懂業務的人從原檔取得</div></div>')
    return (f'<div class="col" style="gap:22px;height:100%;justify-content:space-between"><div class="col" style="gap:22px;zoom:1.25;margin-top:10px">{flow}{loop}</div><div class="row" style="gap:20px;align-items:stretch">'
            f'<div class="card col" style="flex:1.4;gap:4px"><div class="t" style="font-size:24px;margin-bottom:4px">各項修正的檢查程式</div>{exl}</div>{why}</div></div>')


# ---------------- 第 9 頁
@slide(9, "cause", "二、測試與量測", "卡頓的原因", "後端架構不必重做，問題在前端的資料層")
def s9():
    loop = (f'<div class="card a col" style="flex:1.1;gap:22px;align-items:center;justify-content:center;zoom:1.1">'
            f'<div class="row" style="gap:14px">{box("即時波形", "每秒更新十幾次", "", 220, "wave")}{arrow(36)}{box("畫面框架的狀態", "原本用來管理畫面", "", 240, "layers")}</div>'
            f'{vline(36)}<div class="row" style="gap:14px;font-size:26px;font-weight:700;color:{ACCENT_D}">{ic("refresh", 34, ACCENT_D)}整個畫面每秒重繪十次</div>'
            f'<div class="s" style="font-size:20px;text-align:center;color:{INK}">改法：資料放在畫面框架之外，畫面只訂閱低頻的摘要</div></div>')
    bugs = [("同時進來的封包互相覆蓋", "合併時前一包的波形被蓋掉"), ("均勻抽點漏掉峰值", "降低點數的方法會混疊"), ("一個慢的分頁拖住所有人", "後端依序等待每一個瀏覽器")]
    bl = legend(bugs, 25)
    q = quote("感覺 mac 網頁跑起來真的有點卡……整個架構感覺要重新設計？還是你有什麼想法")
    return (f'<div class="row" style="gap:28px;height:100%;align-items:stretch">{loop}'
            f'<div class="col" style="flex:1;gap:16px">{q}<div class="card col" style="gap:22px;flex:1;justify-content:center"><div class="t" style="font-size:26px">同時查出的三個錯誤</div>{bl}</div></div></div>')


# ---------------- 第 10 頁
@slide(10, "measure", "二、測試與量測", "量測方法也要檢驗", "同一份程式量四次，結果分成兩群")
def s10():
    import random
    rnd = random.Random(7)
    pts = [(68.2, 20), (73.9, 4), (67.5, 21), (74.3, 2)]
    dots = "".join(f'<circle cx="{60 + (v - 60) * 22:.0f}" cy="{200 - n * 6:.0f}" r="14" fill="{ACCENT_D if v < 70 else BLUE_D}" opacity=".85"/>' for v, n in pts)
    axis = "".join(f'<text x="{60 + (v - 60) * 22}" y="250" text-anchor="middle" font-size="18" fill="{MUTED}">{v}%</text><line x1="{60 + (v - 60) * 22}" y1="60" x2="{60 + (v - 60) * 22}" y2="225" stroke="{LINE}"/>' for v in (64, 68, 72, 76))
    svg = (f'<svg width="460" height="270" viewBox="0 0 460 270">{axis}{dots}'
           f'<text x="140" y="70" font-size="18" fill="{ACCENT_D}" text-anchor="middle">長任務約 20 次</text><text x="370" y="70" font-size="18" fill="{BLUE_D}" text-anchor="middle">長任務 2 到 5 次</text></svg>')
    left = (f'<div class="card col" style="width:560px;gap:6px;align-items:center;justify-content:center"><div class="t" style="font-size:24px">同一個版本，四次量測的閒置比例</div><div style="zoom:1.15">{svg}</div>'
            f'<div class="note" style="text-align:center">示意；只量一次時，看到的改善可能只是雜訊</div></div>')
    adj = [("正式建置的版本", "開發模式的數字偏慢"), ("量地震段落", "平靜時段的負擔很輕，看不出差異"), ("量測前清除暫存並重啟", "新舊資料交錯，結果無法比較"), ("每版量三次，記中位數與範圍", "範圍不重疊，才算真的改善")]
    q = quote("你測效能的方式可以稍微改一下嗎？感覺原本的方式你不好測？")
    return (f'<div class="row" style="gap:28px;height:100%;align-items:stretch">{left}'
            f'<div class="col" style="flex:1;gap:14px"><div class="card col" style="gap:18px;flex:1;justify-content:center"><div class="t" style="font-size:26px">四項調整</div>{legend(adj, 25)}</div>{q}</div></div>')


# ---------------- 第 11 頁
@slide(11, "result", "二、測試與量測", "量測的結果", "兩個步驟真正有效，刪除舊程式本身沒有明顯改善")
def s11():
    data = [("修改前", 64.3, "", ""), ("刪除舊介面\n約 7,000 行", 67.8, "在雜訊範圍內", ""), ("資料搬出\n畫面框架", 77.6, "第一個三次都明顯改善的步驟", "b"), ("波形幾何\n改寫", 87.0, "貼齊螢幕 120 Hz，沒有長任務", "a")]
    bars = ""
    for k, (t, v, d, kind) in enumerate(data):
        h = (v - 50) * 14
        col = {"a": ACCENT, "b": BLUE}.get(kind, LINE)
        x = 120 + k * 300
        bars += (f'<rect x="{x}" y="{460 - h}" width="150" height="{h}" rx="8" fill="{col}"/>'
                 f'<text x="{x + 75}" y="{450 - h}" text-anchor="middle" font-size="34" font-weight="700" fill="{INK}">{v}%</text>')
        for j, ln in enumerate(t.split("\n")):
            bars += f'<text x="{x + 75}" y="{500 + j * 28}" text-anchor="middle" font-size="22" font-weight="600" fill="{INK}">{ln}</text>'
        if d:
            bars += f'<text x="{x + 75}" y="{560}" text-anchor="middle" font-size="17" fill="{MUTED}">{d}</text>'
    svg = (f'<svg width="1300" height="580" viewBox="0 0 1300 580"><line x1="80" y1="460" x2="1260" y2="460" stroke="{MUTED}" stroke-width="2"/>{bars}'
           f'<text x="80" y="24" font-size="20" fill="{MUTED}">主執行緒的閒置比例（中位數，越高越順）</text></svg>')
    return f'<div class="row" style="height:100%;justify-content:center">{svg}</div>'


# ---------------- 第 12 頁
@slide(12, "refactor-first", "三、重構與新功能", "量不到改善時", "同一份程式服務三個頁面，先重構，再優化")
def s12():
    pages = "".join(box(t, d, "", 230, "monitor", 21) for t, d in [("舊版首頁", "已不使用"), ("歷史頁", "查詢過去的預警"), ("新版介面", "目前使用")])
    shared = (f'<div class="card a col" style="gap:6px;align-items:center;width:760px"><div style="font-size:23px;font-weight:700">共用的程式</div>'
              f'<div class="row" style="gap:12px;font-size:20px"><span class="tag a">波形兩種格式</span><span class="tag a">繪圖兩套</span><span class="tag a">統計兩套</span><span class="tag a">封包處理兩套</span></div></div>')
    left = (f'<div class="col" style="gap:14px;align-items:center;justify-content:center;flex:1.3;zoom:1.12"><div class="row" style="gap:20px">{pages}</div>'
            f'<div class="row" style="gap:180px">{vline()}{vline()}{vline()}</div>{shared}'
            f'<div class="note" style="text-align:center">直接改資料層，要同時顧及三個頁面</div></div>')
    dec = [("舊版首頁退場", "轉到新版介面"), ("歷史頁補進新版後刪除", "先補齊事件清單與篩選"), ("波形只留一種格式", "繪圖、統計只寫一套")]
    q = quote("還是你先看一下目前 ui 程式碼本身是不是要重構，重構完再來改？")
    return (f'<div class="row" style="gap:28px;height:100%;align-items:stretch">{left}'
            f'<div class="col" style="flex:1;gap:14px">{q}<div class="card b col" style="gap:20px;flex:1;justify-content:center"><div class="t" style="font-size:26px">開發者的決定</div>{legend(dec, 25)}</div></div></div>')


# ---------------- 第 13 頁
@slide(13, "steps", "三、重構與新功能", "每一步都能單獨合併", "十一步，每步合併前都跑測試與量測")
def s13():
    labels = ["轉址", "搬檔", "刪首頁", "清理", "精簡", "設定\n固定", "單一\n格式", "資料\n搬出", "幾何\n改寫", "補齊\n歷史", "刪歷史頁"]
    cells = ""
    for k, t in enumerate(labels):
        kind = "a" if k < 6 else ("b" if k in (7, 8) else "")
        cells += (f'<div class="card {kind} col" style="width:112px;height:180px;padding:8px;align-items:center;justify-content:center;gap:8px">'
                  f'<span style="font-size:20px;color:{MUTED}">2-{k + 1}</span><span style="font-size:24px;font-weight:700;text-align:center;line-height:1.25">{t.replace(chr(10), "<br>")}</span></div>')
    brace = (f'<div class="row" style="gap:0"><div style="width:{6 * 112 + 5 * 10}px;border-top:3px solid {ACCENT};text-align:center;padding-top:6px;font-size:20px;color:{ACCENT_D};font-weight:600">以刪除為主，約 −7,000 行</div>'
             f'<div style="width:{112 + 10}px"></div><div style="width:{2 * 112 + 10}px;border-top:3px solid {BLUE};text-align:center;padding-top:6px;font-size:20px;color:{BLUE_D};font-weight:600">效能真正改善</div></div>')
    gate = (f'<div class="row" style="gap:12px;font-size:24px;justify-content:center;margin-top:16px">{ic("shield", 32, BLUE_D)}每一步合併前：前端測試 ＋ 效能量測；量完記進知識庫，再做下一步</div>')
    cards = (f'<div class="row" style="gap:18px;align-items:stretch;margin-top:auto">'
             f'{icard("flag", "a", "刪除歷史頁的前提", "交付檢核表要求「瀏覽歷史預測紀錄並提供篩選查詢」，新版補齊之後才刪", "flex:1;padding:14px 18px", 30)}'
             f'{icard("list", "b", "舊相容程式的登記表", "相容用的標記只能出現在登記的檔案，CI 會檢查", "flex:1;padding:14px 18px", 30)}'
             f'{quote("好，量完記進 kb 再繼續 2-8", 360)}</div>')
    return f'<div class="col" style="gap:14px;height:100%"><div class="row" style="gap:10px">{cells}</div>{brace}{gate}{cards}</div>'


# ---------------- 第 14 頁
@slide(14, "picker", "三、重構與新功能", "除錯：挑波的位移", "程式碼查不到的線索，來自開發者過去的研究")
def s14():
    def panel(title, kind, fixed):
        col = ACCENT_D if kind == "a" else BLUE_D
        w = wave(560, 120, 11, onset=.45, amp=.85, noise=.05, color=INK, sw=1.3)
        wins = ""
        offs = [0, 37, 81, 104] if not fixed else [0, 100, 200, 300]
        for k, o in enumerate(offs):
            wins += f'<rect x="{20 + o}" y="{6 + k * 9}" width="230" height="10" rx="4" fill="{col}" opacity=".35"/>'
        picks = ([248, 256, 262, 251] if not fixed else [252])
        pk = "".join(f'<line x1="{p}" y1="50" x2="{p}" y2="168" stroke="{col}" stroke-width="3"/>' for p in picks)
        svg = f'<svg width="560" height="180" viewBox="0 0 560 180" style="zoom:1.2">{wins}<g transform="translate(0,50)">{w}</g>{pk}</svg>'
        return (f'<div class="card {kind} col" style="flex:1;gap:8px;align-items:center"><div class="t" style="font-size:24px">{title}</div>{svg}</div>')
    w8.ICONS.setdefault("dummy", "")
    left = panel("滑動視窗：每次位置不同，挑波飄動、重複", "a", False)
    right = panel("固定格線：視窗位置固定", "b", True)
    nums = (f'<div class="row" style="gap:20px;justify-content:center;align-items:center"><span style="font-size:22px">主震的挑波</span>'
            f'<span class="big" style="font-size:54px;color:{ACCENT_D}">1,694</span>{arrow(50)}<span class="big" style="font-size:54px;color:{BLUE_D}">452</span><span style="font-size:22px">筆，不再重複</span></div>')
    q = quote("phasenet 之前測試會有個問題，就是稍微移動一點點他的 pick 是會飄的，好像是跟 cnn kernel 的結構有關")
    return f'<div class="col" style="gap:18px;height:100%;justify-content:space-between"><div class="row" style="gap:20px;align-items:stretch">{left}{right}</div><div style="zoom:1.2">{nums}</div>{q}</div>'


# ---------------- 第 15 頁
@slide(15, "rules", "三、重構與新功能", "自動定出地震的規則", "判斷假事件的規則，來自對地震的理解")
def s15():
    R = [("pin", "最近測站的檢查", "震央附近的測站都沒有收進去，很可能是湊出來的", "理論上如果訂到一個很偏的地震，如果震央最近的那幾個站都沒有收進去，那很有可能是湊出來的？"),
         ("chart", "振幅的檢查", "離震央越近的測站，振幅應該越大", "另一個可能可以判斷的依據是振幅要……看起來越大，雖然可能有場址效應之類的"),
         ("layers", "尾波的判斷", "尾波的測站與大地震重疊；真正的餘震則不重疊", "如果是尾波他的那一半會跟大地震重疊，不是的話會是不重疊的"),
         ("up", "大地震先定", "依測站數由多到少處理，很快消化未關聯的挑波", "現在 associator 是不是先找大的地震優先啊？")]
    cards = "".join(f'<div class="card col" style="gap:14px;padding:18px 20px;justify-content:center">'
                    f'<div class="row" style="gap:14px">{badge(i, "b", 30)}<div><div class="t" style="font-size:24px">{t}</div><div class="s" style="font-size:19px;color:{INK}">{d}</div></div></div>'
                    f'<div class="row" style="gap:8px;align-items:flex-start;font-size:18px;color:{MUTED};line-height:1.45">{ic("quote", 20, ACCENT_D)}<span>{q}</span></div></div>' for i, t, d, q in R)
    return (f'<div class="col" style="gap:14px;height:100%"><div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:18px;flex:1;zoom:1.12">{cards}</div>'
            f'<div class="note">流程：AI 挑波 → 關聯 → 現行的三維定位程式精修 → 畫上地圖；上述規則用來撤回不可信的事件。引文為開發者的原話</div></div>')


# ---------------- 第 16 頁
@slide(16, "record", "三、重構與新功能", "事後可查的紀錄", "只留最後一個版本，事後就無法回答「為什麼」")
def s16():
    before = (f'<div class="card a col" style="width:400px;gap:8px"><div class="t" style="font-size:24px">原本保留的資料</div>'
              + bullets(["目錄只留事件的最後一個版本", "暫存的波形只留約一小時", "挑波只留最近 5,000 筆"], "x", ACCENT_D, 21)
              + f'<div class="s" style="font-size:19px;color:{INK};margin-top:6px">事件如何成立、重新定位跳到哪裡、為什麼被撤回，都查不到</div></div>')
    life = "".join(f'<span class="tag b" style="font-size:18px">{t}</span>' + (arrow(18) if k < 4 else "") for k, t in enumerate(["成立", "重新定位", "規模更新", "撤回", "定案"]))
    rec = (f'<div class="col" style="flex:1;gap:16px;align-items:center">'
           f'<div class="card b col" style="gap:8px;align-items:center;width:100%"><div class="row" style="gap:6px">{life}</div>'
           f'<div class="row" style="gap:10px;font-size:22px;font-weight:700">{ic("file", 28, BLUE_D)}管線紀錄：一行一筆，只附加不改寫</div></div>'
           f'{vline()}<div class="row" style="gap:16px;align-items:stretch">'
           f'{box("離線的研究專案", "從原始檔取出波形，換參數重跑", "", 330, "flask", 21)}'
           f'{box("兩邊只以檔案交換", "格式寫成一份契約文件", "", 330, "copy", 21)}</div>'
           f'<div class="note" style="text-align:center">小地震不另存波形：重新定位可能跳很遠，事先決定存哪些測站並不可靠</div></div>')
    q = quote("我是覺得真的要查，可能要有一個 UI 來 QC 這個東西，現在在波型牆上面很難直接放大來看")
    return (f'<div class="col" style="gap:16px;height:100%;justify-content:space-between"><div class="row" style="gap:20px;align-items:center;zoom:1.12">{before}{arrow(40)}{rec}</div>'
            f'<div>{q}</div></div>')


# ---------------- 第 17 頁
@slide(17, "ci", "四、持續整合與容器化", "版本控制與持續整合", "每一步一個 commit，每次推送都經過同一組關卡")
def s17():
    checks = ["版本號一致", "語法檢查", "舊相容標記", "套件鎖定檔", "文件同步與建置", "契約測試", "回放測試"]
    cl = "".join(f'<div class="row" style="gap:8px;font-size:19px;padding:2px 0">{ic("check", 22, GOOD)}{t}</div>' for t in checks)
    ci = f'<div class="card b col" style="width:290px;gap:2px;padding:14px 18px"><div class="row" style="gap:10px;font-size:23px;font-weight:700;margin-bottom:4px">{ic("shield", 28, BLUE_D)}CI 的關卡</div>{cl}</div>'
    flow = (f'<div class="row" style="gap:10px;align-items:center;justify-content:center">'
            f'{box("commit", "一步一個，訊息寫明原因", "", 220, "git", 21)}{arrow(30)}{box("推送", "兩台電腦以推送與拉取同步", "", 220, "up", 21)}{arrow(30)}'
            f'{ci}{arrow(30)}{box("發布", "只有版本號改變時", "a", 210, "package", 21)}{arrow(30)}{box("交付標籤", "原始碼、文件、展示版出自同一個 commit", "a", 230, "flag", 21)}</div>')
    c1 = icard("warn", "a", "只在版本號改變時發布", "原本其他設定檔也會觸發，版本號沒變時，同一版的發布包被覆寫", "flex:1;padding:14px 18px", 30)
    q = quote("可以照實寫……不用怕承認錯誤，保持真實比較重要")
    c2 = (f'<div class="col" style="flex:1;gap:6px">{q}<div class="note">說明文件的「本期更新」：原檔對照查出的錯誤照實寫入</div></div>')
    return f'<div class="col" style="gap:24px;height:100%;justify-content:space-between"><div style="zoom:1.12;margin-top:8px">{flow}</div><div class="row" style="gap:20px;align-items:stretch">{c1}{c2}</div></div>'


# ---------------- 第 18 頁
@slide(18, "containers", "四、持續整合與容器化", "執行環境的版本管理", "程式碼、執行環境與資料，三者都需要版本管理")
def s18():
    three = "".join(box(t, d, k, 250, i, 22) for t, d, k, i in [("程式碼", "Git 管理", "b", "code"), ("執行環境", "Dockerfile 與映像檔", "a", "container"), ("資料", "執行時從外部讀取", "", "db")])
    chain = (f'<div class="row" style="gap:10px;align-items:center">{box("Dockerfile", "環境的規格書，文字檔，進版本控制", "a", 260, "file", 21)}{arrow(30)}'
             f'{box("映像檔", "依規格書建置的環境快照", "", 240, "box", 21)}{arrow(30)}</div>')
    names = ["Earthworm", "Redis", "讀取程式", "網頁後端", "預警模型", "PhaseNet", "PyOcto", "三維定位"]
    grid = "".join(f'<div class="row" style="gap:6px;padding:6px 10px;border:1.5px solid {BLUE};border-radius:10px;background:#fff;font-size:18px">{ic("container", 20, BLUE_D)}{n}</div>' for n in names)
    ctn = f'<div class="card b col" style="width:430px;gap:8px"><div style="font-size:22px;font-weight:700">八個容器組成整套系統</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">{grid}</div></div>'
    les = [("每一個映像檔都要能重建", "曾有一個找不到 Dockerfile，安全性更新時無法重建，從建置歷史反推回來"),
           ("少維護映像檔", "確認署內主機沒有顯示卡，統一改為 CPU 版本"),
           ("各台只寫差異", "共用基本設定，以覆寫檔寫出各台的不同；測試機平常停著，要用再開")]
    return (f'<div class="col" style="gap:16px;height:100%;justify-content:space-between"><div class="row" style="gap:16px;justify-content:center;zoom:1.12">{three}</div>'
            f'<div class="row" style="gap:28px;align-items:center"><div class="row" style="gap:0">{chain}{ctn}</div>'
            f'<div class="col" style="flex:1;gap:16px">{legend(les, 22)}</div></div></div>')


# ---------------- 第 19 頁
@slide(19, "delivery", "四、持續整合與容器化", "兩種交付方式", "同一個目的：在另一台電腦上，以相同的環境得到相同的結果")
def s19():
    left = (f'<div class="card b col" style="flex:1;gap:12px"><div class="row" style="gap:12px">{badge("server", "b", 34)}<div class="t">預警網頁系統</div></div>'
            + bullets(["部署在伺服器，由維護人員管理", "八個服務，含 Earthworm 與多個模型", "重新建置映像檔、重新啟動即更新"], "check", BLUE_D, 21)
            + f'<div class="card col" style="gap:6px;padding:12px 16px;margin-top:6px"><div style="font-size:21px;font-weight:700">離線展示版</div>'
            f'<div class="row" style="gap:8px;font-size:19px">{box("完整 Linux 環境", "Docker、映像檔、程式、波形、權重", "", 250, None, 18)}{arrow(26)}{box("一個檔案", "約 5.9 GB", "", 150, None, 18)}{arrow(26)}{box("Windows 匯入", "約 2 分鐘，不必連網", "", 180, None, 18)}</div>'
            f'<div class="note">另建乾淨的環境匯出，以免帶出金鑰、設定與操作紀錄</div></div></div>')
    right = (f'<div class="card a col" style="flex:1;gap:12px"><div class="row" style="gap:12px">{badge("monitor", "a", 34)}<div class="t">地震目錄工作台</div></div>'
             + bullets(["同仁各自的 Windows 電腦", "主程式只用標準函式庫，打包成 Windows 程式", "解壓縮即可執行，不需要系統管理員權限", "程式內的線上更新，附簽章（第十一、十二週）"], "check", ACCENT_D, 21)
             + f'<div class="note" style="margin-top:auto">以鎖定檔固定打包時的套件版本，自動挑波的環境另外打包</div></div>')
    foot = f'<div class="note">容器適合由專人維護、服務眾多的系統；給每位同仁在自己電腦上使用的工具，減少依賴、直接打包較容易安裝與更新</div>'
    return f'<div class="col" style="gap:14px;height:100%"><div class="row" style="gap:24px;align-items:stretch;flex:1">{left}{right}</div>{foot}</div>'


# ---------------- 第 20 頁
@slide(20, "roles", "五、課程回顧", "人與 Agent 的分工", "開發者的指示很短，因為計畫與結果都已寫在知識庫")
def s20():
    ag = ["查證程式碼、量測效能", "平行對照原檔、撰寫檢查程式", "依步驟重構、更新知識庫", "經 SSH 在測試主機重播與部署", "建置離線展示版"]
    al = "".join(f'<div class="row" style="gap:12px;font-size:25px;padding:9px 0">{ic("bot", 28, BLUE_D)}{t}</div>' for t in ag)
    hu = [("範圍與原則", "交付只到能定出地震；以原檔為準"), ("設計意圖", "保留地圖投影；不採用降採樣"), ("決定方向", "先重構再優化；舊首頁退場"),
          ("領域知識", "最近測站、振幅、尾波；挑波的位移"), ("業務需求", "回放要回答的問題；發報規則"), ("量測與驗收", "改進量測方法；看重播指出問題")]
    hl = "".join(f'<div class="row" style="gap:14px;padding:9px 0"><span class="tag a" style="width:150px;text-align:center;font-size:22px">{a}</span><span style="font-size:24px">{b}</span></div>' for a, b in hu)
    q = quote("好，量完記進 kb 再繼續")
    return (f'<div class="row" style="gap:24px;height:100%;align-items:stretch">'
            f'<div class="card b col" style="flex:.9"><div class="t" style="margin-bottom:8px">Agent 完成的工作</div>{al}<div style="margin-top:auto">{q}</div></div>'
            f'<div class="card a col" style="flex:1.1"><div class="t" style="margin-bottom:8px">開發者提供的判斷</div>{hl}'
            f'<div class="note" style="margin-top:auto">多半是程式碼與文件中找不到的判斷</div></div></div>')


# ---------------- 第 21 頁
@slide(21, "course", "五、課程回顧", "十三次課程", "方法、回到業務、以案例走完開發與維運")
def s21():
    st = [("第一、二週", "方法", "Agent 的運作原理；以簡報走完三個迴圈；把標準存成檔案", "bulb", ""),
          ("第四、五週", "回到業務", "六種介入方式；畫出業務現況圖；導入前的需求釐清", "users", "b"),
          ("第六至十三週", "以案例走完開發與維運", "原型、規則與驗證、翻新設計、自動挑波、整合重構、試用前後、舊專案的維運", "wrench", "a")]
    cards = arrow(30).join(f'<div class="card {k} col" style="flex:1;gap:16px;align-items:center;text-align:center;justify-content:center;padding:28px 24px">{badge(i, k, 44)}'
                           f'<span class="tag" style="background:#fff;font-size:22px">{w}</span><div class="t" style="font-size:32px">{t}</div><div class="s" style="font-size:23px;color:{INK};line-height:1.5">{d}</div></div>' for w, t, d, i, k in st)
    pr = ["判斷由懂業務的人負責", "先備好查證方式，再交給 Agent", "同一件事只有一份正本", "建議與決定分開記錄", "每一步都能退回", "先量測或重現，再修改"]
    pl = "".join(f'<span class="tag b" style="font-size:22px;padding:5px 16px">{t}</span>' for t in pr)
    return (f'<div class="col" style="gap:22px;height:100%"><div class="row" style="gap:10px;align-items:stretch;flex:1">{cards}</div>'
            f'<div class="card col" style="gap:10px;margin-top:auto"><div class="t" style="font-size:24px">貫穿全課的原則</div><div class="row" style="gap:10px;flex-wrap:wrap">{pl}</div></div></div>')


# ---------------- 第 22 頁
@slide(22, "next", "五、課程回顧", "課後的延續", "回到自己的工作，從三件事開始")
def s22():
    three = [("users", "畫出現況圖", "選一件近期確實要完成的工作，標出交接與驗收的位置"),
             ("target", "寫下完成證據與驗收人", "選出其中一段；填不出來時，暫時不交出去也是有依據的決定"),
             ("book", "把標準寫成檔案", "同一類問題修正兩三次，就把做法寫成標準，存進自己的專案資料夾")]
    cards = "".join(f'<div class="card col" style="flex:1;gap:18px;align-items:center;text-align:center;justify-content:center;padding:28px 26px">{badge(i, "a", 50)}'
                    f'<span class="big" style="font-size:56px;color:{ACCENT_D}">{n + 1}</span><div class="t" style="font-size:32px">{t}</div><div class="s" style="font-size:24px;line-height:1.5">{d}</div></div>' for n, (i, t, d) in enumerate(three))
    ext = (f'<div class="card b row" style="gap:16px;margin-top:auto">{ic("help", 34, BLUE_D)}<div style="font-size:23px;line-height:1.5">'
           f'自己的工作中，有哪些「當初為什麼這樣做」只存在某個人的記憶裡？寫下來，才能交給下一個人或下一個 Agent。</div></div>')
    return f'<div class="col" style="gap:22px;height:100%"><div class="row" style="gap:20px;align-items:stretch;flex:1">{cards}</div>{ext}</div>'


SECTIONS = [("一", "找回設計意圖", "知識庫、決策紀錄，以及以原檔對照外顯行為", "book"),
            ("二", "測試與量測", "改動之前先固定流程，先量測再改善", "gauge"),
            ("三", "重構與新功能", "先重構再優化，留下事後可查的紀錄", "refresh"),
            ("四", "持續整合與容器化", "每一步經過同一組關卡，環境也要能重建", "container"),
            ("五", "課程回顧", "人與 Agent 的分工，以及十三次課程", "flag")]
SEC_AT = {3: 1, 7: 2, 12: 3, 17: 4, 20: 5}   # 段落頁放在這一頁之前


FIG_PAGES = (2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20)


def figures():
    """網頁文章用的圖：只留各頁的主體，不含標題與頁碼，輸出到 assets/week13-figs/。"""
    out = HERE.parents[1] / "week13-figs"
    out.mkdir(exist_ok=True)
    w8.TMP = HERE / ".html"
    w8.TMP.mkdir(exist_ok=True)
    for no in FIG_PAGES:
        html = (f'<!doctype html><meta charset="utf-8"><style>{CSS}html,body{{width:1500px;height:665px;background:#fff}}.body{{left:20px;right:20px;top:20px;bottom:20px}}</style>'
                f'<body><div class="body">{SLIDES[no][4]()}</div>')
        src = w8.TMP / f"fig-{no:02d}.html"
        src.write_text(html, encoding="utf-8")
        w8.subprocess.run([w8.CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1.5",
                           "--window-size=1500,665", f"--screenshot={out / f'w13-{no:02d}.png'}", src.as_uri()],
                          check=True, capture_output=True, timeout=90)
        print(f"w13-{no:02d}.png")


def main():
    if sys.argv[1:] == ["figs"]:
        return figures()
    w8.TMP = HERE / ".html"
    w8.TMP.mkdir(exist_ok=True)
    want = [int(a) for a in sys.argv[1:]] or sorted(SLIDES)
    if not sys.argv[1:]:
        for k, sec in enumerate(SECTIONS, 1):
            src = w8.TMP / f"w13-sec{k}.html"
            src.write_text(w8.section_html(*sec), encoding="utf-8")
            shot(src, HERE / f"w13-sec{k}.png")
    for no in want:
        name, sec, title, msg, fn = SLIDES[no]
        hd = f'<div class="sec">{sec}</div><h1>{title}</h1><div class="msg">{msg}</div>' if title else ""
        html = (f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body>{hd}'
                f'<div class="body">{fn()}</div><div class="foot"><span>{FOOT}</span><span>{no}</span></div>')
        src = w8.TMP / f"w13-{no:02d}.html"
        src.write_text(html, encoding="utf-8")
        out = HERE / f"w13-{no:02d}-{name}.png"
        shot(src, out)
        print(out.name)


if __name__ == "__main__":
    main()
