#!/usr/bin/env python3
"""District No. 9 Schoolhouse (00000198), 358 Hoyt Rd., Gilford, NH.
Evidence: Section 7 + Photos viewed: 1815/ca.1835 1.5-story side-gable 3x2-bay wood schoolhouse 24.5x22 ft on granite foundation, clapboard, asphalt roof, brick stove chimney off-center east on ridge, boxed eaves/cornice molding, 6/6 sash, small gable entry projection at east end flush with south facade (5-panel door, 3-light transom), shed-roof shed behind entry, gable-end 12-light windows, outhouse separate (not modelled). Photo 1 south/east view confirms.
MATCH: Assumptive nearest: 5ea496b2 score18.1 dist21.9m area63.2m2, only candidate <=25m; 10.0x6.7m outline = documented 7.5x6.7m main block + east entry/shed projection, size convergence on north side of Hoyt Rd. identity_held.
Frame: u at 0 deg from east, explicit dimensions rooted in Overture footprint
5ea496b2-f856-4ef8-bdbb-fc3de1254c78 v4 area 63.2 m2 score 18.1 dist 21.9 m.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="00000198"; NAME="District No. 9 Schoolhouse"; GERS="5ea496b2-f856-4ef8-bdbb-fc3de1254c78"
ANG=0; EAVE=3.2; TOTAL=5.6
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.25, 0.24, 0.24, 1]; ACCENT=[0.55, 0.28, 0.2, 1]; TEXTURE="clapboard"  # brick stove chimney / door; glass uses roof mat
ANCHOR=(-71.396392575,43.529946000)
FOOTPRINTS=[{'gersId': '5ea496b2-f856-4ef8-bdbb-fc3de1254c78', 'version': 4, 'outline': [[-71.3964525, 43.5299762], [-71.3964545, 43.5299179], [-71.3963326, 43.5299158], [-71.3963307, 43.5299741], [-71.3964525, 43.5299762]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b77a4e7a5fd951c045549742d6c3454088f6b1825fd951c052088959d4c34540acd568835dd951c01c51eb47d4c34540a6b9707b5dd951c00f9df930d6c34540b77a4e7a5fd951c045549742d6c34540",-71.396392575,43.529946000)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.0,2.6,-3.3,3.3,0,3.2)
    s.roof_gable(-5.0,2.6,-3.3,3.3,3.2,5.6,axis='u',over=0.25)
    s.walls(2.6,5.0,-3.3,0.2,0,2.6)
    s.roof_gable(2.6,5.0,-3.3,0.2,2.6,4.1,axis='v',over=0.2)
    s.walls(2.6,5.0,0.2,3.3,0,2.4)
    s.roof_shed_v(2.6,5.0,0.2,3.3,2.9,2.4,over=0.15)
    # Openings/features
    # stage5: documented 3x2 bays exactly (3 south, 3 north, regular rhythm)
    for u in (-3.9,-1.2,1.5):
        s.win(((-5.0,-3.3),(2.6,-3.3)),(u+5.0)/7.6,0.85,1.0,2.5,mat='roof')
        s.win(((2.6,3.3),(-5.0,3.3)),(2.6-u)/7.6,0.85,1.0,2.5,mat='roof')
    s.win(((2.6,-3.3),(5.0,-3.3)),0.5,1.0,0.15,2.05,'door')  # 3-light transom above
    s.win(((5.0,-3.3),(5.0,0.2)),0.5,0.7,1.0,2.1,mat='roof')
    # paired 12-light gable-end windows, west (and east above entry/shed)
    for t in (0.32,0.68):
        s.win(((-5.0,3.3),(-5.0,-3.3)),t,0.65,3.6,4.7,mat='roof')
        s.win(((2.6,-3.3),(2.6,3.3)),t,0.65,3.8,4.8,mat='roof')
    s.win(((5.0,0.2),(5.0,3.3)),0.5,0.65,0.9,1.9,mat='roof')
    # Materials/refinement
    s.chimney(1.2,0,4.6,6.3,w=0.75,mat='accent')
    s.band(-5.0,2.6,-3.3,3.3,0,0.45,mat='trim',off=0.05)  # granite foundation
    s.band(-5.0,2.6,-3.3,3.3,2.95,3.2,mat='trim',off=0.08)
    s.steps(((2.6,-3.3),(5.0,-3.3)),0.5,w=1.4,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.6m from nomination form/photo proportion (Overture height 8.981657981872559 not used as sole source).",photo_credit="NRHP nomination Photos PDF / web evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
