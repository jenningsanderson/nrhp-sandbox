#!/usr/bin/env python3
"""Weldwood (83004086), Old Troy Rd., Dublin.
Evidence read/seen: NPS nomination Text (Section 7/inventory description) + Photos PDF viewed. L-shaped 1.5-story frame farmhouse 1902-03, Greek Revival proportions: corner pilasters, deep cornice, 6/6 fenestration; early-20th-c. front porch-verandah with 3 large dormers above; large semi-octagonal bay window on east; 2 large brick central chimneys. Photo 1 viewed: long front verandah on slender posts, three gabled dormers, two chimneys, shutters.
MATCH: ASSUMPTIVE identity_held: top candidate 14207bde 337.2m2 dist9.7m score30.3, L-shaped footprint matching L-plan text; next candidate 88m away. No name/address convergence in Overture, so identity_held flagged despite nearest<=25m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 19deg, front/facade as coded.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004086"; NAME="Weldwood"; GERS="14207bde-c356-4cc5-b731-347c24ed35ae"
ANG=19; EAVE=4.6; TOTAL=8.2
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-72.10659446, 42.88843138)
FOOTPRINTS=[{'gersId': '14207bde-c356-4cc5-b731-347c24ed35ae', 'version': 4, 'outline': [[-72.1066378, 42.8883702], [-72.1066181, 42.888328], [-72.106414, 42.8883792], [-72.1064653, 42.888489], [-72.1065229, 42.8884746], [-72.1065558, 42.888545], [-72.1066638, 42.8885179], [-72.1066281, 42.8884415], [-72.1067338, 42.888415], [-72.106705, 42.8883534], [-72.1066378, 42.8883702]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000001de15927d30652c0d8de5d1db6714540592ab9d4d20652c0800f5ebbb47145408a75aa7ccf0652c02c39dd68b67145402a6ad553d00652c089edee01ba7145409bf16c45d10652c0d1292389b9714540be0c6bcfd10652c01d03b2d7bb714540b22a6794d30652c08e345df4ba7145406a95aafed20652c060747973b87145402e1801bad40652c04f232d95b771454076543541d40652c02c257090b57145401de15927d30652c0d8de5d1db6714540",-72.10659446,42.88843138)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: slimmed L-plan (main depth 12.8->8.0m, north wing narrowed, west arm removed as sprawl)
    s.walls(-5.5,12.0,-7.4,0.6,0,4.6)  # main south bar, shallow farmhouse depth
    s.roof_gable(-5.5,12.0,-7.4,0.6,4.6,8.2,axis='u',over=0.4)
    s.walls(-2.2,5.0,0.6,8.6,0,4.6)  # north wing of L
    s.roof_gable(-2.2,5.0,0.6,8.6,4.6,7.8,axis='v',over=0.4)
    F=((-5.5,-7.4),(12.0,-7.4))
    for u in (-4.0,-1.0,3.0,6.0,9.0): s.win(F,(u+5.5)/17.5,1.0,1.0,3.2)
    s.win(F,(0.8+5.5)/17.5,1.2,0.1,2.8,'door')
    for u in (-1.0,3.2,7.4): s.dormer(u,-5.9,'S',4.9,w=1.7,h=1.9,depth=2.2)
    s.prism([(10.2,-7.4),(12.0,-7.4),(12.9,-5.8),(12.9,-3.4),(12.0,-1.8),(10.2,-1.8)],0,3.6,mat='wall',cap='roof')  # semi-octagonal east bay
    for t in (0.25,0.55,0.85): s.win(((12.9,-5.8),(12.9,-3.4)),t,0.8,1.0,3.0)
    for t in (0.3,0.7):
        s.win(((-2.2,8.6),(5.0,8.6)),t,1.0,1.0,3.2)
        s.win(((-2.2,8.6),(-2.2,0.6)),t,0.9,1.0,2.8)
        s.win(((-5.5,0.6),(-5.5,-7.4)),t,0.9,1.0,2.8)
    s.box(-5.5,12.0,-9.2,-7.4,3.35,3.6,mat='roof')  # verandah roof
    s.box(-5.5,12.0,-9.2,-7.4,0,0.3,mat='trim')
    for u in (-5.2,-2.2,0.8,3.8,6.8,9.8,11.7): s.column(u,-9.0,0.3,3.35,0.09)
    s.band(-5.5,12.0,-7.4,0.6,4.25,4.6,mat='trim',off=0.09)  # deep cornice
    for u,v in ((-5.5,-7.4),(12.0,-7.4),(-5.5,0.6),(5.0,8.6),(-2.2,8.6)):  # corner pilasters
        s.box(u-0.17,u+0.17,v-0.17,v+0.17,0,4.6,mat='trim')
        s.box(u-0.24,u+0.24,v-0.24,v+0.24,4.15,4.6,mat='trim')  # pilaster capital
    s.chimney(0.5,-3.4,7.4,9.4,w=1.0,mat='accent'); s.chimney(6.0,-3.4,7.4,9.4,w=1.0,mat='accent')
    s.steps(F,(0.8+5.5)/17.5,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 8.2m from nomination description/photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
