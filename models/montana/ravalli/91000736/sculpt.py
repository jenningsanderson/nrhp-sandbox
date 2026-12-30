#!/usr/bin/env python3
"""MANUAL bespoke: Emhoff House (91000736), 401 Church St, Stevensville, ca.1902/1904.
Read S7 + Photos pp.1,3 (captions pp.2,4). Evidence: 2-story T-shaped
gabled-ell, intersecting gable roofs, wood shingles, clapboard, rubble stone
foundation, water table/corner boards/frieze, spindle+scrollwork bargeboard
each gable, main entrance east facade facing Church St, hipped-roof porch
set in ell wrapping NE corner, turned posts/brackets/spindles, stick
balustrade, 2-over-2 double-hung windows singly/pairs, cottage window with
leaded-glass transom centred first floor north elevation, 1-story wing south
from main gable, 1904: second story on main east-facing gable + 16x18ft
2-story north addition. Contributing tri-gabled garage at rear NOT in this
footprint, not modeled. Photo p.1: steep front gable w/ bargeboard, porch
across front wrapping side, paired/single 2/2 windows. P.3: tall gable end
paired cottage windows ground, single upper, attic vent, low 1-story wing
with large windows+door, porch at other end. Captions ('north and west',
'east') conflict with text cardinal directions - flagged; model follows
text (entrance/porch east-NE) + footprint notch at NE as porch ell.
Footprint 8.3x18.0m, NE notch: N-S sequence north addition / main east
gable / south 1-story wing fits 18m; T/porch detail merged in polygon.
Heights by photo proportion (steep 2-story gable): eave 5.5m ridge 8.1m;
Overture ML height 4.78m is mean-roof-like, manifest total 6.89m too low
for photo - override flagged."""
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
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'20046251-18d0-4cac-af32-410c897929e4','version':2,
  'outline':[[-114.0929464,46.5082951],[-114.0929482,46.5081327],[-114.0928409,46.5081321],[-114.0928396,46.5082447],[-114.0928638,46.5082448],[-114.0928632,46.5082947],[-114.0929464,46.5082951]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000736", "20046251-18d0-4cac-af32-410c897929e4"
EAVE, RIDGE = 5.5, 8.1
def block(B, x0,x1,y0,y1,eave):
    B.c = ((x0+x1)/2,(y0+y1)/2)
    B.box("wall", x0,x1,y0,y1, 0.45, eave)                 # clapboard above stone foundation
    B.box("trim", x0-0.07,x1+0.07,y0-0.07,y1+0.07, 0, 0.5) # rubble stone foundation/water table
    # corner boards
    for (cx,cy) in [(x0,y0),(x0,y1),(x1,y0),(x1,y1)]:
        B.box("trim", cx-0.09,cx+0.09,cy-0.09,cy+0.09, 0.5, eave)
    return {"E":([x1,y0],[x1,y1]),"W":([x0,y1],[x0,y0]),"N":([x1,y1],[x0,y1]),"S":([x0,y0],[x1,y0]),
            "x0":x0,"x1":x1,"y0":y0,"y1":y1}
def barge(B, seg, t0=0.06, t1=0.94, h=5.62):
    # spindle/scrollwork bargeboard suggestion: dentil row under gable eave line
    n = 16
    for i in range(n):
        B.rect(seg[0],seg[1],t0+(t1-t0)*(i+0.5)/n,0.13,h,h+0.3,mat="trim",trim=False,mullions=0)
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # North 2-story addition (16x18ft): x -3.85..2.55, y 4.6..9.45, ridge N-S
    NA = block(B,-3.85,2.55,4.6,9.45,EAVE)
    B.gable(-3.85,2.55,4.6,9.45,EAVE,RIDGE,axis="y",over=0.38)
    # Main east-facing gable 2-story: x -3.85..4.35, y -1.6..4.6, ridge E-W
    MN = block(B,-3.85,4.35,-1.6,4.6,EAVE)
    B.gable(-3.85,4.35,-1.6,4.6,EAVE,RIDGE,axis="x",over=0.38)
    # South 1-story wing: x -3.85..3.1, y -8.5..-1.6, ridge N-S, lower
    SW = block(B,-3.85,3.1,-8.5,-1.6,3.15)
    B.gable(-3.85,3.1,-8.5,-1.6,3.15,5.15,axis="y",over=0.38)
    # frieze strips at eaves
    for blk,e in [(NA,EAVE),(MN,EAVE),(SW,3.15)]:
        B.c=((blk["x0"]+blk["x1"])/2,(blk["y0"]+blk["y1"])/2)
        for k in "EWNS": B.strip(blk[k][0],blk[k][1],e-0.32,e,"trim",0.07)
    # --- North elevation: cottage window centred ground, single upper, bargeboard
    B.c=(-0.65,7.0)
    B.rect(NA["N"][0],NA["N"][1],0.5,1.5,1.05,2.75,mullions=1)                 # cottage window
    B.rect(NA["N"][0],NA["N"][1],0.5,1.5,2.82,3.3,mat="accent",trim=True,mullions=3)  # leaded transom
    B.rect(NA["N"][0],NA["N"][1],0.5,0.95,3.85,5.25,mullions=0)                # 2/2 upper
    B.disc(NA["N"][0],NA["N"][1],0.5,0.42,6.55,"trim",0.09,seg=10)             # attic vent
    barge(B,NA["N"],h=5.55)
    # --- East facade main gable: paired windows ground+upper, bargeboard
    B.c=(0.25,1.5)
    for t in (0.36,0.64):
        B.rect(MN["E"][0],MN["E"][1],t,0.95,1.15,2.95,mullions=0)
        B.rect(MN["E"][0],MN["E"][1],t,0.95,3.8,5.2,mullions=0)
    B.disc(MN["E"][0],MN["E"][1],0.5,0.42,6.55,"trim",0.09,seg=10)
    barge(B,MN["E"],h=5.55)
    # main entrance east, south part of main block beside porch ell
    B.door(MN["E"][0],MN["E"][1],0.14,w=1.05,h0=0.55,h1=2.75,transom=True)
    # --- Porch in NE ell: east of north addition (x2.55..4.35), y 3.4..9.45 wrap north-east
    # deck + stone base, hipped roof, turned posts, stick balustrade, spindle frieze
    B.box("trim",2.55,4.5,3.4,9.6,0,0.55)
    B.hip(2.45,4.62,3.3,9.72,3.25,4.25,inset=0.85,mat="roof",over=0.05)
    posts=[(4.35,3.65),(4.35,5.6),(4.35,7.55),(4.35,9.35),(3.35,9.35)]
    for (x,y) in posts:
        B.column(x,y,0.55,3.25,r=0.09)
        B.box("trim",x-0.16,x+0.16,y-0.16,y+0.16,2.78,3.22)   # bracket block
    # balustrade rails + sticks east + north
    B.box("trim",4.28,4.42,3.65,9.35,1.32,1.45); B.box("trim",4.28,4.42,3.65,9.35,0.62,0.72)
    for i in range(26):
        y=3.8+i*0.215; B.box("trim",4.31,4.39,y,y+0.05,0.72,1.32)
    B.box("trim",2.7,4.35,9.28,9.42,1.32,1.45)
    for i in range(7):
        x=2.85+i*0.22; B.box("trim",x,x+0.05,9.31,9.39,0.72,1.32)
    # spindle frieze under porch eave east
    for i in range(24):
        y=3.55+i*0.25; B.box("trim",4.42,4.5,y,y+0.06,2.82,3.2)
    B.steps([4.5,3.4],[4.5,9.6],0.06,w=1.6,top=0.55,n=3)
    # windows behind porch on east face of north addition
    B.c=(-0.65,7.0)
    for t in (0.3,0.7):
        B.rect(NA["E"][0],NA["E"][1],t,0.95,1.15,2.95,mullions=0)
        B.rect(NA["E"][0],NA["E"][1],t,0.95,3.8,5.2,mullions=0)
    # --- South wing east: large windows + door (photo p.3 low wing)
    B.c=(-0.4,-5.0)
    for t in (0.22,0.48,0.74):
        B.rect(SW["E"][0],SW["E"][1],t,1.15,1.0,2.7,mullions=1)
    B.door(SW["E"][0],SW["E"][1],0.92,w=0.95,h0=0.5,h1=2.6,transom=False)
    # south gable end
    B.rect(SW["S"][0],SW["S"][1],0.5,0.95,1.15,2.75,mullions=0)
    B.disc(SW["S"][0],SW["S"][1],0.5,0.38,3.95,"trim",0.09,seg=10)
    barge(B,SW["S"],h=3.2)
    # --- West elevation: regular 2/2 singles/pairs, rear door
    for blk,ts,hs in [(NA,(0.3,0.7),((1.15,2.95),(3.8,5.2))),(MN,(0.3,0.7),((1.15,2.95),(3.8,5.2))),(SW,(0.35,0.7),((1.1,2.7),))]:
        B.c=((blk["x0"]+blk["x1"])/2,(blk["y0"]+blk["y1"])/2)
        for t in ts:
            for (h0,h1) in hs: B.rect(blk["W"][0],blk["W"][1],t,0.95,h0,h1,mullions=0)
    B.c=(0.25,1.5); B.door(MN["W"][0],MN["W"][1],0.5,w=1.0,h0=0.5,h1=2.65,transom=False)
    # south face of main / north face upper windows (side gable slopes)
    B.c=(0.25,1.5)
    for t in (0.35,0.7): B.rect(MN["S"][0],MN["S"][1],t,0.95,3.8,5.2,mullions=0)
    # chimney at main ridge west
    B.chimney(-2.6,1.5,7.4,8.85,w=0.65,mat="wall")
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Emhoff House",GERS,B,
      [0.93,0.91,0.86,1],[0.36,0.33,0.30,1],[0.17,0.21,0.26,1],EAVE,RIDGE,
      "Manual bespoke from S7 + Photos pp.1,3 viewed. White clapboard gabled-ell, intersecting steep gables eave 5.5m ridge 8.1m by photo proportion (Overture ML 4.78m/manifest 6.89m superseded, flagged), bargeboard, NE hipped porch in ell with turned posts/balustrade/spindle frieze, cottage leaded window north, 1-story south wing, stone foundation. Footprint 8.3x18m NE notch used as porch ell; contributing rear garage not in footprint/not modeled; photo caption cardinals conflict with text, flagged. No generator, no photo textures.",
      texture="clapboard")
