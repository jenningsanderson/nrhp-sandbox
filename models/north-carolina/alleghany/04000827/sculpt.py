#!/usr/bin/env python3
"""Rock House (04000827), 7 Chestnut Ln., Roaring Gap.
Evidence: ca.1929 Rustic Revival (Northup & O'Brien), ~9,000 sq ft rambling T-plan of four gabled wings (living/dining/bedroom/kitchen-sunroom); one-story rough-faced randomly-coursed mortared stone front (west) elevation, two-story frame rear with chestnut-bark siding and stone end walls, flat slate tile roof, two original massive rock chimneys plus modern kitchen rock chimney, pentagonal main-entry porch with heavy posts/curvilinear braces on west, rear living-room porch, nine-bay bedroom wing with two-tier east porch, glazed double doors, varied porches/terraces/decks. NPS PDFs not digitized; NC HPO nomination PDF (AL0264) Section 7 read.
MATCH: score 31.6 (<34), nearest 8.4 m, area 600.7 m2, 22-vertex rambling outline; next candidates 156/74 m2 at 31 m rejected as garage/servant's quarters-scale outbuildings north of house. Size/rambling plan converge with 9,000 sq ft house; Chestnut Ln address.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 56.3deg, W=34m D=22m.
No procedural generator; explicit dimensions from evidence above; heights inferred from storey count/form unless noted."""
import math, sys
from pathlib import Path
REF="04000827"; NAME='Rock House'; GERS="eaa23a6c-f836-48d0-a794-f847fde0657b"
ANG=56.3; EAVE=4.6; TOTAL=7.4; W=34; D=22
WALL=[0.45, 0.36, 0.28, 1]; ROOF=[0.32, 0.34, 0.36, 1]; ACCENT=[0.55, 0.5, 0.44, 1]; TEXTURE="stone"
ANCHOR=(-80.96275555,36.41306642)
FOOTPRINTS=[
 {'gersId': 'eaa23a6c-f836-48d0-a794-f847fde0657b', 'version': 4, 'outline': [[-80.9628883, 36.4128775], [-80.9628367, 36.41285], [-80.9626947, 36.4130226], [-80.9625977, 36.4129709], [-80.9625496, 36.4130294], [-80.9625686, 36.4130817], [-80.9626256, 36.4131121], [-80.9626722, 36.4131011], [-80.9626823, 36.4131289], [-80.9626506, 36.4131674], [-80.962724, 36.4132066], [-80.9627494, 36.4132006], [-80.9627765, 36.4131676], [-80.9627999, 36.4131801], [-80.962858, 36.4131664], [-80.9628703, 36.4131515], [-80.9628563, 36.413113], [-80.9627662, 36.413065], [-80.9628072, 36.4130553], [-80.9629494, 36.4128825], [-80.962943, 36.4128646], [-80.9628883, 36.4128775]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000016000000de8c3ff69f3d54c08be07f2bd9344240de78d21d9f3d54c0a913d044d834424015223bca9c3d54c023c1afecdd3442401c2d62339b3d54c08fd9fe3adc344240c931a3699a3d54c0aca4ba25de344240044a54b99a3d54c0bd0974dcdf344240b69267a89b3d54c07b8a77dbe03442402df1db6b9c3d54c08738317fe034424009bc38969c3d54c027446568e1344240631e43119c3d54c0fd625babe2344240c1c41f459d3d54c0e5be30f4e334424098cfa8af9d3d54c003d8dbc1e3344240df3653219e3d54c027e208ade2344240e4c578839e3d54c0d36de415e3344240492c29779f3d54c02de7f7a2e23442408b32c0aa9f3d54c08c65fa25e2344240d8cf07709f3d54c0b74604e3e03442406eac1ff69d3d54c0a60f5d50df3442409d1617a29e3d54c04178fefede344240fb2c85f6a03d54c09d4b7155d9344240603aaddba03d54c08b5649bfd8344240de8c3ff69f3d54c08be07f2bd9344240",-80.96275555,36.41306642)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (four gabled wings, loosely T-shaped; u NE along living wing, +v NW/front-west)
    s.walls(-24,6,-6,6,0,4.6); s.roof_gable(-24,6,-6,6,4.6,7.4,axis='u',over=0.4)          # living wing
    s.walls(-24,-6,6,13,0,5.6); s.roof_gable(-24,-6,6,13,5.6,7.8,axis='u',over=0.4)        # bedroom wing (2-story rear)
    s.walls(-6,8,-13,-6,0,4.2); s.roof_gable(-6,8,-13,-6,4.2,6.6,axis='u',over=0.4)        # dining wing
    s.walls(6,14,-5,5,0,4.0); s.roof_gable(6,14,-5,5,4.0,6.2,axis='v',over=0.4)            # kitchen/sunroom wing
    # Stage 2: openings/features
    for u in (-20,-15,-10,-4,1):
        s.win(((-24,6),(6,6)),(u+24)/30,1.5,0.7,3.2); s.win(((-24,-6),(6,-6)),(u+24)/30,1.5,0.7,3.2)
    for u in (-21,-17,-13,-9):
        s.win(((-24,13),(-6,13)),(u+24)/18,1.1,0.8,2.8); s.win(((-24,13),(-6,13)),(u+24)/18,1.1,3.6,5.4)
    s.win(((-6,-13),(8,-13)),0.5,1.8,0.3,3.0,'door'); s.win(((14,-5),(14,5)),0.5,1.6,0.7,3.0)
    s.win(((-24,-6),(-24,6)),0.5,1.8,0.3,3.1,'door')
    # Stage 3: materials/refinement
    s.chimney(-6,6,4.0,9.0,1.6,mat='accent'); s.chimney(6,0,4.0,8.6,1.6,mat='accent'); s.chimney(13,0,3.6,7.6,1.3,mat='accent')
    s.box(-13,-7,6,9.5,3.1,3.35,mat='roof')  # pentagonal entry porch roof (simplified slab)
    for u in (-12.6,-10,-7.4): s.column(u,9.2,0,3.1,0.16)
    s.box(-22,-8,13,15.2,2.9,3.1,mat='roof')  # bedroom-wing two-tier porch decks
    s.box(-22,-8,13,15.2,0.15,0.35,mat='accent')
    for u in (-21,-17,-13,-9): s.column(u,15.0,0.35,2.9,0.12)
    s.band(-24,6,-6,6,0,0.7,mat='accent',off=0.08)  # stone base
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.4m inferred from documented storey count and form; Overture height 5.5452141761779785 not directly used.",photo_credit="see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
