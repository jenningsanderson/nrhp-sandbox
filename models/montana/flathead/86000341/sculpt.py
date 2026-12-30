#!/usr/bin/env python3
"""MANUAL bespoke: Fielding Snowshoe Patrol Cabin (86000341), Glacier NP, 1936.
Read nomination architectural description + 1993 interior addendum + Photos
p.1 (caption p.2, Aug 1982; pp.3-6 interior/pit toilet, not exterior form).
Evidence: one-story rectangular 25ft N/S x 16ft E/W (7.62x4.88m) frame
gable-roofed cabin, wood shingles, partially visible rock alignment
foundation, dimensional rafters, metal stove pipe in roof, wide lapboard
walls with corner boards, solid wood barricaded windows centred on east,
north and west walls, gabled enclosure to south with east/west walls open
to south joining cabin north, enclosure roof peak lower than cabin supported
on wood poles, wood steps to centred south-facing solid wood entry, no
foundation apparent below north/west walls. Photo p.1: open south enclosure
in shadow foreground, main gable roof behind with wide eaves, east lapboard
wall with barricaded window, stove pipe near north end, woodpile in
enclosure. Principal facade = south gable/entry through enclosure.
FOOTPRINT FLAG: Overture polygon 5.38x6.10m is wider E/W and shorter N/S
than text 4.88x7.62m and does not clearly include south enclosure; sculpted
to text dimensions centred on footprint, enclosure projecting south beyond
polygon - evidence form over polygon. Heights: eave 2.7m ridge 4.35m by
photo proportion (manifest area-default 3.0/4.2m close). Interior addendum
(five-panel door, aquamarine interior) not modeled exteriorly."""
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
 {'gersId':'58493e7a-24c8-44d9-a18d-0b713b9119ff','version':1,
  'outline':[[-113.457006,48.2864501],[-113.4570086,48.2865039],[-113.4570786,48.2865024],[-113.457076,48.2864487],[-113.457006,48.2864501]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000341", "58493e7a-24c8-44d9-a18d-0b713b9119ff"
EAVE, RIDGE = 2.7, 4.35
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    # Cabin body text dims: x -2.44..2.44 (16ft), y -2.0..5.62 (25ft, shifted north so enclosure south)
    x0,x1,y0,y1=-2.44,2.44,-2.0,5.62
    B.c=(0,1.81)
    B.box("wall",x0,x1,y0,y1,0.25,EAVE)                       # wide lapboard walls
    # rock alignment foundation (partial, south/east visible)
    B.box("trim",x0-0.1,x1+0.1,y0-0.1,y0+0.35,0,0.32)
    B.box("trim",x1-0.25,x1+0.1,y0,y1,0,0.28)
    for i in range(9):                                        # individual rocks south
        x=x0+0.3+i*0.55; B.box("trim",x,x+0.42,y0-0.22,y0+0.05,0,0.3)
    # corner boards
    for (cx,cy) in [(x0,y0),(x0,y1),(x1,y0),(x1,y1)]:
        B.box("trim",cx-0.1,cx+0.1,cy-0.1,cy+0.1,0.25,EAVE)
    # gable roof ridge N-S, wide eaves, dimensional rafter tails
    B.gable(x0,x1,y0,y1,EAVE,RIDGE,axis="y",over=0.55)
    for side in (x0-0.5,x1+0.5):
        for i in range(11):
            y=y0+0.35+i*0.72; B.box("trim",side-0.07,side+0.07,y,y+0.12,EAVE-0.22,EAVE-0.05)
    # barricaded solid-wood windows centred E, N, W walls: boarded panels w/ cross battens
    faces={"E":([x1,y0],[x1,y1]),"W":([x0,y1],[x0,y0]),"N":([x1,y1],[x0,y1])}
    for k,seg in faces.items():
        B.c=(0,1.81)
        # boarded window: trim frame + wall-mat boards + horizontal battens (accent gaps)
        B.rect(seg[0],seg[1],0.5,0.95,1.25,2.25,mat="wall",trim=True,mullions=0)
        for h in (1.45,1.75,2.05):
            B.rect(seg[0],seg[1],0.5,0.95,h,h+0.09,mat="trim",trim=False,mullions=0)
        B.rect(seg[0],seg[1],0.5,0.09,1.25,2.25,mat="accent",trim=False,mullions=0)
    # south entry: solid wood door centred, inside enclosure
    S=([x0,y0],[x1,y0]); B.c=(0,1.81)
    B.rect(S[0],S[1],0.5,1.1,0.3,2.42,mat="trim",trim=False,mullions=0)
    B.rect(S[0],S[1],0.5,0.95,0.35,2.35,mat="wall",trim=False,mullions=0)  # solid wood door
    for h in (0.85,1.55):  # door battens
        B.rect(S[0],S[1],0.5,0.95,h,h+0.1,mat="trim",trim=False,mullions=0)
    # --- South gabled enclosure: y -5.1..-2.0, side walls, open south, poles, lower peak
    ex0,ex1,ey0,ey1=-2.2,2.2,-5.1,-2.0
    # side walls (east/west) partial height under enclosure roof
    B.box("wall",ex1-0.12,ex1,ey0,ey1,0.15,1.95)
    B.box("wall",ex0,ex0+0.12,ey0,ey1,0.15,1.95)
    # enclosure gable roof ridge N-S lower peak 3.55, wide overhang south
    B.roof_quad("roof",([ex1+0.45,ey0-0.45],2.25),([ex1+0.45,ey1+0.1],2.5),([0,ey1+0.1],3.65),([0,ey0-0.45],3.4))
    B.roof_quad("roof",([0,ey0-0.45],3.4),([0,ey1+0.1],3.65),([ex0-0.45,ey1+0.1],2.5),([ex0-0.45,ey0-0.45],2.25))
    # open south gable: barge boards only (no infill) + king post
    B.box("trim",-0.07,0.07,ey0-0.42,ey0-0.3,2.05,3.38)
    # support poles at open south corners + mid
    for (x,y) in [(ex0+0.12,ey0+0.1),(ex1-0.12,ey0+0.1)]:
        B.column(x,y,0,2.3,r=0.09,mat="trim",square=True)
    # wood steps to entry inside enclosure
    B.steps(S[0],S[1],0.5,w=1.5,top=0.35,n=2)
    # woodpile hint in enclosure east side (photo) - stacked logs as trim boxes
    for r in range(3):
        for i in range(4):
            B.box("trim",1.25,2.05,ey0+0.45+i*0.34,ey0+0.72+i*0.34,0.12+r*0.3,0.38+r*0.3)
    # metal stove pipe near north end through roof east slope
    B.box("accent",0.75,0.95,4.55,4.75,3.6,4.95)
    B.box("accent",0.68,1.02,4.48,4.82,4.95,5.08)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Fielding Snowshoe Patrol Cabin",GERS,B,
      [0.56,0.47,0.37,1],[0.40,0.34,0.28,1],[0.22,0.19,0.16,1],EAVE,RIDGE,
      "Manual bespoke from nomination description + Photos p.1 viewed. Frame lapboard cabin 7.62x4.88m per text (25x16ft), gable wood-shingle roof eave 2.7m ridge 4.35m, barricaded windows E/N/W, rock foundation, open south gabled enclosure on poles with lower peak, wood steps, stove pipe. Footprint 5.38x6.10m conflicts with text dims and excludes enclosure - evidence form sculpted, flagged. No generator, no photo textures.",
      texture="clapboard")
