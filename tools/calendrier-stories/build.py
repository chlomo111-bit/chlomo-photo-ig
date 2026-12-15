import asyncio,os,json,sys
from playwright.async_api import async_playwright
S=[ # date,n,time,photo,kind,text,pos
('2026-12-17',1,'0800','std38','s','מתי בפעם האחרונה צולמתם ביחד?','top'),
('2026-12-17',2,'1100','preg26','s','הבטן גדלה כל שבוע. בואי נתעד אותה','bot'),
('2026-12-17',3,'1500','prop17','s','מתכננים הצעה? אצלם בלי שהיא תדע','top'),
('2026-12-18',1,'0800','port28','s','הרושם הראשון מתחיל בתמונה','top'),
('2026-12-18',2,'1000','preg89','s','מחכים לתינוק? נתעד את ההמתנה יחד','top'),
('2026-12-18',3,'1200','std67','s','רוצים הזמנה שמרגישה כמוכם? דברו איתי','bot'),
('2026-12-18',4,'1330','port19','v','לקביעת צילומי תדמית',''),
('2026-12-20',1,'0800','std41','s','אין לכם תמונה ביחד שאתם אוהבים?','top'),
('2026-12-20',2,'1100','preg81','s','הבטן כבר בולטת? זה הזמן לצלם','top'),
('2026-12-20',3,'1500','prop46','s','רוצים לתעד את ההפתעה? שלחו לי הודעה','top'),
('2026-12-20',4,'1900','preg107','v','לקביעת צילומי הריון',''),
('2026-12-21',1,'0800','preg40','s','ההריון קורה רק פעם אחת','top'),
('2026-12-21',2,'1100','std62','s','הזוגיות שלכם שווה תמונות יפות','top'),
('2026-12-21',3,'1500','port34','s','אין לכם תמונות מקצועיות לעסק? דברו איתי','bot'),
('2026-12-21',4,'1900','prop24b','v','לקביעת צילומי הצעת נישואין',''),
('2026-12-22',1,'0800','prop33','s','ההצעה נמשכת דקה. התמונות נשארות לתמיד','top'),
('2026-12-22',2,'1100','preg20','s','הזמן הכי טוב לצלם: שבועות 28 עד 36','bot2'),
('2026-12-22',3,'1500','std61','s','שקיעה, חוף ואתם. כתבו לי','bot'),
('2026-12-22',4,'1900','std59','v','לקביעת צילומי זוגיות',''),
('2026-12-23',1,'0800','port30','s','תמונות שמספרות מי אתם','top'),
('2026-12-23',2,'1100','preg83','s','יום אחד תרצי להראות לילד את התמונות האלה','top'),
('2026-12-23',3,'1500','std74','s','בעוד 10 שנים תרצו תמונות מהיום','top'),
('2026-12-23',4,'1900','preg27b','v','לקביעת צילומי הריון',''),
('2026-12-24',1,'0800','preg2','s','רוצים זיכרון מההריון? כתבו לי','bot'),
('2026-12-24',2,'1100','std40','s','יום בחוף רק שלכם','top'),
('2026-12-24',3,'1500','prop37','s','הצעת נישואין שלא תשכחו','top'),
('2026-12-24',4,'1900','std17','v','לקביעת צילומי <bdi dir="ltr">Save The Date</bdi>',''),
('2026-12-25',1,'0800','port32','s','לקוחות סומכים על מי שהם רואים','top'),
('2026-12-25',2,'1000','preg3','s','ההריון באור של שקיעה','bot'),
('2026-12-25',3,'1200','std77','s','יום צילום בקצב שלכם. שלחו לי הודעה','top'),
('2026-12-25',4,'1330','preg113','v','לקביעת צילומי הריון',''),
('2026-12-16',4,'1900','hagi_p4','v','לקביעת צילומי הריון',''),
]
def plain(t): return len(t.replace('<bdi dir="ltr">','').replace('</bdi>',''))
def html(photo,kind,text,pos):
    base='''<html dir="rtl"><head><meta charset="utf-8"><style>@font-face{font-family:H;src:url(file:///tmp/heebo.ttf);font-weight:100 900}body{margin:0}</style></head><body>
<div style="position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;font-family:H">
<img src="src/%s.jpg" style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover">'''%photo
    n=plain(text)
    if kind=='s':
        w,fs=(700,62) if n<=17 else (960,58)
        if n>27: w,fs=(1000,min(52,int(920/(n*0.52))))
        top=248 if pos=='top' else (1560 if pos=='bot' else 1700)
        left=(1080-w)//2
        b='<div style="position:absolute;top:%dpx;left:%dpx;width:%dpx;box-sizing:border-box;background:#F4EBDA;color:#46341F;padding:28px 36px;border-radius:36px;font-size:%dpx;font-weight:800;line-height:1.2;text-align:center;min-height:119px;display:flex;align-items:center;justify-content:center;white-space:nowrap">%s</div>'%(top,left,w,fs,text)
    else:
        w,fs=(700,62) if n<=20 else (900,56)
        left=(1080-w)//2
        b='''<div style="position:absolute;top:901px;left:%dpx;width:%dpx;box-sizing:border-box;background:#F4EBDA;color:#46341F;padding:28px 36px;border-radius:36px;font-size:%dpx;font-weight:800;line-height:1.2;text-align:center;height:119px;white-space:nowrap">%s</div>
<div style="position:absolute;top:1042px;left:190px;width:700px;box-sizing:border-box;background:rgba(244,235,218,.92);color:#46341F;padding:14px 24px;border-radius:28px;font-size:38px;font-weight:800;line-height:1.2;text-align:center"><span style="font-size:68px;line-height:1.15">ב-849 ₪ בלבד</span><br></div>
<div style="position:absolute;top:1657px;left:190px;width:700px;box-sizing:border-box;background:#46341F;color:#F4EBDA;padding:26px 30px;border-radius:40px;font-size:52px;font-weight:800;line-height:1.2;text-align:center">שלחו לי הודעה ונקבע</div>'''%(left,w,fs,text)
    return base+b+'</div></body></html>'
async def main(only=None):
    async with async_playwright() as p:
        br=await p.chromium.launch(); pg=await br.new_page(viewport={'width':1080,'height':1920})
        for d,n,t,ph,k,tx,pos in S:
            name=f'{d}_n{n}_{t}'
            if only and name not in only: continue
            open(f'{name}.html','w').write(html(ph,k,tx,pos))
            await pg.goto(f'file:///home/claude/wk/{name}.html'); await pg.wait_for_timeout(250)
            await pg.screenshot(path=f'out/{name}.png')
            from PIL import Image
            Image.open(f'out/{name}.png').convert('RGB').save(f'out/{name}.jpg',quality=95,subsampling=0)
        await br.close()
asyncio.run(main(sys.argv[1:] or None))
