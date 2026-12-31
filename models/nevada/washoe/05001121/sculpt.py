#!/usr/bin/env python3
"""Kind, J. Clarence, House (05001121), 751 Marsh Ave., Reno.
Evidence read/viewed: 1934 Tudor/Cotswold: false half-timbering, steep flared gabled roof, small panes/dormers, brick+stucco, asymmetrical, dominant front gable 1-story bedroom wing, brick first floor, half-timber stucco second, chimneys both ends. Photo1 stone/brick cottage front gable left, long roof right.
MATCH: Top 8208893f score38.9 dist1.1m area186m2 score>=34; near-duplicate 221m2 candidate same house, top kept.
Frame: u at 60deg from east, u -11..11m, v -7.5..7.5m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.82277901, 39.51842456), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 2.90); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="05001121"; NAME='Kind, J. Clarence, House'; GERS="8208893f-376f-4bdc-9c13-75c8dc778c43"
ANG=60; EAVE=5.0; TOTAL=8.6
U0,U1,V0,V1=-8.5,8.5,-5,5
WALL=[0.6, 0.42, 0.32, 1]; ROOF=[0.36, 0.3, 0.25, 1]; ACCENT=[0.88, 0.82, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-119.82277901,39.51842456)
FOOTPRINTS=[
 {'gersId': '8208893f-376f-4bdc-9c13-75c8dc778c43', 'version': 3, 'outline': [[-119.8227647, 39.5183888], [-119.8226668, 39.5185224], [-119.8227206, 39.518546], [-119.822791, 39.5184499], [-119.8228382, 39.5184707], [-119.8228766, 39.5184182], [-119.822832, 39.5183986], [-119.8228537, 39.5183689], [-119.8227396, 39.5183187], [-119.8227069, 39.5183634], [-119.8227647, 39.5183888]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000068b3452da8f45dc06c4e6f905ac243405160a692a6f45dc0291f27f15ec24340b6af4d74a7f45dc05ebc1fb75fc243405c1c959ba8f45dc0a78efa905cc2434092b98d61a9f45dc09537763f5dc2434032699d02aaf45dc05a530f875bc243408c868c47a9f45dc066a5a4e25ac2434020b990a2a9f45dc0ba6180e959c24340f2c7fec3a7f45dc0dfb3644458c24340636cd73aa7f45dc0c0385dbb59c2434068b3452da8f45dc06c4e6f905ac24340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=.4)
    s.walls(-8.2,-3.0,V1-2.4,V1+2.7,0,4.15)  # dominant asymmetrical front gable wing
    s.roof_gable(-8.2,-3.0,V1-2.4,V1+2.7,4.15,7.7,axis='v',over=.32,gable='trim')
    s.roof_shed_v(U0,U1,V1-1.05,V1+.38,EAVE+.72,EAVE-.1,over=.05)  # flared eaves
    s.roof_shed_v(U0,U1,V0-.38,V0+1.05,EAVE-.1,EAVE+.72,over=.05)
    s.band(U0,U1,V0,V1,2.85,EAVE,mat='trim',off=.045)  # half-timber stucco upper
    for u in (-7.5,-5.5,-1.5,.5,2.5,4.5,6.5,8.0):
        s.box(u-.09,u+.09,V1+.02,V1+.17,2.85,EAVE,mat='accent'); s.box(u-.09,u+.09,V0-.17,V0-.02,2.85,EAVE,mat='accent')
    for u in (-1.5,2.5,6.5):
        s.B.poly(s.T(u,V1+.1),s.T(u+1.6,V1+.1),.5,1.6,
                 [(-.5,3.0),(-.4,3.0),(.5,4.85),(.4,4.85)],"accent",0.08)
    for u in (-6.9,-6.05,-5.2): s.win(((-8.2,V1+2.7),(-3.0,V1+2.7)),(u+8.2)/5.2,.58,1.0,2.75)
    s.win(((-8.2,V1+2.7),(-3.0,V1+2.7)),.5,.75,4.65,6.15)
    for u in (-7.6,-5.6,-3.6): s.box(u-.08,u+.08,V1+2.68,V1+2.84,4.15,6.3,mat='accent')
    for t in (.58,.74,.9):
        s.win(F,t,1.05,1.05,2.7); s.win(F,t,.9,3.55,4.8)
    s.win(F,.42,1.15,.1,2.7,'door')
    for t in (.2,.5,.8): s.win(Bk,t,1.05,1.05,2.7); s.win(Bk,t,.9,3.55,4.8)
    for seg in (Lf,Rt): s.win(seg,.5,1.0,1.05,2.7); s.win(seg,.5,.85,3.55,4.8)
    s.dormer(1.2,V1-1.7,'S',5.55,w=.92,h=1.15); s.dormer(5.2,V1-1.7,'S',5.55,w=.92,h=1.15)
    s.chimney(U0+.4,0,4.2,9.15,.85,mat='accent'); s.chimney(U1-.4,0,4.2,9.15,.85,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 5.6m/total 8.8m from nomination form, photo proportion and Overture height 4.309377193450928.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 2.90)"}))
if __name__=="__main__":
    main()
