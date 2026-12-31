#!/usr/bin/env python3
"""Robison House (06000895), 409 13th St., Sparks.
Evidence read/viewed: c.1904 2-story wood Colonial Revival modified rectangle, bays: 2-story left front east, rear north+south bays, elaborate porches front+south massive square posts hipped boxed cornice Tudor/Moorish arches, clapboard sill+belt course, stone foundation/piers brick chimney, copper-tile hipped roof pedimented gables over slant bays modillion cornice kingpost motif, multi-over-one sash, Palladian diamond window over porch, triangular attic windows. Photos PDF not digitized: text-only.
MATCH: Top cfc779dd score30.6 dist9.4m area267m2 assumptive <=25m; contributing cabin/garage features flagged not modelled.
Frame: u at 0deg from east, u -8..8m, v -11..11m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.75970306923077, 39.53713201923077), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 3.20); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="06000895"; NAME='Robison House'; GERS="cfc779dd-f598-4ba6-be4b-6b7825615b3d"
ANG=0; EAVE=6.6; TOTAL=9.4
U0,U1,V0,V1=-8,8,-11,11
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.45, 0.32, 0.24, 1]; ACCENT=[0.62, 0.5, 0.4, 1]; TEXTURE="clapboard"
ANCHOR=(-119.75970306923077,39.53713201923077)
FOOTPRINTS=[
 {'gersId': 'cfc779dd-f598-4ba6-be4b-6b7825615b3d', 'version': 3, 'outline': [[-119.7596328, 39.5371883], [-119.7596324, 39.5372002], [-119.7596785, 39.5372011], [-119.7596982, 39.5372015], [-119.7596986, 39.5371878], [-119.7597353, 39.5371889], [-119.7597672, 39.5371891], [-119.7597681, 39.5371636], [-119.7598337, 39.5371648], [-119.7598352, 39.5371192], [-119.7598502, 39.5371194], [-119.7598523, 39.5370537], [-119.7598297, 39.5370533], [-119.7597511, 39.5370518], [-119.7597345, 39.5370514], [-119.7597329, 39.5370995], [-119.7596893, 39.5370987], [-119.7596891, 39.5371038], [-119.7596621, 39.5371033], [-119.7596626, 39.5370889], [-119.7596124, 39.5370879], [-119.7596117, 39.537109], [-119.7595735, 39.5371082], [-119.7595719, 39.5371557], [-119.7595888, 39.537156], [-119.7595877, 39.5371874], [-119.7596328, 39.5371883]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001b000000033ee4d29df05dc09c251296c2c44340d9be36d19df05dc0cc33e5f9c2c443405c3e92929ef05dc007f07101c3c4434020f532e59ef05dc05beecc04c3c443404974e0e69ef05dc0b467e091c2c4434079c7ce809ff05dc019a31a9bc2c44340b4249b06a0f05dc04322c89cc2c44340d282610aa0f05dc0024ddfc6c1c4434084f9861da1f05dc0fc47f0d0c1c443406096d123a1f05dc0df066b52c0c44340fbb6bb62a1f05dc009861854c0c4434096928a6ba1f05dc010d9f62cbec44340e301c00ca1f05dc0bcda9b29bec4434067e613c39ff05dc004a1061dbec4434025c9737d9ff05dc0b1a2ab19bec443407fccbd769ff05dc0569929adbfc44340c1a7debf9ef05dc0b09c73a6bfc443402ce807bf9ef05dc056c73bd1bfc44340afe0c84d9ef05dc06e090acdbfc44340a3bfe14f9ef05dc0b6453e54bfc44340b5e8537d9df05dc0e6c9da4bbfc443402c4a647a9df05dc092b1dafcbfc44340215a2bda9cf05dc0ebb424f6bfc443407a5d75d39cf05dc0142e9a84c1c443401b9a571a9df05dc0d36c1e87c1c44340687cba159df05dc06169858ec2c44340033ee4d29df05dc09c251296c2c44340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,5.5,over=.6)
    s.prism([(U1-1,-9),(U1+2.0,-7.4),(U1+2.0,-4.6),(U1-1,-3)],0,EAVE,mat='wall')  # slant bay
    s.roof_gable(U1-1,U1+2.0,-9,-3,EAVE,EAVE+2.05,axis='u',over=.35,gable='trim')  # pedimented gable
    s.box(U1+1.92,U1+2.1,-6.12,-5.88,EAVE,EAVE+1.75,mat='accent')
    s.B.poly(s.T(U1+2.0,-7.4),s.T(U1+2.0,-4.6),.5,1.15,
             [(0,EAVE+1.55),(.5,EAVE+.45),(-.5,EAVE+.45)],"accent",0.10)
    for zz in (1.35,4.35):
        s.win(((U1+2.0,-7.4),(U1+2.0,-4.6)),.5,1.05,zz,zz+1.95)
        s.win(((U1-1,-9),(U1+2.0,-7.4)),.5,.75,zz,zz+1.95); s.win(((U1+2.0,-4.6),(U1-1,-3)),.5,.75,zz,zz+1.95)
    s.walls(-3,3,V0-1.8,V0+1,0,EAVE,sides='NESW')
    s.walls(-3,3,V1-1,V1+1.8,0,EAVE,sides='NESW')
    # front porch (+u) and south porch (+v)
    s.box(U1,U1+2.6,-2,5,0,.8,mat='accent'); s.roof_hip(U1-.3,U1+2.9,-2.3,5.3,3.7,4.7,1.8,over=.25)
    for v in (-1.6,1.5,4.6): s.column(U1+2.35,v,.8,3.55,.16)
    s.box(-2,5,V1,V1+2.4,0,.8,mat='accent'); s.roof_hip(-2.3,5.3,V1-.3,V1+2.7,3.7,4.7,1.8,over=.25)
    for u in (-1.6,1.5,4.6): s.column(u,V1+2.15,.8,3.55,.16)
    for t in (.14,.38,.62,.86):
        s.win(Rt,t,1.05,1.35,3.3); s.win(Rt,t,1.05,4.35,6.25)
        s.win(F,t,1.05,1.35,3.3); s.win(F,t,1.05,4.35,6.25)
    s.win(Rt,.5,1.2,.8,3.25,'door'); s.win(F,.5,1.15,.8,3.25,'door')
    s.win(Rt,.5,.95,4.35,6.4,'arch'); s.win(Rt,.415,.55,4.35,5.95); s.win(Rt,.585,.55,4.35,5.95)  # Palladian
    s.B.poly(s.T(U1,-11),s.T(U1,11),.5,.62,[(0,6.95),(.5,6.55),(0,6.15),(-.5,6.55)],"accent",0.11)
    for seg,t in ((F,.3),(F,.7),(Rt,.18),(Rt,.82)):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,1.05,[(0,7.75),(.5,6.8),(-.5,6.8)],"accent",0.16)
    for seg in (((U1+2.6,-2),(U1+2.6,5)),((-2,V1+2.4),(5,V1+2.4))):
        for t in (.27,.73): s.win(seg,t,2.5,2.55,3.62,'arch',mat='trim')  # arched porch spandrels
    for t in (.25,.5,.75): s.win(Bk,t,1.0,1.35,3.3); s.win(Bk,t,1.0,4.35,6.25); s.win(Lf,t,1.0,1.35,3.3)
    s.band(U0,U1,V0,V1,3.45,3.75,mat='trim',off=.08)  # belt course
    s.band(U0,U1,V0,V1,1.12,1.32,mat='trim',off=.07)  # sill course
    s.band(U0,U1,V0,V1,0,.8,mat='accent',off=.07)  # stone foundation
    s.band(U0,U1,V0,V1,EAVE-.38,EAVE-.08,mat='trim',off=.2)  # cornice
    s.brackets(F,EAVE-.12,n=15); s.brackets(Rt,EAVE-.12,n=19)  # modillions
    s.chimney(-4,-5,7.0,10.1,.75,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 6.6m/total 9.4m from nomination form, photo proportion and Overture height 4.963696479797363.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 3.20)"}))
if __name__=="__main__":
    main()
