"""Lore Incised Test 01. Original hand-constructed Latin display glyphs.
Units are 1000/em. Lowercase intentionally shares capitals in the test."""
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from pathlib import Path
import random, math
OUT=Path(__file__).resolve().parent
# Per-letter strokes, hand-defined, with cap height around 700.
# Geometry is intentionally imperfect; strokes may overshoot and rejoin.
S={
'A':(540,[[(55,0),(268,710),(487,-9)],[(120,235),(430,290)]]),
'B':(525,[[(81,-8),(91,702)],[(85,695),(301,688),(442,566),(414,438),(111,363)],[(108,370),(359,350),(472,215),(426,65),(86,-5)]]),
'C':(520,[[(455,624),(276,714),(80,531),(41,319),(108,108),(304,-2),(464,91)]]),
'D':(550,[[(81,-8),(90,699),(345,664),(482,470),(480,237),(342,62),(81,-8)],[(115,641),(424,127)]]),
'E':(495,[[(97,5),(80,701)],[(82,690),(439,651)],[(92,351),(364,401)],[(96,8),(440,60)]]),
'F':(485,[[(98,-8),(82,700)],[(81,690),(446,661)],[(90,343),(367,397)]]),
'G':(560,[[(478,633),(275,706),(93,540),(46,332),(109,102),(286,-2),(466,85),(475,325),(295,304)]]),
'H':(555,[[(83,-8),(91,707)],[(461,700),(469,-4)],[(87,317),(461,394)]]),
'I':(275,[[(136,-8),(139,706)],[(69,692),(200,709)],[(70,5),(206,14)]]),
'J':(410,[[(331,710),(320,154),(259,37),(119,2),(44,130)],[(164,687),(367,706)]]),
'K':(525,[[(84,-5),(89,703)],[(460,699),(113,322),(470,-8)],[(263,465),(380,414)]]),
'L':(470,[[(87,710),(97,-2),(431,53)]]),
'M':(645,[[(63,-9),(90,704),(317,279),(558,700),(578,-5)]]),
'N':(560,[[(84,-7),(79,705),(476,18),(467,708)]]),
'O':(555,[[(277,704),(493,372),(293,-4),(56,330),(277,704)]]),
'P':(520,[[(82,-6),(88,703),(324,676),(459,533),(319,365),(92,359)]]),
'Q':(560,[[(272,704),(485,382),(281,-2),(59,330),(272,704)],[(299,210),(500,-45)]]),
'R':(535,[[(83,-8),(91,700),(312,676),(457,548),(311,388),(91,355)],[(233,385),(480,-7)]]),
'S':(500,[[(440,663),(254,704),(72,511),(251,354),(427,190),(249,0),(48,43)]]),
'T':(500,[[(35,655),(466,713)],[(251,681),(237,-6)]]),
'U':(550,[[(82,705),(89,182),(181,31),(287,-5),(458,116),(471,706)]]),
'V':(530,[[(46,707),(275,-6),(490,702)],[(126,485),(421,507)]]),
'W':(730,[[(44,710),(186,-8),(364,460),(530,-4),(686,707)]]),
'X':(525,[[(54,700),(467,-9)],[(465,704),(62,-6)]]),
'Y':(530,[[(41,702),(268,355),(484,708)],[(268,355),(255,-6)]]),
'Z':(520,[[(62,681),(458,706),(67,8),(456,57)],[(155,348),(374,374)]]),
'0':(535,[[(263,703),(462,529),(472,185),(277,-4),(72,173),(62,516),(263,703)],[(129,147),(401,560)]]),
'1':(355,[[(45,515),(195,701),(188,-4)],[(72,7),(315,25)]]),
'2':(510,[[(63,573),(220,710),(418,635),(449,481),(63,2),(459,61)]]),
'3':(505,[[(68,675),(426,701),(231,377),(441,272),(424,106),(261,1),(65,58)]]),
'4':(525,[[(345,702),(63,269),(467,300)],[(349,701),(355,-6)]]),
'5':(515,[[(441,693),(86,671),(84,372),(303,390),(453,239),(420,92),(267,-4),(64,49)]]),
'6':(530,[[(440,672),(212,706),(80,491),(64,201),(221,-3),(431,77),(465,256),(327,389),(88,309)]]),
'7':(500,[[(52,670),(451,704),(181,-5)],[(125,367),(394,388)]]),
'8':(530,[[(257,705),(434,586),(288,366),(69,167),(260,-7),(456,166),(270,366),(82,559),(257,705)]]),
'9':(530,[[(452,391),(269,321),(70,445),(81,615),(269,706),(452,553),(448,227),(313,13),(102,25)]]),
'&':(570,[[(471,43),(101,608),(259,709),(389,592),(87,205),(160,48),(319,-5),(495,242)]]),
'?':(470,[[(53,577),(208,704),(399,633),(421,468),(243,322),(239,189)]]),
'!':(230,[[(122,705),(110,200)]]),
'–':(470,[[(44,308),(423,341)]]),
'-':(350,[[(36,311),(310,335)]]),
'_':(490,[[(36,-62),(444,-42)]]),
'/':(420,[[(49,-27),(367,722)]]),
'\\':(420,[[(53,722),(367,-27)]]),
"'":(180,[[(104,711),(72,591)]]),
'’':(180,[[(104,711),(72,591)]]),
'"':(270,[[(86,710),(51,589)],[(204,704),(175,579)]]),
'.':(190,[]),',':(190,[[(106,22),(67,-93)]]),':':(190,[]),';':(190,[[(105,21),(63,-86)]]),
'(': (265,[[(202,715),(77,452),(69,212),(208,-54)]]),
')': (265,[[(65,715),(189,451),(198,206),(57,-54)]]),
'+':(450,[[(48,330),(406,348)],[(223,526),(232,149)]]),
' ': (295,[]),
}
DOTS={'A':[(268,363,15)],'?':[(238,42,21)],'!':[(110,40,21)],'.':[(95,23,22)],':':[(95,485,20),(95,167,21)],';':[(95,485,20)]}
def poly(pen,pts):
    # outline clockwise to ensure overlap fill
    pts=[(round(x),round(y)) for x,y in pts]
    area=sum(x*y2-x2*y for (x,y),(x2,y2) in zip(pts,pts[1:]+pts[:1]))
    if area>0:pts.reverse()
    pen.moveTo(pts[0])
    for pt in pts[1:]:pen.lineTo(pt)
    pen.closePath()
