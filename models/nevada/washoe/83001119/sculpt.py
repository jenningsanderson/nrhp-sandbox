#!/usr/bin/env python3
"""Levy House (111-121 California Ave., Reno).
Evidence: 1906 two-story wood-frame Classical/Colonial Revival, narrow clapboard, almost square, shallow angled side bays, hipped roof gabled dormers, bracketed eaves/dentil, two-story south entrance porch tall Ionic columns grouped by threes, pediment louvred oval vent, balcony turned balusters (Section 7; photo southeast elevation).
MATCH: ACCEPT top by distance: 17.1 m, 262 m2.
Frame u at 12 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 3 of 3 (1 massing, 2 openings/features, 3 materials candidate)."""
import math, sys
from pathlib import Path
REF="83001119"; NAME="Levy House"; GERS="c1372b91-3006-4a09-9ef9-c5496a044e86"
ANG=12; EAVE=6.6; TOTAL=9.4
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-119.8125381125, 39.520388825)
FOOTPRINTS=[
 {'gersId': 'c1372b91-3006-4a09-9ef9-c5496a044e86', 'version': 3, 'outline': [[-119.8124309, 39.5203839], [-119.8124654, 39.5205016], [-119.8126665, 39.5204664], [-119.812632, 39.5203488], [-119.8125761, 39.5203585], [-119.812568, 39.5203309], [-119.8124789, 39.5203464], [-119.8124871, 39.5203741], [-119.8124309, 39.5203839]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a1702cdefef35dc0b6ee8bf09bc243406b88e06efff35dc002c2e2cb9fc2434082035aba02f45dc05b559ba49ec24340b7eba52902f45dc0a5411bca9ac24340b8c02f3f01f45dc00ad9791b9bc24340ac71361d01f45dc0934cf3339ac243402a0c80a7fff35dc0b14bf9b59ac2434000bbe4c9fff35dc0bc97569e9bc24340a1702cdefef35dc0b6ee8bf09bc24340",-119.8125381125,39.520388825)
T,_th=uv_transform(ANG)
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Columns grouped 3+3 with capitals, entablature/pediment/oval vent, angled side bays, dense balcony balusters, dark glass, dormers clear of pediment.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    s.box(-8.71,8.61,-5.48,10.65,0,.45,mat='trim')
    s.walls(-8.46,8.36,-5.23,10.4,.45,6.6); s.roof_hip(-8.46,8.36,-5.23,10.4,6.6,9.4,inset=4.38,over=.55)  # bracketed eaves
    s.brackets(((-8.46,-5.23),(8.36,-5.23)),6.55,n=14)  # dentil/bracket course
    for sx in (-1,1):  # shallow angled side bays
        cx=sx*8.46; s.prism([(cx,-1),(cx+sx*1.1,.5),(cx+sx*1.1,4.5),(cx,6)],.45,6.2,mat='wall')
        W((cx+sx*1.1,.5),(cx+sx*1.1,4.5),[.3,.7],.9,1.2,3.2); W((cx+sx*1.1,.5),(cx+sx*1.1,4.5),[.3,.7],.9,4.4,6.0)
    for t in (.12,.88):
        W((-8.46,-5.23),(8.36,-5.23),[t],1.4,.9,2.97); W((-8.46,-5.23),(8.36,-5.23),[t],1.4,4.39,6.05)
    W((-8.46,-5.23),(8.36,-5.23),[.5],1.8,.45,3.1,'door'); W((-8.46,-5.23),(8.36,-5.23),[.38,.62],1.2,4.39,6.05)
    for seg in [((8.36,10.4),(-8.46,10.4))]:
        W(seg[0],seg[1],[.2,.5,.8],1.3,.9,2.97); W(seg[0],seg[1],[.2,.5,.8],1.3,4.39,6.05)
    for u in (-5.6,-4.7,-3.8,3.7,4.6,5.5):  # tall Ionic columns grouped by threes
        s.column(u,-7.83,.45,6.1,.2); s.box(u-.3,u+.3,-8.13,-7.53,5.8,6.1,mat='trim')
    s.box(-6.4,6.3,-8.2,-5.0,6.1,6.55,mat='trim')  # entablature
    s.roof_gable(-6.4,6.3,-8.2,-5.0,6.55,7.9,axis='v',over=.25)  # pediment
    W((-6.4,-8.2),(6.3,-8.2),[.5],1.1,6.7,7.5,'disc')  # louvred oval vent
    s.box(-3.42,3.31,-7.9,-5.23,3.35,3.55,mat='trim'); s.rail(((-3.42,-7.9),(3.31,-7.9)),3.55,4.35,n=16)  # balcony, turned balusters
    s.box(-6.4,6.3,-8.2,-5.23,0,.45,mat='trim'); s.steps(((-6.4,-8.2),(6.3,-8.2)),.5,w=5,top=.45,n=4)
    for u in (-6.5,6.5): s.dormer(u,-4.53,'S',5.9,w=1.15,h=1.35,depth=1.5)  # gabled dormers clear of pediment

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6 m, total 9.4 m from Section 7 story count/dimensions + photo proportion; Overture height 8.968478202819824 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[3.5, 3, 3, 3, 3.5],"stage":5}))
if __name__=="__main__":
    main()
