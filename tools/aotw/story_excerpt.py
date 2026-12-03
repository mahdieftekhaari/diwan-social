import os
from playwright.sync_api import sync_playwright
DORAN=open('doran.css').read()
FONTS="".join(f"@font-face{{font-family:'Vazirmatn';src:url(../fonts/Vazirmatn-{n}.woff2) format('woff2');font-weight:{w}}}" for n,w in [('Regular',400),('Medium',500),('SemiBold',600),('Bold',700)])
html=f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><style>{DORAN}{FONTS}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1920px;background:#faf7f2;font-family:Vazirmatn,sans-serif;color:#1c1a16;position:relative;overflow:hidden}}
body::before{{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at 50% 0%,rgba(201,168,76,.22),transparent 60%)}}
.f1{{position:absolute;inset:60px;border:2px solid #c9a84c}}.f2{{position:absolute;inset:72px;border:1px solid rgba(201,168,76,.5)}}
.w{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 130px;gap:34px;text-align:center}}
.k{{color:#836a27;font-weight:600;font-size:34px}}
h1{{font-family:Doran,Vazirmatn;font-weight:800;font-size:76px;line-height:1.3}}
.hl{{font-family:Doran,Vazirmatn;font-weight:800;color:#836a27;font-size:56px;line-height:1.75}}
.b{{font-size:42px;line-height:2.05}}
.by{{color:#6b6456;font-size:32px}}
.cta{{color:#836a27;font-weight:700;font-size:42px;margin-top:14px}}.lk{{direction:ltr;color:#836a27;font-weight:700;font-size:40px;letter-spacing:.06em}}
</style></head><body><div class="f1"></div><div class="f2"></div><div class="w">
<div class="k">هنرمند هفته · از نقدِ دلیر</div>
<h1>رستگاری به بهای قطع عضو</h1>
<div class="hl">در یخچال باز می‌شود، ولی به جای آبجو، کله ای قطع شده در آن وجود دارد.</div>
<div class="b">کاراکتر روی کاناپه غرق خون شده لم می دهد، مهمانی شبانه برگزار می‌شود و طی آن، افراد، اعضای بدنشان را قطع می‌کنند.</div>
<div class="by">دلیر</div>
<div class="cta">نقد کامل را در دیوان بخوان</div><div class="lk">diwan.center</div>
</div></body></html>"""
open('out/_story_excerpt.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.goto('file://'+os.getcwd()+'/out/_story_excerpt.html');pg.wait_for_timeout(400)
    print(pg.evaluate("document.querySelector('.w').scrollHeight"))
    pg.screenshot(path='out/story_excerpt.png');b.close()
