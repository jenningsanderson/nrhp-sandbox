#!/usr/bin/env python3
"""Our Lady of Victory Catholic Church (04000718), Fronting 4th St., bet. Cedar and Spruce Sts., Pearce.
Evidence read/viewed: 1917 one-story stuccoed-adobe cruciform church: intersecting roof, gable only over main (north) entrance, hipped roofs on other arms, small cupola-style wood belfry straddling entrance-gable peak, gothic-arched double-hung windows, sacristy filling NW quadrant, corrugated metal roof. Photos 1,2,4,5 viewed.
MATCH: Cruciform 11-point footprint 19.1m north, area 160.1m2, shape-convergent with documented cruciform plan; rectangular neighbour south rejected (no cross plan). Score 20.9 <34, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.0m at -0.4deg, v depth 13.1m, modelled block offset (0.0,0.3) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04000718"; NAME='Our Lady of Victory Catholic Church'; GERS="0e0554d3-f84f-49bc-8047-95bae8965d64"
ANG=-0.4; EAVE=3.9; TOTAL=5.9; W=16.0; D=13.1; OX=0.0; OY=0.3
WALL=[0.94, 0.91, 0.85, 1]; ROOF=[0.52, 0.53, 0.55, 1]; ACCENT=[0.32, 0.28, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-109.82269261,31.90442032)
FOOTPRINTS=[
 {'gersId': '0e0554d3-f84f-49bc-8047-95bae8965d64', 'version': 1, 'outline': [[-109.8226735, 31.9044827], [-109.8227772, 31.9044832], [-109.8227779, 31.9043893], [-109.8227437, 31.9043891], [-109.8227439, 31.9043644], [-109.8226694, 31.904364], [-109.8226693, 31.9043887], [-109.8226085, 31.9043884], [-109.8226081, 31.9044453], [-109.8226737, 31.9044457], [-109.8226735, 31.9044827]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000004b72c0aea6745bc03b4ca02d8ce73f403f79b361a8745bc00cc803368ce73f40c817a364a8745bc0325aa20e86e73f405d1f31d5a7745bc0df5b470b86e73f40f2de07d6a7745bc0aaaae16c84e73f40e01a8e9da6745bc004ae2b6684e73f4016bb229da6745bc0385f910486e73f40583a1f9ea5745bc0bbe188ff85e73f402ebb719ca5745bc05a8528ba89e73f40e03197afa6745bc00182dec089e73f404b72c0aea6745bc03b4ca02d8ce73f40",-109.82269261,31.90442032)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # cruciform massing in footprint coordinates: N-S nave arm + E-W transept arm + NW sacristy
    s.walls(-5.2,2.2,-6.2,7.0,0,EAVE)
    s.walls(-8.0,8.0,-3.2,3.2,0,EAVE)
    s.walls(-8.0,-5.2,3.2,7.0,0,3.3)
    s.roof_gable(-5.2,2.2,-6.2,7.0,EAVE,TOTAL,axis='v',over=0.35)
    s.roof_hip(-8.0,8.0,-3.2,3.2,EAVE,5.15,2.4,over=0.3)  # transept hips below nave ridge (stage 5)
    s.roof_shed_v(-8.0,-5.2,3.2,7.0,3.3,3.7,over=0.2)
    # Stage 2: openings/features on modelled walls
    NF=((-5.2,7.0),(2.2,7.0)); EF=((8.0,3.2),(8.0,-3.2)); WF=((-8.0,-3.2),(-8.0,3.2)); SF=((2.2,-6.2),(-5.2,-6.2))
    s.win(NF,0.5,1.35,0.2,2.9,'door'); s.win(NF,0.5,0.55,3.35,3.95,'disc')
    s.win(EF,0.5,0.85,1.15,3.2,'gothic'); s.win(WF,0.5,0.85,1.15,3.2,'gothic')
    s.win(SF,0.5,0.85,1.15,3.2,'gothic')
    NE=((2.2,3.2),(2.2,7.0)); SE=((2.2,-6.2),(2.2,-3.2))
    s.win(NE,0.5,0.8,1.15,3.1,'gothic'); s.win(SE,0.5,0.8,1.15,3.1,'gothic')
    # stage 5: second gothic window per transept arm + nave side walls (modelled segments)
    for seg in (((-8.0,3.2),(-5.2,3.2)),((2.2,3.2),(8.0,3.2)),((-8.0,-3.2),(-5.2,-3.2)),((2.2,-3.2),(8.0,-3.2))):
        s.win(seg,0.5,0.8,1.15,3.1,'gothic')
    for seg in (((-5.2,-6.2),(-5.2,-3.2)),((-5.2,3.2),(-5.2,7.0))):
        s.win(seg,0.5,0.8,1.15,3.1,'gothic')
    # Stage 3: materials/refinement (porches attached, documented features only)
    # open belfry cupola straddling entrance-gable peak (posts + hip cap + finial)
    # stage 5: small OPEN cupola belfry straddling entrance-gable peak (was oversized pyramid)
    s.box(-2.25,-0.75,5.35,6.65,5.45,5.62,mat='trim')
    for u,v in ((-2.1,5.5),(-0.9,5.5),(-2.1,6.5),(-0.9,6.5)): s.column(u,v,5.62,6.55,0.07)
    s.box(-2.3,-0.7,5.3,6.7,6.55,6.72,mat='trim')
    s.pyramid(-1.5,6.0,0.92,0.82,6.72,7.5)
    s.column(-1.5,6.0,7.5,8.05,0.04,mat='accent')
    s.steps(NF,0.5,w=1.9,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 5.9m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
