#!/usr/bin/env python3
"""Trinity Church (84003203), E of Plymouth on NH 175, Plymouth.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (text+photos). One-story wood church: gable main block 28x36ft, hip vestibule 8.5x8ft west gable, shed pulpit projection 7.5x6ft east gable displaced north; granite foundation, clapboards, cornerboards, asphalt roof; 3 high 12/12 sash with louvred shutters each long side, vestibule south entry door/granite steps, north 12/12 window, gable-end 12/12 windows flanking projections + attic louvers, pulpit east 6/6 window. Photo 1 (west+south) viewed.
MATCH: Confident: exact name 'Trinity Church', score 38.8, 26.2m, 104.1m2 OSM footprint = main block (12.3x8.7m vs 36x28ft+eaves); vestibule/pulpit projections modelled just beyond footprint ends as documented, flagged. Others 228m+ rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 5.0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003203"; NAME="Trinity Church"; GERS="dce16d6a-f142-4061-b2d4-24b1eab65b82"
ANG=5.0; EAVE=3.6; TOTAL=6.8
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.12, 0.12, 0.12, 1]; TEXTURE="clapboard"
ANCHOR=(-71.669636425,43.7568766)
FOOTPRINTS=[
 {'gersId': 'dce16d6a-f142-4061-b2d4-24b1eab65b82', 'version': 1, 'outline': [[-71.6695594, 43.7568432], [-71.669564, 43.75692], [-71.669715, 43.7569111], [-71.6697073, 43.7568321], [-71.6695594, 43.7568432]]},
]
W=10.4; D=8.5
F=((-5.2,-4.25),(5.2,-4.25)); Bk=((5.2,4.25),(-5.2,4.25)); Wg=((-5.2,4.25),(-5.2,-4.25)); Eg=((5.2,-4.25),(5.2,4.25))
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ae6eab0fdaea51c09919ec3ce0e045400da5f622daea51c01bd82ac1e2e0454000a94d9cdcea51c05d3d8276e2e045401ed9017cdcea51c01008cfdfdfe04540ae6eab0fdaea51c09919ec3ce0e04540",-71.669636425,43.7568766)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.2,5.2,-4.25,4.25,0,EAVE)
    s.roof_gable(-5.2,5.2,-4.25,4.25,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(-7.0,-5.2,-1.3,1.3,0,2.9)
    s.roof_hip(-7.0,-5.2,-1.3,1.3,2.9,4.0,0.9,over=0.25)
    s.walls(5.2,6.7,-0.6,1.7,0,2.8)
    s.roof_shed_u(5.2,6.7,-0.6,1.7,3.6,2.9,over=0.2)
    for t in (0.22,0.5,0.78):
        s.win(F,t,0.95,1.0,3.1); s.win(Bk,t,0.95,1.0,3.1)
    for t in (0.16,0.84):
        s.win(Wg,t,0.9,1.0,3.0); s.win(Eg,t,0.9,1.0,3.0)
    s.win(((-7.0,-1.3),(-5.2,-1.3)),0.5,1.0,0.25,2.45,'door')
    s.win(((-7.0,1.3),(-5.2,1.3)),0.5,0.9,1.0,2.7)
    s.win(((6.7,-0.6),(6.7,1.7)),0.5,0.85,1.1,2.6)
    s.win(Wg,0.5,0.45,4.6,5.5); s.win(Eg,0.5,0.45,4.6,5.5)
    s.band(-5.2,5.2,-4.25,4.25,0,0.45,mat='accent',off=0.05)
    for u in (-2.9,0.0,2.9):
        for v in (-4.32,4.32):
            s.box(u-0.85,u-0.52,v-0.04,v+0.04,1.0,3.1,mat='accent')
            s.box(u+0.52,u+0.85,v-0.04,v+0.04,1.0,3.1,mat='accent')
    s.steps(((-7.0,-1.3),(-5.2,-1.3)),0.5,w=1.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/ridge 6.8m from one-story form + Photo 1 proportion; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
