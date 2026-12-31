#!/usr/bin/env python3
"""Peach Springs Trading Post (03001196), 863 W AZ 66, Peach Springs.
Evidence: 1928 Pueblo Revival trading post: uncoursed cobble stone in concrete, larger corner cobbles, concrete sills/lintels, two stories in front/one at rear, shed roof sloping front-to-rear behind low straight front parapet, stepped side parapets, symmetrical east/west wings flanking central bay, recessed front porch on four unhewn ponderosa vigas, rock pillars on massive bases, central 4ft 9-light door, second west door, casement/double-hung wood windows. Photos 1-3 viewed (construction + front).
MATCH: Chosen 307.2m2 candidate score29.5 dist10.5m over nearer 108.7m2 (6.3m): winged two-story-front massing/area convergence; smaller footprint cannot hold central bay+wings. Stone gas station to east is Osterman (09000543) ~150m away, not this footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21.5m at 11.3deg, v depth 15.6m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03001196"; NAME="Peach Springs Trading Post"; GERS="4fd51213-2f66-44b2-9aab-358554f37317"
ANG=11.3; EAVE=6.4; TOTAL=7.4; W=21.5; D=15.6
WALL=[0.55, 0.48, 0.42, 1]; ROOF=[0.45, 0.38, 0.33, 1]; ACCENT=[0.25, 0.2, 0.16, 1]; TEXTURE="stone"
ANCHOR=(-113.42746933,35.52905562)
FOOTPRINTS=[
 {'gersId': '4fd51213-2f66-44b2-9aab-358554f37317', 'version': 1, 'outline': [[-113.4275934, 35.5290905], [-113.4275591, 35.528952], [-113.4273266, 35.52899], [-113.4273558, 35.5291079], [-113.427488, 35.5290863], [-113.4274931, 35.529107], [-113.4275934, 35.5290905]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000123fb5b05d5b5cc0e90fcd3cb9c34140dce6d7205d5b5cc0af93fab2b4c341407fedaa51595b5cc09df4bef1b5c34140613024cc595b5cc01247c3ceb9c34140addba0f65b5b5cc07ea19119b9c3414001f1040c5c5b5cc0d78a36c7b9c34140123fb5b05d5b5cc0e90fcd3cb9c34140",-113.42746933,35.52905562)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_shed_v(-W2,W2,-D2,D2,EAVE-1.6,EAVE,over=0.3)  # slopes front(+v) to rear
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.12,1.0,1.0,2.6,'rect')
    s.win(F,0.3,1.0,1.0,2.6,'rect')
    s.win(F,0.7,1.0,1.0,2.6,'rect')
    s.win(F,0.88,1.0,1.0,2.6,'rect')
    s.win(F,0.12,1.0,4.0,5.6,'rect')
    s.win(F,0.3,1.0,4.0,5.6,'rect')
    s.win(F,0.7,1.0,4.0,5.6,'rect')
    s.win(F,0.88,1.0,4.0,5.6,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.25,1.0,1.0,2.6,'rect')
    s.win(Lf,0.5,1.0,1.0,2.6,'rect')
    s.win(Lf,0.75,1.0,1.0,2.6,'rect')
    s.win(Lf,0.25,1.0,4.0,5.6,'rect')
    s.win(Lf,0.5,1.0,4.0,5.6,'rect')
    s.win(Lf,0.75,1.0,4.0,5.6,'rect')
    s.win(Rt,0.25,1.0,1.0,2.6,'rect')
    s.win(Rt,0.5,1.0,1.0,2.6,'rect')
    s.win(Rt,0.75,1.0,1.0,2.6,'rect')
    s.win(Rt,0.25,1.0,4.0,5.6,'rect')
    s.win(Rt,0.5,1.0,4.0,5.6,'rect')
    s.win(Rt,0.75,1.0,4.0,5.6,'rect')
    s.win(Bk,0.25,1.0,1.0,2.6,'rect')
    s.win(Bk,0.5,1.0,1.0,2.6,'rect')
    s.win(Bk,0.75,1.0,1.0,2.6,'rect')
    s.win(Bk,0.25,1.0,4.0,5.6,'rect')
    s.win(Bk,0.5,1.0,4.0,5.6,'rect')
    s.win(Bk,0.75,1.0,4.0,5.6,'rect')
    # Stage 3: materials/refinement + documented features
    s.box(-W2,W2,D2-0.25,D2+0.05,6.4,7.0,mat='wall')  # front parapet
    for sx in (-1,1):
        s.box(sx*W2-0.2,sx*W2+0.2,-D2,D2,6.0,6.9,mat='wall')  # stepped side parapets (simplified)
    s.box(-3.6,3.6,D2-1.6,D2,3.15,3.4,mat='trim')  # recessed porch roof / 2nd-story floor on vigas
    for u in (-3.2,-1.1,1.1,3.2): s.column(u,D2-0.25,0.35,3.15,0.17,mat='accent')  # ponderosa vigas/posts
    for u in (-1.5,1.5): s.box(u-0.95,u+0.95,D2-0.55,D2+0.05,0,0.65,mat='wall')  # pillar bases/seating
    s.steps(F,0.5,w=2.2,top=0.35,n=3)
    # Stage 5 fix: wings proud of recessed central porch; vigas/pillars/cobble legible
    for sx in (-1,1):
        s.box(min(sx*3.9,sx*W2),max(sx*3.9,sx*W2),D2,D2+0.85,0,6.4,mat='wall')  # wing fronts
        s.box(min(sx*3.9,sx*W2),max(sx*3.9,sx*W2),D2+0.8,D2+0.95,6.4,7.0,mat='wall')  # wing parapets
        seg=((sx*4.6,D2+0.85),(sx*10.0,D2+0.85)) if sx>0 else ((sx*10.0,D2+0.85),(sx*4.6,D2+0.85))
        s.win(seg,0.28,1.05,1.0,2.65); s.win(seg,0.72,1.05,1.0,2.65)
        s.win(seg,0.28,1.05,4.0,5.65); s.win(seg,0.72,1.05,4.0,5.65)
        s.box(sx*3.9-0.55,sx*3.9+0.55,D2-0.4,D2+0.85,0,3.15,mat='wall')  # rock pillar on massive base
        s.box(sx*3.9-0.75,sx*3.9+0.75,D2-0.55,D2+0.9,0,0.7,mat='trim')
    for u in (-3.2,-1.1,1.1,3.2): s.column(u,D2-0.15,0.35,3.2,0.26,mat='accent')  # unhewn ponderosa vigas, enlarged
    s.box(-3.9,3.9,D2-1.7,D2+0.1,3.2,3.5,mat='accent')  # porch beam/shadow line, centre stays recessed
    s.win(F,0.5,1.45,0.2,2.9,'door')  # central 4ft 9-light door on recessed wall
    for h in (1.6,3.3,5.0): s.band(-W2,W2,-D2,D2+0.85,h,h+0.16,mat='accent',off=0.04)  # cobble coursing suggestion
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 7.4m from nomination form stories + photo proportion; Overture height None not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
