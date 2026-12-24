import json,sys,re,os
from playwright.sync_api import sync_playwright
DORAN=open('doran.css',encoding='utf-8').read()
FA=str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹')
def fa(n): return str(n).translate(FA)
L=lambda s:f'<span dir="ltr" class="lt">{s}</span>'
N=5
K='پرسه در جهان کلمه'
def V(*cp): return [list(c) for c in cp]
S=[
 dict(k='cover',art='assets/cover.jpg',kicker=K,title='شتر دیدی؟<br>ندیدی!',sub=''),
 dict(k='blocks',title='مورد مصرف',fb=33,jus=1,uni=1,cps=.8,one=1,blocks=[
   ('p','وقتی از کسی می‌خواهیم چیزی را که دیده یا شنیده نادیده بگیرد و جایی بازگو نکند، می‌گوییم «شتر دیدی؟ ندیدی!»'),
   ('p','فرهنگ معین در برابر آن نوشته است: «سفارش به کتمان راز».'),
   ('p','جامی، شاعر قرن نهم قمری (پانزدهم میلادی)، از محتسب می‌خواهد مستی او را نادیده بگیرد:'),
   ('v',[['جامی از کوی مغان مست و کف‌انداز رسید','بگذر ای محتسب شهر، شتر دیدی؟ نی']]),
   ('p','در یک دوبیتی منسوب به باباطاهر هم آمده است، شاعری که گویا در قرن پنجم قمری (یازدهم میلادی) می‌زیست:'),
   ('v',[['خداوندا به حق هشت و چارت','ز مو بگذر، شتر دیدی ندیدی']]),
   ('p','اما چرا شتر؟ قصه‌ای که برایش می‌گویند درباره‌ی شتری است که سه برادر ندیده بودندش و باز همه‌ی نشانی‌هایش را درست گفتند.'),
 ]),
 dict(k='imgtext',img='assets/s3.jpg',imgw='assets/s3w.jpg',pos='50%',ih=560,pfs=32,pfw=dict(tg=19,x=23),para=1,body='پادشاه سراندیب سه پسر باهوش داشت. برای آزمودنشان تاج و تخت را به آن‌ها پیشنهاد کرد و هیچ‌کدام نپذیرفتند. شاه در دل آفرین گفت، اما خودش را خشمگین نشان داد و از کشور بیرونشان کرد.\n\nدر راه، ساربانی دوان‌دوان رسید و پرسید: «شتری ندیدید که از این طرف برود؟»\n\nاولی گفت: «یک چشمش کور نبود؟» دومی گفت: «یک دندانش نیفتاده بود؟» سومی گفت: «یک پایش نمی‌لنگید؟»\n\nساربان گفت: «چرا، خودش است!» گفتند: «پس همین راه را بگیر و زود برو».'),
 dict(k='imgtext',img='assets/s4.jpg',imgw='assets/s4w.jpg',pos='50%',ih=600,pfs=34,pfw=dict(tg=20,x=24),para=1,body='ساربان یک فرسنگ دوید و گرد شتر را هم ندید. برگشت و سه برادر را زیر درختی کنار چشمه پیدا کرد.\n\nاین بار گفتند: «یک طرف بارش روغن است و طرف دیگرش عسل. زنی هم سوارش است که باردار است».\n\nنشانی‌ها آن‌قدر درست بود که ساربان یقین کرد شتر پیش خودشان است. دامنشان را گرفت و کار به پادشاه آن شهر کشید.'),
 dict(k='imgtext',img='assets/s5.jpg',imgw='assets/s5w.jpg',pos='40%',ih=560,pfs=33,pfw=dict(tg=19,x=23),para=1,body='برادرها گفتند شتری ندیده‌اند و فقط شوخی کرده‌اند. شاه باور نکرد: «شتر را پس بدهید و بهانه نیاورید!» و هر سه را به زندان انداخت.\n\nتا اینکه خارکشی شتر را در کوه پیدا کرد؛ مهارش به درختی گیر کرده بود و زن هنوز سوارش بود. ساربان خودش پیش شاه رفت و آزادی زندانی‌ها را خواست.\n\nشاه با شرمندگی آزادشان کرد و پرسید: «چیزی را که ندیده بودید، از کجا می‌شناختید؟»'),
 dict(k='imgtext',img='assets/s6b.jpg',imgw='assets/s6bw.jpg',pos='60%',ih=500,pfs=31,pfw=dict(tg=17,x=21),para=1,body='اولی گفت: «گیاه فقط در یک سمت راه خورده شده بود. فهمیدم یک چشمش کور است».\n\nدومی گفت: «لای برگ‌های جویده‌ای که ریخته بود، برگ سالم هم دیدم. پس یک دندان نداشت. رد یک پایش هم روی خاک کشیده شده بود».\n\nبعد نوبت بار شتر شد: «یک سمت راه مورچه‌ها دنبال روغن آمده بودند و سمت دیگر مگس‌ها دنبال عسل. جایی هم که شتر زانو زده بود، رد کفش زنی مانده بود که به‌سختی از زمین بلند شده بود. پس باردار بود».\n\nشاه آفرین گفت و پاداششان داد. اما سه برادر با همه‌ی هوششان، برای حرف زدن از شتری که ندیده بودند به زندان افتاده بودند. این است که می‌گویند «شتر دیدی؟ ندیدی!»'),
 dict(k='imgtext',img='assets/v2.jpg',imgw='assets/v2w.jpg',pos='45%',ih=540,pfs=32,pfw=dict(tg=18,x=22),para=1,kicker='روایت دوم',title='پسرک و قاضی',body='در روایتی که امروز بیشتر شنیده می‌شود، پسرکی تیزهوش نشانی شتر گمشده را به صاحبش می‌دهد. پیرمرد او را پیش قاضی می‌برد که «اگر شتر پیش او نیست، این همه نشانی را از کجا دارد؟»\n\nپسرک ماجرای علف‌ها و مگس‌ها را می‌گوید. قاضی از هوشش خوشش می‌آید، اما نصیحتش می‌کند: «زبانت برایت دردسر شد. از این به بعد شتر دیدی، ندیدی!»\n\nدر روایتی عامیانه، آن رهگذر تیزبین سعدی است و کتک هم می‌خورد؛ اما در آثار سعدی نشانی از آن پیدا نکردیم.'),
 dict(k='blocks',title='قصه‌ای کهنه‌تر',fb=31,jus=1,uni=1,blocks=[
   ('p','امیرخسرو دهلوی قصه‌ی سه برادر را حدود سال ۷۰۱ قمری (۱۳۰۲ میلادی) به شعر درآورد، اما اصل قصه خیلی کهنه‌تر است.'),
   ('p','در تلمود، دو اسیر در راه می‌گویند شتری که جلوتر می‌رود یک چشمش کور است و یک مشک شراب و یک مشک روغن بار دارد. از کجا فهمیدند؟ گیاه فقط از یک سمت خورده شده، شراب در خاک فرو رفته و روغن رویش مانده بود. مردی که اسیرشان کرده بود دید راست گفته‌اند و آزادشان کرد.'),
   ('p','در تاریخ طبری، چهار پسر نزار، از نیاکان عرب‌ها، برای تقسیم ارث پدر پیش داوری در نجران می‌روند. در راه به مردی که شترش گم شده می‌گویند شترت یک‌چشم است، کج راه می‌رود، دم ندارد و رمیده است. مرد گریبانشان را می‌گیرد و پیش داور می‌برد. داور دلیل‌هایشان را می‌شنود و می‌گوید: «این‌ها شترت را ندارند، برو دنبالش بگرد».'),
 ]),
 dict(k='imgtext',img='assets/s6.jpg',tpos='30%',pos='4%',ih=560,pfs=33,pfw=dict(tg=18,x=22),para=1,title='شتری که به انگلیسی رسید',body='سراندیب نام قدیم سری‌لانکاست. قصه‌ی سه شاهزاده‌اش در ۱۵۵۷ در ونیز به ایتالیایی چاپ شد و از آنجا به زبان‌های دیگر رفت.\n\nدر ۱۷۵۴ هوراس والپول، نویسنده‌ی انگلیسی، در نامه‌ای از روی نام همین قصه واژه‌ی '+L('serendipity')+' را ساخت، برای وقتی که با تیزهوشی و از سر اتفاق چیزی را پیدا می‌کنی که دنبالش نبوده‌ای.\n\nالبته والپول قصه را درست به یاد نداشت و به‌جای شتر نوشت قاطر!'),
 dict(k='big',text='هر مثل قصه‌ای دارد.<br>تو هم قصه‌هایت را<br>در دیوان بنویس.<br><span class="lt" style="display:block;font-size:.6em;margin-top:.4em;text-align:center;color:#836a27">diwan.center</span>'),
]

