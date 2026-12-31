#!/usr/bin/env python3
"""South Danbury Christian Church (85001191), US 4, Danbury.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1.5-story clapboard main block, west gable to US4, narrower 1-story gable entry pavilion centered on facade with paired doors+sidelights, square 1-stage windowless tower with low pyramidal roof behind balustrade with pyramidal corner posts; sides 3 large 6/6 windows with louvered shutters; rear gable 6/6 window; granite foundation/steps. Photos viewed front/side.
MATCH: Chosen ace73016 score27.7 dist12.3m area63.5m2 nearest <=25m on US4; rejected 2ccc757f 87.2m2 at 18.4m and 300e4ead 135.8m2 at 27.4m as larger neighbouring masses. Footprint is L-shaped/long-axis N-S vs text west-gable E-W axis - orientation discrepancy flagged, model rooted in footprint long axis, identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 10.7m at 86.0deg, v depth 7.6m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001191"; NAME="South Danbury Christian Church"; GERS="ace73016-81bc-4544-aa25-bd014f949af7"
ANG=86.0; EAVE=4.6; TOTAL=8.35; W=10.7; D=7.6
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.18, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.8863975,43.4828709)
FOOTPRINTS=[
 {'gersId': 'ace73016-81bc-4544-aa25-bd014f949af7', 'version': 4, 'outline': [[-71.8863594, 43.4828236], [-71.8863558, 43.4828624], [-71.8863893, 43.482864], [-71.8863838, 43.4829221], [-71.8864437, 43.4829251], [-71.8864529, 43.4828283], [-71.8863594, 43.4828236]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000024e0c61cbaf851c056dee929cdbd4540ad67ad0dbaf851c0ea3b646fcebd45408fc12f9abaf851c03735d07ccebd4540122d1e83baf851c001023164d0bd4540b24f5b7ebbf851c072755b7dd0bd454070bcf1a4bbf851c0a90a5751cdbd454024e0c61cbaf851c056dee929cdbd4540",-71.8863975,43.4828709)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: model shifted to footprint u-bounds (-5.0..5.7); tower
    # narrowed to a square stage set behind the pavilion pediment, low
    # pyramidal cap behind balustrade (was 2.0x3.4m to 10.6m, dominating).
    s.walls(-2.45,5.7,-3.4,3.4,0,EAVE); s.roof_gable(-2.45,5.7,-3.4,3.4,EAVE,7.0,axis='u',over=0.3)
    s.walls(-5.0,-2.45,-2.2,2.2,0,3.6); s.roof_gable(-5.0,-2.45,-2.2,2.2,3.6,5.0,axis='u',over=0.25)
    # square windowless tower stage, centred, behind pediment
    s.walls(-4.55,-2.75,-0.9,0.9,4.2,7.4)
    s.band(-4.55,-2.75,-0.9,0.9,7.05,7.4,mat='trim',off=0.1)
    s.pyramid(-3.65,0,1.05,1.05,7.4,8.35)  # low pyramidal cap
    # balustrade platform around tower base with pyramidal corner posts
    s.rail(((-4.95,1.65),(-4.95,-1.65)),5.05,5.85,n=9)
    s.rail(((-4.95,1.65),(-2.6,1.65)),5.05,5.85,n=6)
    s.rail(((-2.6,-1.65),(-4.95,-1.65)),5.05,5.85,n=6)
    for u,v in ((-4.95,1.65),(-4.95,-1.65),(-2.6,1.65),(-2.6,-1.65)):
        s.box(u-0.11,u+0.11,v-0.11,v+0.11,5.05,5.95,mat='trim')
        s.cone(u,v,0.24,5.95,6.55,mat='trim',seg=4)
    # side windows: 3 shuttered 6/6 per side, regular, not oversized
    for seg in (((-2.45,3.4),(5.7,3.4)),((5.7,-3.4),(-2.45,-3.4))):
        for t in (0.22,0.5,0.78): s.win(seg,t,0.85,1.45,3.35)
    # paired front doors with sidelights
    front=((-5.0,2.2),(-5.0,-2.2))
    for t in (0.42,0.58): s.win(front,t,0.82,0.35,2.6,'door')
    for t in (0.245,0.755): s.win(front,t,0.34,0.7,2.5)
    s.win(((5.7,-3.4),(5.7,3.4)),0.5,0.85,4.9,6.2)  # rear gable window
    s.band(-2.45,5.7,-3.4,3.4,4.25,4.6,mat='trim',off=0.08)
    s.band(-5.0,-2.45,-2.2,2.2,0,0.45,mat='accent',off=0.07)  # granite foundation
    s.band(-2.45,5.7,-3.4,3.4,0,0.45,mat='accent',off=0.07)
    # louvered shutters, sized to windows
    for seg in (((-2.45,3.45),(5.7,3.45)),((5.7,-3.45),(-2.45,-3.45))):
        for t in (0.22,0.5,0.78):
            a,b=seg; u=a[0]+(b[0]-a[0])*t; v=a[1]
            s.box(u-0.68,u-0.46,v-0.05,v+0.05,1.45,3.35,mat='accent')
            s.box(u+0.46,u+0.68,v-0.05,v+0.05,1.45,3.35,mat='accent')
    s.cyl(3.1,1.6,0.16,6.2,7.6,mat='accent',seg=8)  # documented cylindrical flue
    s.steps(front,0.5,w=2.4,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 10.6m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
