#!/usr/bin/env python3
"""Boler's Inn (99000838), Jackson Rd., Union.
Evidence: Seven-bay two-story wood-frame I-house/dog-trot inn facing south, wood siding, asphalt shingle roof, two-story undercut front porch with chamfered columns at both floors, 6/6 first-floor and 9/6 second-floor sash, central openings, rear cabinet-room section. Photos 1-2 viewed.
MATCH: score 33.0, dist 7.0 m, area 453.5 m2; footprint 14.7x31.7 m is merged northward with rear structures, main house modelled at south end, flagged merged/oversize. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at 180deg, +v toward front (270deg from east). Blocks (ou,ov,W,D,eave,roof): [(0, 10, 14.5, 9, 6.6, 'gable_u'), (0, 2, 13, 7, 3.6, 'shed')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='99000838'; NAME="Boler's Inn"; GERS='2b7efa43-2b81-43db-8459-82a0ee93d000'
ANG=180; EAVE=6.6; TOTAL=9.0; W=14.5; D=9
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE='clapboard'
ANCHOR=(-89.1214550,32.5730104)
FOOTPRINTS=[
 {'gersId': '2b7efa43-2b81-43db-8459-82a0ee93d000', 'version': 4, 'outline': [[-89.1213807, 32.5731536], [-89.1215336, 32.5731519], [-89.1215293, 32.5728672], [-89.1213764, 32.5728688], [-89.1213807, 32.5731536]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000066378eb3c44756c0d6cadf185d4940405f57dd34c74756c0f4119d0a5d4940405f40d422c74756c0bd7960b653494040662085a1c44756c00b73ccc35349404066378eb3c44756c0d6cadf185d494040',-89.1214550,32.5730104)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (footprint-rooted documented blocks)
    s.walls(-7.25,7.25,5.5,14.5,0,6.6)
    s.roof_gable(-7.25,7.25,5.5,14.5,6.6,9.0,axis='u',over=0.35)
    s.walls(-6.5,6.5,-1.5,5.5,0,3.6)
    s.roof_shed_v(-6.5,6.5,-1.5,5.5,2.8,4.2,over=0.3)
    # Openings/features (bay rhythm from nomination/photos)
    F=((-7.25,14.5),(7.25,14.5)); Bk=((7.25,5.5),(-7.25,5.5))
    Lf=((-7.25,5.5),(-7.25,14.5)); Rt=((7.25,14.5),(7.25,5.5))
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]:
        if abs(t-0.5)<0.01: s.win(F,t,1.5,0.15,2.6,"door")
        else: s.win(F,t,0.93,0.90,3.10,'rect')
    for t in [0.25, 0.75]:
        s.win(Lf,t,0.95,0.90,3.10,'rect'); s.win(Rt,t,0.95,0.90,3.10,'rect')
        s.win(Bk,t,0.95,0.90,3.10,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]:
        s.win(F,t,0.93,4.20,6.10,'rect')
    for t in [0.25, 0.75]:
        s.win(Lf,t,0.95,4.20,6.10,'rect'); s.win(Rt,t,0.95,4.20,6.10,'rect')
        s.win(Bk,t,0.95,4.20,6.10,'rect')
    for t in [0.25,0.5,0.75]:  # Stage-5: rear cabinet section fenestrated
        s.win(((6.5,-1.5),(6.5,5.5)),t,0.95,1.0,2.9); s.win(((-6.5,5.5),(-6.5,-1.5)),t,0.95,1.0,2.9)
    s.win(((6.5,-1.5),(-6.5,-1.5)),0.3,0.95,1.0,2.9); s.win(((6.5,-1.5),(-6.5,-1.5)),0.72,1.1,0.15,2.5,"door")
    # Details (porch, chimneys, documented features)
    # Stage-5: two-story undercut porch open at both levels under the main roof
    s.box(-7.25,7.25,14.5,17.1,0.25,0.5,mat="trim")
    s.box(-7.25,7.25,14.5,17.1,3.38,3.56,mat="trim")  # upper porch floor
    s.roof_shed_v(-7.25,7.25,14.5,17.1,6.58,6.0,over=0.2)  # main-roof slope continued, no mid-height slab
    for i in range(7):
        u=-7.25+14.5*i/6
        s.column(u,16.85,0.5,3.38,0.15); s.column(u,16.85,3.56,6.12,0.15)  # chamfered columns, both levels
    s.rail(((-7.25,16.95),(-1.1,16.95)),0.5,1.35,n=8); s.rail(((1.1,16.95),(7.25,16.95)),0.5,1.35,n=8)
    s.rail(((-7.25,16.95),(7.25,16.95)),3.56,4.42,n=14)  # upper rail; upper seven bays exposed
    s.steps(((-7.25,17.1),(7.25,17.1)),0.5,w=2.4,top=0.5,n=3)
    s.chimney(-7.4,10,6.799999999999999,9.2,0.8,mat="accent")
    s.chimney(7.4,10,6.799999999999999,9.2,0.8,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
