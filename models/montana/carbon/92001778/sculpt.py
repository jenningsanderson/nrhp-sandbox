#!/usr/bin/env python3
"""MANUAL bespoke: IOOF Hall and Fromberg Co-operative Mercantile Building
(92001778), Fromberg. From nomination Section 7 + Photos pp.1,3 viewed
(captions pp.2,4: south elevation view north; west+north view southeast).
Evidence: 1906 rectangular two-story, concrete foundation, brick English
bond, flat roof, brick parapets concrete coping front+sides, front/west
parapets flat with corbeled cornice, east parapet four elongated steps,
concrete medallion centre front parapet ('IOOF','1906', emblem), segmental
arch lintels, sandstone sills, 1/1 double-hung; storefront recessed central
entry + large display windows/transom wrapping a few feet around west wall,
altered 1964 post office (photo: sign band, 2-pane displays, recessed door
with sidelights); upper single windows (front 2, west 5, north 3 in photos),
north lower paired windows, two inaccessible upper doors east wall north
end, ground doors north/west modern slabs, NW chimney (photo p.3).
FOOTPRINT MAJOR MISMATCH: ML polygon 66.1x39.4m merges whole downtown
block; evidence form ~10.2m wide x 21.5m deep anchored at polygon SW corner
(south front y=-12 on W. River, west wall x=-31.6 on Montana Ave, the NW
corner lot per text), rest of polygon left empty. ML height 4.48m rejected;
parapet 8.6m by photo proportion. Plan x=east y=north, glTF [x,h,-y]."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'00cb6ed1-e36c-4667-b881-fb92db0e125e','version':4,
  'outline':[[-108.90877,45.3921421],[-108.9089164,45.3921407],[-108.9089122,45.3919072],[-108.9082853,45.3919128],[-108.9082609,45.3918715],[-108.9082616,45.3919137],[-108.9082399,45.3918768],[-108.9082311,45.3918794],[-108.9081175,45.3918804],[-108.9080708,45.391894],[-108.9080732,45.392024],[-108.9081107,45.3920236],[-108.9081117,45.3920782],[-108.9082152,45.3920773],[-108.908218,45.392228],[-108.9083236,45.392227],[-108.9083213,45.3920948],[-108.9083046,45.3920666],[-108.9083038,45.3920219],[-108.9085052,45.3920201],[-108.908524,45.392052],[-108.9086021,45.3920513],[-108.908604,45.3921574],[-108.9087006,45.3921566],[-108.9087011,45.3921879],[-108.9087709,45.3921873],[-108.90877,45.3921421]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = _REPO
REF, GERS = "92001778", "00cb6ed1-e36c-4667-b881-fb92db0e125e"
PARAPET = 8.6

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    X0, X1, Y0, Y1 = -31.6, -21.4, -12.0, 9.5   # anchored SW of merged polygon
    ref = [(X0+X1)/2, (Y0+Y1)/2]
    south=([X0,Y0],[X1,Y0]); north=([X1,Y1],[X0,Y1])
    west=([X0,Y1],[X0,Y0]); east=([X1,Y0],[X1,Y1])
    def lintel(a,b,t,w,h):
        o=[(-.5,h),(.5,h),(.5,h+.08)]
        for i in range(1,7):
            import math; ang=math.pi*i/6
            o.append((0.5*math.cos(ang),h+.08+0.14*math.sin(ang)))
        o.append((-.5,h+.08)); B.poly_on_face(a,b,t,w+0.22,o,"trim",0.06,ref)
    def win(a,b,t,w,h0,h1,mull=0):
        B.window(a,b,t,w,h0,h1,mullions=mull,ref=ref); lintel(a,b,t,w,h1+0.05)

    for a,b in (east,north,west):
        B.wall(a,b,0.45,"roof",0,0.0,ref)       # concrete foundation
        B.wall(a,b,PARAPET,"wall",0.45,0.0,ref)
    # south wall: solid above storefront, piers below (recessed entry open)
    B.wall(south[0],south[1],0.45,"roof",0,0.0,ref)
    B.wall(south[0],south[1],PARAPET,"wall",3.34,0.0,ref)
    for xa,xb in ((X0,X0+0.55),(-27.85,-27.85+0.0),(-25.15,X1)):
        if xb>xa: B.wall([xa,Y0],[xb,Y0],3.34,"wall",0.45,0.0,ref)
    B.wall([-27.9,Y0],[-27.55,Y0],3.34,"wall",0.45,0.0,ref)  # pier display/entry
    B.wall([-25.45,Y0],[-25.1,Y0],3.34,"wall",0.45,0.0,ref)
    B.roof_slab([[X0,Y0],[X1,Y0],[X1,Y1],[X0,Y1]],8.05,"roof",inset=0.02)
    # parapet coping + corbeled cornice (front/west flat; north plain)
    for a,b in (south,west,north):
        B.strip(a,b,PARAPET-0.16,PARAPET,"trim",0.10,ref)
        B.strip(a,b,7.78,7.95,"wall",0.14,ref)
        B.dentils(a,b,7.95,ref=ref,spacing=0.38)
    # east parapet: four elongated steps descending northward (text)
    for i in range(4):
        ya=Y0+i*(Y1-Y0)/4; yb=Y0+(i+1)*(Y1-Y0)/4; h=PARAPET-i*0.42
        B.strip([X1,ya],[X1,yb],h-0.16,h,"trim",0.10,ref)
        if i: B.wall([X1,ya],[X1,ya+0.01],PARAPET,"wall",h,0.0,ref)
    # concrete medallion centre front parapet + emblem/date blocks
    B.disc(south[0],south[1],0.5,1.25,7.28,"trim",0.09,seg=18)
    B.disc(south[0],south[1],0.5,0.95,7.28,"accent",0.11,seg=18)
    for dx in (-0.22,0,0.22):
        g.box("trim",[(X0+X1)/2+dx,7.45,-(Y0-0.13)],[0.13,0.2,0.05])
    g.box("trim",[(X0+X1)/2,7.12,-(Y0-0.13)],[0.55,0.16,0.05])

    # front upper: two 1/1 windows (photo p.1)
    for t in (0.235,0.765):
        win(south[0],south[1],t,1.1,4.95,7.05)
    # storefront: dark sign band + white strip over displays (photo)
    B.strip(south[0],south[1],3.62,4.5,"roof",0.07,ref)
    B.strip(south[0],south[1],3.34,3.62,"trim",0.09,ref)
    for t in (0.20,0.80):  # large display windows, 2 panes
        B.window(south[0],south[1],t,2.7,0.55,3.3,mullions=1,ref=ref)
    # display wraps a few feet around west wall
    B.window(west[0],west[1],0.93,2.2,0.55,3.3,mullions=1,ref=ref)
    B.strip([X0,-8.0],[X0,Y0],3.34,4.5,"roof",0.05,ref)  # band wraps corner only
    # recessed central entry: recess cheeks, sidelights, door set back 1.1m
    CX=(X0+X1)/2
    B.wall([CX-1.35,Y0],[CX-1.35,Y0+1.1],3.34,"wall",0,0.0,[CX,Y0+2])
    B.wall([CX+1.35,Y0+1.1],[CX+1.35,Y0],3.34,"wall",0,0.0,[CX,Y0+2])
    B.window([CX-1.35,Y0],[CX-1.35,Y0+1.1],0.5,0.8,0.55,3.1,ref=[CX,Y0+2])
    B.window([CX+1.35,Y0+1.1],[CX+1.35,Y0],0.5,0.8,0.55,3.1,ref=[CX,Y0+2])
    B.wall([CX-1.35,Y0+1.1],[CX+1.35,Y0+1.1],3.34,"wall",0,0.0,[CX,Y0+2])
    B.door([CX-1.35,Y0+1.1],[CX+1.35,Y0+1.1],0.5,w=1.15,h0=0.12,h1=2.75,
           ref=[CX,Y0+2],transom_h=0.5)
    g.box("trim",[CX,0.09,-(Y0-0.35)],[3.4,0.18,0.9])   # entry platform

    # west elevation (photo p.3): 5 upper singles, 2 ground slab doors
    for t in (0.16,0.34,0.52,0.70,0.86):
        win(west[0],west[1],t,0.95,5.0,6.9)
    for t in (0.30,0.62):
        B.door(west[0],west[1],t,w=1.0,h0=0.12,h1=2.45,ref=ref)
    # north elevation (photo p.3): 3 upper, paired lower, door, small window
    for t in (0.22,0.5,0.78):
        win(north[0],north[1],t,0.95,5.0,6.9)
    win(north[0],north[1],0.30,1.7,1.15,2.9,mull=1)     # paired lower
    B.door(north[0],north[1],0.62,w=1.05,h0=0.12,h1=2.6,ref=ref)
    B.window(north[0],north[1],0.82,0.8,2.5,3.35,mullions=1,ref=ref)
    lintel(north[0],north[1],0.62,1.05,2.72)
    # east elevation: 2 inaccessible upper doors north end + sparse windows
    for t in (0.78,0.90):
        B.door(east[0],east[1],t,w=0.95,h0=4.7,h1=6.85,ref=ref)
    for t in (0.18,0.42,0.62):
        win(east[0],east[1],t,0.95,5.0,6.9)
    B.door(east[0],east[1],0.30,w=1.0,h0=0.12,h1=2.45,ref=ref)
    # NW chimney (photo p.3)
    g.box("wall",[X0+0.9,8.95,-(Y1-1.2)],[0.75,1.8,0.75])
    g.box("trim",[X0+0.9,9.9,-(Y1-1.2)],[0.92,0.16,0.92])
    return B

def main():
    B=build()
    bm.facade_texture=plain_texture("brick"); bm.OUT=ROOT/"public/models/montana"
    model={"slug":REF,"name":"IOOF Hall and Fromberg Co-operative Mercantile Building",
      "nrhpRef":REF,"buildingId":GERS,"photoTitle":"",
      "photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,
      "wallColor":[0.52,0.32,0.24,1],"roofColor":[0.30,0.28,0.26,1],
      "accentColor":[0.15,0.19,0.23,1],"eaveHeightM":7.95,"totalHeightM":9.98,
      "heightNote":"Manual model S7+photos pp.1,3; parapet 8.6m by photo proportion, ML 4.48m rejected. MAJOR: ML footprint 66x39m merges block; 10.2x21.5m evidence form anchored SW corner."}
    print(bm.write_gltf(model,B.g,b""))

if __name__=="__main__":
    main()
