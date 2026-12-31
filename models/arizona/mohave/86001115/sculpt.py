#!/usr/bin/env python3
"""Blakeley, William G., House (86001115), 503 Spring St., Kingman.
Evidence: 1887 Neo-Colonial Revival adobe house, thick stucco, 45x40ft, hip asphalt-shingle roof eyebrow vent east slope, boxed eaves, 2/2 paired+discrete wood windows, central entry classical pediment on columns single door, central pediment ornament, rear addition (front veranda removed 1920s). Form+photo read/viewed.
MATCH: Nearest 264.1m2 dist6.4m score33.6 (just below 34) assumptive <=25m, identity_held; rear addition explains area vs 45x40ft. Margin 12.3. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21.8m at 81.4deg, v depth 13.1m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001115"; NAME="Blakeley, William G., House"; GERS="b2a55be8-13d8-4cea-a76a-cdf77957d0c9"
ANG=81.4; EAVE=4.2; TOTAL=6.6; W=21.8; D=13.1
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.35, 0.3, 0.26, 1]; TEXTURE="stucco"
ANCHOR=(-114.05077920,35.19179024)
FOOTPRINTS=[
 {'gersId': 'b2a55be8-13d8-4cea-a76a-cdf77957d0c9', 'version': 2, 'outline': [[-114.0508019, 35.1918561], [-114.0508084, 35.1918206], [-114.050844, 35.191825], [-114.0508734, 35.1916661], [-114.0507312, 35.1916486], [-114.0506984, 35.1918262], [-114.0507397, 35.1918312], [-114.0507366, 35.1918481], [-114.0508019, 35.1918561]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c7c49c5640835cc0e1849dbd8e9841402c17e07140835cc07cd9d1938d984140a94c310741835cc011c7bab88d984140204f818241835cc03da0c78388984140c238132e3f835cc07fa9faf087984140697d80a43e835cc00bc2cbc28d984140f706ba513f835cc01d2dbdec8d984140746db9443f835cc05ea6817a8e984140c7c49c5640835cc0e1849dbd8e984140",-114.05077920,35.19179024)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,-W2+13.7,-D2,D2,EAVE,TOTAL,4.2,over=0.45)  # hip over documented core only
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.2,1.15,1.1,3.1,'rect')
    s.win(F,0.8,1.15,1.1,3.1,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.25,1.15,1.1,3.1,'rect')
    s.win(Lf,0.5,1.15,1.1,3.1,'rect')
    s.win(Lf,0.75,1.15,1.1,3.1,'rect')
    s.win(Rt,0.25,1.15,1.1,3.1,'rect')
    s.win(Rt,0.5,1.15,1.1,3.1,'rect')
    s.win(Rt,0.75,1.15,1.1,3.1,'rect')
    s.win(Bk,0.25,1.15,1.1,3.1,'rect')
    s.win(Bk,0.5,1.15,1.1,3.1,'rect')
    s.win(Bk,0.75,1.15,1.1,3.1,'rect')
    # Stage 3: materials/refinement + documented features
    s.box(-1.9,1.9,D2,D2+1.5,3.25,3.5,mat='trim'); s.roof_gable(-1.9,1.9,D2-0.1,D2+1.6,3.5,4.35,axis='v',over=0.15)  # entry pediment
    for u in (-1.6,1.6): s.column(u,D2+1.3,0.25,3.25,0.13,mat='trim')
    s.box(-1.6,1.6,D2-0.15,D2+0.1,4.35,5.15,mat='wall'); s.roof_gable(-1.6,1.6,D2-0.3,D2+0.25,5.15,5.85,axis='v',over=0.12)  # central pediment dormer
    s.steps(F,0.5,w=2.0,top=0.3,n=2)
    # Stage 5 fix: near-square core vs rear/east addition; eyebrow vent
    s.box(-W2+13.7,-W2+14.15,-D2,D2,0,4.35,mat='trim')  # seam at 45ft core
    s.box(-W2+14.15,W2,-D2,D2,2.95,3.25,mat='roof')  # lower rear-addition roof
    s.band(-W2,-W2+13.7,-D2,D2,3.85,4.2,mat='trim',off=0.12)  # boxed eaves, core only
    seg=((-W2+0.8,D2),(-W2+12.9,D2))
    for t in (0.18,0.3,0.7,0.82): s.win(seg,t,0.95,1.05,2.9)  # paired 2/2 on core front
    s.box(W2-3.4,W2-1.6,D2-3.2,D2-2.2,4.6,5.05,mat='accent')  # eyebrow vent suggestion, east slope
    for u in (-1.6,1.6): s.column(u,D2+1.35,0.25,3.3,0.17,mat='trim')  # pediment columns enlarged
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.6m from nomination form stories + photo proportion; Overture height 4.98406982421875 not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
