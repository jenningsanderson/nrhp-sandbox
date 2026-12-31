#!/usr/bin/env python3
"""Russell--Colbath House (86003416), Kancamagus Hwy., Albany.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Early-1830s 1.5-story center-chimney cape, unpainted cedar clapboard, wood-shingle gable roof, close eaves; long south front center 6-panel door sidelights/pilasters/pseudo-pedimental entablature, two 9/6 windows each side; gable ends 9/6 first + 6/6 second + attic louver; rear center 1-story bathroom projection shed roof; center chimney south of ridge, concrete cap. Historic photo viewed.
MATCH: Chosen 419b242c name-sim1.00 'Russell-Colbath House' score25 dist69.1m (NR point offset N), 106m2 11.5x9.2m cape; confident by exact name+form. Rejected 668c7ae3 'Russell-Colbath Barn' 321m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 2.0deg, v depth/rear as noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86003416"; NAME="Russell--Colbath House"; GERS="419b242c-881b-4a52-9590-d990de696408"
ANG=2.0; EAVE=4.3; TOTAL=7.1
WALL=[0.72, 0.64, 0.52, 1]; ROOF=[0.45, 0.38, 0.3, 1]; ACCENT=[0.47, 0.36, 0.3, 1]; TEXTURE="clapboard"  # stage-5: muted weathered brick (was too red)
ANCHOR=(-71.3398113,43.9957171)
FOOTPRINTS=[
 {'gersId': '419b242c-881b-4a52-9590-d990de696408', 'version': 2, 'outline': [[-71.3397418, 43.9957605], [-71.339885, 43.9957568], [-71.3398809, 43.9956737], [-71.3397376, 43.9956774], [-71.3397418, 43.9957605]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000063056454bed551c006137f1475ff4540a9d903adc0d551c0836275f574ff45403e82d19bc0d551c0607e5d3c72ff45402e4ec642bed551c0e32e675b72ff454063056454bed551c006137f1475ff4540",-71.3398113,43.9957171)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing / Stage 2 openings / Stage 3 refinement (final script folds all)
    s.walls(-5.7,5.7,-4.6,4.6,0,4.3); s.roof_gable(-5.7,5.7,-4.6,4.6,4.3,7.1,axis='u',over=0.25)
    s.walls(-1.6,1.6,4.6,6.1,0,2.7); s.roof_shed_v(-1.6,1.6,4.6,6.1,3.6,2.7,over=0.2)
    s.band(-5.7,5.7,-4.6,4.6,0,0.45,mat='trim',off=0.05)
    # Openings/features
    F=((-5.7,-4.6),(5.7,-4.6))
    for t in (0.14,0.34,0.66,0.86): s.win(F,t,0.85,1.15,3.0)
    s.win(F,0.5,1.1,0.2,2.85,'door')
    # Stage-5: documented gable ends -- one 9/6 first-floor, one smaller
    # 6/6 second-floor, attic louver (was an invented 4+2 window row)
    for seg in (((-5.7,4.6),(-5.7,-4.6)),((5.7,-4.6),(5.7,4.6))):
        s.win(seg,0.5,0.85,1.15,3.0)
        s.win(seg,0.5,0.7,3.6,5.0)
        s.win(seg,0.5,0.55,5.55,6.4,mat='trim')  # attic louver
    Bk=((5.7,4.6),(-5.7,4.6))
    for t in (0.18,0.82): s.win(Bk,t,1.3,1.2,2.9)
    # Materials/refinement
    s.chimney(0,-0.8,5.2,8.2,w=1.2,mat='accent')
    s.box(-0.68,0.68,-1.48,-0.12,8.2,8.42,mat='trim')  # concrete chimney cap
    s.box(-1.0,1.0,-4.85,-4.6,3.0,3.35,mat='trim'); s.box(-0.7,0.7,-4.85,-4.6,3.35,3.6,mat='trim')
    for u in (-0.85,0.85): s.win(F,(u+5.7)/11.4,0.35,0.9,2.8)
    s.steps(F,0.5,w=1.7,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/ridge 7.1m 1.5-story cape proportion; Overture height 4.6m approx eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