N=10; XS=[1,3,6,9]
assert len(S)==N
SIZES={'st':(1080,1920),'ig':(1080,1350),'tg':(1280,720),'x':(1600,900)}
CSS=DORAN+"""
@font-face{font-family:'Vazirmatn';src:url(../fonts/Vazirmatn-Regular.woff2) format('woff2');font-weight:400}
@font-face{font-family:'Vazirmatn';src:url(../fonts/Vazirmatn-Medium.woff2) format('woff2');font-weight:500}
@font-face{font-family:'Vazirmatn';src:url(../fonts/Vazirmatn-SemiBold.woff2) format('woff2');font-weight:600}
@font-face{font-family:'Vazirmatn';src:url(../fonts/Vazirmatn-Bold.woff2) format('woff2');font-weight:700}
@font-face{font-family:'Vazirmatn';src:url(../fonts/Vazirmatn-ExtraBold.woff2) format('woff2');font-weight:800}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:100%;height:100%;background:#faf7f2}
body{font-family:Vazirmatn,sans-serif;direction:rtl;color:#1c1a16}
.slide{position:relative;width:var(--W);height:var(--H);overflow:hidden;background:#faf7f2;display:flex}
.slide::before{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at 50% 0%,rgba(201,168,76,.16),transparent 62%);pointer-events:none}
.lt{direction:ltr;unicode-bidi:isolate;display:inline-block;font-family:Vazirmatn,sans-serif}
.panel{position:relative;flex:1;display:flex;flex-direction:column;min-width:0;padding:var(--pad);gap:var(--gap)}
.imgp{position:relative;flex:0 0 var(--imgw);height:100%;background-size:cover;background-position:center}
.kick{display:flex;align-items:center;justify-content:center;gap:16px;color:#836a27;font-weight:600;font-size:var(--fk)}
.kick i{width:var(--rule);height:2px;background:#c9a84c}
h1,h2{font-family:Doran,Vazirmatn,sans-serif;font-weight:800;line-height:1.3;text-align:center;font-size:var(--ft)}
.body{font-size:var(--fb);line-height:1.95;text-align:center;white-space:pre-line}
.main{flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center;gap:var(--gap2);align-items:center}
.foot{display:flex;align-items:center;justify-content:space-between;color:#836a27;font-weight:600;font-size:var(--ff)}
.foot b{font-family:Doran,Vazirmatn,sans-serif;font-size:calc(var(--ff)*1.45);color:#836a27}
.foot .pg{color:#6b6456;font-weight:500}
.frame{position:absolute;inset:var(--m);border:2px solid #c9a84c;pointer-events:none;z-index:3}
.frame::after{content:"";position:absolute;inset:9px;border:1px solid #c9a84c;opacity:.5}
.dia{position:absolute;width:24px;height:24px;background:#c9a84c;transform:rotate(45deg);z-index:4}
.dia.a{top:calc(var(--m) - 12px);left:calc(var(--m) - 12px)}.dia.b{top:calc(var(--m) - 12px);right:calc(var(--m) - 12px)}
.dia.c{bottom:calc(var(--m) - 12px);left:calc(var(--m) - 12px)}.dia.d{bottom:calc(var(--m) - 12px);right:calc(var(--m) - 12px)}
.verse{position:relative;text-align:center;font-size:var(--fv);line-height:2.05;font-weight:500;padding:0 28px}
.verse.sm{font-size:calc(var(--fv)*.82)}
.vcap{color:#836a27;font-weight:600;font-size:calc(var(--fb)*.85)}
.src{color:#6b6456;font-size:calc(var(--fb)*.72);text-align:center}
.chips{display:flex;gap:18px;justify-content:center;flex-wrap:wrap}
.chip{border:2px solid #c9a84c;border-radius:14px;padding:10px 26px;text-align:center;background:rgba(201,168,76,.10)}
.chip .w{font-size:calc(var(--fb)*1.25);font-weight:700;color:#1c1a16;direction:ltr}.chip .l{font-size:calc(var(--fb)*.66);color:#6b6456}
.note{font-size:calc(var(--fb)*.72);color:#6b6456;text-align:center}
.eq{font-family:Doran,Vazirmatn;font-size:calc(var(--ft)*1.05);color:#836a27;font-weight:800;text-align:center}
.chain{display:flex;flex-direction:var(--cdir);align-items:center;justify-content:center;gap:var(--cgap)}
.node{border:2px solid #c9a84c;border-radius:16px;padding:14px 22px;text-align:center;background:#fff9ec;min-width:var(--nw)}
.node .w{font-size:calc(var(--fb)*1.15);font-weight:700;direction:ltr}.node .l{font-size:calc(var(--fb)*.68);color:#836a27;font-weight:600}.node .m{font-size:calc(var(--fb)*.66);color:#6b6456}
.arr{color:#c9a84c;font-size:calc(var(--fb)*1.3);line-height:1}
.tree{display:flex;flex-direction:column;align-items:center;gap:var(--cgap);width:100%}
.kids{display:flex;gap:18px;width:100%;justify-content:center}
.kid{flex:1;border:2px solid #c9a84c;border-radius:16px;padding:14px 12px;text-align:center;background:#fff9ec}
.kid .w{font-family:Doran,Vazirmatn;font-size:calc(var(--fb)*1.3);font-weight:800}.kid .e{font-size:calc(var(--fb)*.62);color:#836a27;direction:ltr;font-weight:600;margin:4px 0}.kid .m{font-size:calc(var(--fb)*.66);color:#6b6456}
.root{border:2px solid #836a27;background:#836a27;color:#fff;border-radius:16px;padding:10px 34px;text-align:center}
.root .w{font-size:calc(var(--fb)*1.3);font-weight:800;direction:ltr}.root .m{font-size:calc(var(--fb)*.7)}
.tbl{width:100%;border-collapse:collapse;font-size:var(--ftb)}
.tbl th{background:#c9a84c;color:#0c0a07;padding:var(--tp) 14px;font-weight:700}
.tbl td{padding:var(--tp) 14px;border-bottom:1px solid #ddd8ce;text-align:center}
.tbl td:first-child{font-weight:700;font-family:Doran,Vazirmatn}
.tbl tr.win td{background:#fff1cc;font-weight:800;color:#1c1a16}.tbl td.bd{color:#836a27;font-weight:800;font-size:.72em}.tbl td:nth-child(2){font-family:Vazirmatn,sans-serif}.kk2{color:#836a27;font-weight:600;font-size:var(--fk)}.lead{font-size:calc(var(--fb)*.85);color:#6b6456;text-align:center}
.acard{width:100%;border:2px solid #d7d2c6;border-radius:26px;padding:var(--ap);display:flex;flex-direction:var(--cdir);align-items:center;justify-content:center;gap:var(--ag);background:linear-gradient(165deg,rgba(43,93,147,.09),#fffdf8 65%)}
.aav{display:flex;flex-direction:column;align-items:center;gap:14px}.arch{width:var(--aw);height:calc(var(--aw)*1.25);border-radius:999px 999px 14px 14px;border:3px solid rgba(43,93,147,.4);background-size:cover;background-position:center}
.lvl{border:1.5px solid #2b5d93;color:#2b5d93;border-radius:999px;padding:4px 22px;font-size:calc(var(--fb)*.6);font-weight:500}
.atx{text-align:center}.aname{font-family:Doran,Vazirmatn;font-weight:800;font-size:calc(var(--ft)*1.1)}.aact{color:#6b6456;font-size:calc(var(--fb)*.85);margin-top:6px}
.wk{display:flex;align-items:center;gap:16px;background:#fff;border:1.5px solid #e3ded3;border-radius:16px;padding:12px 16px;max-width:var(--wkw)}
.wt{font-weight:600;font-size:calc(var(--fb)*.62);line-height:1.7;text-align:right}.wc{flex:0 0 var(--cw);height:var(--cw);border-radius:10px;background-size:cover;background-position:center}
.final{white-space:pre-line;font-family:Doran,Vazirmatn;font-weight:800;color:#1c1a16;font-size:var(--fb2);text-align:center;line-height:1.6}
.link{direction:ltr;font-weight:700;letter-spacing:.06em;color:#836a27;font-size:var(--ff2);text-align:center}
.cover .shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,16,8,0) 35%,rgba(20,16,8,.88) 100%);z-index:1}
.cover{background-size:cover}
.dfs{display:flex;flex-direction:column;gap:calc(var(--gap2,18px)*.7);width:100%;text-align:right}.df{display:flex;flex-direction:column;gap:2px;padding:0 6px;border-right:4px solid #c9a84c;padding-right:16px}
.df b{font-family:Doran,Vazirmatn;font-size:calc(var(--fb)*1.02);color:#7a5f1c}.df span{font-size:calc(var(--fb)*.86);line-height:1.7}.par{font-size:var(--fb);line-height:1.95;text-align:right;width:100%}.par p+p{margin-top:.55em}.cred{font-size:calc(var(--fb)*.62);color:#6b6456;text-align:right;width:100%}.dnote{font-size:calc(var(--fb)*.7);color:#6b6456}

.ol{list-style:none;width:100%;display:flex;flex-direction:column;gap:calc(var(--gap2)*.7)}.ol li{display:flex;gap:20px;align-items:flex-start;font-size:calc(var(--fb)*1.02);line-height:1.8}.ol b{flex:0 0 1.7em;height:1.7em;border-radius:50%;background:#c9a84c;color:#0c0a07;text-align:center;line-height:1.7em;font-family:Doran,Vazirmatn;font-size:.9em}
.cover .ct{position:absolute;left:0;right:0;bottom:0;z-index:2;padding:var(--cpad);text-align:center;color:#faf7f2;display:flex;flex-direction:column;gap:18px;align-items:center}
.cover h1{color:#faf7f2;font-size:var(--fct)}
.cover .sub{font-size:var(--fb);color:#f1e7c9;line-height:1.8}
.bp,.bq,.bn,h2{text-wrap:balance}.jus .bp{text-align:justify;text-wrap:pretty}.ra .bp{text-align:right}.ra .bq{text-align:right;text-align-last:right}.ra{align-items:stretch!important}.bl{display:flex;flex-direction:column;gap:calc(var(--fb)*.55);width:100%;align-items:center}
.bp{font-size:var(--fb);line-height:1.9;text-align:center;width:100%}
.bn{font-size:calc(var(--fb)*.85);line-height:1.8;color:#6b6456;text-align:center}
.bq{font-size:calc(var(--fb)*var(--bqs,.92));line-height:1.95;text-align:center;width:100%;padding:0 10px;border-top:1px solid #d7c88f;border-bottom:1px solid #d7c88f;padding-top:.35em;padding-bottom:.35em}
.bv{display:flex;flex-direction:column;gap:calc(var(--fb)*.4);width:100%}
.cpl.one{display:flex;justify-content:center;gap:1.6em;white-space:nowrap}.bv{align-items:center}
.cover .du{text-decoration-color:#e3c46b}
.du{text-decoration:none;border-bottom:2px dashed #836a27;padding-bottom:.18em}
.cpl{text-align:center;font-weight:500;font-size:calc(var(--fb)*var(--cps,1.12));line-height:2}
.cover .kk{color:#e3c46b;font-weight:600;font-size:var(--fk)}
"""
VARS={
'ig':"--W:1080px;--H:1350px;--m:44px;--pad:104px 100px 96px;--gap:34px;--gap2:30px;--fk:30px;--rule:60px;--ft:70px;--fb:40px;--ff:27px;--ff2:36px;--fv:48px;--ftb:35px;--tp:20px;--fb2:44px;--cdir:column;--cgap:20px;--nw:520px;--imgw:0px;--fct:104px;--cpad:90px 80px 100px",
'tg':"--W:1280px;--H:720px;--m:28px;--pad:56px 64px 46px;--gap:16px;--gap2:18px;--fk:21px;--rule:44px;--ft:42px;--fb:24px;--ff:20px;--ff2:24px;--fv:30px;--ftb:21px;--tp:8px;--fb2:32px;--cdir:row;--cgap:12px;--nw:170px;--imgw:700px;--fct:84px;--cpad:50px 60px 60px",
'x':"--W:1600px;--H:900px;--m:32px;--pad:70px 80px 56px;--gap:20px;--gap2:22px;--fk:24px;--rule:50px;--ft:52px;--fb:29px;--ff:23px;--ff2:28px;--fv:36px;--ftb:25px;--tp:10px;--fb2:38px;--cdir:row;--cgap:14px;--nw:200px;--imgw:860px;--fct:104px;--cpad:60px 80px 70px",
}
VARS['st']=VARS['ig'].replace('--H:1350px','--H:1920px')
def foot(i,plat):
    pos,tot=(XS.index(i)+1,len(XS)) if plat=='x' else (i,N)
    return f'<div class="foot"><span><b>دیوان</b> &nbsp;<span class="lt">diwan.center</span></span><span class="pg" dir="ltr">{fa(pos)} / {fa(tot)}</span></div>'

