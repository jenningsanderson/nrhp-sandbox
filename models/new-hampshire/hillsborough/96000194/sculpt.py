#!/usr/bin/env python3
"""Peterborough Town House (96000194), 1 Grove St., Peterborough.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1918 Colonial Revival rectangular brick town house slate gable roof, ground floor raised basement stone beltcourse, east front 5 bays: 5 round-headed openings, 3 central double doors fanlights, outer multi-pane windows keystones; upper fluted Corinthian pilasters 6, central 3 bays 8/12 + 28/28 fanlight sash, corner niches, triangular pediment brick tympanum round window dentils/modillions, octagonal lantern square quoin base on ridge; north side 7 bays, 5x 28/28 fanlight + 4/4 below, blind end panels, 12/12 below beltcourse; south similar.
MATCH: confident: point-in-footprint, score 111.1, Overture name 'Peterborough Town Hall'. GERS 25208a81-1cdb-4731-9efb-8cd9f90583f0 v2 score 111.1 dist 0.0m area 668.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -17.5deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="96000194"; NAME="Peterborough Town House"; GERS="25208a81-1cdb-4731-9efb-8cd9f90583f0"
ANG=-17.5; EAVE=11.4; TOTAL=17.6
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-71.950736375,42.877491200)
FOOTPRINTS=[
 {'gersId': '25208a81-1cdb-4731-9efb-8cd9f90583f0', 'version': 2, 'outline': [[-71.9504978, 42.8775285], [-71.9509013, 42.8776229], [-71.950975, 42.8774539], [-71.9505714, 42.8773595], [-71.9504978, 42.8775285]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e07ab9f4d4fc51c06a6798da52704540544e2091dbfc51c03fdc7af25570454012143fc6dcfc51c0b31fce6850704540d4e06c29d6fc51c0deaaeb504d704540e07ab9f4d4fc51c06a6798da52704540",-71.950736375,42.877491200)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-17.3,17.3,-9.8,9.8,0,11.4)  # rectangular brick block 34.6x19.6m, front east (+u)
    s.roof_gable(-17.3,17.3,-9.8,9.8,11.4,15.2,axis='u',over=0.5)
    s.walls(-2.1,2.1,-2.1,2.1,14.2,15.4)  # lantern square base
    s.cyl(0,0,1.85,15.4,16.9,mat='trim',seg=8)  # octagonal lantern
    s.cone(0,0,2.05,16.9,17.6,seg=8)  # lantern dome approximated

    F=((17.3,9.8),(17.3,-9.8)); Nf=((-17.3,9.8),(17.3,9.8)); Sf=((17.3,-9.8),(-17.3,-9.8)); Bk=((-17.3,-9.8),(-17.3,9.8))
    for t in (0.3,0.5,0.7): s.win(F,t,1.9,0.1,4.0,'arch')
    for t in (0.1,0.9): s.win(F,t,1.7,0.7,4.0,'arch')
    for t in (0.3,0.5,0.7):
        s.win(F,t,1.5,4.8,7.0); s.win(F,t,1.6,7.3,10.6,'arch')
    for t in (0.1,0.9):
        s.win(F,t,1.4,4.8,7.0); s.win(F,t,1.35,7.6,10.4,'arch')
    s.win(F,0.5,1.15,12.15,13.3,'disc')
    for seg in (Nf,Sf):
        for t in (0.24,0.37,0.5,0.63,0.76):
            s.win(seg,t,1.55,7.2,10.6,'arch'); s.win(seg,t,1.25,4.9,6.7)
        for t in (0.08,0.92):
            s.win(seg,t,1.4,7.4,10.4,'arch'); s.win(seg,t,1.3,4.9,6.9)
        for t in (0.16,0.3,0.44,0.58,0.72): s.win(seg,t,1.15,1.0,3.6)
    for t in (0.25,0.5,0.75):
        s.win(Bk,t,1.4,4.9,7.0); s.win(Bk,t,1.5,7.4,10.5,'arch')

    s.band(-17.3,17.3,-9.8,9.8,4.25,4.65,mat='trim',off=0.13)  # stone beltcourse
    s.band(-17.3,17.3,-9.8,9.8,10.85,11.4,mat='trim',off=0.16)  # modillioned entablature
    for v in (-9.3,-5.6,-1.9,1.9,5.6,9.3):
        s.box(17.15,17.62,v-0.34,v+0.34,4.65,10.85,mat='trim')  # front Corinthian pilasters
    for u in (-15,-10,-5,0,5,10,15):
        s.box(u-0.34,u+0.34,9.65,10.08,4.65,10.85,mat='trim')
        s.box(u-0.34,u+0.34,-10.08,-9.65,4.65,10.85,mat='trim')
    s.brackets(((17.75,9.8),(17.75,-9.8)),11.35,n=16)
    s.steps(F,0.5,w=5.5,top=0.35,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.4/total 17.6m lantern: raised basement + tall hall + pediment/lantern photo; Overture height 9.9m underestimates pediment.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
