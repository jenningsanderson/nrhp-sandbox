#!/usr/bin/env python3
"""Hill, Sam, Hardware (78003252), 154 S. Montezuma, Prescott, Arizona.
Evidence read/viewed: NPS nomination inventory Text PDF (physical description) + Photos PDF viewed in cache-az5-1. Sam Hill Hardware, main construction completed 1901, late territorial brick commercial, composite over three lots, 75ft wide x 150ft deep, front facade approx 18ft high, masonry pilasters demarcate three bays, large plate glass between pilasters, upper facade approx 2/5 decorated brick string courses and panels, sign band in photo. Photos PDF viewed (front facade from east).
MATCH: Chosen f916e43f (score 30.3, dist 9.7m, area 715.6m2, depth 45.5m=149ft matching 150ft nomination depth, front 16.2m narrower than 75ft width - footprint split, adjacent 4689bfdb north set back from frontage not merged). West side S Montezuma = even 154. identity_held split-footprint. Anchor = footprint ring vertex-mean (-112.47064039,34.54079411), never NRHP point [-112.47022185399999, 34.54084876300004].
Frame: u along front facade (W=16.18m), v depth (D=45.51m), front facade at +v, ANG=-90deg. Openings placed on modelled walls (porch/main-block walls inset from footprint bbox where noted), porches attached to those walls.
No procedural generator; explicit dimensions/features from evidence above. Unseen elevations follow documented rhythm; inference flagged in README."""
import math, sys
from pathlib import Path
REF="78003252"; NAME="Hill, Sam, Hardware"; GERS="f916e43f-b2c2-452c-991a-2cc8713bc92f"
ANG=-90; EAVE=5.5; TOTAL=5.9; W=16.183; D=45.509
U0=-9.162; U1=7.021; V0=-16.782; V1=28.727
WALL=[0.55, 0.31, 0.25, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.68, 0.58, 0.47, 1]; TEXTURE="brick"
ANCHOR=(-112.47064039,34.54079411)
FOOTPRINTS=[
 {'gersId': 'f916e43f-b2c2-452c-991a-2cc8713bc92f', 'version': 1, 'outline': [[-112.4708213, 34.540877], [-112.4708234, 34.5407355], [-112.4708134, 34.5407345], [-112.4707805, 34.5407334], [-112.4703287, 34.5407306], [-112.4703271, 34.5408725], [-112.4705883, 34.5408753], [-112.4708213, 34.540877]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000a770a9ef211e5cc04d1421753b454140424c78f8211e5cc0a22424d23645414030e186ce211e5cc0d2a8c0c9364541400dc68844211e5cc06d6d86c036454140b1378cdd191e5cc0267909a9364541400b3bd6d6191e5cc02367614f3b4541405698631e1e1e5cc06b5bde663b454140a770a9ef211e5cc04d1421753b454140",-112.47064039,34.54079411)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: three-bay front reads at split-footprint width (cannot widen to 75ft without
    # adjacent footprint; identity_held) - deep pilasters, tall plate glass, strong sign band,
    # framed upper brick panels, regular long-side openings. Front east=+v.
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.28,U1+0.28,V0-0.28,V1+0.28,EAVE,EAVE+0.42,mat='roof')
    s.box(U0-0.1,U1+0.1,V1-0.05,V1+0.34,5.28,5.62,mat='accent')  # parapet cornice
    for t in (0.185,0.5,0.815):
        s.win(F,t,4.15,0.3,3.3)
    s.win(F,0.5,1.6,0.3,3.3,'door')  # entry within centre plate-glass bay
    for seg in (((U0,V1),(U0,V0)),((U1,V0),(U1,V1))):
        for i in range(8):
            s.win(seg,0.08+i*0.12,1.15,1.5,3.55)
    BkM=((U1,V0),(U0,V0))
    s.win(BkM,0.5,1.5,0.3,2.9,'door')
    for t in (0.2,0.8):
        s.win(BkM,t,1.1,1.5,3.55)
    for i in range(4):
        u=U0+0.4+i*(W-0.8)/3
        s.box(u-0.5,u+0.5,V1-0.05,V1+0.55,0.2,5.5,mat='accent')
        s.box(u-0.65,u+0.65,V1-0.05,V1+0.62,5.15,5.5,mat='trim')
        s.box(u-0.65,u+0.65,V1-0.05,V1+0.62,0.2,0.75,mat='trim')
    for h0,h1 in ((3.32,3.66),(4.32,4.6)):
        s.box(U0,U1,V1-0.02,V1+0.26,h0,h1,mat='accent')
    for t in (0.185,0.5,0.815):
        u=U0+W*t
        s.box(u-1.85,u+1.85,V1-0.02,V1+0.2,3.74,4.26,mat='accent')
        s.box(u-1.55,u+1.55,V1+0.18,V1+0.3,3.86,4.14,mat='wall')
    s.box(U0+0.35,U1-0.35,V1-0.02,V1+0.3,4.68,5.2,mat='trim')  # sign band, no lettering
    s.band(U0,U1,V0,V1,5.2,5.5,mat='accent',off=0.14)
    s.steps(F,0.5,w=2.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 5.9m from nomination stories/form + photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
