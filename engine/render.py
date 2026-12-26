#!/usr/bin/env python3
"""python3 engine/render.py kare  <proje> 0.9,3.2,...        → <proje>/onizleme.png
python3 engine/render.py film  <proje>                    → <proje>/cikti/<proje>.mp4 (ses dahil)
python3 engine/render.py afis  <proje>                    → afis.html içindeki her .afis → PNG"""
import sys,os,json,asyncio,subprocess,shutil,tempfile
from playwright.async_api import async_playwright
FPS=30; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W=os.cpu_count() or 4
async def page(b,p,f='index.html',scale=1):
    pg=await b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=scale); pg.on('pageerror',lambda e:print('JS HATASI:',e))
    pg.on('requestfailed',lambda r:print('EKSİK DOSYA:',r.url)); await pg.goto('file://'+os.path.abspath(f'{p}/{f}')); await pg.evaluate('document.fonts.ready'); return pg
async def shoot(p,times,out):
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=['--allow-file-access-from-files'])
        async def work(k):
            pg=await page(b,p)
            for i in range(k,len(times),W): await pg.evaluate(f'render({times[i]})'); await pg.screenshot(path=f'{out}/{i:05d}.jpg',type='jpeg',quality=95)
        await asyncio.gather(*[work(k) for k in range(min(W,len(times)))]); await b.close()
async def info(p):
    async with async_playwright() as pw:
        b=await pw.chromium.launch(); pg=await page(b,p); r=await pg.evaluate('({d:DURATION,c:CUES})'); await b.close(); return r
async def posters(p):
    os.makedirs(f'{p}/cikti',exist_ok=True)
    async with async_playwright() as pw:
        b=await pw.chromium.launch(); pg=await page(b,p,'afis.html'); await pg.wait_for_timeout(300)
        for e in await pg.query_selector_all('.afis'): n=await e.get_attribute('id'); await e.screenshot(path=f'{p}/cikti/{n}.png'); print(n)
        await b.close()
def main():
    mode,p=sys.argv[1],sys.argv[2].rstrip('/')
    if mode=='afis': return asyncio.run(posters(p))
    d=tempfile.mkdtemp()
    if mode=='kare':
        from PIL import Image
        ts=[float(x) for x in sys.argv[3].split(',')]; asyncio.run(shoot(p,ts,d)); c=min(6,len(ts)); r=-(-len(ts)//c); im=Image.new('RGB',(c*360,r*640))
        for i in range(len(ts)): im.paste(Image.open(f'{d}/{i:05d}.jpg').resize((360,640)),(i%c*360,i//c*640))
        im.save(f'{p}/onizleme.png')
    elif mode=='ses': I=asyncio.run(info(p)); [I.update(json.load(open(f'{p}/muzik.json')))]; I.update(vo=os.path.abspath(f'{p}/media/ses.wav')); json.dump(I,open(f'{d}/c.json','w')); subprocess.run([sys.executable,f'{ROOT}/engine/ses.py',f'{d}/c.json',sys.argv[3]],check=True)
    else:
        I=asyncio.run(info(p)); n=round(I['d']*FPS); [I.update(json.load(open(f'{p}/muzik.json')))] if os.path.exists(f'{p}/muzik.json') else 0; I.update(vo=os.path.abspath(f'{p}/media/ses.wav')) if os.path.exists(f'{p}/media/ses.wav') else 0; json.dump(I,open(f'{d}/cues.json','w')); os.makedirs(f'{p}/cikti',exist_ok=True)
        subprocess.run([sys.executable,f'{ROOT}/engine/ses.py',f'{d}/cues.json',f'{d}/a.wav'],check=True); asyncio.run(shoot(p,[i/FPS for i in range(n)],d))
        o=f'{p}/cikti/{os.path.basename(p)}.mp4'
        subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(FPS),'-i',f'{d}/%05d.jpg','-i',f'{d}/a.wav','-vf','noise=alls=3:allf=t,format=yuv420p','-af','loudnorm=I=-14:TP=-1:LRA=9','-c:v','libx264','-crf','20','-maxrate','12M','-bufsize','24M','-preset','medium','-c:a','aac','-b:a','256k','-ar','48000','-t',str(I['d']),'-movflags','+faststart',o],check=True); print(o)
    shutil.rmtree(d)
main()
