#!/usr/bin/env python3
"""MANUAL bespoke: Dean School (100004713), 1915 one-room school.
Read S7 + nomination photos embedded in Text PDF pp.36-43 (Photos PDF is
NPS not-digitized placeholder PNG). Evidence: white narrow cedar lap siding,
40ft N-S x 38ft E-W, mortared sandstone foundation, main classroom unit east
(24ft wide) with moderately steep hipped roof, attached teacherage west
22x14ft lower hipped roof aligned to south wall (NW notch, ramp to its north
door - photos pp.38-39,42), north facade symmetrical central projecting
9x8ft low-slope hipped porch flanked by single 1/1 windows, square pyramidal
hip belfry projecting from north roof slope with paired louvers + flared
eaves, east ribbon of 7 large 2/2 windows to frieze, south classroom wall
blank (blackboard), west walls blank, teacherage paired 1/1 on north+south
ends, asphalt shingles, beadboard eaves, corner/frieze boards. Separate
garage/outbuilding east NOT modeled (contributing outbuilding flagged).
FOOTPRINT FLAG: Overture ML polygon 7.7x9.4m vs nominated 11.6x12.2m -
undersized ~35%; evidence dimensions centred on footprint centroid, north
facade to Nye Rd. Heights by photo proportion + 11ft classroom ceiling:
eave 3.7m, main ridge 6.4m, belfry top 8.8m (manifest area-default total
9.09m close). Principal facade north per text/photos.
Local: x east, y north, origin building centre.
"""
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
 {'gersId':'2de83d94-5704-4053-be55-0a513ef12d65','version':4,
  'outline':[[-109.690256,45.404275],[-109.690259,45.404192],[-109.690162,45.40419],[-109.69016,45.404274],[-109.690256,45.404275]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100004713", "2de83d94-5704-4053-be55-0a513ef12d65"
EAVE=3.7
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    B.c=(0,0)
    # main unit x -1.5..5.8 (24ft), y -6.1..6.1 (40ft); teacherage x -5.8..-1.5
    # (14ft), y -6.1..0.6 (22ft, south-aligned)
    def rect_block(x0,x1,y0,y1,h):
        plan=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
        for i in range(4):
            a=list(plan[i]); c=list(plan[(i+1)%4])
            B.wall(a,c,h,"wall",0,0)
            B.strip(a,c,0,0.42,"trim",0.06)          # sandstone foundation (trim)
            B.strip(a,c,h-0.22,h,"trim",0.07)        # frieze board
        for (cx,cy) in plan:                          # corner boards
            g.box("trim",[cx,h/2,-cy],[0.18,h,0.18])
    rect_block(-1.5,5.8,-6.1,6.1,EAVE)
    rect_block(-5.8,-1.5,-6.1,0.6,3.25)
    # roofs: main hip ridge N-S, teacherage lower hip ridge N-S
    B.hip(-1.5,5.8,-6.1,6.1,EAVE,6.4,inset=3.4,over=0.42)
    B.hip(-5.8,-1.5,-6.1,0.6,3.25,4.85,inset=2.0,over=0.38)
    # north facade: porch central to main unit (x=2.15), flanked 1/1 windows
    n=([-1.5,6.1],[5.8,6.1])
    for x in (0.1,4.2):
        B.rect(n[0],n[1],(x+1.5)/7.3,0.95,1.15,2.95,mullions=0)
    B.door(n[0],n[1],(2.15+1.5)/7.3,w=1.0,h0=0.45,h1=2.65,transom=False)
    # porch 9x8ft open: deck, posts, low hip roof, steps, sign board
    B.box("trim",0.8,3.5,6.1,8.5,0,0.42)
    for (px,py) in [(0.95,8.3),(3.35,8.3),(0.95,6.35),(3.35,6.35)]:
        B.column(px,py,0.42,2.95,r=0.09,square=True)
    B.hip(0.65,3.65,6.0,8.65,2.95,3.75,inset=1.35,over=0.18)
    # front steps north of porch deck
    for i in range(3):
        hh=0.42*(3-i)/3
        g.box("trim",[2.15,hh/2,-(8.65+i*0.3)],[1.7,hh,0.32])
    g.box("accent",[2.15,2.62,-8.55],[1.9,0.34,0.07])   # DEAN SCHOOL sign board
    # belfry on north slope, centred on main unit x=2.15, y~4.6
    bx,by=2.15,4.55
    B.box("wall",bx-0.85,bx+0.85,by-0.85,by+0.85,4.55,6.85)
    B.box("trim",bx-0.95,bx+0.95,by-0.95,by+0.95,6.72,6.88)  # eave flare band
    # paired louvers north + single louver each side
    bf=([bx-0.85,by+0.85],[bx+0.85,by+0.85])
    for t in (0.32,0.68):
        B.rect(bf[0],bf[1],t,0.42,5.55,6.55,mat="accent",trim=True,mullions=0)
    for seg in [([bx+0.85,by+0.85],[bx+0.85,by-0.85]),([bx-0.85,by-0.85],[bx-0.85,by+0.85])]:
        B.rect(seg[0],seg[1],0.5,0.5,5.55,6.55,mat="accent",mullions=0)
    # pyramidal flared roof (2-stage)
    B.mansard_rect(bx-1.05,bx+1.05,by-1.05,by+1.05,6.85,7.45,inset=0.42,mat="roof",bell=True)
    B.hip(bx-0.68,bx+0.68,by-0.68,by+0.68,7.42,8.8,inset=0.62,over=0.05)
    g.box("accent",[bx,8.88,-by],[0.14,0.22,0.14])       # finial
    # east ribbon: 7 large 2/2 windows
    e=([5.8,6.1],[5.8,-6.1])
    for i in range(7):
        y=4.55-i*1.52
        B.rect(e[0],e[1],(6.1-y)/12.2,1.18,1.0,3.35,mullions=1)
    # south: classroom blank; teacherage paired windows
    s=([5.8,-6.1],[-5.8,-6.1])
    for x in (-4.35,-2.95):
        B.rect(s[0],s[1],(5.8-x)/11.6,0.9,1.2,2.85,mullions=0)
    # teacherage north end: paired windows + door + ramp with shed roof posts
    tn=([-5.8,0.6],[-1.5,0.6])
    for x in (-5.0,-4.05):
        B.rect(tn[0],tn[1],(x+5.8)/4.3,0.82,1.25,2.8,mullions=0)
    B.door(tn[0],tn[1],(-2.35+5.8)/4.3,w=0.95,h0=0.4,h1=2.55,transom=False)
    # ramp slab sloping north (approx stepped) + posts + flat shed roof
    for i in range(5):
        hh=0.42-i*0.085
        g.box("trim",[-2.35,hh/2,-(0.95+i*0.62)],[1.25,hh,0.64])
    for (px,py) in [(-2.95,3.6),(-1.75,3.6),(-2.95,0.85),(-1.75,0.85)]:
        B.column(px,py,0,2.75,r=0.07,square=True)
    B.box("roof",-3.15,-1.55,0.55,3.85,2.75,2.88)
    # west walls blank (text) - no openings; masonry chimney hint at north
    g.box("trim",[2.15,6.15,-3.2],[0.55,1.1,0.55])
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Dean School",GERS,B,
      [0.97,0.96,0.93,1],[0.30,0.30,0.31,1],[0.16,0.20,0.24,1],EAVE,8.95,
      "Manual bespoke from S7 + Text-PDF photos pp.36-43 (Photos PDF not-digitized placeholder). White lap siding, main hipped classroom unit + lower south-aligned teacherage west, north porch, pyramidal belfry on north slope, east ribbon of 7 windows, blank south classroom/west walls, sandstone foundation. Eave 3.7m, ridge 6.4m, belfry 8.95m by photo proportion/11ft ceiling. FOOTPRINT: ML polygon 7.7x9.4m undersized vs nominated 11.6x12.2m; evidence dims centred on centroid. Garage outbuilding not modeled. No generator, no photo textures.",
      texture="clapboard")
