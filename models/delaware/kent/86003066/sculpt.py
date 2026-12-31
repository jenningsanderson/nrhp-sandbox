#!/usr/bin/env python3
"""Clayton Railroad Station (Bassett St., Clayton).
Clayton Railroad Station (Bassett St., Clayton), c.1855. Evidence: NPS Text Sec.7 + Photos 1,3,5 viewed (1885 bird's-eye; track facade Photo 3; street facade Photo 5). Five-bay 1-story brick Italianate depot, low hip roof extending about three feet forming overhang, three metal roof vents, pressed brick stretcher bond, all windows/doors arched with hood moulds and fanlights, originally double doors (now single), 6/6 sash, two original ridge chimneys with decorative tops, shallow eave brackets removed, south passenger shed removed, brick sidewalk. MATCH: top candidate chosen, exact Overture name, score 88.9, dist 1.1 m, area 235.3 m2, clean 20.6x11.2 m rectangle = depot with overhang. Larger candidates east/north are neighbouring buildings, rejected. Anchor unverified. Station signage not modelled (lettering).
Frame u at -68.1 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86003066"; NAME="Clayton Railroad Station"; GERS="609a278a-7d4c-47d3-bb36-d422eb9abe54"
ANG=-68.1; EAVE=3.9; TOTAL=5.9
WALL=[0.52,0.3,0.24,1]; ROOF=[0.32,0.31,0.3,1]; ACCENT=[0.14,0.16,0.19,1]; TEXTURE="brick"
ANCHOR=(-75.6329478, 39.2912065)
FOOTPRINTS=[
 {'gersId': '609a278a-7d4c-47d3-bb36-d422eb9abe54', 'version': 2, 'outline': [[-75.6329319, 39.2913119], [-75.6330543, 39.2912734], [-75.6329637, 39.2911011], [-75.6328413, 39.2911396], [-75.6329319, 39.2913119]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000017c6ccf481e852c0c2b755b549a54340e6c52ef683e852c0ed985f7248a5434088c32d7a82e852c0312a04cd42a54340b8c3cb7880e852c00749fa0f44a5434017c6ccf481e852c0c2b755b549a54340",-75.6329478,39.2912065)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-10.3,10.3,-5.6,5.6,0,0.3,mat='trim')  # brick sidewalk/plinth to footprint edge
    s.walls(-9.6,9.6,-4.9,4.9,0,3.9)  # 1-story depot, u along tracks/street
    s.roof_hip(-9.6,9.6,-4.9,4.9,3.9,5.7,inset=4.6,over=0.95)  # low hip, ~3 ft overhang
def openings(s):
    W=lambda seg,ts,w,h0,h1: [s.win(seg,t,w,h0,h1,"arch") for t in ts]
    for v,flip in ((-4.9,False),(4.9,True)):  # track + street facades: win-door-win-door-win
        seg=((9.6,v),(-9.6,v)) if flip else ((-9.6,v),(9.6,v))
        W(seg,[0.12,0.5,0.88],1.05,0.85,3.25)
        for t in (0.31,0.69): s.win(seg,t,1.25,0.15,3.35,"arch")  # arched doors w/ fanlights
    for u in (-9.6,9.6):  # ends: arched door + window (Photos 3,5)
        W(((u,-4.9),(u,4.9)),[0.32],1.05,0.85,3.25); s.win(((u,-4.9),(u,4.9)),0.68,1.25,0.15,3.35,"arch")
def refine(s):
    s.band(-9.6,9.6,-4.9,4.9,3.5,3.88,mat='trim',off=0.14)  # deep eave fascia/cornice
    s.band(-9.6,9.6,-4.9,4.9,0.3,0.62,mat='trim',off=0.07)
    for u in (-4.2,4.2): s.chimney(u,0,5.0,5.95,w=0.55)  # ridge chimneys/vents
    s.cyl(0,0,0.16,5.55,6.05,mat='accent')  # centre metal vent
    s.brackets(((-9.6,-4.9),(9.6,-4.9)),3.5,n=16); s.brackets(((9.6,4.9),(-9.6,4.9)),3.5,n=16)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9 m, low hip ridge 5.7 m, vents/chimneys 5.9 m from Photos 3,5 (1-story, ~3 ft roof overhang). Overture height 3.83 m matches eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
