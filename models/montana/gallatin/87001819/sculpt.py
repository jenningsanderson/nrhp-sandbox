#!/usr/bin/env python3
"""MANUAL bespoke: Bozeman YMCA (87001819), 1914-15, Fred F. Willson.
Read nomination text + Photos p.1 (caption p.2: 6 W Babcock, looking SW).
Evidence: detached 3-story brick, full daylight basement, irregular plan,
enclosed projecting front entry, concrete steps, symmetrical 5-bay facade,
central 6-pane wooden door, 6/6 double-hung windows, 3-story wing at SW
corner, running-bond brick, concrete foundation, flat built-up roof, brick
parapet w/ concrete coping, one offset brick chimney; shaped-head entry
porch, later canopy on wooden columns + penthouse flush w/ east wall.
Photo p.1 (north facade, east at left): ground 4 tall windows E of entry,
3 W; upper floors 8 windows (single-paired-paired-paired-single); small
basement windows; corbelled frieze under parapet; string course below 3rd
floor; stepped Art-Deco surround + canopy on 2 columns at entry; lower SW
wing peeking at right (west).
Footprint (Overture, axis-aligned L): main block x[-5.5,14.85] y[-12.95,16.38],
SW wing x[-19.1,-5.5] y[-12.9,3.72]. Heights Overture parapet 10.36m kept;
wing modeled lower (8.8m) per photo; chimney total 11.96m (manifest).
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
 {'gersId':'a5b18019-ba3c-4033-a95e-7c92db9b740b','version':2,
  'outline':[[-111.0372918,45.6778705],[-111.0372902,45.6781357],[-111.037552,45.6781364],[-111.0375527,45.6780213],[-111.0377267,45.6780218],[-111.0377276,45.6778717],[-111.0372918,45.6778705]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001819", "a5b18019-ba3c-4033-a95e-7c92db9b740b"
PAR = 10.36; WING = 8.8

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # main block + SW wing walls
    main = [([-5.5,16.38],[14.85,16.38]), ([14.85,16.38],[14.8,-12.95]),
            ([14.8,-12.95],[-5.5,-12.92]), ([-5.5,3.72],[-5.5,16.38])]
    wing = [([-19.1,3.72],[-5.5,3.72]), ([-19.14,-12.9],[-19.1,3.72]), ([-5.5,-12.92],[-19.1,-12.9])]
    for a,bb in main: B.wall(a,bb,PAR,"wall")
    for a,bb in wing: B.wall(a,bb,WING,"wall")
    B.wall([-5.5,-12.9],[-5.5,3.72],PAR,"wall",WING-0.05,0)  # main wall above lower wing roof
    # flat roof slabs
    for (x0,x1,y0,y1,h) in [(-5.5,14.85,-12.95,16.38,PAR-0.25),(-19.1,-5.5,-12.9,3.72,WING-0.25)]:
        g.quad("roof",P([x0,y0],h),P([x1,y0],h),P([x1,y1],h),P([x0,y1],h),u=6,v=6,normal=[0,1,0])
    # parapet coping + frieze + string course + foundation, all faces
    for a,bb,h in [(s[0],s[1],PAR) for s in main]+[(s[0],s[1],WING) for s in wing]:
        B.strip(a,bb,h-0.18,h,"trim",0.10)          # concrete coping
        B.strip(a,bb,h-1.05,h-0.55,"wall",0.09)     # corbelled frieze band
        B.strip(a,bb,0,0.7,"trim",0.06)             # concrete foundation
    for a,bb in main: B.strip(a,bb,6.95,7.18,"wall",0.08)  # string course
    def W(seg,x,w,h0,h1,**kw):  # x = plan coord along axis-aligned seg
        a,bb=seg; L=math.hypot(bb[0]-a[0],bb[1]-a[1])
        d=abs(x-a[0]) if abs(bb[0]-a[0])>abs(bb[1]-a[1]) else abs(x-a[1])
        B.rect(a,bb,d/L,w,h0,h1,**kw)
    N=main[0]; E=main[1]; S=main[2]; WN=wing[0]; WW=wing[1]
    # north facade: upper floors 1-2-2-2-1 (photo), ground 4E+3W tall, basement
    upper=[-3.6,0.0,1.5,4.0,5.5,8.0,9.5,13.0]
    for x in upper:
        W(N,x,0.95,4.95,6.6,mullions=1); W(N,x,0.95,7.75,9.35,mullions=1)
    for x in [7.6,9.7,11.8,13.6,-1.2,-3.0,-4.6]:
        W(N,x,1.05,1.55,3.85,mullions=1)
    for x in [8.6,11.6,-2.2,-4.2]:
        W(N,x,0.9,0.25,1.05,mullions=0)
    # entry: projecting surround, stepped deco head, canopy on columns, door, steps
    cx=4.7
    B.box("wall",cx-1.7,cx+1.7,16.38,16.95,0,4.35)
    seg=([cx-1.7,16.95],[cx+1.7,16.95])
    B.door(seg[0],seg[1],0.5,w=1.5,h0=0.55,h1=3.15,double=True,transom=True)
    B.steps(seg[0],seg[1],0.5,w=2.6,top=0.55,n=3)
    for dx in (-1.45,1.45): B.column(cx+dx,17.55,0.5,4.15,r=0.13)
    B.box("roof",cx-1.95,cx+1.95,16.3,17.85,4.15,4.38)       # canopy slab
    B.box("accent",cx-1.6,cx+1.6,17.8,17.88,4.38,4.95)       # sign panel
    for i,(w,h) in enumerate([(3.6,4.62),(2.6,4.85),(1.6,5.08)]):  # stepped surround below 2nd-floor sills (photo)
        B.box("trim",cx-w/2,cx+w/2,16.38,16.58,4.38 if i==0 else [4.62,4.85][i-1],h)
    # east facade: 6 bays x 3 floors + basement (inferred regular)
    for y in [13.5,9.5,5.5,1.5,-2.5,-6.5,-10.5]:
        for h0,h1 in [(1.55,3.85),(4.55,6.35),(7.75,9.35)]: W(E,y,1.0,h0,h1,mullions=1)
        W(E,y,0.85,0.25,1.05,mullions=0)
    # south facade main+wing
    for x in [12,9,6,3,0,-3]:
        for h0,h1 in [(1.55,3.85),(4.55,6.35),(7.75,9.35)]: W(S,x,1.0,h0,h1,mullions=1)
    for x in [-8,-11,-14,-17]:
        for h0,h1 in [(1.55,3.7),(4.5,6.2),(6.9,8.1)]: W(wing[2],x,1.0,h0,h1,mullions=1)
    B.door(S[0],S[1],(14.8-1.5)/20.3,w=1.2,h0=0.4,h1=2.9,transom=False)
    # wing north + west faces
    for x in [-8,-11,-14,-17]:
        for h0,h1 in [(1.55,3.7),(4.5,6.2),(6.9,8.1)]: W(WN,x,1.0,h0,h1,mullions=1)
    for y in [1,-2,-5,-8,-11]:
        for h0,h1 in [(1.55,3.7),(4.5,6.2)]: W(WW,y,1.0,h0,h1,mullions=1)
    # offset chimney + east penthouse (text alteration)
    B.chimney(-2.5,-8.5,PAR-0.3,11.96,w=0.95)
    B.box("wall",11.2,14.6,7.0,12.5,PAR-0.25,PAR+0.95)
    B.box("roof",11.1,14.7,6.9,12.6,PAR+0.95,PAR+1.1)
    seg=([11.2,12.5],[14.6,12.5])
    for t in (0.3,0.7): B.rect(seg[0],seg[1],t,0.9,PAR+0.2,PAR+0.8,mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF,"Bozeman YMCA",GERS,B,[0.48,0.32,0.25,1],[0.30,0.28,0.26,1],
      [0.16,0.20,0.24,1],PAR,11.96,
      "Manual bespoke from nomination text + Photos p.1 viewed (looking SW). "
      "3-story running-bond brick, daylight basement, flat roof, brick parapet/concrete coping "
      "10.36m (Overture), offset chimney 11.96m, lower SW wing 8.8m per photo, 5-bay north facade "
      "1-2-2-2-1 upper windows, projecting entry w/ stepped deco surround + column canopy, east "
      "penthouse. Footprint L used as-is. No generator, no photo textures.",texture="brick")
