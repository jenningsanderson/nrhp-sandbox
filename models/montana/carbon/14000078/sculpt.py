#!/usr/bin/env python3
"""MANUAL bespoke: Yodeler Motel (14000078), 1909 apartments / 1961-62 motel.
Read S7; Photos PDF is NPS not-digitized placeholder -> TEXT-ONLY, labeled.
Evidence: one-story rectangular N-S block facing east on Broadway, painted
white brick, partial daylight basement, saltbox corrugated-metal roof,
N+S parapets (decorative brick cornice on north), 14 main rooms: east seven
paired entries w/ entry-window-entry fenestration, wood steps/landings,
porch eave extensions on wood posts w/ exposed joists/scrolled bargeboards/
scroll-sawn balusters; west 14 entries+1/1 windows, full covered walkway,
10 basement rooms west + east basement casements in wells w/ segmental
lintels; north-end stucco office projecting east w/ faux timbering, plate
glass, 10-light yellow transom, large E-W gable drive-through shelter on
posts (wood shingles, scrolled barge, hanging sign), hot-tub shelter SW rear,
2 solar panels, no openings N/S ends.
FOOTPRINT FLAG (MAJOR): Overture polygon 8.16x6.08m cannot be a 14-room
motel - fragment/wrong match. Evidence form modeled centered: ~44m long x
9m wide estimated from 7 paired-entry bays (length unsourced, flagged);
eave 4.2m/ridge 6.1m, office shelter peak 6.9m estimated."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'855397d7-107d-4c4d-8706-c0af1ae82f23','version':1,
  'outline':[[-109.247824,45.182494],[-109.24772,45.182494],[-109.24772,45.182549],[-109.247824,45.182549],[-109.247824,45.182494]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "14000078", "855397d7-107d-4c4d-8706-c0af1ae82f23"
X=4.5; Y=22.0; EAVE=4.2; RIDGE=6.1
def build():
    pts,_=footprint(GERS); B=Builder(pts); g=B.g
    faces={"east":([X,-Y],[X,Y]),"west":([-X,Y],[-X,-Y]),"north":([-X,Y],[X,Y]),"south":([X,-Y],[-X,-Y])}
    for a,b in faces.values():
        B.wall(a,b,EAVE,"wall",0,0)
        B.strip(a,b,0,1.0,"trim",0.07)          # concrete daylight basement
        B.strip(a,b,3.95,EAVE,"trim",0.10)
    # saltbox roof: ridge offset west, long east slope, steep west slope
    g.quad("roof",P([X+0.7,-Y-0.2],3.95),P([X+0.7,Y+0.2],3.95),P([-1.0,Y+0.2],RIDGE),P([-1.0,-Y-0.2],RIDGE),u=8,v=3)
    g.quad("roof",P([-X-0.7,Y+0.2],4.55),P([-X-0.7,-Y-0.2],4.55),P([-1.0,-Y-0.2],RIDGE),P([-1.0,Y+0.2],RIDGE),u=8,v=2)
    # N/S parapets stepping to roof profile + N decorative cornice dentils
    for ysgn in (1,-1):
        y=ysgn*Y
        for x0,x1,h in [(-X,-1.0,5.55),(-1.0,1.5,5.05),(1.5,X,4.5)]:
            B.box("wall",x0,x1,y-0.18,y+0.18,EAVE,h)
    a,b=faces["north"]
    for i in range(22): B.rect(a,b,(i+0.5)/22,0.22,4.35,4.62,mat="trim",trim=False,mullions=0)
    B.box("accent",-1.6,1.6,Y,Y+0.22,4.75,5.45)  # 'Yodeler' script sign panel (no text geometry)
    # solar panels on east roof slope
    for y in (-8,6):
        g.quad("accent",P([1.2,y-1.6],5.32),P([1.2,y+1.6],5.32),P([3.4,y+1.6],4.62),P([3.4,y-1.6],4.62))
    pairs=[-17.5,-11.7,-5.9,0.0,5.9,11.7,16.2]   # 7 paired-entry bays, east
    ea,eb=faces["east"]
    for cy in pairs:
        for dy in (-1.55,1.55):                   # paired solid doors
            t=(cy+dy+Y)/(2*Y); B.door(ea,eb,t,w=0.95,h0=1.05,h1=3.25,transom=False)
        t=(cy+Y)/(2*Y)
        B.rect(ea,eb,t,1.7,1.65,3.3,mullions=1)   # large fixed window between entries
        B.box("trim",X,X+0.45,cy-0.55,cy+0.55,1.05,1.5)  # AC unit
        # landing + steps + scroll-baluster rails (simplified balusters)
        B.box("trim",X,X+1.5,cy-2.5,cy+2.5,0.82,1.02)
        for i in range(3): B.box("trim",X+1.5+i*0.34,X+1.84+i*0.34,cy-1.1,cy+1.1,0,0.82-i*0.27)
        for sy in (-2.45,2.45):
            B.box("trim",X,X+1.5,cy+sy-0.05,cy+sy+0.05,1.85,1.95)
            for i in range(6): B.box("trim",X+0.15+i*0.25,X+0.22+i*0.25,cy+sy-0.04,cy+sy+0.04,1.02,1.85)
        # basement casement in well, segmental lintel
        B.arch(ea,eb,t,1.15,0.18,0.95)
        # porch eave extension on posts over this bay
        g.quad("roof",P([X+1.85,cy-2.9],3.35),P([X+1.85,cy+2.9],3.35),P([X-0.1,cy+2.9],4.05),P([X-0.1,cy-2.9],4.05))
        for sy in (-2.7,2.7): B.column(X+1.7,cy+sy,1.0,3.35,r=0.09,square=True)
        B.box("accent",X+1.78,X+1.92,cy-2.9,cy+2.9,3.22,3.42)  # scrolled barge fascia
    # west: 14 entries + 1/1 windows, full covered walkway
    wa,wb=faces["west"]  # t:0=north
    B.box("trim",-X-1.7,-X,-Y+1,Y-1,0.82,1.02)    # walkway deck
    g.quad("roof",P([-X-1.95,Y-0.6],3.4),P([-X-1.95,-Y+0.6],3.4),P([-X+0.1,-Y+0.6],4.15),P([-X+0.1,Y-0.6],4.15),u=8,v=1)
    for i in range(15):
        y=-Y+2+i*2.85; B.column(-X-1.8,y,1.0,3.4,r=0.09,square=True)
    B.box("trim",-X-1.9,-X-1.8,-Y+1,Y-1,1.85,1.95)
    for i in range(70):
        y=-Y+1.3+i*0.58; B.box("trim",-X-1.88,-X-1.82,y,y+0.07,1.02,1.85)
    for i in range(14):
        y=-19.3+i*2.9; t=(Y-y)/(2*Y)
        B.door(wa,wb,t,w=0.92,h0=1.05,h1=3.2,transom=False)
        B.rect(wa,wb,(Y-(y+1.25))/(2*Y),0.85,1.7,3.15,mullions=0)  # 1/1 window
    for i in range(10):  # basement rooms west
        y=-17+i*3.6; t=(Y-y)/(2*Y)
        B.arch(wa,wb,t,0.85,0.05,0.92,mat="accent")
    # office projecting east at north end + faux timbering + plate glass
    B.box("trim",X-0.2,X+2.6,17.6,22.0,0,3.9)
    oa,ob=[X+2.6,17.6],[X+2.6,22.0]
    for t in (0.28,0.55,0.82): B.rect(oa,ob,t,1.05,1.35,3.15,mullions=1)
    B.rect(oa,ob,0.5,3.6,3.28,3.72,mat="accent",trim=False,mullions=4)  # 10-light transom band
    for yy in (18.0,19.8,21.6): B.box("accent",X+2.55,X+2.72,yy-0.09,yy+0.09,0.9,3.9)  # timbering
    B.box("accent",X+2.55,X+2.72,17.7,21.9,3.82,4.0)
    sa,sb=[X+2.6,17.6],[X-0.2,17.6]
    B.door(sa,sb,0.35,w=1.05,h0=0.55,h1=2.95,transom=False)
    for t in (0.62,0.85): B.rect(sa,sb,t,0.75,1.25,3.1,mullions=1)
    # drive-through gable shelter east of office, posts, hanging sign
    for sy in (17.9,21.7):
        B.column(X+6.6,sy,0,4.15,r=0.13,square=True); B.column(X+4.2,sy,0,4.15,r=0.11,square=True)
    g.quad("roof",P([X+7.3,17.3],4.15),P([X+7.3,19.8],6.9),P([X+1.8,19.8],6.9),P([X+1.8,17.3],4.15),u=3,v=2)
    g.quad("roof",P([X+1.8,22.3],4.15),P([X+1.8,19.8],6.9),P([X+7.3,19.8],6.9),P([X+7.3,22.3],4.15),u=3,v=2)
    g.triangle("wall",P([X+7.3,17.3],4.15),P([X+7.3,22.3],4.15),P([X+7.3,19.8],6.9))
    B.box("accent",X+7.25,X+7.45,18.9,20.7,3.1,4.35)  # shield/neon sign panel
    # hot-tub shelter SW rear
    B.box("trim",-X-3.4,-X-1.8,-21.5,-18.0,0,2.5)
    g.quad("roof",P([-X-3.6,-21.7],2.85),P([-X-3.6,-17.8],2.85),P([-X-1.6,-17.8],2.55),P([-X-1.6,-21.7],2.55))
    return B
if __name__=="__main__":
    write_model(REF,"Yodeler Motel",GERS,build(),
      [0.92,0.90,0.86,1],[0.45,0.46,0.47,1],[0.25,0.20,0.16,1],EAVE,6.9,
      "Manual bespoke TEXT-ONLY (Photos PDF not digitized). White painted brick saltbox motel, 7 paired east entries w/ porch extensions/posts/balusters, west walkway 14 entries, basement rooms, N/S parapets+cornice, stucco office + E-W gable drive-through shelter + sign, hot-tub shelter, solar panels. FOOTPRINT MAJOR MISMATCH: Overture 8.16x6.08m fragment vs 14-room motel; ~44x9m evidence form estimated/flagged. No generator/photo textures.",
      texture="brick")
