#!/usr/bin/env python3
"""Hawkins House (79001465), 549 Court St., Reno.
Evidence read/viewed: Hawkins House 1911 2.5-story Georgian red brick Flemish bond white wood trim, imposing portico composite/Doric columns full entablature second-level railing, square plan central stair, rectangular long axis E-W, full basement, attic servants dormers. Photo1 brick mansion portico balcony dormers.
MATCH: Top ae9be868 score30.0 dist10.0m area278m2 assumptive <=25m accepted.
Frame: u at -61deg from east, u -8..8m, v -10..10m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.81963095833333, 39.52213924166667), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix applied, held pending independent re-judge (sculptor a558ba99-df9a-4c6c-af6d-d579749e8a49); same-agent self-check only.
"""
import math, sys
from pathlib import Path
REF="79001465"; NAME='Hawkins House'; GERS="ae9be868-e35a-40d2-a1a7-bd57fbda38a8"
ANG=-61; EAVE=7.4; TOTAL=10.8
U0,U1,V0,V1=-8,8,-10,10
WALL=[0.52, 0.28, 0.21, 1]; ROOF=[0.34, 0.31, 0.29, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-119.81963095833333,39.52213924166667)
FOOTPRINTS=[
 {'gersId': 'ae9be868-e35a-40d2-a1a7-bd57fbda38a8', 'version': 3, 'outline': [[-119.8197714, 39.5221445], [-119.8197054, 39.5220508], [-119.819649, 39.5220745], [-119.8196312, 39.5220492], [-119.8195337, 39.5220901], [-119.8195515, 39.5221154], [-119.8194952, 39.522139], [-119.8195608, 39.5222322], [-119.8196381, 39.5221998], [-119.8196583, 39.5222044], [-119.8196856, 39.5221929], [-119.8196913, 39.5221781], [-119.8197714, 39.5221445]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000008d4c762277f45dc0a5a487a1d5c24340b256a30d76f45dc0e26c848fd2c24340be4c142175f45dc0acc95356d3c2434000b26bd674f45dc094731882d2c2434012de793d73f45dc05e8830d9d3c24340d178228873f45dc075de6badd4c24340a8cefe9b72f45dc0ab7b6473d5c243405a4524af73f45dc085f53581d8c243408f835cf374f45dc0277d6b71d7c243404719164875f45dc0e5e90198d7c24340234097ba75f45dc009da8937d7c2434035947fd275f45dc0fd1763bbd6c243408d4c762277f45dc0a5a487a1d5c24340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Long axis swapped, portico centred on long front, capitalled columns, entablature, dense 2nd-level railing, proper dormers, dark glass.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    # long axis now u (-10..10), portico centred on long front (+v)
    s.walls(-10,10,-8,8,0,EAVE); s.roof_hip(-10,10,-8,8,EAVE,TOTAL,4.6,over=.55)
    s.box(-5.5,5.5,8,11,0,.8,mat='trim'); s.box(-5.9,5.9,7.8,11.4,6.7,7.45,mat='trim')  # entablature
    s.roof_hip(-5.9,5.9,7.8,11.4,7.45,8.7,3.0,over=.25)
    for u in (-5.2,-2.6,0,2.6,5.2):
        s.column(u,10.75,.8,6.7,.24); s.box(u-.34,u+.34,10.41,11.09,6.35,6.7,mat='trim')  # composite/Doric capitals
    s.box(-5.5,5.5,8,11,3.85,4.1,mat='trim'); s.rail(((-5.5,10.9),(5.5,10.9)),4.1,5.0,n=22)  # 2nd-level railing
    for t in (.1,.24,.76,.9):
        W((-10,8),(10,8),[t],1.15,1.45,3.6); W((-10,8),(10,8),[t],1.15,4.7,6.9)
        W((10,-8),(-10,-8),[t],1.1,1.45,3.6); W((10,-8),(-10,-8),[t],1.1,4.7,6.9)
    W((-10,8),(10,8),[.5],1.5,.8,3.7,'door'); W((-10,8),(10,8),[.5],1.25,4.7,6.9)
    for seg in (((-10,-8),(-10,8)),((10,8),(10,-8))):
        W(seg[0],seg[1],[.25,.5,.75],1.1,1.45,3.6); W(seg[0],seg[1],[.25,.5,.75],1.1,4.7,6.9)
    for u in (-6.5,0,6.5): s.dormer(u,6.1,'N',7.8,w=1.25,h=1.55)
    for u in (-6.5,6.5): s.dormer(u,-6.1,'S',7.8,w=1.25,h=1.55)
    s.chimney(-7,-2,8.2,11.4,.8,mat='accent'); s.chimney(7,-2,8.2,11.4,.8,mat='accent')
    s.steps(((-5.5,11),(5.5,11)),.5,w=3.4,top=.8,n=4)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 7.4m/total 10.8m from nomination form, photo proportion and Overture height 6.0627360343933105.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[3, 3.5, 2.5, 3.5, 3],"stage":5}))
if __name__=="__main__":
    main()
