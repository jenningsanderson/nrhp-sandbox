#!/usr/bin/env python3
"""Patrick Ranch House (03000417), 1225 Gordon Ave., Reno.
Evidence read/viewed: c.1901 Folk Victorian/Queen Anne 2-story, stone foundation, 3-wrap porch NE with stone railing wall, second-story balcony square columns wood railing, 8:12 roof boxed eaves frieze, horizontal v-groove siding, tall 1/1 sash, two-story sloping bay north, offset front door. Photo1 two-story house, full porch+balcony, front gable.
MATCH: Top 89fdb853 score34.9 dist5.1m area191m2 ML rectangle 21.1x9.0, score>=34; porch/bay modelled inside rectangle.
Frame: u at 1deg from east, u -10.5..10.5m, v -4.5..4.5m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.81859285, 39.51214035), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 2.90); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="03000417"; NAME='Patrick Ranch House'; GERS="89fdb853-53dc-4efc-bb28-51a89b790075"
ANG=1; EAVE=6.2; TOTAL=9.0
U0,U1,V0,V1=-10.5,10.5,-4.5,4.5
WALL=[0.42, 0.36, 0.3, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="clapboard"
ANCHOR=(-119.81859285,39.51214035)
FOOTPRINTS=[
 {'gersId': '89fdb853-53dc-4efc-bb28-51a89b790075', 'version': 4, 'outline': [[-119.8184708, 39.512182], [-119.8187159, 39.5121802], [-119.8187149, 39.5120987], [-119.8184698, 39.5121005], [-119.8184708, 39.512182]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c8ae59d361f45dc0c9cc052e8fc14340c6cd5fd765f45dc05254ec1e8fc14340de0f2ed365f45dc07d6940738cc14340e0f027cf61f45dc0f4e159828cc14340c8ae59d361f45dc0c9cc052e8fc14340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0+2.2,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+2.2,U1,V0,V1,EAVE,TOTAL,axis='u',over=.5)
    s.walls(1.2,6.2,V1-2.2,V1+.35,0,EAVE,sides='NESW')  # clear front cross gable
    s.roof_gable(1.2,6.2,V1-2.2,V1+.35,EAVE,TOTAL+.25,axis='v',over=.45,gable='trim')
    s.win(((1.2,V1+.35),(6.2,V1+.35)),.5,.85,6.9,8.15)
    bay=[(-10.5,-2.1),(-8.7,-3.5),(-6.1,-3.5),(-6.1,3.5),(-8.7,3.5),(-10.5,2.1)]
    s.prism(bay,0,EAVE,mat='wall')  # two-story sloping polygonal bay
    s.roof_hip(-10.5,-6.1,-3.5,3.5,EAVE,TOTAL-.85,1.7,over=.42)
    for zz in (1.3,4.1):
        s.win(((-10.5,-2.1),(-10.5,2.1)),.5,1.35,zz,zz+1.85)
        s.win(((-10.5,2.1),(-8.7,3.5)),.5,.8,zz,zz+1.85); s.win(((-8.7,-3.5),(-10.5,-2.1)),.5,.8,zz,zz+1.85)
    s.box(U0,U1,V1,V1+2.0,0,.8,mat='accent')
    s.box(U0,0.2,V1+1.72,V1+2.0,.8,1.55,mat='accent'); s.box(2.6,U1,V1+1.72,V1+2.0,.8,1.55,mat='accent')
    s.box(U0,U1,V1,V1+2.0,3.32,3.56,mat='trim'); s.box(U0,U1,V1+1.82,V1+2.02,3.02,3.32,mat='trim')
    for u in (-9.8,-6.6,-3.4,-.2,3.0,6.2,9.4):
        s.box(u-.13,u+.13,V1+1.67,V1+1.93,.8,3.32,mat='trim'); s.box(u-.12,u+.12,V1+1.68,V1+1.92,3.56,6.0,mat='trim')
    s.rail(((U0,V1+1.85),(U1,V1+1.85)),3.56,4.5,n=30)
    s.roof_hip(U0,U1,V1-.2,V1+2.3,6.3,7.05,2.4,over=.22)
    s.steps(((0.2,V1+2.0),(2.6,V1+2.0)),.5,w=2.0,top=.8,n=4)
    for t in (.18,.42,.68,.88):
        s.win(F,t,1.0,1.3,3.15); s.win(F,t,1.0,4.1,5.95)
    s.win(F,.55,1.15,.8,3.1,'door')
    for t in (.2,.5,.8): s.win(Bk,t,1.0,1.3,3.1); s.win(Bk,t,1.0,4.1,5.9)
    s.win(Rt,.5,1.0,1.3,3.1); s.win(Rt,.5,1.0,4.1,5.9)
    s.band(U0+2.2,U1,V0,V1,5.75,6.2,mat='trim',off=.08)
    s.chimney(6,-2,6.8,9.6,.7,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 6.2m/total 9.0m from nomination form, photo proportion and Overture height 4.408864498138428.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 2.90)"}))
if __name__=="__main__":
    main()
