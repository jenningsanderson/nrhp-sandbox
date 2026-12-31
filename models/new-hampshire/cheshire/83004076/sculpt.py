#!/usr/bin/env python3
"""Stone Farm (83004076), Old Marlborough Rd. Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory description/history) + Photos PDF viewed in cache-cheshire-8. Stone Farm/Blueberry Hill Farm: clapboard main house 2-1/2 stories, 5-bay facade, pair of semi-octagonal 2/2 oriel windows first floor, peaked central dormer (cross-gable), corner boards, 6/6 windows; long 1-1/2-story wing with four gabled dormers on wing facade. T-plan barn east and 1930 Cape cottage further east not modelled. Photos: house+wing in snow, and barn separately.
MATCH: ASSUMPTIVE identity_held: nearest 2d8582e5 142.2m2 dist30.1m score9.9, next 101m/149m rejected by distance (south complex across Old Marlborough Rd); diagonal rectangle read as main+wing compressed in ML outline, wing dormers/oriels modelled inside it, barn/cottage east excluded. 25-50m band: isolation + roadside farm-complex convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 48.1deg from east, front facade at -v unless noted in build comments.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004076"; NAME='Stone Farm'; GERS="2d8582e5-d078-4af2-a51b-a0f5958b76fe"
ANG=48.1; EAVE=6.0; TOTAL=8.6
WALL=[0.93, 0.92, 0.87, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-72.1473211,42.8947754)
FOOTPRINTS=[
 {'gersId': '2d8582e5-d078-4af2-a51b-a0f5958b76fe', 'version': 5, 'outline': [[-72.1472156, 42.8947979], [-72.1473039, 42.8948549], [-72.1474265, 42.894753], [-72.1473383, 42.894696], [-72.1472156, 42.8947979]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000081ddfafa6b0952c0c683d2bc88724540b044566d6d0952c02a15f99a8a72454014048f6f6f0952c0bb7f2c4487724540b0fc9efd6d0952c057ee05668572454081ddfafa6b0952c0c683d2bc88724540",-72.1473211,42.8947754)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.6,-1,-4.6,4.6,0,6.0)
    s.roof_gable(-7.6,-1,-4.6,4.6,6.0,8.6,axis='u')
    s.walls(-1,7.6,-4.2,4.2,0,3.4)
    s.roof_gable(-1,7.6,-4.2,4.2,3.4,6.0,axis='u')
    F=((-7.6,-4.6),(-1,-4.6)); Bk=((-1,4.6),(-7.6,4.6))
    for t in (0.15,0.38,0.62,0.85): s.win(F,t,0.9,3.8,5.6); s.win(Bk,t,0.9,1.0,2.9); s.win(Bk,t,0.9,3.8,5.6)
    s.win(F,0.5,1.05,0.15,2.7,'door')
    for u in (0.5,2.8,5.1,7.0): s.win(((-1,-4.2),(7.6,-4.2)),(u+1)/8.6,0.85,0.9,2.7)
    for u in (0.5,2.8,5.1,7.0): s.dormer(u,-3.4,'S',3.55,w=0.95,h=1.35,depth=1.5)  # four wing dormers
    s.dormer(-4.3,-3.6,'S',5.9,w=1.3,h=1.9,depth=1.9)  # peaked central cross-gable dormer
    for u in (-6.2,-2.4): s.box(u-0.85,u+0.85,-5.35,-4.6,0.75,3.15,mat='wall')  # semi-octagonal oriel masses
    for u in (-6.2,-2.4): s.win(((u-0.85,-5.35),(u+0.85,-5.35)),0.5,1.15,1.05,2.85)
    for u in (-6.2,-2.4): s.pyramid(u,-4.95,0.95,0.5,3.15,3.75)
    s.chimney(-6.8,0,7.6,9.2,w=0.85,mat='accent'); s.chimney(3.5,0,5.2,6.7,w=0.8,mat='accent')
    s.band(-7.6,-1,-4.6,4.6,0,0.5,mat='accent',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 8.6m from nomination storeys + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
