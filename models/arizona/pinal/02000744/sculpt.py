#!/usr/bin/env python3
"""House at 323 West Eighth St. (02000744), 323 W. Eighth St., Casa Grande.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-az4-0). Bungalow/Craftsman wood-frame house, wood shingle walls with weatherboard lower 3ft, wood shingle roof, side-gabled main roof with gabled entry-porch wing protruding from front, battered porch piers, exterior chimney, decorative porch-gable treatment, L-plan porch filling rectangle. Photo: shingled gable front, stone/battered porch piers, steep roof. Front modelled on long -v face per photo form; street orientation inference flagged.
MATCH: score 32.5, dist 7.5m, area 144.1m2 vs <1500sqft; margin 7.7 over 48m2 outbuilding-scale candidate. Porch zone within footprint front strip, main wall recessed. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -88.0deg from footprint longest edge; modelled walls are the
decomposed footprint rectangles/polygon in build(), openings only on those walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000744"; NAME="House at 323 West Eighth St."; GERS="3edc9cf2-32ba-4345-b040-5dca9bbfc424"
ANG=-88.0; EAVE=3.3; TOTAL=5.6
WALL=[0.55, 0.44, 0.32]; ROOF=[0.42, 0.34, 0.26]; ACCENT=[0.16, 0.14, 0.12]; TEXTURE="clapboard"
ANCHOR=(-111.75708142,32.880283)
FOOTPRINTS=[{'gersId': '3edc9cf2-32ba-4345-b040-5dca9bbfc424', 'version': 2, 'outline': [[-111.7570253, 32.8803441], [-111.7571424, 32.8803408], [-111.7571376, 32.8802219], [-111.7570204, 32.8802252], [-111.7570253, 32.8803441]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a76f3e1a73f05bc0005d8f1daf7040408f9a650575f05bc0d0aae001af7040409aa443f174f05bc08bdc781cab704040e919b10573f05bc0ba8e2738ab704040a76f3e1a73f05bc0005d8f1daf704040",-111.75708142,32.880283)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def _box(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    s.box=_box  # uv-aligned boxes (lib box yaw misaligns on angled frames)
    def rect(u0,u1,v0,v1,h,cap='accent'):
        s.walls(u0,u1,v0,v1,0,h); s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h-0.02,h,mat='wall',cap=cap)

    rect(-6.6,6.6,-3.2,5.5,3.3)
    s.roof_gable(-6.6,6.6,-3.2,5.5,3.3,5.6,axis='u',over=0.4)
    s.band(-6.6,6.6,-3.2,5.5,0,0.9,mat='trim',off=0.05)  # weatherboard lower wall band
#STAGE2
    F=((-6.6,-3.2),(6.6,-3.2)); Bk=((6.6,5.5),(-6.6,5.5)); E=((6.6,-3.2),(6.6,5.5)); Wf=((-6.6,5.5),(-6.6,-3.2))
    s.win(F,0.35,1.1,0.2,2.5,'door')
    for t in (0.12,0.62,0.86): s.win(F,t,1.2,1.0,2.5)
    for t in (0.3,0.65): s.win(Bk,t,1.1,1.0,2.5)
    s.win(E,0.5,1.1,1.0,2.5); s.win(Wf,0.5,1.1,1.0,2.5)
#STAGE3
    s.box(-4.6,0.6,-5.5,-3.2,0,0.4,mat='trim')  # porch deck attached to front wall
    s.roof_gable(-4.6,0.6,-5.5,-3.2,2.9,4.3,axis='v',over=0.3)  # porch gable wing
    for u in (-4.3,0.3):
        s.box(u-0.34,u+0.34,-5.75,-5.05,0.4,1.5,mat='wall')  # battered pier
        s.column(u,-5.4,1.5,2.9,0.13)
    s.win(((-4.6,-5.5),(0.6,-5.5)),0.5,0.55,3.35,3.9,'disc')  # porch gable vent
    s.chimney(6.85,1.0,2.2,5.2,0.85,mat='wall')  # documented exterior chimney
    s.brackets(F,3.25,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 5.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