_D='[\u064B-\u0655]*'
_W='[\u0621-\u063A\u0641-\u0655\u067E\u0686\u0698\u06A9\u06AF\u06CC\u200c]*'
def _stem(w): return _D.join(re.escape(c) for c in w)
_KEYS=['qqqqqq']
_RX=re.compile('(?<![\u0621-\u063A\u0641-\u0655\u067E\u0686\u0698\u06A9\u06AF\u06CC\u200c])('+'|'.join(_stem(k) for k in _KEYS)+')'+_W+_D)
def kw(t):
    # skip text already inside tags
    parts=re.split(r'(<[^>]+>.*?</u>|<[^>]+>)',t)
    return ''.join(p if p.startswith('<') else _RX.sub(lambda m:'<u class="du">'+m.group(0)+'</u>',p) for p in parts)
def nb(t):
    i=t.rfind(' ')
    return t[:i]+'\u00a0'+t[i+1:] if i>0 else t
def par(b): return '<div class="par">'+''.join('<p>'+nb(' '.join(x.split('\n')))+'</p>' for x in b.split('\n\n'))+'</div>'
def html(i,s,plat):
    k=s['k']; W,H=SIZES[plat]; wide=plat in ('tg','x')
    frame='<div class="frame"></div><div class="dia a"></div><div class="dia b"></div><div class="dia c"></div><div class="dia d"></div>'
    def kick(): return ''
    if k=='cover' and s.get('art'):
        U='../'+s['art']
        if not wide:
            return (f'<div class="slide cover" style="background:linear-gradient(180deg,rgba(20,16,8,0) 55%,rgba(20,16,8,.92) 100%),#14100a url({U}) center top/cover no-repeat"><div class="ct" style="bottom:64px;gap:10px"><div class="kk">{s["kicker"]}</div><h1 style="line-height:1.5;font-size:78px">{s["title"]}</h1></div></div>')
        iw=int(H*928/1152)
        return (f'<div class="slide cover" style="background:#14100a;flex-direction:row;align-items:stretch"><div style="flex:0 0 {iw}px;background:url({U}) center/cover no-repeat"></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;text-align:center;padding:0 40px"><div class="kk">{s["kicker"]}</div><h1 style="line-height:1.55;font-size:62px">{s["title"]}</h1></div></div>')
    if k=='cover':
        bg=(f'background-image:url(../{s["img"]});background-position:center 22%' if s.get('img') else 'background:radial-gradient(ellipse at 50% 35%,#4a3a1c,#14100a 70%)')
        orn='' if s.get('img') else '<div class="frame" style="border-color:#c9a84c"></div><div class="dia a"></div><div class="dia b"></div><div class="dia c"></div><div class="dia d"></div>'
        return f'<div class="slide cover" style="{bg}">{orn}<div class="shade"></div><div class="ct"{' style="top:0;bottom:auto;justify-content:center;height:100%"' if not s.get('img') else ''}><div class="kk">{s["kicker"]}</div><h1{(' style="font-size:%s"'%s['fs']) if s.get('fs') else ''}>{s["title"]}</h1><div class="sub">{kw(s["sub"])}</div></div></div>'
    inner=''
    if k=='chips':
        inner=f'<h2>{s["title"]}</h2><div class="body">{s["body"]}</div><div class="chips">'+''.join(f'<div class="chip"><div class="w">{w}</div><div class="l">{l}</div></div>' for w,l in s['chips'])+f'</div><div class="note">{s["note"]}</div>'
    elif k=='blocks':
        out=[]
        for t,x in s['blocks']:
            if t=='p': out.append(f'<div class="bp">{nb(x.replace('⟦','«').replace('⟧','»'))}</div>')
            elif t=='n': out.append(f'<div class="bn">{x}</div>')
            elif t=='c': out.append(f'<div class="vcap">{x}</div>')
            elif t=='q': out.append(f'<div class="bq">{kw(x)}</div>')
            elif t=='v': out.append('<div class="bv"'+(' style="display:grid;grid-template-columns:1fr 1fr;column-gap:4%"' if (s.get('cols') and plat in ('tg','x')) else '')+'>'+''.join(('<div class="cpl one">'+''.join('<span class="hm">'+kw(h)+'</span>' for h in c)+'</div>' if s.get('one') else '<div class="cpl">'+'<br>'.join(kw(h) for h in c)+'</div>') for c in x)+'</div>')
        inner=(f'<h2>{s["title"]}</h2>' if s.get('title') else '')+f'<div class="bl{' ra' if s.get('ra') else ''}{' jus' if s.get('jus') else ''}" style="{('--bqs:1;--cps:%s;'%s.get('cps',1)) if s.get('uni') else ''}--fb:{round(s.get("fb",38)*{"ig":1,"st":1.1,"tg":.6,"x":.72}[plat])}px">'+''.join(out)+'</div>'
    elif k=='big':
        inner=f'<div class="final" style="font-size:calc(var(--ft)*1.25)">{s["text"]}</div>'
    elif k=='text':
        inner=f'<div class="kk2">{s["kicker"]}</div><h2>{s["title"]}</h2>'+par(s['body'])
    elif k=='word':
        inner=f'<h2>{s["title"]}</h2><div class="eq">{s["eq"]}</div><div class="body">{s["body"]}</div>'
    elif k=='verse':
        inner=f'<div class="vcap">{s["cap1"]}</div><div class="verse">{"<br>".join(s["v1"])}</div><div class="vcap">{s["cap2"]}</div><div class="verse">{"<br>".join(s["v2"])}</div><div class="src">{s.get("src","")}</div>'
    elif k=='chain':
        parts=[]
        for n,(w,l,m) in enumerate(s['chain']):
            if n: parts.append('<div class="arr">'+('◀' if wide else '▼')+'</div>')
            parts.append(f'<div class="node"><div class="w">{w}</div><div class="l">{l}</div><div class="m">{m}</div></div>')
        inner=f'<h2>{s["title"]}</h2><div class="chain">{"".join(parts)}</div><div class="note">{s["note"]}</div>'
    elif k=='tree':
        r=s['root']
        inner=f'<h2>{s["title"]}</h2><div class="tree"><div class="root"><div class="w" style="direction:rtl">{r[0]}</div><div class="m">{r[1]}</div></div><div class="arr">▼</div><div class="kids">'+''.join(f'<div class="kid"><div class="w">{a}</div><div class="e">{b}</div><div class="m">{c}</div></div>' for a,b,c in s['kids'])+'</div></div>'
    elif k=='table':
        inner=f'<h2>{s["title"]}</h2><table class="tbl"><tr>'+''.join(f'<th>{h}</th>' for h in s['head'])+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in s['rows'])+'</table>'
    elif k=='aotw':
        inner=(f'<div class="kk2">{s["kicker"]}</div><h2 style="font-size:calc(var(--ft)*1.25)">{s["title"]}</h2><div class="lead">{s["lead"]}</div>'
          f'<div class="acard"><div class="aav"><div class="arch" style="background-image:url(../'+CFG['avatar']+')"></div></div>'
          f'<div class="atx"><div class="aname">{s["name"]}</div><div class="aact">{s["act"]}</div></div>'
          f'<div class="wk"><div class="wt">{s["work"]}</div><div class="wc" style="background-image:url(../'+CFG['cover']+')"></div></div></div>')
    elif k=='lb':
        rows=''.join('<tr'+(' class="win"' if n==0 else '')+'>'+''.join(f'<td>{c}</td>' for c in r)+('<td class="bd">'+s['badge']+'</td>' if n==0 else '<td class="bd"></td>')+'</tr>' for n,r in enumerate(s['rows']))
        inner=f'<h2>{s["title"]}</h2><table class="tbl"><tr>'+''.join(f'<th>{h}</th>' for h in s['head'])+'<th></th></tr>'+rows+f'</table><div class="note">{s["note"]}</div>'
    elif k=='list':
        inner=f'<h2>{s["title"]}</h2><ol class="ol">'+''.join(f'<li><b>{fa(n+1)}</b><span>{t}</span></li>' for n,t in enumerate(s['items']))+'</ol>'
    elif k=='defs':
        rows=''.join(f'<div class="df"><b>{a}</b><span>{b}</span></div>' for a,b in s['items'])
        inner=f'<div class="kk2">{s["kicker"]}</div><h2>{s["title"]}</h2><div class="dfs">{rows}</div>'+(f'<div class="dnote">{s["note"]}</div>' if s.get('note') else '')
    elif k=='poets':
        rows=''.join(f'<div class="df"><b>{a}</b><div class="verse sm">{b}<br>{c}</div>'+(f'<span>{d}</span>' if d else '')+'</div>' for a,b,c,d in s['items'])
        inner=f'<div class="kk2">{s["kicker"]}</div><h2>{s["title"]}</h2><div class="dfs" style="gap:calc(var(--gap2,18px)*.5)">{rows}</div>'+(f'<div class="dnote">{s["more"]}</div>' if s.get('more') else '')
    elif k=='tv':
        vs=f'<div class="verse sm">{"<br>".join(s["verse"])}</div>'
        inner=f'<div class="kk2">{s["kicker"]}</div><h2>{s["title"]}</h2>'+((vs+par(s['body'])) if s.get('vfirst') else (par(s['body'])+vs))
    elif k=='close':
        inner=f'<h2>{s["title"]}</h2>'+par(s['body'])+f'<div class="final">{s["final"]}</div><div class="link">diwan.center</div>'+(f'<div class="note">{s["src"]}</div>' if s.get('src') else '')
    elif k in('imgtext','imgverse'):
        t=(f'<div class="kk2">{s["kicker"]}</div>' if s.get('kicker') else '')+(f'<h2>{s["title"]}</h2>' if s.get('title') else '')
        if s.get('body'): t+=(par(s['body']) if s.get('para') else f'<div class="body">{s["body"]}</div>')
        if s.get('cred'): t+=f'<div class="cred">{s["cred"]}</div>'
        if s.get('verse') and not (wide and s.get('igverse')): t+=f'<div class="verse sm">{"<br>".join(s["verse"])}</div><div class="src">{s.get("src","")}</div>'
        if wide:
            return f'<div class="slide"><div class="panel" style="--pad:44px 56px 40px">{kick()}<div class="main">{t}</div>{foot(i,plat)}</div><div class="imgp" style="background-image:url(../{s.get("imgw",s["img"])});background-position:{s.get("tpos","50%")} center;{("flex-basis:%dpx"%s["pw"][plat]) if s.get("pw") else ""}"></div></div>'
        # ig: image top, text bottom
        ih=s.get('ih',720)
        return (f'<div class="slide" style="flex-direction:column"><div style="height:{ih}px;background-image:url(../{s["img"]});background-size:cover;background-position:center {s.get("pos","50%")};border-bottom:3px solid #c9a84c"></div>'
                f'<div class="panel" style="--pad:18px 90px 26px;--gap:10px">{kick()}<div class="main" style="--gap2:14px">{t}</div>{foot(i,plat)}</div></div>')
    return f'<div class="slide">{frame}<div class="panel">{kick()}<div class="main">{inner}</div>{foot(i,plat)}</div></div>'
