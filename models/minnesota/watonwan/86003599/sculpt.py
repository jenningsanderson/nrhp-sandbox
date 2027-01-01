#!/usr/bin/env python3
"""Nelson and Albin Cooperative Mercantile Association Store (86003599), Co. Hwy. 6, LaSalle.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1894 two-story gable-roofed woodframe clapboard store (Godahl), east main facade: recessed central entrance, large display windows under leaded-glass transoms, two 2nd-story 2/2 windows, false front with bracketed cornice + simple pediment + flagpole; 1896 L-shaped north/rear addition with east display window/transom; side/rear 2/2 windows and single doors; wood-shingle roof. Separate 1895 warehouse west is second contributing building, not in chosen footprint. Photo looking east/southwest viewed.
MATCH: Chosen GERS score 90.0 point-in-footprint, dist 0.0m, area 340.0m2, margin 73.3. Footprint 25.0x13.5m rectangle includes 1896 addition merged with main store; warehouse candidate west not modelled (flagged).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, bounds u[-12.7,12.7] v[-7.1,7.1] (25.4x14.3m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86003599"; NAME='Nelson and Albin Cooperative Mercantile Association Store'; GERS="5df40a0b-088f-4873-8234-d73a62e7c127"
ANG=0; EAVE=7.0; TOTAL=10.2; W=25.4; D=14.3
U0,U1,V0,V1=-12.69,12.69,-7.14,7.14
POLY=[]
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="wood"
ANCHOR=(-94.63976933,44.10868925)
FOOTPRINTS=[{'gersId': '5df40a0b-088f-4873-8234-d73a62e7c127', 'version': 4, 'outline': [[-94.6396106, 44.1086315], [-94.6396157, 44.1087538], [-94.6399281, 44.108747], [-94.6399229, 44.1086247], [-94.6396106, 44.1086315]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000324b4c61efa857c060e811a3e70d46408560b076efa857c06a28ffa4eb0d4640a752fd94f4a857c0e144f46beb0d464089dd2d7ff4a857c0d704076ae70d4640324b4c61efa857c060e811a3e70d4640",-94.63976933,44.10868925)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # STAGE1 massing: gable ridge E-W (u), false front at east (+u)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.35)
    s.box(U1-0.35,U1+0.15,V0,V1,0,9.3,mat='wall')
    # STAGE2 openings: east storefront, side 2/2 rhythm
    EF=((U1,V0),(U1,V1)); NF=((U0,V1),(U1,V1)); SF=((U1,V0),(U0,V0)); WF=((U0,V1),(U0,V0))
    s.win(EF,0.5,1.6,0.2,3.2,'door'); s.win(EF,0.22,3.2,0.6,3.4); s.win(EF,0.78,3.2,0.6,3.4)
    s.win(EF,0.32,1.1,4.6,6.6); s.win(EF,0.68,1.1,4.6,6.6)
    for seg in (NF,SF):
        for i in range(5):
            t=0.12+0.19*i; s.win(seg,t,1.1,1.3,3.1); s.win(seg,t,1.1,4.6,6.5)
    s.win(WF,0.35,1.1,1.3,3.1); s.win(WF,0.65,1.0,0.2,2.5,'door')
    # STAGE3 refinement: pediment, bracketed cornice, flagpole, chimney, transom band
    s.box(U1-0.3,U1+0.25,-2.6,2.6,9.3,10.0,mat='trim')
    s.box(U1-0.2,U1+0.35,V0-0.2,V1+0.2,8.85,9.3,mat='trim')
    s.brackets(EF,8.85,n=9)
    s.column(U1+0.1,0,10.0,13.2,0.05,mat='trim')
    s.box(U1,U1+0.16,V0+0.6,V1-0.6,3.4,3.95,mat='accent')
    s.chimney(-6.0,0,9.2,11.3,0.7)
    s.steps(EF,0.5,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.2m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
