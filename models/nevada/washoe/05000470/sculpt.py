#!/usr/bin/env python3
"""Miller--Rowe--Holgate House (05000470), 18 Winter St., Reno.
Evidence read/viewed: 2-story simplified Colonial Revival rectangular concrete foundation front gable, brick chimney rear, projecting 2-story bay north of front door, attached porch square posts lattice, balcony above decorative railing, paneled door 3 lights, stretcher brick veneer soldier-course arches, 4/1 2/2 3/3 sash. Photo1 brick house bay left, porch+balcony centre.
MATCH: Top 982a3640 score90 point-in-footprint area124m2 (named Rolled Mountain Creamery, current use); accepted.
Frame: u at 14deg from east, u -10..10m, v -3.6..3.6m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.8222554125, 39.5220555125), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 3.40); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="05000470"; NAME='Miller--Rowe--Holgate House'; GERS="982a3640-1bc7-411d-ae71-791b48cbbc21"
ANG=14; EAVE=6.3; TOTAL=8.8
U0,U1,V0,V1=-10,10,-3.6,3.6
WALL=[0.52, 0.3, 0.22, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-119.8222554125,39.5220555125)
FOOTPRINTS=[
 {'gersId': '982a3640-1bc7-411d-ae71-791b48cbbc21', 'version': 3, 'outline': [[-119.8223261, 39.5220194], [-119.822316, 39.5220213], [-119.8223182, 39.5220282], [-119.8222666, 39.5220379], [-119.8222676, 39.5220462], [-119.8220933, 39.5220791], [-119.822109, 39.5221285], [-119.8223465, 39.5220835], [-119.8223261, 39.5220194]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006c89a6fda0f45dc053701d88d1c2434090be49d3a0f45dc05fa80d98d1c24340f5f983dca0f45dc07d4befd1d1c24340f6e51604a0f45dc0e2e24d23d2c24340dea34808a0f45dc02300ee68d2c24340b070372d9df45dc06a36ea7cd3c24340d32f116f9df45dc09fe74f1bd5c24340b9de3653a1f45dc0ff23d3a1d3c243406c89a6fda0f45dc053701d88d1c24340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=.45)
    s.walls(-3.0,3.0,V1-2.0,V1+.25,0,EAVE,sides='NESW')  # front cross gable
    s.roof_gable(-3.0,3.0,V1-2.0,V1+.25,EAVE,TOTAL+.3,axis='v',over=.42,gable='trim')
    s.win(((-3.0,V1+.25),(3.0,V1+.25)),.5,.8,6.95,8.1)
    bay=[(-9.4,V1-.6),(-8.5,V1+2.1),(-4.9,V1+2.1),(-4.0,V1-.6)]
    s.prism(bay,0,EAVE,mat='wall')  # projecting polygonal two-story bay
    s.roof_hip(-9.4,-4.0,V1-.6,V1+2.1,EAVE,EAVE+1.35,1.7,over=.3)
    for zz in (1.25,4.25):
        for t in (.25,.5,.75): s.win(((-8.5,V1+2.1),(-4.9,V1+2.1)),t,.85,zz,zz+1.9,'arch')
        s.win(((-9.4,V1-.6),(-8.5,V1+2.1)),.5,.7,zz,zz+1.9,'arch')
        s.win(((-4.9,V1+2.1),(-4.0,V1-.6)),.5,.7,zz,zz+1.9,'arch')
    s.box(-2.5,2.5,V1,V1+2.2,0,.6,mat='trim'); s.box(-2.5,2.5,V1,V1+2.2,3.3,3.55,mat='trim')
    for u in (-2.3,2.3): s.column(u,V1+2.0,.6,3.3,.11); s.column(u,V1+2.0,3.55,5.9,.10)
    s.rail(((-2.5,V1+2.1),(2.5,V1+2.1)),3.55,4.5,n=10)
    s.roof_shed_v(-2.8,2.8,V1-.2,V1+2.5,6.15,5.8,over=.2)
    s.win(F,.5,1.15,.6,3.1,'door')
    for t in (.68,.85):
        s.win(F,t,1.0,1.3,3.25,'arch'); s.win(F,t,1.0,4.3,6.05,'arch')
    s.win(F,.5,1.0,4.3,6.05,'arch')
    for t in (.2,.5,.8): s.win(Bk,t,1.0,1.3,3.2); s.win(Bk,t,1.0,4.3,6.0)
    for seg in (Lf,Rt): s.win(seg,.5,1.0,1.3,3.2); s.win(seg,.5,1.0,4.3,6.0)
    s.chimney(6,V0-.35,3.0,9.5,.75,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 6.3m/total 8.8m from nomination form, photo proportion and Overture height 4.8341450691223145.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 3.40)"}))
if __name__=="__main__":
    main()
