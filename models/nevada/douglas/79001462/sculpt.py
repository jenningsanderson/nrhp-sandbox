#!/usr/bin/env python3
"""Carson Valley Hospital (1466 U.S. 395, Gardnerville).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
Carson Valley Hospital: 2-story brick, hipped composition roof no dormers, boxed cornice ornamental bracket frieze, front porch flat roof balcony above solid brick parapet between columns, rear enclosed porch shed roof balcony, inside brick chimney SE, 8 windows front (Photo 1).
MATCH: score 90 point-in-footprint (now Dickson Realty). Chosen GERS cce9ed14-87ad-4fc8-a1a3-0afbed6c29fa v3, 230.8 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-119.751600375, 38.94271105), never NRHP point.
Frame u at 45 deg (footprint long axis), front -v. Heights eave 6.8 /
total 9.2 m from text/photos/Overture height 6.290150165557861.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled."""
import math, sys
from pathlib import Path
REF="79001462"; NAME="Carson Valley Hospital"; GERS="cce9ed14-87ad-4fc8-a1a3-0afbed6c29fa"
ANG=45; EAVE=6.8; TOTAL=9.2
WALL=[0.68, 0.38, 0.28, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="brick"
ANCHOR=(-119.751600375, 38.94271105)
FOOTPRINTS=[
 {'gersId': 'cce9ed14-87ad-4fc8-a1a3-0afbed6c29fa', 'version': 3, 'outline': [[-119.7514695, 38.9427395], [-119.7515696, 38.9428116], [-119.7517276, 38.9426818], [-119.7516348, 38.9426113], [-119.7514695, 38.9427395]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000419c871318f05dc0de921cb0ab784340bd2a61b719f05dc00c25ee0cae7843400960144e1cf05dc068c416cca97843404622d9c81af05dc0872bb17ca7784340419c871318f05dc0de921cb0ab784340",-119.751600375,38.94271105)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage5: central porch+balcony per photo; true hip.
    s.box(-9.31,9.47,-5.45,5.64,0,0.35,mat='trim')
    s.walls(-9.06,9.22,-5.20,5.39,0.35,6.80)
    s.roof_hip(-9.06,9.22,-5.20,5.39,6.80,9.20,4.6,over=0.45)  # hipped composition roof
    s.band(-9.06,9.22,-5.20,5.39,6.30,6.80,mat='trim',off=0.12)  # boxed cornice
    s.brackets(((-9.06,-5.55),(9.22,-5.55)),6.30,n=12)  # ornamental bracket frieze
    s.brackets(((-9.06,5.74),(9.22,5.74)),6.30,n=12)
    for t in [0.12,0.32,0.68,0.88]:  # 8 front windows (4+4)
        s.win(((9.22,-5.20),(-9.06,-5.20)),t,1.15,0.95,2.95,'rect')
        s.win(((9.22,-5.20),(-9.06,-5.20)),t,1.15,3.95,5.95,'rect')
    for t in [0.25,0.75]:
        s.win(((-9.06,-5.20),(-9.06,5.39)),t,1.1,1.0,2.9,'rect')
        s.win(((9.22,5.39),(9.22,-5.20)),t,1.1,1.0,2.9,'rect')
    s.win(((9.22,-5.20),(-9.06,-5.20)),0.5,1.6,0.35,2.90,'door')
    s.win(((9.22,-5.20),(-9.06,-5.20)),0.5,1.3,3.95,5.95,'door')  # balcony door
    # central flat-roof porch, balcony with solid brick parapet between columns
    s.box(-3.40,3.56,-7.60,-5.20,0.30,0.55,mat='trim')
    s.box(-3.60,3.76,-7.80,-5.20,3.45,3.75,mat='trim')  # flat porch roof / balcony floor
    for u in [-3.3,-1.1,1.26,3.46]: s.column(u,-7.45,0.55,3.45,0.17)
    s.box(-3.40,3.56,-7.72,-7.48,3.75,4.75,mat='wall')  # solid brick balcony parapet
    for u in [-3.3,3.46]: s.column(u,-7.45,3.75,5.30,0.14)
    # rear enclosed porch + shed balcony
    s.walls(-3.0,3.2,5.39,7.60,0.35,3.30); s.roof_shed_v(-3.0,3.2,5.39,7.60,3.85,3.30,over=0.25)
    for t in [0.25,0.5,0.75]: s.win(((-3.0,7.60),(3.2,7.60)),t,1.1,1.0,2.8,'rect')
    s.rail(((-3.0,7.45),(3.2,7.45)),3.85,4.70,n=10)
    s.chimney(7.62,2.4,6.80,10.30,0.75,mat='wall')  # SE interior chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8/total 9.2 m from Section 7/photos; Overture height 6.290150165557861. Match: score 90 point-in-footprint (now Dickson Realty)",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
