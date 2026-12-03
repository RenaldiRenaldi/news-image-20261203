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

def text(x, y, words, size, fill=INK, bold=True, max_width=None, condensed=False):
    name = 'DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'
    path = '/usr/share/fonts/truetype/dejavu/' + name
    font = ImageFont.truetype(path, size*S)
    if condensed:
        # Preserve full glyph coverage (including the arrow) and larger cap height.
        natural_width = round(d.textlength(words, font=font)) + 2*S
        lettering = Image.new('RGBA', (natural_width, size*S*2))
        ImageDraw.Draw(lettering).text((0,0), words, font=font, fill=fill, anchor='lt')
        target_width = min(round(natural_width*.94), round((max_width or 1024)*S))
        lettering = lettering.resize((target_width, lettering.height), Image.Resampling.LANCZOS)
        im.paste(lettering, (round(x*S),round(y*S)), lettering)
        return
    if max_width:
        while d.textlength(words, font=font) > max_width*S:
            size -= 1
            font = ImageFont.truetype(path, size*S)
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
box((87,391,540,420),INK)
text(104,394,'OBOLON  /  MALL',24,'#fff8e8')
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
box((638,180,994,451),'#294653')
for x,y,w in [(650,354,41),(691,315,44),(909,352,42),(956,386,31)]:
    box((x,y,x+w,511),'#34505a')
    windows(x+8,y+13,x+w-5,498,18,25,'#bcac77')
poly([(661,392),(692,246),(724,392)],'#607e84')
ellipse((681,291,704,314),GOLD)
box((757,265,877,511),'#69868a')
box((766,255,868,266),'#adc0b6')
windows(770,278,867,492,23,24,'#fff0ba')
# A broken upper-right corner, with exposed slabs and smoke rising from impact.
poly([(828,255),(849,270),(863,262),(877,280),(877,339),(862,329),
      (852,341),(836,319),(817,316),(825,292),(813,280)],INK)
poly([(838,285),(860,282),(870,302),(855,321),(833,310)],RED)
poly([(851,289),(862,292),(860,307),(846,302)],GOLD)
line([(834,268),(847,280),(839,287)],'#c2c9b7',3)
line([(866,321),(857,335),(870,346)],'#adc0b6',3)
for x,y,r in [(830,275,24),(812,247,27),(820,218,25),(840,201,20)]:
    ellipse((x-r,y-r,x+r,y+r),'#586b72')
# Narrow torn missile fuselage travels down-left into the damaged corner.
for x,y,r in [(975,196,9),(963,207,11),(949,221,12),(936,234,10)]:
    ellipse((x-r,y-r,x+r,y+r),'#82928f')
poly([(927,229),(939,239),(885,294),(872,299),(878,283)],'#d6dbcf')
poly([(934,236),(939,239),(885,294),(872,299),(882,286)],'#8ba1a3')
poly([(918,237),(918,221),(930,232)],'#a9b9b6')
poly([(933,246),(949,246),(939,236)],'#a9b9b6')
line([(923,241),(931,248)],INK,3)
poly([(927,229),(932,232),(930,237),(936,236),(939,239)],INK)
line([(881,300),(891,314)],GOLD,3)
line([(874,305),(874,319)],GOLD,3)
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
# Two seated committee members: chair backs, faces, shirt fronts and bent arms.
for cx in (174,392):
    box((cx-32,716,cx+32,769),'#705a49')
    ellipse((cx-16,701,cx+16,737),'#bc9476')
    poly([(cx-17,715),(cx-15,703),(cx,699),(cx+13,704),
          (cx+17,715),(cx+8,710),(cx-8,710)],'#6c655c')
    poly([(cx-17,735),(cx-31,744),(cx-35,768),(cx+35,768),
          (cx+30,744),(cx+17,735)],'#344957')
    poly([(cx-10,736),(cx,759),(cx+11,736)],PAPER)
    poly([(cx,739),(cx-4,745),(cx,761),(cx+4,745)],RED)
    line([(cx-23,747),(cx-26,761),(cx-11,765)],'#789092',3)
    line([(cx+23,747),(cx+26,761),(cx+12,765)],'#789092',3)
    ellipse((cx-13,760,cx-3,767),'#bc9476')
    ellipse((cx+3,760,cx+13,767),'#bc9476')
