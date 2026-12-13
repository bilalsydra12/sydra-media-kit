import asyncio, os
KIT='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'kit.html'))
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
        await pg.goto(KIT); await pg.wait_for_timeout(800)
        await pg.evaluate("document.fonts.ready")
        els=await pg.query_selector_all('.page')
        for i,e in enumerate(els): await e.screenshot(path=f'p{i+1}.png')
        await pg.pdf(path='Sydra Bukhari Media Kit 2026.pdf',width='1080px',height='1350px',print_background=True)
        await b.close()
    ims=[Image.open(f'p{i}.png').resize((360,450),Image.LANCZOS) for i in range(1,9)]
    sh=Image.new('RGB',(4*360+50,2*450+30),'#777')
    for i,im in enumerate(ims): sh.paste(im,(10+(i%4)*370,10+(i//4)*460))
    sh.save('sheet.jpg',quality=85)
asyncio.run(main())
