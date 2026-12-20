from PIL import Image,ImageDraw,ImageFont
import re,datetime,sys,urllib.request,io,pathlib
def fetch(url,file):
    return pathlib.Path('work/'+file).read_bytes() if '--local' in sys.argv else urllib.request.urlopen(url,timeout=30).read()
s=fetch('https://github.com/users/Tiendat-nguyen07/contributions','grid.html').decode()
days=sorted(re.findall(r'data-date="([0-9-]+)"[^>]*data-level="(\d)"',s))
assert len(days)>350
root=pathlib.Path(__file__).resolve().parent
im=Image.new('RGB',(1200,536),'#030c19')
d=ImageDraw.Draw(im)
cream='#e0f6ff'
blue='#48ceff'
muted='#9bbcd7'
def font(n):
    return ImageFont.truetype('consolab.ttf' if sys.platform=='win32' else 'DejaVuSansMono-Bold.ttf',n)
def label(x,y,t,n=24,c=cream):
    d.text((x,y),t,c,font(n),anchor='lt')
for a,b in [(1,288),(306,534)]:
    d.rounded_rectangle((1,a,1198,b),19,'#020f22','#174675',2)
im.paste(Image.open(root/'ronaldo.png').resize((256,256)),(20,16))
label(308,43,'~/ Tiendat-nguyen07',25,blue)
mask=Image.new('L',(300,60))
ImageDraw.Draw(mask).text((0,0),'TIEN DAT',255,font(44),anchor='lt')
mask=mask.crop(mask.getbbox()).resize((104,12))
for x in range(104):
    for y in range(12):
        if mask.getpixel((x,y))>90:
            a,b=308+x*8,96+y*8
            d.ellipse((a,b,a+6,b+6),('#92faff','#42ccff','#388aff')[y//4])
label(310,223,'$ cd projects/    Python  +  AI',25)
label(43,339,'$ git contributions',27)
label(1154-10*14,340,days[-1][0],22,muted)
palette=['#102641','#13469e','#166df6','#26bbff','#80faff']
start=datetime.date.fromisoformat(days[0][0])
for date,level in days:
    i=(datetime.date.fromisoformat(date)-start).days
    x,y=44+21*(i//7),388+17*(i%7)
    d.rounded_rectangle((x,y,x+16,y+12),3,palette[int(level)])
im.save(root/'profile.png')
