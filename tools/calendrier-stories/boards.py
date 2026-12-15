import json,re,importlib.util,sys
sys.argv=['x','none']
src=open('build.py').read().split("def plain")[0]
ns={}; exec(src.replace("import asyncio,os,json,sys\nfrom playwright.async_api import async_playwright",""),ns)
S=[s for s in ns['S'] if s[0]!='2026-12-16']
blob={'preg40':'9c5be0cdef97b99ca21e01049770a99d','port34':'36537427adb2f28a5a22f844ac999877','prop37':'9f6cf9e700e143dc16747ac97029b348','std38':'cd06e4a046b5d43d0ec2f7af11f3a1db','preg26':'8cd8adc199614f4958c1e2be713886ff','prop17':'5d40c855c6012e8442630f4b9db360c7','port28':'a8506282d921b6c2ef642ab6f18f9a41','preg89':'f0d83627ca8ce5a0c12dba8f5606e99b','std67':'1005f4e7fe233b1422230779adb4fff1','port19':'c90608bfbef571afef44208e58d28305','std41':'7ee34f2689da193ad59e9b0fca2645f2','preg81':'3485dbd135a32315766289a86b9b71c3','prop46':'8503b777b93d44bc41cb9f95d98cc5ee','preg107':'e3514fda929451e64e9d25b974c27653','preg33':'f2186b7b42e2d9e951a93124a266b11f','std62':'798872e3af2d2aa85f7bdb67af31b43a','port9':'5aab72a9b1010502b3f777bbbd3ecaa4','prop24b':'10fb1b7a85440083dce1570f230db363','prop33':'c5d15594547da8ec1c5f85430bc0caff','preg20':'92695207fcef256df2a56ae22eb68d43','std61':'0deafe36beef139f004569f5ded443ca','std59':'0c140cf2b79ce9a821db35a1e87d41f0','port30':'31f9c979ad6d0118ba3099e17d45382a','preg83':'548b11a2879ca1300106e59ef3e1d18b','std74':'b6a0684dabcf62263da7fdaa30564b7e','preg27b':'a0f1fc3547d3e81ba97f429a5dfb762b','preg2':'57b862a055c94bd733d1cb984cdfb3f9','std40':'809c172492cae13f87f5cedb40146973','std17':'a47bb9d46b9f9da674006b8398564ff3','preg3':'4824c804e155da76588eac365029d062','port32':'4ae785617ee9670f3cc82ee235194ca3','std77':'ba7a72d04831c90f637aea463d175537','preg113':'377d49a779d0090e3d527b8dd9b09d34','flyer':'757d22525bafd38bbf77c1f6a0f713e7'}
def plain(t): return len(t.replace('<bdi dir="ltr">','').replace('</bdi>',''))
HEAD='''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<title>%s</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@800;900&amp;display=swap" rel="stylesheet">
<style>
body{margin:0}
</style>
</helmet>
<div style="position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000; font-family: 'Heebo', sans-serif">
<img src="/_blob/%s" alt="%s" style="position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover">
'''
TAIL='''</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"bannerBg":{"editor":"color","default":"#F4EBDA","options":["#F4EBDA","#E8D5B7","#FFFFFF","#D9B99B"]},"textColor":{"editor":"color","default":"#46341F","options":["#46341F","#000000","#FFFFFF","#8A5A2B"]},"$preview":{"width":1080,"height":1920}}'>
class Component extends DCLogic {
  renderVals() {
    return { bannerBg: this.props.bannerBg ?? '#F4EBDA', textColor: this.props.textColor ?? '#46341F' };
  }
}
</script>
</body>
</html>
'''
def banner(top,left,w,fs,text,extra='min-height: 119px; display: flex; align-items: center; justify-content: center; white-space: nowrap'):
    return '<div style="position: absolute; top: %dpx; left: %dpx; width: %dpx; box-sizing: border-box; background: {{bannerBg}}; color: {{textColor}}; padding: 28px 36px; border-radius: 36px; font-size: %dpx; font-weight: 800; line-height: 1.2; text-align: center; %s">%s</div>\n'%(top,left,w,fs,extra,text)
files={}; boards={}; order=[]
rows={'2026-12-17':1,'2026-12-18':2,'2026-12-20':3,'2026-12-21':4,'2026-12-22':5,'2026-12-23':6,'2026-12-24':7,'2026-12-25':8}
def add(d,n,t,photo,kind,text,pos):
    dd=d[8:]+'.12'
    fn=f'D{d[8:]}_n{n}.dc.html'
    title=f'{dd} · n°{n} · {t[:2]}:{t[2:]} · '+re.sub('<[^>]+>','',text)
    body=HEAD%('Story '+dd+' n'+str(n),blob[photo],'photo')
    if kind=='s':
        k=plain(text); w,fs=(700,62) if k<=17 else (960,58)
        if k>27: w,fs=1000,min(52,int(920/(k*0.52)))
        top=248 if pos=='top' else (1560 if pos=='bot' else 1700)
        body+=banner(top,(1080-w)//2,w,fs,text)
    elif kind=='v':
        k=plain(text); w,fs=(700,62) if k<=20 else (900,56)
        body+=banner(901,(1080-w)//2,w,fs,text,'height: 119px; white-space: nowrap')
        body+='<div style="position: absolute; top: 1042px; left: 190px; width: 700px; box-sizing: border-box; background: rgba(244,235,218,0.92); color: #46341F; padding: 14px 24px; border-radius: 28px; font-size: 38px; font-weight: 800; line-height: 1.2; text-align: center"><span style="font-size: 68px; line-height: 1.15">ב-849 ₪ בלבד</span><br></div>\n'
        body+='<div style="position: absolute; top: 1657px; left: 190px; width: 700px; box-sizing: border-box; background: #46341F; color: #F4EBDA; padding: 26px 30px; border-radius: 40px; font-size: 52px; font-weight: 800; line-height: 1.2; text-align: center">שלחו לי הודעה ונקבע</div>\n'
    files[fn]=body+TAIL
    r=rows[d]
    boards[fn]={'h':1920,'title':title,'w':1080,'x':1160*(n-1),'y':2100*r}
    order.append(fn)
for d,n,t,ph,k,tx,pos in S: add(d,n,t,ph,k,tx,pos)
# Thu 17 n4 flyer
fn='D17_n4.dc.html'
files[fn]=HEAD%('Story 17.12 n4',blob['flyer'],'flyer')+TAIL
boards[fn]={'h':1920,'title':'17.12 · n°4 · 19:00 · Vente couple (flyer)','w':1080,'x':1160*3,'y':2100}
order.insert(3,fn)
import os
for fn,c in files.items(): open('boards/'+fn,'w').write(c)
json.dump({'boards':boards,'order':order},open('boards_meta.json','w'),ensure_ascii=False)
print(len(files))