def stroke(pen, a,b,r, width=32, echo=False):
    x,y=a; dx=b[0]-x;dy=b[1]-y;L=math.hypot(dx,dy)
    if L<1:return
    ux,uy=dx/L,dy/L;nx,ny=-uy,ux
    # Pointed hand scratches and asymmetrically varying pressure.
    start=r.uniform(-13,4);end=L+r.uniform(-2,16)
    ts=[start,L*.20,L*.47,L*.73,end]
    mid=[r.uniform(-7,7) for _ in ts]
    ws=[width*r.uniform(.20,.45),width*r.uniform(.70,1.12),width*r.uniform(.8,1.18),width*r.uniform(.56,.98),width*r.uniform(.12,.38)]
    l=[];rr=[]
    for t,z,w in zip(ts,mid,ws):
        l.append((x+ux*t+nx*(z+w/2),y+uy*t+ny*(z+w/2)))
        rr.append((x+ux*t+nx*(z-w/2),y+uy*t+ny*(z-w/2)))
    poly(pen,l+rr[::-1])
    if not echo and L>180 and r.random()<.67:
        offset=r.choice([-1,1])*r.uniform(20,31)
        t1=r.uniform(.05,.38)*L;t2=r.uniform(.58,.98)*L
        p1=(x+ux*t1+nx*offset,y+uy*t1+ny*offset)
        p2=(x+ux*t2+nx*(offset+r.uniform(-8,8)),y+uy*t2+ny*(offset+r.uniform(-8,8)))
        stroke(pen,p1,p2,r,width=r.uniform(7,12),echo=True)
def glyph(ch,variant=0):
    width,paths=S[ch];pen=TTGlyphPen(None);r=random.Random(ord(ch)*887+variant*6143)
    # different alternate from the same letter structure, with slight lean and offsets.
    lean=r.uniform(-.033,.033);ys=r.uniform(.97,1.018)
    def xf(pt):
      x,y=pt
      return x+lean*y+r.uniform(-5,5),y*ys+r.uniform(-10,10)
    for line in paths:
        coords=[xf(pt) for pt in line]
        for a,b in zip(coords,coords[1:]):stroke(pen,a,b,r,r.uniform(29,46))
    for x,y,rad in DOTS.get(ch,[]):
        x,y=xf((x,y));poly(pen,[(x+math.cos(i*math.tau/7)*rad*r.uniform(.8,1.12),y+math.sin(i*math.tau/7)*rad*r.uniform(.8,1.12)) for i in range(7)])
    g=pen.glyph();return g,(width,0)
glyphs={};metrics={};cmap={};order=['.notdef']
p=TTGlyphPen(None);g=p.glyph();glyphs['.notdef']=g;metrics['.notdef']=(500,0)
for ch in S:
    name='uni%04X'%ord(ch)
    order.append(name);glyphs[name],metrics[name]=glyph(ch);cmap[ord(ch)]=name
    if ch.isalpha():cmap[ord(ch.lower())]=name
    if ch.isalpha():
        alt=name+'.alt';order.append(alt);glyphs[alt],metrics[alt]=glyph(ch,1)
# FontBuilder requires hmtx LSB to match the outline bbox.
for name,g in glyphs.items():
    if g.numberOfContours>0:
        g.recalcBounds(None);metrics[name]=(metrics[name][0],g.xMin)
fb=FontBuilder(1000,isTTF=True);fb.setupGlyphOrder(order);fb.setupCharacterMap(cmap);fb.setupGlyf(glyphs);fb.setupHorizontalMetrics(metrics);fb.setupHorizontalHeader(ascent=850,descent=-200);fb.setupNameTable({'familyName':'Lore Incised Test','styleName':'Regular','uniqueFontIdentifier':'Lore Incised Test 001','fullName':'Lore Incised Test 001','psName':'LoreIncisedTest001-Regular','version':'Version 0.1'});fb.setupOS2(sTypoAscender=850,sTypoDescender=-200,sTypoLineGap=50,usWinAscent=850,usWinDescent=200);fb.setupPost();fb.setupMaxp()
# Consecutive repetitions: second letter has a slightly independent drawing.
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
letters=[c for c in S if c.isalpha()]
normal=[cmap[ord(c)] for c in letters];alts=[g+'.alt' for g in normal]
pairs='\n'.join("sub %s %s' by %s;"%(g,g,a) for g,a in zip(normal,alts))
feature='languagesystem DFLT dflt; languagesystem latn dflt; feature calt {\n'+pairs+'\n} calt;'
addOpenTypeFeaturesFromString(fb.font,feature)
fb.save(OUT/'Lore-Incised-Test001.ttf')
f=TTFont(OUT/'Lore-Incised-Test001.ttf');f.flavor='woff2';f.save(OUT/'Lore-Incised-Test001.woff2')
print('Built',len(order),'glyphs;',len(cmap),'encoded characters')