def page(i,s,plat):
    # tweak: imgtext on IG uses smaller text sizes
    pv={'ig':'--ap:40px 36px;--ag:22px;--aw:200px;--wkw:100%;--cw:84px','st':'--ap:44px 36px;--ag:26px;--aw:250px;--wkw:100%;--cw:92px','tg':'--ap:22px 40px;--ag:40px;--aw:130px;--wkw:46%;--cw:64px','x':'--ap:26px 50px;--ag:46px;--aw:160px;--wkw:46%;--cw:76px'}[plat]
    extra=(('.body{line-height:1.65!important}') if plat=='tg' else '')+':root{'+pv+'}'+('.pg{display:none}' if plat=='st' else '')+'.body{font-size:calc(var(--fb)*1.2)}h2{font-size:calc(var(--ft)*1.12)}'
    if plat in('tg','x'): extra+='.dfs{display:grid;grid-template-columns:1fr 1fr;gap:14px 34px}.df span{font-size:calc(var(--fb)*.78)}'
    if plat=='ig' and s['k'] in('imgtext','imgverse'): extra='.body{font-size:33px;line-height:1.85}h2{font-size:56px}.verse.sm{font-size:37px}.kick{font-size:26px}.par{font-size:%dpx;line-height:1.9}.par p+p{margin-top:.5em}'%s.get('pfs',34)
    if plat=='ig' and s['k']=='defs': extra+=':root{--fb:37px;--gap2:26px}h2{font-size:64px}'
    if plat in('tg','x') and s['k']=='imgtext' and s.get('pfw'): extra+='.par{font-size:%dpx;line-height:1.75}'%s['pfw'][plat]
    if plat=='ig' and s['k']=='chain' and len(s['chain'])>3: extra+='.node{padding:8px 20px}.chain{gap:10px}.node .w{font-size:36px}'
    return f'<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><style>{CSS}:root{{{VARS[plat]}}}{extra}</style></head><body>{html(i,s,plat)}</body></html>'
