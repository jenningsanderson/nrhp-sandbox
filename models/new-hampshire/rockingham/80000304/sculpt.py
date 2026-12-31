#!/usr/bin/env python3
"""Sewall, Edward, Garrison (80000304), 16 Epping Rd., Exeter.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Clapboard four-bay main block 40x22ft, off-center door, gable roof, two interior
chimneys in end positions, flanked by porches either side; northern portion is
1676 garrison 32x22ft, southern added c.1730-1751; 1.5-story rear addition
c.1810, larger rear addition c.1880 with stickwork porch. Photo 1 viewed:
front (east) elevation, photographer facing W, 8/77 - two-story white clapboard,
steep dark gable roof, two pale end chimneys, four upper sash, off-center door.
MATCH: assumptive, identity_held. All tranche candidates REJECTED: NPS point
(-70.960844,42.993367) is ~1.05km north of 16 Epping Rd / Park Street Common
(42.98389,-70.96028); tranche candidates are 147-284m industrial footprints
(7630/2830m2 etc.) around that wrong point, wrong identity/size. Reassigned
from local Overture 2026-12-16.0 extract at corrected address: 88f9df26 v1,
OSM house, 86m2, 8.8x9.7m, ~15m from corrected coords, south side of Epping Rd
facing Park Street Common. Caveat: footprint is squarer/smaller than the
40x22ft main block plus rear additions (area ~ main block alone), so identity
is held for judge/finalize verification. Anchor = footprint ring vertex-mean,
never NRHP point.
Frame: u at 37.0deg (NE, facade width), v NW depth; front facade at v=-4.85.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000304"; NAME="Sewall, Edward, Garrison"; GERS="88f9df26-1336-4388-9231-07460c169cdc"
ANG=37.0; EAVE=5.6; TOTAL=9.0
WALL=[0.93,0.92,0.88,1]; ROOF=[0.28,0.27,0.27,1]; ACCENT=[0.55,0.52,0.48,1]; TEXTURE="clapboard"
ANCHOR=(-70.960116975,42.983827225)
FOOTPRINTS=[
 {'gersId': '88f9df26-1336-4388-9231-07460c169cdc', 'version': 1, 'outline': [[-70.9600378, 42.9838164], [-70.9601102, 42.9838859], [-70.9601962, 42.9838381], [-70.9601237, 42.9837685], [-70.9600378, 42.9838164]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001f7b624271bd51c05da21fb2ed7d454096630d7272bd51c06dbf21f9ef7d4540952fc3da73bd51c086072868ee7d454054e7acaa72bd51c0e02a4f20ec7d45401f7b624271bd51c05da21fb2ed7d4540",-70.960116975,42.983827225)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing: main block front (v -4.85..1.85 = 6.7m/22ft deep),
    # rear additions behind (v 1.85..4.85), inside 8.8x9.7m footprint.
    # Stage 5: modelled at documented size -- 40x22ft (12.2x6.7m) main block
    # plus both rear additions behind it -- even though this exceeds the
    # square 86m2 footprint; rematch/identity remains held (see README).
    s.walls(-6.1,6.1,-4.85,1.85,0,EAVE)
    s.roof_gable(-6.1,6.1,-4.85,1.85,EAVE,8.3,axis='u',over=0.3)
    s.walls(-4.5,4.5,1.85,4.2,0,4.4)  # c.1810 1.5-story rear addition
    s.roof_gable(-4.5,4.5,1.85,4.2,4.4,6.0,axis='u',over=0.25)
    s.walls(-3.8,3.8,4.2,6.4,0,3.6)  # c.1880 larger rear addition
    s.roof_gable(-3.8,3.8,4.2,6.4,3.6,5.4,axis='u',over=0.25)
    # Stage 2 openings: four-bay front, off-center door (photo), sash regular.
    F=((-6.1,-4.85),(6.1,-4.85)); Bk=((3.8,6.4),(-3.8,6.4))
    Lf=((-6.1,1.85),(-6.1,-4.85)); Rt=((6.1,-4.85),(6.1,1.85))
    for u in (-4.6,-1.55,1.55,4.6): s.win(F,(u+6.1)/12.2,0.85,3.5,5.1)
    for u in (-4.6,1.55,4.6): s.win(F,(u+6.1)/12.2,0.85,0.9,2.6)
    s.win(F,(-1.55+6.1)/12.2,1.05,0.15,2.5,'door')
    for seg in (Lf,Rt):
        s.win(seg,0.35,0.8,0.9,2.6); s.win(seg,0.35,0.8,3.5,5.1)
        s.win(seg,0.72,0.8,0.9,2.6)
    for u in (-2.4,0.0,2.4): s.win(Bk,(3.8-u)/7.6,0.8,0.9,2.6)
    s.win(Bk,0.5,0.9,0.15,2.3,'door')
    # Stage 3 refinement: two end chimneys, side porches, trim, steps.
    s.chimney(-5.4,-1.5,6.8,9.0,w=0.85,mat='accent')
    s.chimney(5.4,-1.5,6.8,9.0,w=0.85,mat='accent')
    s.chimney(2.6,5.3,4.6,6.2,w=0.7,mat='accent')  # rear addition chimney
    for u0,u1 in ((-7.4,-6.1),(6.1,7.4)):  # full side porches flanking the main block
        s.box(u0,u1,-4.85,-0.8,0.15,0.4,mat='trim')  # porch deck
        s.roof_shed_u(u0,u1,-4.85,-0.8,2.75 if u0<0 else 3.15,3.15 if u0<0 else 2.75,over=0.15)
        for v in (-4.5,-2.8,-1.1): s.column((u0+u1)/2+(0.45 if u0<0 else -0.45),v,0.4,2.8,r=0.08)
        s.rail(((u0+(0.1 if u0<0 else -0.1),-4.7),(u0+(0.1 if u0<0 else -0.1),-0.95)),0.45,1.25,n=9)
    # c.1880 stickwork porch across the rear addition
    s.box(-3.8,3.8,6.4,7.5,0.15,0.4,mat='trim')
    s.roof_shed_v(-3.8,3.8,6.4,7.5,3.1,2.7,over=0.15)
    for u in (-3.5,-1.75,0.0,1.75,3.5): s.column(u,7.3,0.4,2.75,r=0.07)
    s.rail(((-3.7,7.4),(3.7,7.4)),0.45,1.3,n=15)
    s.brackets(((-3.7,7.35),(3.7,7.35)),2.7,n=10)  # stickwork brackets
    s.band(-6.1,6.1,-4.85,1.85,5.25,5.6,mat='trim',off=0.08)
    s.band(-6.1,6.1,-4.85,1.85,0,0.45,mat='accent',off=0.05)
    s.box(-2.2,-0.9,-5.05,-4.8,2.5,2.72,mat='trim')  # door surround head
    s.steps(F,(-1.55+6.1)/12.2,w=1.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m two stories, ridge 8.3m steep gable, total 9.0m end chimneys, from photo proportion; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
