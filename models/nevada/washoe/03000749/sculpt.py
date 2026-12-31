#!/usr/bin/env python3
"""Upson, Pearl, House (03000749), 937 Jones St., Reno.
Evidence read/viewed: Pearl Upson House 2-story red brick common bond rock foundation, rectangular, gable-on-hip roof vent west gable, small gable over two-story bay south front, single-story hipped kitchen east, boxed eaves, one chimney north, wrap porch west+south hipped roof 4 Doric columns west square shingle columns south shingle railing, 1/1 sash. Photo1 brick house wrap porch, hip/gable roof.
MATCH: Top bf699287 score37.0 dist3.0m area194m2 score>=34 accepted.
Frame: u at 12deg from east, u -9.5..9.5m, v -6.4..6.4m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.82472795, 39.52221530833334), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Held pending independent judge (sculptor a558ba99-df9a-4c6c-af6d-d579749e8a49); same-agent self-check only.
"""
import math, sys
from pathlib import Path
REF="03000749"; NAME='Upson, Pearl, House'; GERS="bf699287-0302-487e-852c-66a65b437950"
ANG=12; EAVE=6.4; TOTAL=9.2
U0,U1,V0,V1=-9.5,9.5,-6.4,6.4
WALL=[0.52, 0.27, 0.2, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-119.82472795,39.52221530833334)
FOOTPRINTS=[
 {'gersId': 'bf699287-0302-487e-852c-66a65b437950', 'version': 3, 'outline': [[-119.8248437, 39.5222003], [-119.8248261, 39.5221392], [-119.8246871, 39.5221631], [-119.8246924, 39.5221817], [-119.8246758, 39.5221845], [-119.8246824, 39.5222074], [-119.8246172, 39.5222186], [-119.8246388, 39.5222934], [-119.8247177, 39.5222799], [-119.8247134, 39.5222648], [-119.8248262, 39.5222455], [-119.8248146, 39.5222053], [-119.8248437, 39.5222003]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000f2f33a3dcaf45dc00f3b9d75d7c24340c81869f3c9f45dc0d4fa1175d5c24340b8fb66acc7f45dc0c8d68e3dd6c24340a0d0a1c2c7f45dc0eb0896d9d6c243405eb3017dc7f45dc033fd12f1d6c243408e65b098c7f45dc0565d2cb1d7c24340066e3887c6f45dc0742e200fd8c24340d040d1e1c6f45dc055f59782dac24340ab7bbf2cc8f45dc0d8ed5811dac24340ab64b61ac8f45dc00eedad92d9c243409378d4f3c9f45dc0d87dc7f0d8c24340da102dc3c9f45dc021a68e9fd7c24340f2f33a3dcaf45dc00f3b9d75d7c24340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0+1.5,U1-2.5,V0,V1,0,EAVE)
    s.roof_hip(U0+1.5,U1-2.5,V0,V1,EAVE,TOTAL,4.2,over=.55)
    s.roof_gable(U0+1.5,U0+6.5,V0+2,V1-2,TOTAL-1.5,TOTAL+.2,axis='u',over=.3)  # gable-on-hip
    s.walls(U1-2.5,U1+1.8,-4.2,2.2,0,3.4)  # kitchen wing
    s.roof_hip(U1-2.5,U1+1.8,-4.2,2.2,3.4,5.2,1.8,over=.4)
    s.walls(-6.5,-2.5,V1-1,V1+1.3,0,EAVE,sides='NESW')  # two-story bay
    s.roof_gable(-6.5,-2.5,V1-1,V1+1.3,EAVE,EAVE+1.5,axis='v',over=.3)
    s.box(U0,U1-2.5,V1,V1+2.1,0,.75,mat='trim'); s.box(U0,U0+2.0,V0,V1,0,.75,mat='trim')
    s.roof_hip(U0,U1-2.5,V1-.3,V1+2.3,3.75,4.55,3.0,over=.25)
    for u in (-8.5,-4.5,-.5,3.5,6.5): s.column(u,V1+1.9,.75,3.6,.13)
    s.box(U0,U1-2.5,V1+1.85,V1+2.1,.75,1.65,mat='trim')
    for t in (.16,.38,.62,.85):
        s.win(F,t,1.0,1.35,3.3); s.win(F,t,1.0,4.3,6.1)
    s.win(F,.5,1.15,.75,3.2,'door')
    for t in (.2,.5,.8): s.win(Bk,t,1.0,1.35,3.3); s.win(Bk,t,1.0,4.3,6.1)
    for seg in (Lf,Rt): s.win(seg,.4,1.0,1.35,3.3); s.win(seg,.4,1.0,4.3,6.1)
    s.chimney(2,V0-.3,3.5,9.8,.8,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 6.4m/total 9.2m from nomination form, photo proportion and Overture height 5.026802062988281.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"pending independent judge; same-agent self-check only"}))
if __name__=="__main__":
    main()
