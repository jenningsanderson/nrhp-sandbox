#!/usr/bin/env python3
"""Lake Mansion (72000767), Adjacent to the Centennial Coliseum on U.S. 395, Reno.
Evidence read/viewed: 1877 2-story frame Victorian 36ft square, 5/12 hipped roof truncated widow's walk, 1x8 redwood white, 6ft 1-story veranda three sides Italianate turned balusters columns 12ft centres ornate brackets cornice, 12ft/10ft ceilings, stone foundation porch 30in. Moved to Court St facing north. Photo1 white square house wrap veranda hip roof.
MATCH: REASSIGNED moved building: tranche candidates at old Coliseum point (top Olive Garden) rejected; chosen e1882f37 Lake Mansion Arts and Cultural Center v3 from Overture cache at Court St site, bbox22x26m height7.18, flagged rematch.
Frame: u at 0deg from east, u -8.2..8.2m, v -8.2..8.2m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.8159313875, 39.5225805375), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Held pending independent judge (sculptor a558ba99-df9a-4c6c-af6d-d579749e8a49); same-agent self-check only.
"""
import math, sys
from pathlib import Path
REF="72000767"; NAME='Lake Mansion'; GERS="e1882f37-e624-4ebc-9c20-34555d27d9a7"
ANG=0; EAVE=7.6; TOTAL=10.2
U0,U1,V0,V1=-8.2,8.2,-8.2,8.2
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.7, 0.62, 0.5, 1]; TEXTURE="clapboard"
ANCHOR=(-119.8159313875,39.5225805375)
FOOTPRINTS=[
 {'gersId': 'e1882f37-e624-4ebc-9c20-34555d27d9a7', 'version': 3, 'outline': [[-119.8158883, 39.5227031], [-119.816063, 39.5226673], [-119.8160152, 39.5225289], [-119.8159725, 39.5225377], [-119.8159504, 39.5224734], [-119.8158307, 39.522498], [-119.8158716, 39.5226167], [-119.8158594, 39.5226192], [-119.8158883, 39.5227031]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000196c8f8337f45dc0480268efe7c24340711e4e603af45dc0251818c3e6c243407d42d19739f45dc0805b1c3ae2c24340dd7bb8e438f45dc0aa36ee83e2c243401fca068838f45dc0d5038b68e0c24340a9e4f79136f45dc0da1ce736e1c243400def833d37f45dc0f66ba11ae5c243409648580a37f45dc07f219a2fe5c24340196c8f8337f45dc0480268efe7c24340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,5.2,over=.55)
    s.box(-3.4,3.4,-3.4,3.4,TOTAL-.15,TOTAL+.35,mat='trim')  # widow's walk deck
    s.rail(((-3.4,3.4),(3.4,3.4)),TOTAL+.35,TOTAL+1.25,n=12)
    s.rail(((-3.4,-3.4),(3.4,-3.4)),TOTAL+.35,TOTAL+1.25,n=12)
    # veranda three sides front/left/right
    s.box(U0-1.9,U1+1.9,V1,V1+1.9,0,.75,mat='trim')
    s.box(U0-1.9,U0,V0,V1,0,.75,mat='trim'); s.box(U1,U1+1.9,V0,V1,0,.75,mat='trim')
    s.roof_shed_v(U0-1.9,U1+1.9,V1-.2,V1+2.2,4.15,3.75,over=.2)
    s.roof_shed_u(U0-2.2,U0+.2,V0,V1,3.75,4.15,over=.2)
    s.roof_shed_u(U1-.2,U1+2.2,V0,V1,4.15,3.75,over=.2)
    for u in (-9.6,-4.8,0,4.8,9.6): s.column(u,V1+1.7,.75,3.75,.12)
    for v in (-6,-1,4): s.column(U0-1.7,v,.75,3.75,.12); s.column(U1+1.7,v,.75,3.75,.12)
    s.rail(((U0-1.8,V1+1.8),(U1+1.8,V1+1.8)),.75,1.65,n=28)
    s.brackets(((U0-1.9,V1+2.0),(U1+1.9,V1+2.0)),3.8,n=14)
    for t in (.18,.5,.82):
        s.win(F,t,1.25,1.5,3.9); s.win(F,t,1.2,5.0,7.15)
        s.win(Bk,t,1.15,1.5,3.9); s.win(Bk,t,1.15,5.0,7.15)
    s.win(F,.5,1.35,.75,3.85,'door')
    for seg in (Lf,Rt):
        for t in (.25,.55,.85): s.win(seg,t,1.15,1.5,3.9); s.win(seg,t,1.15,5.0,7.15)
    s.band(U0,U1,V0,V1,7.15,7.6,mat='trim',off=.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 7.6m/total 10.2m from nomination form, photo proportion and Overture height 7.176.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"pending independent judge; same-agent self-check only"}))
if __name__=="__main__":
    main()