box((30,769,502,796),'#896b53')
poly([(201,829),(214,775),(252,761),(296,764),(326,786),(339,829)],'#101416')
poly([(252,765),(271,780),(290,765),(284,815),(258,815)],'#242a2c')
# Black leather, broad folded lapels, silver zipper and reflected seam edges.
poly([(249,763),(240,778),(258,802),(264,782)],'#40494b')
poly([(293,765),(307,780),(283,803),(278,783)],'#4f595a')
line([(271,785),(271,821)],'#b5bbb5',2)
line([(219,783),(211,813)],'#637071',3)
line([(318,791),(326,815)],'#485354',3)
line([(228,801),(246,806)],'#8c9895',2)
ellipse((246,698,298,763),'#d8ac83')
poly([(245,729),(241,710),(249,695),(278,691),(297,703),(301,724),(288,713),(263,715)],'#c2c6bf')
line([(249,730),(268,730),(271,737),(275,730),(294,730)],INK,2)
line([(250,730),(251,737),(265,737),(268,730)],INK,2)
line([(276,730),(278,737),(291,737),(294,730)],INK,2)
ellipse((246,776,250,780),'#bdc5bf')
ellipse((297,778,301,782),'#bdc5bf')
line([(271,744),(279,744)],'#885f4d',2)
line([(328,802),(337,755)],INK,3)
ellipse((331,749,342,761),INK)
box((47,803,189,822),'#d8c8a6',INK,1)
text(56,805,'J. HUANG',19,INK,max_width=126)
box((340,779,495,820),'#f5e3b4',INK,1)
text(346,782,'SENATE BANKING',18,INK,max_width=143,condensed=True)
text(346,802,'COMMITTEE',18,INK,max_width=143,condensed=True)
box((30,822,502,880),INK)
text(44,834,'HUANG FACES SENATE',37,PAPER,max_width=444)
box((40,671,491,697),PAPER)
text(49,674,'NVIDIA / AI CHIPS TO CHINA',23,INK,max_width=433)

# Lower right: blue-grey floodwater, white foam and debris behind the memorial.
box((520,664,994,880),'#cbdcda')
poly([(520,794),(598,684),(644,740),(717,671),(793,756),(866,693),(994,800)],'#6e979b')
poly([(566,728),(598,684),(625,720),(606,715),(597,723),(586,713)],PAPER)
poly([(677,714),(717,671),(756,715),(731,706),(718,717),(707,703)],PAPER)
poly([(520,810),(628,755),(709,803),(815,737),(994,799),(994,827),(520,827)],'#49767c')
poly([(681,775),(716,778),(735,793),(767,799),(801,813),(835,827),
      (632,827),(677,811),(699,800)],'#577d94')
poly([(700,783),(716,785),(733,802),(765,807),(794,821),(702,821),
      (720,809),(708,796)],'#9cb9c7')
line([(684,779),(699,785),(705,791)],'#edf7f7',3)
line([(676,815),(688,811),(698,812)],'#ffffff',3)
line([(747,814),(761,815),(775,820)],'#ffffff',3)
line([(704,793),(711,793),(718,796)],'#ffffff',2)
# Floating timber and a roof fragment make the floodwater explicit.
line([(729,806),(753,812)],'#543f30',5)
line([(741,802),(739,815)],'#543f30',3)
poly([(675,819),(685,809),(700,818)],'#704d38')
line([(788,819),(806,823)],'#543f30',4)
line([(654,822),(664,818),(674,819)],'#ffffff',2)
line([(758,802),(769,803),(778,808)],'#ffffff',2)
ellipse((754,813,779,820),'#ffffff')
ellipse((756,813,777,817),'#577d94')
box((876,759,921,813),'#d4c8b0')
poly([(866,760),(896,739),(930,760)],INK)
for x in [840,857,939]:
    box((x,795,x+10,820),GOLD)
    poly([(x+5,778),(x-1,790),(x+1,795),(x+8,796),(x+11,790)],'#f5de91')
    line([(x+5,792),(x+5,799)],INK,1)
box((529,671,985,697),PAPER)
text(538,674,'AUGUST FLOOD TOLL REVISED',23,INK,max_width=439)
box((520,822,994,880),INK)
text(534,834,'NEPAL: 5,366 DEAD',39,PAPER,max_width=446)

# Three succinct news wires; every story occupies one line.
line([(30,904),(994,904)],INK,3)
text(31,918,'ISRAEL: 6 BENNETT MPs DEFECT; EISENKOT BID REVIVED',30,max_width=962,condensed=True)
text(31,950,'UN: EL NIÑO STRONGEST ON RECORD',30,max_width=962,condensed=True)
text(31,982,'PRABOWO: DANANTARA PLAN / 1,000 → 70 SOEs IN 2027',30,max_width=962,condensed=True)

im = im.resize((1024,1024), Image.Resampling.LANCZOS)
im.save(ROOT/'entry.png', optimize=True)
im.resize((300,300), Image.Resampling.LANCZOS).save(ROOT/'entry-300.png', optimize=True)
im.resize((512,512), Image.Resampling.LANCZOS).save(ROOT/'entry-512.png', optimize=True)