if __name__=='__main__':
    only=[1] if 'card' in sys.argv else ([int(x) for x in sys.argv[1:]] or range(1,N+1))
    PL=lambda i:[p for p in SIZES if p!='st' and not (p=='x' and i not in XS)]+(['st'] if i==1 else [])
    os.makedirs('out',exist_ok=True)
    over=[]
    with sync_playwright() as p:
        b=p.chromium.launch(channel=os.environ.get('PW_CHANNEL') or None)
        for i in only:
            s=S[i-1]
            for plat in PL(i):
                W,H=SIZES[plat]
                open(f'out/_s{i}_{plat}.html','w',encoding='utf-8').write(page(i,s,plat))
                pg=b.new_page(viewport={'width':W,'height':H})
                pg.goto(f'file:///{os.getcwd().lstrip("/")}/out/_s{i}_{plat}.html'); pg.wait_for_timeout(300)
                bad=pg.evaluate("""()=>{const m=document.querySelector('.main');const p=document.querySelector('.panel');const r=[];if(m&&m.scrollHeight>m.clientHeight+2)r.push('main');if(p&&p.scrollHeight>p.clientHeight+2)r.push('panel');const sl=document.querySelector('.slide');if(sl.scrollHeight>sl.clientHeight+2||sl.scrollWidth>sl.clientWidth+2)r.push('slide');return r}""")
                if bad: over.append((i,plat,bad))
                pg.screenshot(path=f'out/s{i:02d}_{plat}.png',clip={'x':0,'y':0,'width':W,'height':H}); pg.close()
        b.close()
    print('overflow:',over)
