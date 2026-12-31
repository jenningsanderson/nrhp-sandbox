#!/usr/bin/env python3
"""Minden Flour Milling Company (6th St. and U.S. 395, Minden).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
Flour mill: central 3-story brick 32x48ft full basement/attic, frame+corrugated sheds 1-3 stories 3 sides, four 45ft-high 23ft-dia steel silos sheet-metal roof connected by 3.5-story corrugated enclosure, overall 56x141ft, brick parapet end walls above roof (Photo 1).
MATCH: ASSUMPTIVE <=25m: 351bb2c8 181m2 at 18.7m = central mill fragment; silos/sheds modelled from text extending beyond fragment, footprint fit low. Chosen GERS 351bb2c8-411d-4178-b95f-b055945083d2 v1, 181.0 m2,
dist 18.7 m, score 21.3, sources ['Esri Community Maps'], evidence ['dist 18.7m'].
Anchor = footprint ring vertex-mean (-119.76396455, 38.9551071), never NRHP point.
Frame u at 63 deg (footprint long axis), front -v. Heights eave 11.0 /
total 12.4 m from text/photos/Overture height None.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled."""
import math, sys
from pathlib import Path
REF="78001721"; NAME="Minden Flour Milling Company"; GERS="351bb2c8-411d-4178-b95f-b055945083d2"
ANG=63; EAVE=11.0; TOTAL=12.4
WALL=[0.64, 0.33, 0.25, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.6, 0.6, 0.58, 1]; TEXTURE="brick"
ANCHOR=(-119.76396455, 38.9551071)
FOOTPRINTS=[
 {'gersId': '351bb2c8-411d-4178-b95f-b055945083d2', 'version': 1, 'outline': [[-119.7638657, 38.9551623], [-119.7639649, 38.955202], [-119.7640634, 38.9550519], [-119.7639642, 38.9550122], [-119.7638657, 38.9551623]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005002f62ce3f05dc0a26f1cc2427a4340af3209cde4f05dc07289230f447a434084c42c6ae6f05dc0c83d02243f7a4340269419cae4f05dc0f823fbd63d7a43405002f62ce3f05dc0a26f1cc2427a4340",-119.76396455,38.9551071)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage5: true-scale silos. FOOTPRINT PROBLEM retained: fragment match,
    # overall 56x141 ft complex modelled at text scale around fragment anchor.
    s.box(-7.55,7.55,-5.15,5.15,0,0.35,mat='trim')
    s.walls(-7.30,7.30,-4.90,4.90,0.35,11.00)  # central 3-story brick 32x48 ft
    s.roof_gable(-7.30,7.30,-4.90,4.90,11.00,12.40,axis='u',over=0.4)
    for u in [-7.30,7.30]: s.box(u-0.25,u+0.25,-4.90,4.90,11.00,13.10,mat='wall')  # parapet end walls above roof
    for st,(h0,h1) in enumerate([(1.2,3.1),(4.6,6.5),(8.0,9.9)]):
        for t in [0.2,0.5,0.8]: s.win(((7.30,-4.90),(-7.30,-4.90)),t,1.15,h0,h1,'rect')
    s.win(((7.30,-4.90),(-7.30,-4.90)),0.5,1.7,0.35,2.75,'door')
    # four silos at true 45 ft / 23 ft dia (13.7 m / 7.0 m), documented row
    for v in [-10.5,-3.5,3.5,10.5]:
        s.cyl(12.6,v,3.5,0,13.7,mat='accent',seg=18)
        s.cone(12.6,v,3.65,13.7,14.9,mat='roof',seg=18)  # sheet-metal roof
    s.walls(7.30,10.6,-13.5,13.5,0.35,10.60,mat='accent')  # 3.5-story corrugated enclosure linking silos
    s.roof_shed_u(7.30,10.6,-13.5,13.5,11.4,10.6,over=0.25)
    # frame/corrugated sheds 1-3 stories on 3 sides
    s.walls(-7.30,7.30,-8.30,-4.90,0.35,4.20,mat='accent'); s.roof_shed_v(-7.30,7.30,-8.30,-4.90,3.7,4.45,over=0.25)
    s.walls(-7.30,2.0,4.90,8.10,0.35,6.80,mat='accent'); s.roof_shed_v(-7.30,2.0,4.90,8.10,7.3,6.8,over=0.25)
    s.walls(-10.6,-7.30,-4.90,4.90,0.35,5.40,mat='accent'); s.roof_shed_u(-10.6,-7.30,-4.90,4.90,4.9,5.65,over=0.25)
    for t in [0.25,0.75]: s.win(((7.30,-8.30),(-7.30,-8.30)),t,1.6,0.6,3.0,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0/total 12.4 m from Section 7/photos; Overture height None. Match: ASSUMPTIVE <=25m: 351bb2c8 181m2 at 18.7m = central mill fragment; silos/sheds modelled from text extending beyond fragment, footprint fit low",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
