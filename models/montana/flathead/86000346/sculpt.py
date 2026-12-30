#!/usr/bin/env python3
"""MANUAL bespoke: Huckleberry Fire Outlook/Lookout (86000346), Glacier NP, 1933.
Read architectural description + 1995 interior addendum + Photos pp.1,3,5
(p.1 exterior 1982, pp.3/5 interior). Evidence: two-story square 14x14ft
(4.27m) frame, 1x10 lapboard, pyramidal hip roof rolled asphalt, rubble-
stone/concrete pad, lower level solid w/ single board-and-batten entry,
upper reached by 2x8 plank stairway, double-pane windows + catwalk wrap
four sides of upper level; standard 14x14 house on 10-ft tower w/ catwalk;
large multi-light awning windows dominate all elevations, pairs of large
two-light windows. Photo p.1: enclosed solid lower story (not open legs),
door front, small square window side, glazed cab, catwalk railing, external
stair at left descending from catwalk, broad-eaved low pyramidal roof,
lightning rod. Heights from text: tower/lower 10ft=3.05m, cab to eave
5.65m, roof top 6.75m (manifest total 6.74 area-default agrees).
FOOTPRINT FLAG: Overture 5.4x6.18m rectangle vs text 4.27m square -
footprint evidently includes catwalk/stair and is not square; cab/lower
sculpted 4.27m square centered, catwalk to 5.67m square."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from manual_lib import Builder,footprint,write_model,P
import footprints
FOOTPRINTS=[
 {'gersId':'a2b9762e-e73d-43e0-8e31-a273f5e84bb7','version':1,
  'outline':[[-114.1345202,48.6004459],[-114.1345199,48.60039],[-114.1344466,48.6003902],[-114.1344469,48.6004461],[-114.1345202,48.6004459]]},
]
footprints.use(FOOTPRINTS)
REF,GERS="86000346","a2b9762e-e73d-43e0-8e31-a273f5e84bb7"
EAVE,TOP=5.65,6.75; H=2.135  # half of 14ft
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    faces={"south":([-H,-H],[H,-H]),"east":([H,-H],[H,H]),"north":([H,H],[-H,H]),"west":([-H,H],[-H,-H])}
    for seg in faces.values():
        B.wall(seg[0],seg[1],3.05,"wall"); B.strip(seg[0],seg[1],0,0.42,"trim",0.07)  # rubble/concrete pad
        B.wall(seg[0],seg[1],EAVE,"wall",h0=3.05)  # cab wall (mostly glazed below)
        B.strip(seg[0],seg[1],3.05,3.5,"wall",0.04)   # cab sill band
        B.strip(seg[0],seg[1],5.38,EAVE,"wall",0.05)  # header band
    # glazed cab: paired large two-light windows each side (west has door)
    for name,seg in faces.items():
        if name=="west":
            B.door(seg[0],seg[1],0.5,w=0.92,h0=3.12,h1=5.32,transom=False)
            for tt in (0.17,0.83): B.rect(seg[0],seg[1],tt,1.05,3.55,5.35,mullions=0)
        else:
            for tt in (0.27,0.73): B.rect(seg[0],seg[1],tt,1.72,3.55,5.35,mullions=1)
    # lower level: board-and-batten door south, small windows E/N/W
    B.door(faces["south"][0],faces["south"][1],0.38,w=0.92,h0=0.08,h1=2.25,transom=False)
    for name in ("east","north","west"):
        seg=faces[name]; B.rect(seg[0],seg[1],0.62,0.68,1.55,2.25,mullions=0)
    for x in (-0.85,-0.55,-0.25): pass
    # catwalk platform + railing four sides
    B.box("wall",-2.84,-2.84+5.68,-2.84,2.84,2.94,3.08)
    B.box("wall",-H,H,-H,H,3.0,3.12)  # cab floor cover center
    for i in range(13):
        t=-2.78+i*(5.56/12)
        for x,y in [(t,-2.78),(t,2.78),(-2.78,t),(2.78,t)]: B.column(x,y,3.08,4.02,r=0.04,square=True,mat="accent")
    for (x0,x1,y0,y1) in [(-2.84,2.84,-2.84,-2.72),(-2.84,2.84,2.72,2.84),(-2.84,-2.72,-2.84,2.84),(2.72,2.84,-2.84,2.84)]:
        B.box("accent",x0,x1,y0,y1,3.94,4.04); B.box("accent",x0,x1,y0,y1,3.52,3.60)
    # external plank stair along south face descending west from catwalk (photo left)
    for i in range(11):
        x=-2.55-i*0.34; h=2.92-i*0.27
        B.box("wall",x-0.36,x,-3.62,-2.86,max(0,h-0.34),h)
    for i in range(11):  # sloped stringer + handrail segments following treads
        x=-2.55-i*0.34; h=2.92-i*0.27
        B.box("accent",x-0.36,x,-3.66,-3.58,h-0.28,h-0.16)
        B.box("accent",x-0.36,x,-3.66,-3.58,h+0.82,h+0.92)
        if i%3==0: B.column(x-0.18,-3.62,h, h+0.88,r=0.035,square=True,mat="accent")
    # pyramidal hip roof, broad eaves
    B.hip(-H,H,-H,H,EAVE,TOP,inset=2.35,over=0.55)
    g.cylinder("accent",[0,TOP-0.1,0],0.025,1.5,segments=6)  # lightning rod (photo)
    B.chimney(1.15,1.15,5.9,6.85,w=0.34,mat="accent")  # stove flue (interior photo)
    return B
if __name__=="__main__":
    B=build(); write_model(REF,"Huckleberry Fire Outlook",GERS,B,
      [0.45,0.36,0.27,1],[0.27,0.26,0.25,1],[0.18,0.22,0.26,1],EAVE,TOP,
      "Manual bespoke from description+addendum+Photos pp.1,3,5 viewed. 14x14ft lapboard lookout: solid lower story on 10ft tower, board-and-batten door, glazed cab paired two-light windows all sides, wraparound catwalk+railing, external plank stair, pyramidal rolled-asphalt hip roof. Eave 5.65/top 6.75 from 10ft tower text. Footprint 5.4x6.18 rectangle vs 4.27m square text - flagged. No generator, no photo textures.",texture="clapboard")
