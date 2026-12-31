#!/usr/bin/env python3
"""Landi, A., General Merchandise Building (92001347), AR 8, Grand Lake.
Evidence: c.1920 single-story detached wood-frame Plain Traditional commercial storefront on Highway 8, rectangular plan with attached wood shed to north, asphalt roof, novelty siding, brick piers, single brick chimney near center just north of gable ridge, east front wood parapet with raised center section (formerly stenciled store name), shed-roof porch on four paired wood-plank posts sheltering two central single-leaf entrances flanked by paired windows with three pair of transoms above, north shed central entrance, west two windows + central entrance, south two horizontal windows under cornice, north blank shed wall + one horizontal window.
MATCH: Assumptive nearest: score 15.2, dist 24.8m (<=25m), area 174.8m2, margin 11.8 over next; size/plan (9.5x12.8m + north shed notch in outline) converges with store+shed description. identity_held.
Frame: u along front facade at -90deg, front at +v, W=9.5m D=12.8m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001347"; NAME="Landi, A., General Merchandise Building"; GERS="10489537-feae-47f7-bc67-317e4c436c3f"
ANG=-90; EAVE=4.2; TOTAL=6.1; W=9.5; D=12.8
U0=-2.8; U1=6.7; V0=-7.7; V1=5.1
WALL=[0.8, 0.76, 0.68, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.3, 0.3, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-91.2109615,33.092146)
FOOTPRINTS=[
 {'gersId': '10489537-feae-47f7-bc67-317e4c436c3f', 'version': 4, 'outline': [[-91.210958, 33.092101], [-91.210907, 33.092101], [-91.210907, 33.092171], [-91.210937, 33.092171], [-91.210937, 33.092227], [-91.211044, 33.092227], [-91.211044, 33.092085], [-91.210958, 33.092085], [-91.210958, 33.092101]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000018b5fb5580cd56c0e6762ff7c98b4040d7df12807fcd56c0e6762ff7c98b4040d7df12807fcd56c0df516342cc8b40400c21e7fd7fcd56c0df516342cc8b40400c21e7fd7fcd56c073672618ce8b40401781b1be81cd56c073672618ce8b40401781b1be81cd56c0e0b9f770c98b404018b5fb5580cd56c0e0b9f770c98b404018b5fb5580cd56c0e6762ff7c98b4040",-91.2109615,33.092146)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.3)
    s.walls(U0-6.2,U0,V0+2.5,V1-2.8,0,3.2)  # attached north shed (u- side)
    s.roof_shed_u(U0-6.2,U0,V0+2.5,V1-2.8,2.7,3.5,over=0.2)
    s.box(U0,U1,V1,V1+2.0,0,0.25,mat='trim')  # porch deck
    # Openings/features

    for t in (0.42,0.58): s.win(F,t,1.1,0.2,2.6,'door')
    for t in (0.14,0.26,0.74,0.86): s.win(F,t,1.0,0.9,2.6)
    for t in (0.2,0.5,0.8): s.win(F,t,1.4,2.85,3.45)
    s.win(Bk,0.5,1.1,0.2,2.5,'door')
    for t in (0.22,0.78): s.win(Bk,t,1.0,1.0,2.6)
    for t in (0.3,0.7): s.win(Rt,t,1.3,3.2,3.8)
    s.win(( (U0-6.2,V1-2.8),(U0,V1-2.8)),0.5,1.1,0.2,2.4,'door')
    # Materials/refinement

    s.box(U0,U1,V1,V1+0.18,EAVE,5.15,mat='wall')  # front wood parapet
    s.box(0.2,3.7,V1,V1+0.2,5.15,5.75,mat='wall')  # raised center parapet (stenciled name not modelled)
    for u in (-2.2,0.9,3.0,6.1):
        s.box(u-0.22,u+0.02,V1+1.75,V1+1.95,0.25,3.0,mat='trim')
        s.box(u+0.08,u+0.32,V1+1.75,V1+1.95,0.25,3.0,mat='trim')  # paired plank posts
    s.roof_shed_v(U0,U1,V1,V1+2.2,3.75,3.0,over=0.25)  # shed porch roof
    s.chimney(1.2,-1.5,5.2,6.9,0.75)
    s.steps(F,0.5,w=3.0,top=0.25,n=2)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.1m from nomination form, story count and photo proportion; Overture height used only as sanity check where noted.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder/not separately digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
