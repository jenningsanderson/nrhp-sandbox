#!/usr/bin/env python3
"""Drummond, Fred, House (81000466), 305 N. Price Ave., Hominy.
Evidence read/viewed: Section 7 + photo: Drummond House Victorian eclectic three stories, first of huge sandstone blocks, upper frame originally shingled green/white now white, three bays wide, balcony over first-floor porch with circular section over steps, square turret with spire above second-story center door to balcony, square second-story front windows, angled bay south, dormers in photo.
MATCH: score 90 point-in-footprint area 197.6m2 extents 15.9x13.2m, margin 90. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.9m at -2.4deg, v depth 13.2m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="81000466"; NAME='Drummond, Fred, House'; GERS="a13a97e2-b812-45f4-8efa-a34c26f4392c"
ANG=-2.4; EAVE=8.6; TOTAL=12.4; W=15.9; D=13.2
WALL=[0.72, 0.63, 0.5, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="stone"
ANCHOR=(-96.39436431,36.41807103)
FOOTPRINTS=[
 {'gersId': 'a13a97e2-b812-45f4-8efa-a34c26f4392c', 'version': 2, 'outline': [[-96.3944628, 36.4180119], [-96.3943065, 36.4180066], [-96.394306, 36.4180162], [-96.3942895, 36.418015], [-96.3942859, 36.4181115], [-96.3943012, 36.4181119], [-96.3943014, 36.418125], [-96.3944148, 36.4181297], [-96.3944153, 36.4181199], [-96.3944612, 36.4181217], [-96.3944628, 36.4180119]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000455fe6e03e1958c05febf769813542406a8654513c1958c08e41823d8135424076a73b4f3c1958c05e190a8e81354240ffe9060a3c1958c0641ef983813542408871edfa3b1958c06f4a79ad8435424082b1193b3c1958c0c248d4b0843542401771f03b3c1958c0ec51b81e85354240bdc392173e1958c03f7e254685354240b1a2ab193e1958c04527f0f3843542409e6230da3e1958c0bc9f090385354240455fe6e03e1958c05febf76981354240",-96.39436431,36.41807103)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=5.6,over=0.4)
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.25, 0.5, 0.75): s.win(F,t,1.05,0.95,2.67,'rect')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,0.95,2.67,'rect'); s.win(Rt,t,0.95,0.95,2.67,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,0.95,2.67,'rect')
    for t in (0.25, 0.5, 0.75): s.win(F,t,1.05,3.82,5.53,'rect')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,3.82,5.53,'rect'); s.win(Rt,t,0.95,3.82,5.53,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,3.82,5.53,'rect')
    for t in (0.25, 0.5, 0.75): s.win(F,t,1.05,6.68,8.15,'rect')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,6.68,8.15,'rect'); s.win(Rt,t,0.95,6.68,8.15,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,6.68,8.15,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.box(-W2,W2,-D2-2.0,-D2,0,0.5,mat='trim'); s.box(-W2,W2,-D2-2.0,-D2,3.6,3.85,mat='trim')  # porch + balcony deck
    for i in range(7): s.column(-W2+0.7+i*(W-1.4)/6,-D2-1.8,0.5,3.6,0.12)
    s.rail(((-W2+0.3,-D2-1.9),(W2-0.3,-D2-1.9)),3.85,4.75,n=15)  # balcony rail
    s.cyl(0,-D2+0.6,1.35,7.6,11.0,mat='wall',seg=4); s.cone(0,-D2+0.6,1.8,11.0,13.6,seg=4)  # square turret + spire
    s.dormer(-4.2,-D2+1.8,'S',8.4,w=1.2,h=1.4); s.dormer(4.2,-D2+1.8,'S',8.4,w=1.2,h=1.4)
    s.chimney(3.5,2.5,9.6,12.0,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 12.4m from nomination stories/dimensions + photo proportion; Overture height 4.5606865882873535 noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
