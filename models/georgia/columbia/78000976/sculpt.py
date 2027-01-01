#!/usr/bin/env python3
"""Kiokee Baptist Church (78000976), Kiokee Rd., Appling.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ga3). 1808 one-story brick, Flemish bond handmade brick, stone lintels (concrete-covered), gable roof eaves flare slightly, boxed wood cornice, 12/12 windows wood shutters, three entrances six-panel doors, cedar shingle roof, concrete border lower four feet, stone steps/sills, round slatted window each gable; spec 60x40ft, 15ft clear, three large doors, windows four front/four back/two each end, two large round gable windows, small window above pulpit (not modelled separately). Photos viewed south+east and east facades.
MATCH: score 90.0 point-in-footprint, margin 90.0; 18.2x12.6m / 225.8m2 vs documented 60x40ft=223m2 exact convergence. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78000976"; NAME="Kiokee Baptist Church"; GERS="ddf17f8f-109d-4e90-8042-bdfb170d7715"
ANCHOR=(-82.29203785,33.5781307)
FOOTPRINTS=[{'gersId': 'ddf17f8f-109d-4e90-8042-bdfb170d7715', 'version': 4, 'outline': [[-82.2921423, 33.5780838], [-82.2919491, 33.5780651], [-82.2919334, 33.5781776], [-82.2921266, 33.5781963], [-82.2921423, 33.5780838]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ce119e75b29254c078ac63a6fec940402f26474baf9254c0c0ba8509fec940400c676d09af9254c0cfa33db901ca4040ab52c433b29254c088951b5602ca4040ce119e75b29254c078ac63a6fec94040",-82.29203785,33.5781307)
ANG=-7; EAVE=5.4; TOTAL=8.8
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-9.1,9.1,-6.3,6.3
WALL=[0.52,0.3,0.24,1]; ROOF=[0.45,0.38,0.3,1]; ACCENT=[0.9,0.88,0.82,1]; TEXTURE="brick"
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: 1808 one-story Flemish-bond brick church, 60x40ft, steep gable roof (cedar shingle), boxed cornice
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    # === STAGE2 ===
    # 12/12 shuttered windows: four front/back, two each end; three six-panel entrances
    for seg in (F,Bk):
        for t in (0.13,0.32,0.68,0.87): s.win(seg,t,1.15,1.7,3.9)
        s.win(seg,0.5,1.25,0.35,3.1,'door')
    for seg in (Lf,Rt):
        for t in (0.3,0.7): s.win(seg,t,1.15,1.7,3.9)
    s.win(Lf,0.5,1.25,0.35,3.1,'door')
    # === STAGE3 ===
    s.band(U0,U1,V0,V1,0,1.2,mat='trim',off=0.06)  # concrete border, lower four feet
    s.band(U0,U1,V0,V1,5.05,5.4,mat='trim',off=0.1)  # boxed wood cornice
    s.win(Rt,0.5,1.0,6.3,7.3,'disc'); s.win(Lf,0.5,1.0,6.3,7.3,'disc')  # round slatted gable windows
    for seg in (F,Bk):  # shutters flanking front/back windows
        for t in (0.13,0.32,0.68,0.87):
            u=U0+(U1-U0)*t if seg is F else U1-(U1-U0)*t
            v=V0-0.07 if seg is F else V1+0.07
            s.box(u-0.92,u-0.64,v-0.05,v+0.05,1.7,3.9,mat='roof'); s.box(u+0.64,u+0.92,v-0.05,v+0.05,1.7,3.9,mat='roof')  # stage-5: dark wood shutters, narrower
    s.win(Rt,0.5,0.7,4.35,5.15)  # stage-5: small window above/behind pulpit, higher than other windows, east gable end
    s.steps(F,0.5,w=2.0,top=0.35,n=2); s.steps(Lf,0.5,w=1.8,top=0.35,n=2)  # stage-5: steps to west/rear door, not blank east gable end
    # === STAGE5 fix (f-ga3, judge largest discrepancy) folded in above ===
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 8.8m from 15ft-clear spec + photo proportion; Overture height 3.68m noted.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
