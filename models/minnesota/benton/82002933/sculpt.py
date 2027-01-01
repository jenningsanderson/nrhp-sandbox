#!/usr/bin/env python3
"""Esselman Brothers General Store (82002933), Co. Hwys. 1 and 13, Rice.
Evidence read/viewed: NPS nomination Text (Section 7/description) + Photos PDF, cache-mn3.
1897 rectangular two-story gable-roofed store, clapboard painted green; single-story additions flank both sides (east addition originally family quarters, central entrance flanked by double-hung windows); double-hung windows all sides, small evenly spaced windows near roofline on sides; front recessed central doorway, large glass windows, false front above each addition, concrete platform with tin awning across front (c.1935). Photo 1 viewed: front south, gable front, awning, platform, chimney on side slope.
MATCH: Chosen score 39.4, dist 0.6 m, area 259.0 m2, 12.5x20.6 m. Explicitly rejected second candidate score 37.1 area 752.3 m2 (29x40 m complex east of store, merged/oversize, exceeds 60x80 ft legal parcel); size convergence favours chosen despite small score margin 2.3. Identity confidence moderate-high, flag margin.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002933"; NAME="Esselman Brothers General Store"; GERS="466d9160-ee68-4f1e-b342-329233d43b35"
ANG=0.0; EAVE=6.2; TOTAL=8.8
WALL=[0.25, 0.38, 0.28, 1]; ROOF=[0.22, 0.23, 0.24, 1]; ACCENT=[0.14, 0.17, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-94.11069328,45.71335548)
FOOTPRINTS=[
 {'gersId': '466d9160-ee68-4f1e-b342-329233d43b35', 'version': 4, 'outline': [[-94.110759, 45.7132816], [-94.1105981, 45.7132802], [-94.1105947, 45.7134663], [-94.1107556, 45.7134677], [-94.110759, 45.7132816]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000036afeaac168757c0566bbccf4cdb4640fc9f0d0a148757c032f1fdc34cdb464019e7cafb138757c029a61cdd52db464054f6a79e168757c04d20dbe852db464036afeaac168757c0566bbccf4cdb4640",-94.11069328,45.71335548)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # STAGE1
    s.walls(-1.5,4.5,-8.3,12.4,0,6.2)  # two-story central store
    s.roof_gable(-1.5,4.5,-8.3,12.4,6.2,8.8,axis='v',over=0.35)
    s.walls(-5.1,-1.5,-8.3,6.0,0,3.6)  # west addition
    s.walls(4.5,7.7,-8.3,6.0,0,3.6)  # east addition
    s.roof_shed_v(-5.1,-1.5,-8.3,6.0,3.9,3.6); s.roof_shed_v(4.5,7.7,-8.3,6.0,3.9,3.6)
    # STAGE2
    F=((-1.5,-8.3),(4.5,-8.3))
    s.win(F,0.5,1.3,0.35,2.7,'door')
    s.win(F,0.18,1.7,0.8,2.9); s.win(F,0.82,1.7,0.8,2.9)  # large glass
    s.win(F,0.3,0.95,4.1,5.8); s.win(F,0.7,0.95,4.1,5.8)
    for seg in (((-5.1,-8.3),(-1.5,-8.3)),((4.5,-8.3),(7.7,-8.3))):
        s.win(seg,0.5,1.05,0.35,2.55,'door'); s.win(seg,0.18,0.9,1.0,2.6); s.win(seg,0.82,0.9,1.0,2.6)
    for t in (0.15,0.35,0.55,0.75,0.92):
        s.win(((-1.5,12.4),(-1.5,-8.3)),t,0.9,1.2,3.0); s.win(((4.5,-8.3),(4.5,12.4)),t,0.9,1.2,3.0)
        s.win(((-1.5,12.4),(-1.5,-8.3)),t,0.7,4.9,5.9); s.win(((4.5,-8.3),(4.5,12.4)),t,0.7,4.9,5.9)
    # STAGE3
    s.box(-5.3,7.9,-10.1,-8.2,3.35,3.55,mat='roof')  # tin awning
    for u in (-4.8,-1.0,1.5,4.2,7.4): s.column(u,-9.9,0.35,3.35,0.07,mat='trim')
    s.box(-5.3,7.9,-10.2,-8.2,0,0.35,mat='trim')  # concrete platform
    s.box(-5.1,-1.5,-8.55,-8.25,3.6,4.5,mat='wall'); s.box(4.5,7.7,-8.55,-8.25,3.6,4.5,mat='wall')  # false fronts
    s.chimney(-0.6,2.0,7.2,9.0,0.65)
    s.box(-0.6,3.6,-8.48,-8.3,5.95,6.35,mat='trim')  # sign band, lettering not modelled
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.8m from nomination description + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
