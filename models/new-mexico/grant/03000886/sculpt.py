#!/usr/bin/env python3
"""Silver City Woman's Club (03000886), 411 Silver Heights Blvd., Silver City.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1936 one-story Pueblo Revival, white stucco adobe, flat roof curvilinear/stepped parapet, decorative bell tower over main entry + SW corner detail, vigas over three front window groupings and entry, grouped 6/6 double-hung, double three-panel entry + two double glass doors with five-light transoms on front, L plan hall 43x69ft, patio wall east. Photos 1-2 viewed.
MATCH: Exact Overture name match; nearest unnamed 18m rejected in favour of named footprint 29.4m from NRHP point. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 25m at 180deg, v depth 16m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000886"; NAME="Silver City Woman's Club"; GERS="5f0912a7-2bc1-4278-9a97-7c2b85b589ac"
ANG=180; EAVE=4.6; TOTAL=5.6; W=25; D=16; CU=0; CV=0
WALL=[0.93, 0.9, 0.84, 1]; ROOF=[0.5, 0.46, 0.42, 1]; ACCENT=[0.42, 0.3, 0.2, 1]; TEXTURE='stucco'
ANCHOR=(-108.27152865, 32.78294385)
FOOTPRINTS=[
 {'gersId': '5f0912a7-2bc1-4278-9a97-7c2b85b589ac', 'version': 5, 'outline': [[-108.2716015, 32.7830267], [-108.2716792, 32.7830322], [-108.2716973, 32.7828784], [-108.2716209, 32.7828734], [-108.2716206, 32.7828817], [-108.2714744, 32.78287], [-108.2714719, 32.7829014], [-108.2714396, 32.7829005], [-108.2714375, 32.7829136], [-108.2714164, 32.7829134], [-108.2714074, 32.7829704], [-108.2714303, 32.7829723], [-108.2714277, 32.7829915], [-108.2716036, 32.7830056], [-108.2716015, 32.7830267]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f000000da0242eb61115bc089320a383a64404038c0273163115bc0835b2d663a644040567a127d63115bc0565f025c356440403f9aa03c62115bc044f4103235644040e07a5e3b62115bc08511b17735644040e16c29d65f115bc080828b15356440401c12adcb5f115bc00e7ff21c36644040b73533445f115bc0d2c26515366440401d5a643b5f115bc0fccb4983366440404766e4e25e115bc0d24c9c81366440401db924bd5e115bc037dec25f386440402f69311d5f115bc04216b36f38644040a0ae49125f115bc0e3c5c2103964404075de10f461115bc0dd4a0a8739644040da0242eb61115bc089320a383a644040',-108.27152865,32.78294385)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # Stage 6: true L plan -- full-depth west hall + front east wing,
    # open patio in the rear-east notch (was a plain rectangle).
    s.walls(U0,2.0,V0,V1,0,EAVE)  # west hall leg
    s.walls(2.0,U1,-1.0,V1,0,EAVE)  # east front wing; patio notch behind it
    s.box(U0+0.3,1.7,V0+0.3,V1-0.3,EAVE-0.25,EAVE+0.05,mat='roof')  # recessed hall roof
    s.box(2.3,U1-0.3,-0.7,V1-0.3,EAVE-0.25,EAVE+0.05,mat='roof')  # recessed wing roof
    s.walls(U0,2.0,V0,V1,EAVE-0.1,TOTAL-0.35)  # hall parapet
    s.walls(2.0,U1,-1.0,V1,EAVE-0.1,TOTAL-0.35)  # wing parapet
    s.walls(2.0,U1,V0,-1.0,0,1.15,sides='SE')  # patio enclosure wall in the notch
    s.win(((2.0,-1.0),(U1,-1.0)),0.5,1.9,0.15,3.0,'door')  # hall door opening to patio
    for a,b,h in ((-12.5,-8,5.45),(-8,-3.2,5.95),(3.2,8,5.95),(8,12.5,5.45)): s.box(a,b,D2-0.25,D2+0.18,EAVE,h,mat='wall')  # curvilinear/stepped front parapet steps
    # Stage 2: openings/features
    for t in (0.14,0.20,0.80,0.86): s.win(F,t,1.25,0.85,2.85,'rect')  # grouped 6/6 pairs flanking entry
    for t in (0.167, 0.5, 0.833): s.win(Lf,t,1.05,0.9,2.6,'rect')
    for t in (0.2, 0.55): s.win(((U1,V1),(U1,-1.0)),t,1.05,0.9,2.6,'rect')  # east wing side only
    for t in (0.2, 0.5, 0.8): s.win(((2.0,V0),(U0,V0)),t,1.05,0.9,2.6,'rect')  # hall rear
    for u in (-10.5,-6.0,-1.5): s.box(u-0.11,u+0.11,-D2-0.55,-D2+0.3,3.95,4.18,mat='accent')  # hall rear viga ends only, none over patio notch
    s.win(F,0.5,1.6,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.box(-2.1,2.1,D2-0.6,D2+0.75,0,TOTAL+1.7,mat='wall')  # prominent entry bell tower, full height
    s.box(-2.35,2.35,D2-0.7,D2+0.85,TOTAL+1.35,TOTAL+1.7,mat='wall'); s.box(-1.2,1.2,D2-0.5,D2+0.7,TOTAL+1.7,TOTAL+2.15,mat='wall')  # stepped tower cap
    s.win((( -2.1,D2+0.75),(2.1,D2+0.75)),0.5,1.15,TOTAL+0.25,TOTAL+1.3,'arch')  # bell opening
    s.box(-W2,-W2+1.2,D2-0.4,D2+0.4,EAVE,TOTAL+0.3,mat='wall')  # SW parapet detail
    for u in (-9.5,-8.6,-7.7,-1.2,0,1.2,7.7,8.6,9.5): s.box(u-0.11,u+0.11,D2-0.3,D2+0.85,3.95,4.18,mat='accent')  # protruding viga ends over window groups/entry
    s.win(F,0.34,1.9,0.15,3.15,'door'); s.win(F,0.66,1.9,0.15,3.15,'door')  # double glass doors
    for t in (0.34,0.5,0.66): s.win(F,t,1.9,3.2,3.65,'rect')  # five-light transoms
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.6m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
