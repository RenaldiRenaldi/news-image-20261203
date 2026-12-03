"""Draw one original newspaper poster with Pillow; no downloaded artwork."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
S = 3
PAPER = '#f5efdf'
INK = '#152c38'
RED = '#ba3d2d'
GOLD = '#efb34c'
TEAL = '#487d83'
im = Image.new('RGB', (1024*S, 1024*S), PAPER)
d = ImageDraw.Draw(im)

def box(coords, fill, outline=None, width=1):
    d.rectangle(tuple(round(v*S) for v in coords), fill, outline, width=width*S)

def poly(points, fill):
    d.polygon([(round(x*S), round(y*S)) for x,y in points], fill)

def ellipse(coords, fill):
    d.ellipse(tuple(round(v*S) for v in coords), fill)

def line(points, fill=INK, width=2):
    d.line([(round(x*S), round(y*S)) for x,y in points], fill, width*S)

def text(x, y, words, size, fill=INK, bold=True, max_width=None):
    name = 'DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/'+name, size*S)
    if max_width:
        while d.textlength(words, font=font) > max_width*S:
            size -= 1
            font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/'+name, size*S)
    d.text((x*S, y*S), words, font=font, fill=fill, anchor='lt')

def windows(x0,y0,x1,y1,dx=23,dy=23,color='#86a7ac'):
    for x in range(x0,x1,dx):
        for y in range(y0,y1,dy):
            box((x,y,x+8,y+12),color)

# An emphatic two-line date, sized to survive a phone thumbnail.
box((24,22,1000,29),INK)
text(30,43,'THURSDAY, 3 DECEMBER 2026',55,max_width=964)
text(32,111,'THE WORLD IN ONE DAY',35,max_width=954)
line([(30,160),(994,160)],INK,3)

# Lead panel: winter morning, a low mall and a clearly visible smoke plume.
box((30,180,620,582),'#c5d4d3')
ellipse((486,204,558,276),'#e6d3a0')
for x,y,w in [(38,292,62),(104,272,80),(190,304,56),(505,285,62),(566,315,48)]:
    box((x,y,x+w,420),'#80989a')
    windows(x+10,y+15,x+w-9,398,color='#b4c5bf')
poly([(30,438),(620,422),(620,582),(30,582)],'#657b7b')
for x,y,r in [(337,347,44),(364,311,48),(340,266,49),(384,232,43),(424,214,30)]:
    ellipse((x-r,y-r,x+r,y+r),'#53646a')
for x,y,r in [(325,348,31),(342,310,29),(322,267,26),(363,233,29)]:
    ellipse((x-r,y-r,x+r,y+r),'#6b7778')
box((76,378,553,482),'#e5d5b3')
poly([(68,377),(290,356),(559,378)],INK)
box((87,395,540,416),TEAL)
text(104,397,'OBOLON  /  MALL',17,PAPER)
for x in range(96,535,50):
    box((x,430,x+34,480),'#304f59')
    line([(x+16,431),(x+16,480)],'#7c9598',2)
poly([(303,482),(314,422),(330,444),(341,382),(361,433),(381,411),(402,482)],RED)
poly([(326,482),(335,444),(347,462),(355,421),(374,482)],GOLD)
poly([(80,482),(146,492),(209,483),(280,494),(418,484),(551,491),(575,506),(68,506)],'#b5aca0')
line([(30,516),(620,516)],PAPER,3)
box((30,485,620,515),INK)
text(48,488,'RUSSIAN MISSILE STRIKE',24,PAPER,max_width=550)
box((30,522,620,646),INK)
text(47,533,'KYIV MALL HIT',48,PAPER,max_width=555)
text(48,590,'4 KILLED',43,GOLD)

# Riyadh: night palette, intercepted missile debris at an office tower.
box((638,180,994,646),INK)
ellipse((937,200,966,229),'#d5d9c4')
for x,y,w in [(650,354,41),(691,315,44),(909,352,42),(956,386,31)]:
    box((x,y,x+w,511),'#34505a')
    windows(x+8,y+13,x+w-5,498,18,25,'#bcac77')
poly([(661,392),(692,246),(724,392)],'#607e84')
ellipse((681,291,704,314),GOLD)
box((757,265,877,511),'#69868a')
box((766,255,868,266),'#adc0b6')
windows(770,278,867,492,23,24,'#d6ceae')
poly([(779,298),(802,286),(820,300),(831,286),(846,307),(838,329),(816,341),(791,325)],INK)
poly([(791,307),(809,301),(817,319),(802,328)],RED)
for x,y,r in [(835,282,22),(856,261,28),(874,233,24)]:
    ellipse((x-r,y-r,x+r,y+r),'#586b72')
poly([(915,227),(928,233),(910,246)],'#d0b684')
line([(947,205),(929,224)],'#d0b684',2)
box((638,511,994,646),INK)
box((638,452,994,514),INK)
text(654,455,'MISSILE DEBRIS',27,PAPER,max_width=325)
text(654,486,'AFTER INTERCEPTION',24,PAPER,max_width=325)
text(654,523,'RIYADH',39,PAPER)
text(654,568,'TOWER STRUCK',33,PAPER,max_width=326)
text(654,608,'4 HURT',31,GOLD)

# Lower left: hearing room and a bespoke illustration of Jensen Huang.
box((30,664,502,866),'#d4c1a1')
for x in range(44,493,34):
    box((x,675,x+9,779),'#b69c7c')
box((55,683,122,785),'#e8e4d7')
box((55,683,77,744),INK)
for y in range(748,785,9):
    box((55,y,122,y+3),RED)
ellipse((153,698,196,741),INK)
ellipse((371,699,413,742),INK)
box((144,740,208,774),INK)
box((357,741,424,775),INK)
box((30,769,502,796),'#896b53')
poly([(201,829),(214,775),(252,761),(296,764),(326,786),(339,829)],'#202e34')
poly([(257,768),(271,784),(285,766),(281,805),(263,805)],'#73877d')
ellipse((246,698,298,763),'#d8ac83')
poly([(245,729),(241,710),(249,695),(278,691),(297,703),(301,724),(288,713),(263,715)],'#c2c6bf')
line([(249,730),(268,730),(271,737),(275,730),(294,730)],INK,2)
line([(271,744),(279,744)],'#885f4d',2)
line([(328,802),(337,755)],INK,3)
ellipse((331,749,342,761),INK)
box((30,822,502,880),INK)
text(44,834,'HUANG FACES SENATE',37,PAPER,max_width=444)
box((40,671,491,697),PAPER)
text(49,674,'NVIDIA / AI CHIPS TO CHINA',23,INK,max_width=433)

# Lower right: Himalayan valley and a memorial, not a fresh flood scene.
box((520,664,994,880),'#cbdcda')
poly([(520,794),(598,684),(644,740),(717,671),(793,756),(866,693),(994,800)],'#6e979b')
poly([(566,728),(598,684),(625,720),(606,715),(597,723),(586,713)],PAPER)
poly([(677,714),(717,671),(756,715),(731,706),(718,717),(707,703)],PAPER)
poly([(520,810),(628,755),(709,803),(815,737),(994,799),(994,827),(520,827)],'#49767c')
poly([(682,784),(715,784),(749,820),(822,827),(661,827),(705,811)],'#acc9c6')
box((876,759,921,813),'#d4c8b0')
poly([(866,760),(896,739),(930,760)],INK)
for x in [848,862,937]:
    box((x,800,x+5,815),GOLD)
    ellipse((x-1,792,x+6,802),'#f5de91')
box((529,671,985,697),PAPER)
text(538,674,'AUGUST FLOOD TOLL REVISED',23,INK,max_width=439)
box((520,822,994,880),INK)
text(534,834,'NEPAL: 5,366 DEAD',39,PAPER,max_width=446)

# Three succinct news wires; every story occupies one line.
line([(30,904),(994,904)],INK,3)
text(31,918,'ISRAEL: 6 BENNETT MPs DEFECT; EISENKOT BID REVIVED',27,max_width=962)
text(31,950,'GOOGLE: GEMINI 4 LIVE / 0.39s VOICE RESPONSE',27,max_width=962)
text(31,982,'PRABOWO: DANANTARA PLAN / 1,000 → 70 SOEs IN 2027',27,max_width=962)

im = im.resize((1024,1024), Image.Resampling.LANCZOS)
im.save(ROOT/'entry.png', optimize=True)
im.resize((300,300), Image.Resampling.LANCZOS).save(ROOT/'entry-300.png', optimize=True)
im.resize((512,512), Image.Resampling.LANCZOS).save(ROOT/'entry-512.png', optimize=True)
