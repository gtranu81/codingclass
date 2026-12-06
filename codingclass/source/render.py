import sys, subprocess, os, asyncio
from playwright.async_api import async_playwright
mode=sys.argv[1]; FPS=30
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1920,'height':1080})
        await pg.goto('file://'+os.path.abspath('video.html'))
        await pg.wait_for_function('window.READY')
        # walk timeline once so every glyph is laid out, then wait for fonts
        for t in range(0,71): await pg.evaluate(f'seek({t})')
        await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(1500)
        await pg.evaluate('seek(0)')
        if mode=='stills':
            for t in [float(x) for x in sys.argv[2].split(',')]:
                await pg.evaluate(f'seek({t})')
                await pg.screenshot(path=f'stills/s_{t:05.1f}.jpg',type='jpeg',quality=80)
        else:
            cuts=[0,6.4,12.4,24.2,31.4,45.5,54.2,62,70]
            os.makedirs('out/seg',exist_ok=True)
            for k in range(len(cuts)-1):
                a,bb=cuts[k],cuts[k+1]; n=round((bb-a)*FPS)
                tmp=f'out/seg/tmp{k}.mp4'
                ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-',
                    '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',str(FPS),tmp],stdin=subprocess.PIPE)
                for i in range(n):
                    await pg.evaluate(f'seek({a+i/FPS})')
                    ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
                ff.stdin.close()
                if ff.wait()==0: os.rename(tmp,f'out/seg/s{k}.mp4')
                print('seg',k,'done',flush=True)
        await b.close()
asyncio.run(main())
