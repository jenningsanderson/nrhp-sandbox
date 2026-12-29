import subprocess, pathlib
from PIL import Image, ImageDraw
refs='80002425 96000546 80002426 100002041 70000362 70000363 100002298 90000990 74001096 97000253 85000994 84002452 01001014'.split()
for ref in refs:
    # photos pdf if real else text pdf last pages (photo log at end)
    src=pathlib.Path(f'cache/{ref}-Photos.pdf')
    if src.stat().st_size<5000: src=pathlib.Path(f'cache/{ref}-Text.pdf')
    prefix=f'pages/{ref}'
    subprocess.run(['pdftoppm','-png','-r','55',str(src),prefix],check=False)
    imgs=sorted(pathlib.Path('pages').glob(f'{ref}-*.png'))
    # for text-embedded photos, keep last 12 pages; photos pdf keep all up to 24
    if 'Text' in src.name: imgs=imgs[-12:]
    else: imgs=imgs[:24]
    if not imgs: continue
    thumbs=[]
    for i,p in enumerate(imgs):
        im=Image.open(p).convert('RGB'); im.thumbnail((360,460))
        canvas=Image.new('RGB',(370,490),'white'); canvas.paste(im,((370-im.width)//2,24))
        d=ImageDraw.Draw(canvas); d.text((6,4),p.name,fill='black')
        thumbs.append(canvas)
    cols=4; rows=(len(thumbs)+cols-1)//cols
    sheet=Image.new('RGB',(cols*370,rows*490),'white')
    for i,t in enumerate(thumbs): sheet.paste(t,((i%cols)*370,(i//cols)*490))
    sheet.save(f'pages/{ref}-sheet.jpg',quality=82)
    print(ref,src.name,len(imgs),'pages sheet',sheet.size)
