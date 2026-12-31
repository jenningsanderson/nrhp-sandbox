#!/usr/bin/env python3
"""Hotel Love (95001407), 200 W. Main St., Purcell.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1896 three-story red-brick Italianate Hotel Love with 1909 west addition giving L-shaped facade; original 125x48 ft, addition 50x27 ft; shed-roofed second-story wood balcony with spindled columns/frieze/railing across original front, machicolated/corbelled brick parapet, segmental-arched windows, five bays front upper floors, east elevation twelve bays with pilasters and tower-like corner/midpoint caps, stone sills/cornice/coping. Photos 1-2 viewed.
MATCH: Chosen 759.3 m2 L-shaped OSM footprint (19.9 m, score 20.1) over nearer 280-327 m2 N-S strip fragments (15-16 m): nomination original+addition = ~682 m2 in L plan, which only this candidate approximates; strips are building parts. Footprint likely merged/oversize by ~11%, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 23.8m at -3.52deg, v depth 47.48m, front facade at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="95001407"; NAME="Hotel Love"; GERS="85734b38-1b25-4c83-8a4f-59d0e3f01964"
ANG=-3.52; EAVE=11.0; TOTAL=12.1; W=23.8; D=47.48
WALL=[0.56, 0.26, 0.19, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.15, 0.13, 0.12, 1]; TEXTURE="brick"
ANCHOR=(-97.36140726666667,35.01184438666667)
FOOTPRINTS=[
 {'gersId': '85734b38-1b25-4c83-8a4f-59d0e3f01964', 'version': 1, 'outline': [[-97.3614085, 35.0120778], [-97.361501, 35.01208], [-97.3615158, 35.0119438], [-97.3615298, 35.0117588], [-97.3614514, 35.0117555], [-97.3614386, 35.0119345], [-97.3613662, 35.0119306], [-97.3613817, 35.0117055], [-97.3614293, 35.0117071], [-97.3614333, 35.0116489], [-97.3613622, 35.0116451], [-97.3613582, 35.0117], [-97.361273, 35.0116956], [-97.3612475, 35.0120377], [-97.3614125, 35.0120449], [-97.3614085, 35.0120778]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000010000000c5ff1d51215758c0fa00eec38b8141402a1e17d5225758c0c47762d68b814140307f2a13235758c0ea31db5f87814140e2e1e24d235758c059b8f64f81814140fb850d05225758c02906483481814140c5a05dcf215758c0d998d711878141404fb8b29f205758c02c6920f186814140ddb7b5e0205758c077d7d9907f8141403cd45ba8215758c0c5d0459e7f814140ddcb22b9215758c066440eb67d814140aec0eb8e205758c04fd42d967d8141400dc9247e205758c07daeb6627f81414061fbc9181f5758c0e9c0cd3d7f814140c190d5ad1e5758c0d7e88b738a81414066f7e461215758c0b3caf1af8a814140c5ff1d51215758c0fa00eec38b814140",-97.36140726666667,35.01184438666667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-1.5,13.0,-D2+4,D2-4.5,0,EAVE)
    s.walls(-W2+1.2,-1.5,D2-19,D2-4.5,0,EAVE-0.7)
    s.box(-1.5,13.0,-D2+4,D2-4.5,EAVE-0.18,EAVE,mat='roof'); s.box(-W2+1.2,-1.5,D2-19,D2-4.5,EAVE-0.88,EAVE-0.7,mat='roof')
    # Stage 2: openings/features
    Fn=((-1.5,D2-4.5),(13.0,D2-4.5)); Fa=((-W2+1.2,D2-4.5),(-1.5,D2-4.5))
    Re=((13.0,D2-4.5),(13.0,-D2+4)); Lw=((-1.5,-D2+4),(-1.5,D2-19)); Bs=((13.0,-D2+4),(-1.5,-D2+4))
    for t in (0.12,0.31,0.5,0.69,0.88):
     s.win(Fn,t,1.05,4.4,6.8,'arch'); s.win(Fn,t,1.05,8.1,10.4,'arch')
    for t in (0.22,0.78): s.win(Fn,t,1.7,0.3,3.3,'door')
    s.win(Fn,0.5,2.6,0.75,3.3,'arch')
    for i in range(12):  # stage5: twelve documented east bays
     t=0.04+i*0.083
     s.win(Re,t,1.0,1.1,3.3,'arch'); s.win(Re,t,1.0,4.5,6.8,'arch'); s.win(Re,t,1.0,8.1,10.4,'arch')
    for i in range(6):
     t=0.1+i*0.16; s.win(Lw,t,1.0,4.5,6.8,'arch'); s.win(Lw,t,1.0,8.1,10.4,'arch')
    for t in (0.3,0.7): s.win(Bs,t,1.0,4.5,6.8,'arch'); s.win(Bs,t,1.0,8.1,10.4,'arch')
    s.win(Bs,0.5,1.3,0.25,3.0,'door')
    for t in (0.25,0.75): s.win(Fa,t,1.05,4.2,6.4); s.win(Fa,t,1.05,7.7,9.9); s.win(Fa,t,1.4,0.3,3.1,'door')
    # Stage 3: materials/refinement
    s.band(-1.5,13.0,-D2+4,D2-4.5,10.55,11.0,mat='wall',off=0.13)
    s.band(-1.5,13.0,-D2+4,D2-4.5,7.35,7.6,mat='trim',off=0.07)
    for u,v in ((-1.5,D2-4.5),(13.0,D2-4.5),(13.0,-D2+4)):
     s.box(u-0.85,u+0.85,v-0.85,v+0.85,EAVE-0.4,TOTAL,mat='wall')
    s.box(12.15,13.85,-2.5,-0.8,EAVE-0.4,TOTAL-0.3,mat='wall')
    s.box(-1.2,12.7,D2-4.5,D2-2.7,3.85,4.05,mat='trim')
    # stage5: balcony columns rise from deck to shed roof (not ground-to-deck),
    # with spindled frieze under the shed and denser railing spindles
    for i in range(9):
     u=-0.6+i*1.62; s.column(u,D2-2.95,4.05,6.7,0.09)
    s.box(-1.2,12.7,D2-3.05,D2-2.8,6.25,6.65,mat='trim')  # spindled frieze band
    for i in range(25): s.column(-0.9+i*0.55,D2-2.92,6.25,6.65,0.035)
    s.rail(((-1.2,D2-2.85),(12.7,D2-2.85)),4.05,4.95,n=33)
    s.roof_shed_v(-1.2,12.7,D2-4.5,D2-2.65,7.15,6.65,over=0.08,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 12.1m from nomination form, story count and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
