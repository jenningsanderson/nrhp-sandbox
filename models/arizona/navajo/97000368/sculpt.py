#!/usr/bin/env python3
"""Ellsworth, Abner, House (97000368), 260 N. 8th St., Show Low.
Evidence: Two-story brick Colonial Revival 47x40ft + 24x12ft rear woodframe shed, cross-hipped roof higher cross gables, wood shingles gable ends, wall dormers N/E/W, south full-height recessed porch (4 square posts, pediment cross-gable, 2nd-story sleeping porch/balustrade), NE 1-story porch, 2/2 windows. Photo 1 viewed (vacant/boarded then).
MATCH: Nearest candidate rejected: 360.5m2 L-shaped merged/oversize vs 47x40ft=175m2. Chosen 2nd score23.6 dist16.4m area199.8, 16.3x12.3m fits house+shed; identity_held, extant status to verify by judge. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.3m at 0deg, v depth 12.3m. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="97000368"; NAME="Ellsworth, Abner, House"; GERS="9659988e-d78d-4a14-aa3f-7f1d9d2e68fd"
ANG=0; EAVE=6.6; TOTAL=10.0; W=16.3; D=12.3
WALL=[0.58, 0.32, 0.26, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-110.0339935,34.2519715)
FOOTPRINTS=[{'gersId': '9659988e-d78d-4a14-aa3f-7f1d9d2e68fd', 'version': 2, 'outline': [[-110.033905, 34.251916], [-110.033905, 34.252027], [-110.034082, 34.252027], [-110.034082, 34.251916], [-110.033905, 34.251916]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f08ae07f2b825bc069ab92c83e204140f08ae07f2b825bc0c05ab56b4220414077d844662e825bc0c05ab56b4220414077d844662e825bc069ab92c83e204140f08ae07f2b825bc069ab92c83e204140",-110.0339935,34.2519715)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: cross-hipped roof with higher cross gables (wood-shingle
    # gable ends), openings on modelled walls (E/W were on the bbox frame),
    # NE porch added.
    s.walls(-7,7,-6,6,0,EAVE)
    s.roof_hip(-7,7,-6,6,EAVE,9.2,3.6,over=0.45)            # cross-hip base
    s.roof_gable(-3.0,3.0,-6,6,7.1,TOTAL+0.2,axis='v',over=0.3,gable='roof')
    s.roof_gable(-7,7,-2.6,2.6,7.1,TOTAL-0.1,axis='u',over=0.3,gable='roof')
    south=((7,-6),(-7,-6)); north=((-7,6),(7,6))
    west=((-7,-6),(-7,6)); east=((7,6),(7,-6))
    s.win(south,0.5,1.25,0.2,2.9,'door'); s.win(south,0.5,1.1,3.8,6.1,'door')
    for t in (0.16,0.84):
        s.win(south,t,0.95,1.0,3.0); s.win(south,t,0.95,4.2,6.2)
    for t in (0.3,0.7):
        s.win(north,t,0.95,1.0,3.0); s.win(north,t,0.95,4.2,6.2)
        s.win(west,t,0.95,1.0,3.0); s.win(west,t,0.95,4.2,6.2)
        s.win(east,t,0.95,1.0,3.0); s.win(east,t,0.95,4.2,6.2)
    # south full-height porch + sleeping porch
    s.box(-3.4,3.4,-7.6,-6,3.45,3.7,mat='trim')
    s.box(-3.4,3.4,-7.6,-6,6.7,6.95,mat='trim')
    s.box(-3.4,3.4,-7.6,-6,0,0.3,mat='trim')
    for u in (-3.2,-1.1,1.1,3.2): s.column(u,-7.35,0.3,6.7,0.18)
    s.rail(((-3.4,-7.5),(3.4,-7.5)),3.7,4.55,n=11)
    s.roof_gable(-3.6,3.6,-7.8,-5.8,6.95,8.7,axis='v',over=0.25)
    # NE one-story porch
    s.box(3.5,7.2,6,7.7,0,0.3,mat='trim')
    s.box(3.4,7.3,5.95,7.8,2.9,3.12,mat='roof')
    for u in (3.8,7.0): s.column(u,7.5,0.3,2.9,0.13)
    # wall dormers offset from the cross gables
    s.dormer(-5.7,3.8,'W',6.7,w=1.2,h=1.5,depth=1.4)
    s.dormer(5.7,-3.8,'E',6.7,w=1.2,h=1.5,depth=1.4)
    s.dormer(-4.6,4.7,'N',6.7,w=1.2,h=1.5,depth=1.4)
    s.walls(-7,-3.5,6,8.2,0,3.0,mat='trim'); s.roof_shed_v(-7,-3.5,6,8.2,3.4,3.0)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 10.0m from nomination form, photo proportion and footprint scale; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
