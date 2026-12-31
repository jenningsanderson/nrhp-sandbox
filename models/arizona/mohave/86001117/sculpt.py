#!/usr/bin/env python3
"""Building at 218 Spring (86001117), 218 Spring St., Kingman.
Evidence: c.1917 Bungalow apartment/lodging house 70x40ft 1 story, rusticated concrete block, hip asphalt-shingle roof open cut rafter ends, 1/1 double-hung concrete sills/lintels, central entry under porch, hip-roof porch east side/front extension of house roof on square concrete posts. Form+photo read/viewed.
MATCH: Point-in-footprint score90 dist0 area333.1m2; margin 60.3. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 22.2m at 82.9deg, v depth 15.5m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001117"; NAME="Building at 218 Spring"; GERS="a614ae00-1056-428d-8ef7-8e310fc890ba"
ANG=82.9; EAVE=4.0; TOTAL=6.2; W=22.2; D=15.5
WALL=[0.68, 0.6, 0.52, 1]; ROOF=[0.46, 0.43, 0.4, 1]; ACCENT=[0.34, 0.29, 0.24, 1]; TEXTURE="ashlar"
ANCHOR=(-114.05509420,35.19163537)
FOOTPRINTS=[
 {'gersId': 'a614ae00-1056-428d-8ef7-8e310fc890ba', 'version': 4, 'outline': [[-114.0551885, 35.1917326], [-114.0552187, 35.191534], [-114.0550496, 35.1915169], [-114.0550286, 35.191655], [-114.0550445, 35.1916566], [-114.0550353, 35.1917171], [-114.0551885, 35.1917326]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000061a7583588835cc0dd499fb18a9841402ba803b488835cc03909a52f849841401beac1ee85835cc0cf1033a0839841400f56ad9685835cc0b48eaa2688984140c7d45dd985835cc002881634889841400968c7b285835cc0bf4a992f8a98414061a7583588835cc0dd499fb18a984140",-114.05509420,35.19163537)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,5.0,over=0.45)
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.14,1.0,1.05,2.9,'rect')
    s.win(F,0.3,1.0,1.05,2.9,'rect')
    s.win(F,0.7,1.0,1.05,2.9,'rect')
    s.win(F,0.86,1.0,1.05,2.9,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.2,1.0,1.05,2.9,'rect')
    s.win(Lf,0.4,1.0,1.05,2.9,'rect')
    s.win(Lf,0.6,1.0,1.05,2.9,'rect')
    s.win(Lf,0.8,1.0,1.05,2.9,'rect')
    s.win(Rt,0.2,1.0,1.05,2.9,'rect')
    s.win(Rt,0.4,1.0,1.05,2.9,'rect')
    s.win(Rt,0.6,1.0,1.05,2.9,'rect')
    s.win(Rt,0.8,1.0,1.05,2.9,'rect')
    s.win(Bk,0.2,1.0,1.05,2.9,'rect')
    s.win(Bk,0.4,1.0,1.05,2.9,'rect')
    s.win(Bk,0.6,1.0,1.05,2.9,'rect')
    s.win(Bk,0.8,1.0,1.05,2.9,'rect')
    # Stage 3: materials/refinement + documented features
    s.box(-W2,W2,D2,D2+2.0,0,0.28,mat='trim')
    s.roof_hip(-W2,W2,D2-0.3,D2+2.2,3.55,4.45,2.2,over=0.2)  # front porch hip roof (house-roof extension)
    for i in range(7): s.box(-W2+0.5+i*(W-1)/6-0.17,-W2+0.5+i*(W-1)/6+0.17,D2+1.75,D2+2.05,0.28,3.55,mat='trim')  # square concrete posts
    s.steps(F,0.5,w=2.2,top=0.28,n=2)
    # Stage 5 fix: hip porch as house-roof extension, front+east; rafter ends
    s.box(W2,W2+2.0,-D2,D2+2.0,0,0.28,mat='trim')  # east porch deck
    s.roof_hip(W2-0.3,W2+2.2,-D2,D2+2.2,3.55,4.45,2.2,over=0.2)  # east hip, continuous with front
    for i in range(6): s.box(W2+1.75,W2+2.05,-D2+0.6+i*(D-0.2)/5-0.17,-D2+0.6+i*(D-0.2)/5+0.17,0.28,3.55,mat='trim')
    s.brackets(F,3.95,n=14); s.brackets(Rt,3.95,n=10)  # cut rafter ends
    for t in (0.18,0.34,0.66,0.82):
        s.win(F,t,1.05,1.05,2.95); s.box(-W2+t*W-0.65,-W2+t*W+0.65,D2,D2+0.14,2.95,3.18,mat='trim')  # concrete lintels
        s.box(-W2+t*W-0.65,-W2+t*W+0.65,D2,D2+0.14,0.82,1.05,mat='trim')  # concrete sills
    s.win(F,0.5,1.3,0.28,2.95,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 6.2m from nomination form stories + photo proportion; Overture height 4.072728157043457 not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
