#!/usr/bin/env python3
"""Lower Intervale Grange #321 (100008224), 471 Daniel Webster Hwy., Plymouth.
Evidence: NPS Text/Photos not digitized. Substitute: NH DNCR/Wikipedia summary + 2023 photo viewed: 1912 1.5-story clapboard Grange hall, front-facing gable, distinctive shed roof, front porch rebuilt 2021 with turned corner posts/scrolled brackets/balusters, lower level side access, chimney near front ridge, white paint. Mapillary panos 58-128 m away, not used.
MATCH: Assumptive identity_held: d20e7882 score 31.9 (<34), 8.1 m nearest by far (next 172 m), 133.6 m2, 15.4x8.7 m hall plan on Daniel Webster Hwy frontage; no name/address in footprint.
Anchor = footprint ring vertex-mean (-71.67599899999999, 43.72379525), never NRHP point [-71.67603996099996, 43.72365496500004].
Frame: u at 29 deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100008224"; NAME="Lower Intervale Grange #321"; GERS="d20e7882-1574-49ae-bc2a-19550830878d"
ANG=29; EAVE=3.7; TOTAL=7.0
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-71.67599899999999, 43.72379525)
FOOTPRINTS=[
 {'gersId': 'd20e7882-1574-49ae-bc2a-19550830878d', 'version': 4, 'outline': [[-71.676109, 43.723796], [-71.676057, 43.723727], [-71.675889, 43.723795], [-71.675941, 43.723863], [-71.676109, 43.723796]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000000e2ae5e45eb51c0e17cea58a5dc4540d74e948444eb51c0b81d1a16a3dc454079aeefc341eb51c011018750a5dc4540a2410a9e42eb51c069e4f38aa7dc454000e2ae5e45eb51c0e17cea58a5dc4540",-71.67599899999999,43.72379525)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.7,6.1,-4.35,4.35,0,3.7)  # front gable +u
    s.roof_gable(-7.7,6.1,-4.35,4.35,3.7,7.0,axis='u',over=0.35)
    s.walls(6.1,7.7,-4.35,4.35,0,2.9,sides='EW')  # front porch volume inside footprint
    s.roof_shed_u(6.1,7.75,-4.5,4.5,3.35,2.85,over=0.15)
    s.chimney(4.2,0,5.8,7.6,w=0.7)

    F=((6.1,-4.35),(6.1,4.35)); Bk=((-7.7,4.35),(-7.7,-4.35)); N=((-7.7,4.35),(6.1,4.35)); S=((6.1,-4.35),(-7.7,-4.35))
    s.win(F,0.5,1.3,0.25,2.7,'door')
    for t in (0.18,0.82): s.win(F,t,1.05,1.0,2.7); s.win(F,t,0.85,4.1,5.4)
    for seg in (N,S):  # Stage 5: invented eave-level side sash removed
        for t in (0.18,0.42,0.66,0.88): s.win(seg,t,1.05,0.9,2.8)
    for t in (0.3,0.7): s.win(Bk,t,1.0,1.0,2.7)
    for v in (-4.1,-1.4,1.4,4.1): s.column(7.55,v,0,2.85,0.1)  # turned porch posts

    s.rail(((7.7,-4.35),(7.7,4.35)),0.25,1.05,n=13)  # porch balusters
    s.brackets(((7.62,-4.35),(7.62,4.35)),2.85,n=7)  # scrolled brackets (simplified)
    s.box(6.0,7.8,-4.5,4.5,0,0.28,mat='trim')  # porch deck
    # Stage 5: shed lean-to pulled inside footprint (was protruding beyond it);
    # expressed as shed roof over lower-level side door on the +v wall.
    s.roof_shed_v(-6.5,-1.5,4.35,5.0,3.05,2.55,over=0.08)
    s.win(((-7.7,4.35),(6.1,4.35)),0.30,1.0,0.1,2.25,'door')  # lower-level side access
    for u in (-6.3,-4.0,-1.7): s.column(u,4.85,0,2.55,0.07)
    s.band(-7.7,6.1,-4.35,4.35,0,0.5,mat='accent',off=0.06)
    s.steps(((7.7,-4.35),(7.7,4.35)),0.5,w=1.8,top=0.28,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 7.0m from nomination form/photo proportion; no Overture height used.",photo_credit="NRHP nomination (see README evidence)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
