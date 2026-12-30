#!/usr/bin/env python3
"""MANUAL bespoke: Apgar Fire Lookout (86003695), 1930.
Read S7+addendum, viewed Photos p.1 (caption p.2, 1982). Evidence: two-story
square frame, 196 sf/story (14x14 ft), asphalt-shingle pyramidal hip roof,
concrete/stone foundation, lapboard siding, lower solid walls with entry,
upper double-pane/multi-light awning windows on four sides, frame catwalk
around upper level, 14x14 house on 10-ft tower. Photo: dark shingled lower
enclosure inset between corner posts, diagonal stair to catwalk landing,
railed catwalk, glazed cab ribbon, broad eaves. Antenna masts excluded.
Footprint 4.81x4.96m fits catwalk; cab modeled 4.27m. Stair face orientation
not captioned - placed south, flagged. Eave 5.65m, peak 6.95m estimated
from 10ft tower+cab+roof."""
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
 {'gersId':'aa05111a-103d-46ff-94c2-7f50cfb70e3b','version':1,
  'outline':[[-114.0208803,48.5181146],[-114.0208813,48.5180703],[-114.0208171,48.5180697],[-114.0208161,48.518114],[-114.0208803,48.5181146]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86003695", "aa05111a-103d-46ff-94c2-7f50cfb70e3b"
H=2.135; DECK=3.05; EAVE=5.65; TOP=6.95
def beam(B,a,b,r=0.06,mat="wall"):
    import numpy as np
    a=np.array(a,float); b=np.array(b,float); d=b-a; d/=np.linalg.norm(d)
    u=np.cross(d,[0,0,1])
    if np.linalg.norm(u)<.1: u=np.cross(d,[0,1,0])
    u/=np.linalg.norm(u); v=np.cross(d,u)
    cs=[a+u*r+v*r,a-u*r+v*r,a-u*r-v*r,a+u*r-v*r]; ds=[b+u*r+v*r,b-u*r+v*r,b-u*r-v*r,b+u*r-v*r]
    for i in range(4):
        j=(i+1)%4
        B.g.quad(mat,P([cs[i][0],cs[i][1]],cs[i][2]),P([cs[j][0],cs[j][1]],cs[j][2]),
                 P([ds[j][0],ds[j][1]],ds[j][2]),P([ds[i][0],ds[i][1]],ds[i][2]))
def build():
    pts,_=footprint(GERS); B=Builder(pts)
    # foundation plinth + inset solid lower story (dark lapboard/shingle in photo)
    B.box("trim",-2.05,2.05,-2.05,2.05,0,0.35)
    lo=1.62
    faces_lo={"n":([-lo,lo],[lo,lo]),"e":([lo,lo],[lo,-lo]),"s":([lo,-lo],[-lo,-lo]),"w":([-lo,-lo],[-lo,lo])}
    for a,b in faces_lo.values(): B.wall(a,b,DECK,"wall",0.25,0)
    a,b=faces_lo["s"]; B.door(a,b,0.5,w=0.9,h0=0.3,h1=2.35,transom=False)
    a,b=faces_lo["e"]; B.rect(a,b,0.5,0.7,1.5,2.3,mullions=1)
    # corner tower posts + diagonal braces to catwalk
    for sx in (-1,1):
        for sy in (-1,1):
            B.box("wall",sx*2.25-0.11,sx*2.25+0.11,sy*2.25-0.11,sy*2.25+0.11,0,DECK+0.1)
            beam(B,[sx*2.25,sy*2.25,0.5],[sx*1.2,sy*2.25,DECK-0.15],0.055)
            beam(B,[sx*2.25,sy*2.25,0.5],[sx*2.25,sy*1.2,DECK-0.15],0.055)
    # catwalk deck (footprint-sized) + railing
    B.box("roof",-2.48,2.48,-2.48,2.48,DECK-0.12,DECK)
    for sx,sy,ex,ey in [(-2.42,2.42,2.42,2.42),(2.42,2.42,2.42,-2.42),(2.42,-2.42,-2.42,-2.42),(-2.42,-2.42,-2.42,2.42)]:
        beam(B,[sx,sy,DECK+0.95],[ex,ey,DECK+0.95],0.045,"trim")
        beam(B,[sx,sy,DECK+0.5],[ex,ey,DECK+0.5],0.035,"trim")
        for i in range(7):
            t=i/6; x=sx+(ex-sx)*t; y=sy+(ey-sy)*t
            B.box("trim",x-0.035,x+0.035,y-0.035,y+0.035,DECK,DECK+0.95)
    # cab: lower panel, window ribbon all sides, header
    faces={"n":([-H,H],[H,H]),"e":([H,H],[H,-H]),"s":([H,-H],[-H,-H]),"w":([-H,-H],[-H,H])}
    for a,b in faces.values():
        B.wall(a,b,EAVE,"wall",DECK,0)
        B.strip(a,b,DECK,3.72,"wall",0.03)
        B.strip(a,b,5.32,EAVE,"trim",0.05)
        for t in (0.16,0.38,0.62,0.84):  # multi-light awning ribbon, 4/side
            B.rect(a,b,t,0.82,3.78,5.28,mullions=1)
            B.rect(a,b,t,0.82,4.5,4.57,mat="trim",trim=False,mullions=0)
    a,b=faces["s"]; B.door(a,b,0.5,w=0.85,h0=DECK,h1=5.25,transom=False)  # cab door to catwalk/stair
    # pyramidal asphalt hip roof, broad eaves
    B.hip(-H,H,-H,H,EAVE,TOP,inset=2.45,mat="roof",over=0.42)
    B.g.cylinder("accent",[0,TOP-0.03,0],0.14,0.12,segments=8)
    # external stair: south side, ground west -> catwalk landing east (photo diagonal)
    for i in range(11):
        x=-2.9+i*0.42; h=0.28+i*0.27
        B.box("trim",x-0.21,x+0.21,-3.25,-2.45,h-0.09,h)
    beam(B,[-3.1,-3.28,1.05],[1.45,-3.28,DECK+0.95],0.04,"trim")
    beam(B,[-3.1,-2.5,0.15],[1.45,-2.5,DECK-0.1],0.06,"wall")
    beam(B,[-3.1,-3.2,0.15],[1.45,-3.2,DECK-0.1],0.06,"wall")
    B.box("wall",-3.05,-2.9,-3.3,-3.15,0,1.05); B.box("wall",1.3,1.45,-3.3,-3.15,0,DECK+0.9)
    return B
if __name__=="__main__":
    write_model(REF,"Apgar Fire Lookout",GERS,build(),
      [0.45,0.38,0.30,1],[0.30,0.29,0.28,1],[0.16,0.20,0.23,1],EAVE,TOP,
      "Manual bespoke from S7+addendum+Photos p.1. 14x14ft cab on 10ft tower, inset solid lower story, railed catwalk (footprint-sized), multi-light ribbon 4/side, pyramidal asphalt roof, external stair (face orientation inferred, flagged). Eave 5.65/peak 6.95m estimated. Antennas excluded. No generator/photo textures.",
      texture="clapboard")
