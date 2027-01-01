#!/usr/bin/env python3
"""First Baptist Church of Moffat (08000710), 401 Lincoln Ave., Moffat.
Evidence: Generally T-shaped, concrete foundation ornamental concrete block walls wood sash/doors/trim; cross-gabled roof corner steeple + two secondary steeples + brick chimney; gables/spires/roofs stamped metal fishscale; panel-faced block chamfered smooth; double-hung stained-glass upper over clear lower, concrete sills/lintels; east concrete stair 7 risers to corner entry in projecting steeple, stained transom double five-panel doors, louvered upper steeple stamped metal; south three closely spaced 1/1 + Palladian gable window; west infilled openings + pair gable sash; interior sanctuary 1100sqft.
MATCH: score63.3 dist1.7m area360m2 name-sim1.00, 28.7x16.7m T-plan bounding, margin48.9. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 24.0m at 6deg, v depth 14.0m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08000710"; NAME="First Baptist Church of Moffat"; GERS="57856bc9-8a9d-4c14-8ada-67a7313002fa"
ANG=6; EAVE=5.4; TOTAL=8.8; W=24.0; D=14.0; CX=0; CY=0
WALL=[0.74, 0.7, 0.64, 1]; ROOF=[0.46, 0.48, 0.5, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="stone"
ANCHOR=(-105.9057135,37.998378887499996)
FOOTPRINTS=[
 {'gersId': '57856bc9-8a9d-4c14-8ada-67a7313002fa', 'version': 1, 'outline': [[-105.9058856, 37.9983597], [-105.905875, 37.9982773], [-105.90555, 37.9983033], [-105.9055695, 37.9984538], [-105.9056848, 37.9984445], [-105.9056807, 37.9984122], [-105.9057335, 37.998408], [-105.9057289, 37.9983723], [-105.9058856, 37.9983597]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b67a9807fa795ac07b922a40caff4240e5d022dbf9795ac06aebf18cc7ff424024b9fc87f4795ac0947e0c67c8ff424053b0c6d9f4795ac091c88855cdff4240ff1e61bdf6795ac07f2f8507cdff424094c72eacf6795ac0b57691f8cbff42401059a489f7795ac04a0856d5cbff4240b1225976f7795ac0bcdddca9caff4240b67a9807fa795ac07b922a40caff4240",-105.9057135,37.998378887499996)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X1,CY-4.5,CY+4.5,0,5.4); s.roof_gable(X0,X1,CY-4.5,CY+4.5,5.4,8.8,axis='u',over=0.35)
    s.walls(CX-4.5,CX+4.5,Y0,Y1,0,5.4); s.roof_gable(CX-4.5,CX+4.5,Y0,Y1,5.4,8.8,axis='v',over=0.35)
    # Stage 2: openings/features
    for seg in (((X0,CY+4.5),(CX-4.5,CY+4.5)),((CX+4.5,CY+4.5),(X1,CY+4.5)),((X0,CY-4.5),(CX-4.5,CY-4.5)),((CX+4.5,CY-4.5),(X1,CY-4.5))):
        s.win(seg,0.3,1.05,1.5,4.3,'arch'); s.win(seg,0.7,1.05,1.5,4.3,'arch')
    s.win(F,0.5,1.5,1.6,4.6,'arch'); s.win(Bk,0.5,1.3,1.6,4.4,'arch')
    s.win(Rt,0.5,1.4,5.9,7.8,'arch'); s.win(Lf,0.5,1.2,5.9,7.8,'arch')
    # Stage 3: materials/refinement
    # corner steeple SE + two secondary steeples + chimney + steps
    for (tx,ty,th,tw) in ((X1-2.2,Y0+2.2,13.5,4.4),(X0+2.0,Y1-2.0,10.5,3.6),(X0+2.0,Y0+2.0,10.5,3.6)):
        s.walls(tx-tw/2,tx+tw/2,ty-tw/2,ty+tw/2,0,th-3.4)
        s.pyramid(tx,ty,tw/2+0.25,tw/2+0.25,th-3.4,th)
        s.box(tx-0.09,tx+0.09,ty-0.09,ty+0.09,th,th+0.8,mat='trim')
    s.win(((X1-4.4,Y0),(X1,Y0)),0.5,1.8,0.5,3.4,'door')
    s.steps(((X1-4.4,Y0),(X1,Y0)),0.5,w=2.4,top=0.9,n=5)
    s.chimney(CX-6,CY,7.6,9.8,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 8.8m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
