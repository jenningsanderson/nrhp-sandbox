#!/usr/bin/env python3
"""Chaves County Courthouse (87000892), 400 Blk. Main St., Roswell.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (west elevation partial). Chaves County Courthouse Beaux-Arts yellow brick, two stories + raised basement, large green-tiled central dome, Shelbyville square Main St, main west facade symmetrical five parts central entry vestibule recessed bays projecting corner wings, denticulated cornice, basement horizontal brick bands, recessed entry two-story Ionic columns, two-leaf glazed door seven-light transom, arched first windows garland/shield relief, paired/triplet 4/1 second windows, attic windows, parapet balustrade corners. Jail SE + rear additions connected (not modelled as historic block).
MATCH: Score 114.0 point-in-footprint, 4287m2 named Chavez County Courthouse — identity certain, footprint merged courthouse+jail+additions (99x90m). Model historic courthouse block in western part of trace, offset west in frame; dome centre west of anchor. Anchor verified by name+point-in, model offset flagged.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 90deg, v outward to front (+v = front);
model envelope 46.0x30.0m centred at offset (-14.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000892"; NAME='Chaves County Courthouse'; GERS="f9e69de9-3f51-44e8-9fca-16565a34b181"
ANG=90; EAVE=11.0; TOTAL=23.0; W=46.0; D=30.0
OU=-14.0; OV=0.0
WALL=[0.76, 0.62, 0.42, 1]; ROOF=[0.3, 0.48, 0.42, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-104.52170529130434,33.39696792826087)
FOOTPRINTS=[
 {'gersId': 'f9e69de9-3f51-44e8-9fca-16565a34b181', 'version': 1, 'outline': [[-104.521607, 33.3965711], [-104.52152, 33.3965717], [-104.5215204, 33.3966112], [-104.5213938, 33.396612], [-104.5213949, 33.3967178], [-104.5212692, 33.3967187], [-104.5212705, 33.3968457], [-104.5213815, 33.3968449], [-104.5213827, 33.3969708], [-104.521483, 33.3969701], [-104.5214833, 33.3969924], [-104.5214505, 33.3969954], [-104.5214391, 33.3970621], [-104.5214552, 33.3971238], [-104.5214847, 33.3971251], [-104.5214849, 33.3971433], [-104.5213731, 33.3971445], [-104.5213772, 33.397402], [-104.5217537, 33.3973978], [-104.5217499, 33.3971609], [-104.5218266, 33.3971601], [-104.5218269, 33.3971822], [-104.5217965, 33.3971825], [-104.5217979, 33.3972962], [-104.5220936, 33.3972937], [-104.5220925, 33.3971991], [-104.5220401, 33.3971995], [-104.5220393, 33.3971263], [-104.5220764, 33.397126], [-104.5220755, 33.3970634], [-104.5220751, 33.3969893], [-104.5220378, 33.3969896], [-104.5220371, 33.3969127], [-104.5220824, 33.3969124], [-104.5220818, 33.3968364], [-104.5217847, 33.3968381], [-104.5217854, 33.3969204], [-104.521822, 33.3969202], [-104.5218222, 33.3969454], [-104.5217457, 33.3969458], [-104.5217447, 33.3968222], [-104.5217017, 33.3968224], [-104.5217013, 33.3967784], [-104.5217375, 33.3967782], [-104.5217363, 33.396651], [-104.5216078, 33.3966519]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002f0000005797530262215ac0f68480d7c2b240406f0d6c9560215ac0730289dcc2b24040998c199760215ac0199de227c4b2404094d519845e215ac0bf99982ec4b2404047f3b6885e215ac0db5e1ca6c7b24040609a7d795c215ac0171ba9adc7b24040a777f17e5c215ac0748703d7cbb2404053cf82505e215ac0cd8a4dd0cbb24040d04c8b555e215ac0c5bb6df0cfb24040e19a3bfa5f215ac0b37e8eeacfb2404040ba7dfb5f215ac05a619fa5d0b24040e7feea715f215ac0cbd4c9bed0b24040c3561a425f215ac094fd4eeed2b240401195a1855f215ac04cbbe2f3d4b2404052f75c0160215ac0da75cafed4b24040e7b6330260215ac0aba97697d5b24040e860472d5e215ac0a5a487a1d5b2404053b8793e5e215ac0b8ae9811deb240404a84a16964215ac04d405deeddb240403e4cb15964215ac0fe5f1a2bd6b24040b44b659b65215ac057636424d6b24040136ba79c65215ac0d4c6c7ddd6b24040b4aa251d65215ac092054ce0d6b24040c6e7042365215ac09ce9149adab24040dc5c46fb69215ac013341c85dab24040293fa9f669215ac015408c6bd7b24040d62ce11a69215ac0683ee76ed7b24040832e861769215ac0d470db08d5b24040dc0022b369215ac016325706d5b24040bea25baf69215ac023b836f9d2b240409423aead69215ac0542e9e8bd0b24040a7913b1169215ac0126d228ed0b240401ef34b0e69215ac0fcee0c09ceb240404d744ccc69215ac03db08806ceb240408e35c8c969215ac062eeff88cbb240406783a7eb64215ac044a74297cbb24040f02197ee64215ac0c08ea449ceb2404055151a8865215ac0960ff747ceb24040ead4f08865215ac019a65b1bcfb240400895134864215ac06ca4b61ecfb2404020d7e14364215ac0d4a9e111cbb2404020f1868f63215ac0fd288f13cbb24040f771d98d63215ac02ee175a2c9b2404032e6ae2564215ac00462c8a0c9b24040b568a62064215ac07d76c075c5b24040aa95ae0562215ac0b9324d7dc5b240405797530262215ac0f68480d7c2b24040",-104.52170529130434,33.39696792826087)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0+3,V1-3,0,EAVE)
    s.box(U0-0.2,U1+0.2,V0+2.8,V1-2.8,EAVE,EAVE+0.45,mat='wall')
    s.box(U0,U0+7,V1-3.6,V1,0,EAVE-0.6,mat='wall')
    s.box(U1-7,U1,V1-3.6,V1,0,EAVE-0.6,mat='wall')
    s.walls(U0+5,U1-11,V0,V0+3,0,6.4,mat='trim')  # jail/rear additions demoted (pale, not dome-green)
    s.box(U0+4.8,U1-10.8,V0-0.15,V0+3.15,6.4,6.75,mat='trim')
    for t in (0.2,0.4,0.6,0.8): s.win(((U1-11,V0),(U0+5,V0)),t,0.85,2.4,4.6)  # sparse jail sash
    s.cyl(OU,OV,7.4,EAVE,15.1,mat='wall',seg=16)  # dome drum at photo scale
    s.cyl(OU,OV,7.95,15.1,15.85,mat='trim',seg=16)  # drum cornice ring
    s.cone(OU,OV,8.25,15.85,18.1,mat='roof',seg=16)  # bell dome: flared tile skirt
    s.cone(OU,OV,6.5,18.1,20.2,mat='roof',seg=16)  # bell dome: mid slope
    s.cone(OU,OV,4.3,20.2,21.65,mat='roof',seg=16)  # bell dome: crown
    s.cyl(OU,OV,1.35,21.5,22.35,mat='wall',seg=10)  # lantern
    s.cone(OU,OV,1.7,22.35,TOTAL,mat='roof',seg=10)
    for t in (0.34,0.42,0.5,0.58,0.66): s.win(((OU-7.4,OV+7.15),(OU+7.4,OV+7.15)),t,0.95,12.1,14.7)  # drum windows
    for t in (0.16,0.28,0.4,0.6,0.72,0.84): s.win(((U0,V1-3),(U1,V1-3)),t,0.8,9.65,10.3)  # attic windows under cornice
    CF=((U0,V1-3),(U1,V1-3))
    s.win(CF,0.5,2.2,1.2,5.0,'door')
    for t in (0.42,0.58): s.win(CF,t,1.3,2.2,5.2,'arch')
    for t in (0.46,0.5,0.54): s.win(CF,t,0.95,6.4,9.2)
    for t in (0.20,0.27,0.34,0.66,0.73,0.80):
        s.win(CF,t,1.6,2.1,5.4,'arch'); s.win(CF,t,1.1,6.3,9.4)  # wide arched first floor, paired/triplet second
    for t in (0.075,0.925):
        s.win(F,t,1.4,2.2,5.2,'arch')
        for dt in (-0.035,0,0.035): s.win(F,t+dt,0.85,6.4,9.2)
    for t in (0.25,0.5,0.75):
        s.win(Lf,t,1.2,2.2,5.2,'arch'); s.win(Rt,t,1.2,2.2,5.2,'arch')
        s.win(Lf,t,0.95,6.4,9.2); s.win(Rt,t,0.95,6.4,9.2)
    for cu in (OU-3.6,OU-1.8,OU+1.8,OU+3.6): s.column(cu,V1+0.7,1.2,10.2,0.46)  # two-story Ionic entry columns
    s.box(OU-4.8,OU+4.8,V1-0.4,V1+1.5,0,1.2,mat='trim')  # entry podium under columns
    s.brackets(CF,10.35,n=27)  # denticulated cornice
    s.rail(((U0+0.4,V1-2.75),(U1-0.4,V1-2.75)),11.5,12.35,n=27)  # parapet balustrade
    for t in (0.2,0.4,0.6,0.8): s.win(Bk,t,1.35,2.1,5.4,'arch'); s.win(Bk,t,1.05,6.3,9.4)
    s.box(OU-4.6,OU+4.6,V1-0.2,V1+1.3,10.2,11.0,mat='trim')
    s.band(U0,U1,V0+3,V1-3,10.35,11.0,mat='trim',off=0.16)
    s.band(U0,U1,V0+3,V1-3,5.55,6.05,mat='trim',off=0.1)
    s.band(U0,U1,V0+3,V1-3,0,1.15,mat='wall',off=0.1)  # raised-basement brick bands
    s.steps(F,0.5,w=9.0,top=1.2,n=5)
    for i in range(8): s.box(U0+1+i*5.8,U0+3.4+i*5.8,V1-0.25,V1+0.05,EAVE-0.5,EAVE+0.25,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two stories+basement+attic, dome to ~21m from Section 7/photo; Overture height 11.2m approx eave.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()
