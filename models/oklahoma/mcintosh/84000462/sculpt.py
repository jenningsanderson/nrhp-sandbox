#!/usr/bin/env python3
"""Methodist Episcopal Church, South (84000462), 419 W. Gentry St., Checotah.
Evidence read/viewed: 1917 two-story smooth red-brick Federalist Revival Methodist church, limestone watertable, cross gables forming pediments on low central-hipped roof topped by 12-sided lantern with rectangular lights, west pediment half-round fanlight, brick pilasters, tall paired stained-glass panels (stationary/triple/double sash), double brick stringcourse; photos show pedimented front, lantern, tall windows, raised entry steps, later classroom wing rear.
MATCH: score 37.6 dist 2.4 m but footprint 1160 m2 43.9x44.3 m 31 pts = church merged with later classrooms/covered walk; model sanctuary block + lower rear wing within footprint; footprint complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 43.9m at -14.6deg, v depth 44.3m, centre offset (6.38,-4.01) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000462"; NAME="Methodist Episcopal Church, South"; GERS="a5cb3caa-fbd6-4553-af32-a7673a3d095f"
ANG=-14.6; EAVE=7.6; TOTAL=10.4; W=43.9; D=44.3; CU=6.38; CV=-4.01
WALL=[0.42, 0.16, 0.11, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-95.52488355,35.47093044)
FOOTPRINTS=[
 {'gersId': 'a5cb3caa-fbd6-4553-af32-a7673a3d095f', 'version': 2, 'outline': [[-95.5249131, 35.4707289], [-95.5248465, 35.4709355], [-95.5246937, 35.4709029], [-95.5247283, 35.4707954], [-95.5246123, 35.4707706], [-95.524545, 35.4709795], [-95.5246385, 35.4709995], [-95.5246281, 35.4710317], [-95.5246939, 35.4710458], [-95.5246898, 35.4710586], [-95.524761, 35.4710739], [-95.5247651, 35.4710609], [-95.5249077, 35.4710914], [-95.5249048, 35.4711007], [-95.5249764, 35.471116], [-95.5249809, 35.471102], [-95.5250045, 35.4711071], [-95.5250404, 35.4709956], [-95.5249638, 35.4709792], [-95.5249721, 35.4709536], [-95.5250022, 35.47096], [-95.5250227, 35.4708962], [-95.5250479, 35.4709015], [-95.5250717, 35.4708276], [-95.5250464, 35.4708222], [-95.5250655, 35.4707628], [-95.5250328, 35.4707559], [-95.5250444, 35.4707201], [-95.5249591, 35.4707019], [-95.524948, 35.4707363], [-95.5249131, 35.4707289]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001f0000007d6f1d2d98e157c01a6437d840bc4140e23ac61597e157c041834d9d47bc4140b47ae29494e157c0b88bd58b46bc414049f2012695e157c0ba0d0f0643bc414014e5773f93e157c08b75053642bc4140f111312592e157c010cb660e49bc41403dee5bad93e157c057772cb649bc41400204bd8193e157c08c7049c44abc4140493ab99594e157c086f5903a4bbc4140dee2868494e157c0f1bff0a54bbc4140d74d29af95e157c0e53f49264cbc414042a55bc095e157c050f63bb94bbc4140ca3a771698e157c0a33616b94cbc4140dc604d0a98e157c0b5cf19074dbc4140ff4a9d3699e157c0a94f72874dbc414094217d4999e157c0448a01124dbc41402e7079ac99e157c0eab4c93c4dbc41400ac50c439ae157c0ab47759549bc41405e25c40199e157c0528ce20b49bc4140ff33942499e157c07cf7223548bc4140ffd4d3a299e157c0b1dcd26a48bc4140168acff899e157c0c467a15346bc414058d581629ae157c09411178046bc414087e354c69ae157c0ef062c1444bc41407b38375c9ae157c08a9ddfe643bc414081b053ac9ae157c0321697f441bc4140f3542c239ae157c01473b5ba41bc4140abbcd3539ae157c0f188658e40bc4140358f0dee98e157c02155b9f53fbc414070067fbf98e157c020c54a1641bc41407d6f1d2d98e157c01a6437d840bc4140",-95.52488355,35.47093044)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    CU0,CU1=U0,U0+W*.58; s.walls(CU0,CU1,V0,V1,0,EAVE); s.roof_hip(CU0,CU1,V0,V1,EAVE,9.6,5.0)
    s.walls(U0+W*.58,U1,V0+3,V1-3,0,4.6); s.box(U0+W*.58,U1,V0+3,V1-3,4.6,4.85,mat='roof')
    CF=((CU0,V1),(CU1,V1))
    for t in (.18,.82): s.win(CF,t,1.25,2.0,6.6,'arch')
    s.win(CF,.5,1.6,.4,3.4,'door'); s.win(CF,.5,1.5,4.6,6.6,'arch')
    for seg in (((CU0,V0),(CU0,V1)),((CU1,V1),(CU1,V0))):
     for t in [.18,.38,.62,.82]: s.win(seg,t,1.15,2.0,6.6,'arch')
    for t in (.3,.55,.8): s.win(((U0+W*.58,V1-3),(U1,V1-3)),t,1.1,1.2,3.6)
    s.cyl((CU0+CU1)/2,CV,1.55,9.35,10.55,mat='trim',seg=12)
    s.cone((CU0+CU1)/2,CV,1.8,10.55,11.55,mat='roof',seg=12)
    s.win(CF,.5,1.7,7.75,8.75,'disc')
    s.band(CU0,CU1,V0,V1,7.25,7.6,mat='accent',off=.08)
    s.steps(CF,.5,w=3.2,top=.5,n=3)
    # stage-5 fix: cross-gable pediments, enlarged 12-sided lantern, fanlight, tall stained glass, deeper brick
    s.roof_gable(CU0+1,CU1-1,V0+4,V1,7.45,9.35,axis='v',over=.25)
    s.roof_gable(CU0,CU1,CV-5,CV+5,7.45,9.1,axis='u',over=.25)
    s.cyl((CU0+CU1)/2,CV,2.05,9.2,10.9,mat='trim',seg=12)
    s.cone((CU0+CU1)/2,CV,2.35,10.9,12.15,mat='roof',seg=12)
    s.win(CF,.5,2.3,7.55,8.9,'disc')
    for t in (.18,.82): s.win(CF,t,1.7,1.7,6.9,'arch')
    s.band(CU0,CU1,V0,V1,.75,1.1,mat='trim',off=.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.4m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
