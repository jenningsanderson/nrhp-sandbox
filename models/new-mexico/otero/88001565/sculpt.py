#!/usr/bin/env python3
"""Auditorium and Recreation Building (88001565), 1900 N. White Sands Blvd., NMSVH, Alamogordo.
Evidence: 1930 one-and-half-story Decorative Brick, hipped asphalt roof, soffitted overhang brackets, metal casements with fanlites, continuous concrete sill, west entry Doric wood columns, side entries bracketed French-tile hoods, raised entry stairs. Photo west facade viewed.
MATCH: score 106.4 point-in-footprint + name 'Ditzler Auditorium/Recreation Center'; footprint 669m2 larger than 100x60ft nomination boundary, includes later extent. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 26m at 90deg, v depth 34m, front facade at +v, centre offset (0.5,-5.2).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001565"; NAME='Auditorium and Recreation Building'; GERS="606287db-8bd1-4a5c-afce-5e569a1030ab"
ANG=90; EAVE=6.2; TOTAL=9.6; W=29; D=39; CU=0.5; CV=4.5
WALL=[0.54, 0.3, 0.22, 1]; ROOF=[0.34, 0.31, 0.29, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE='brick'
ANCHOR=(-105.9590499,32.91371333)
FOOTPRINTS=[
 {'gersId': '606287db-8bd1-4a5c-afce-5e569a1030ab', 'version': 2, 'outline': [[-105.9590008, 32.9137722], [-105.9593077, 32.9137719], [-105.9593075, 32.9136508], [-105.958999, 32.9136511], [-105.9589989, 32.9135839], [-105.958892, 32.913584], [-105.9588924, 32.9138464], [-105.9590009, 32.9138463], [-105.9590008, 32.9137722]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000009f35e444607d5ac03a7fc97cf674404043931f4c657d5ac07c40457af6744040aed3484b657d5ac06cfb6882f27440406479573d607d5ac02b3aed84f27440409919ec3c607d5ac079533651f074404059198d7c5e7d5ac00e130d52f074404082983a7e5e7d5ac09ec838ebf87440406a954f45607d5ac00a0962eaf87440409f35e444607d5ac03a7fc97cf6744040',-105.9590499,32.91371333)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): T-plan traced (west stem+east crossbar, twin hips), grand raised Doric portico with pediment/stairs replacing thin posts/slab, dark tall casements single system, quoins, bracketed tile side hoods, invented chimney removed
    s=UVSculptor(PTS,T,_th)
    # T-plan traced: west stem (entry) + east crossbar
    s.walls(-7,7,-5,24,0,EAVE); s.walls(-14,15,-15,-5,0,EAVE)
    s.roof_hip(-7,7,-5,24,EAVE,TOTAL,5.0,over=0.55)
    s.roof_hip(-14,15,-15,-5,EAVE,TOTAL-0.4,4.2,over=0.55)
    # grand west Doric portico: raised deck, 4 columns, entablature+pediment, wide stairs
    s.box(-4.6,4.6,24,27.2,0,0.95,mat='trim')
    for u in (-3.9,-1.3,1.3,3.9): s.column(u,26.7,0.95,5.5,0.3,mat='trim')
    s.box(-4.9,4.9,23.9,27.4,5.5,6.05,mat='trim')
    s.roof_gable(-4.9,4.9,23.9,27.4,6.05,7.5,axis='v',over=0.25,mat='roof',gable='trim')
    s.steps((( -4.6,27.2),(4.6,27.2)),0.5,w=6.5,top=0.95,n=5)
    s.win((( -7,24),(7,24)),0.5,2.2,0.95,3.9,'door')
    for t in (0.16,0.84): s.win((( -7,24),(7,24)),t,1.2,1.5,4.1,'arch')
    # tall casements + fanlites, single system; small attic squares under eave
    for seg in (((-7,-5),(-7,24)),((7,24),(7,-5))):
        for t in (0.18,0.42,0.66,0.88): s.win(seg,t,1.15,1.15,3.9,'arch')
    for t in (0.14,0.32,0.68,0.86): s.win(((-14,-5),(15,-5)),t,1.15,1.15,3.9,'arch')
    s.band(-7,7,-5,24,0.92,1.1,mat='trim',off=0.08)  # continuous concrete sill
    for (u,v) in ((-7,24),(7,24),(-14,-15),(15,-15)):  # brick quoins
        for i in range(5): s.box(u-0.34,u+0.34,v-0.34,v+0.34,i*1.15,i*1.15+0.62,mat='trim')
    for seg in (((-7,6),(-7,14)),((7,14),(7,6))):  # side entries, bracketed tile hoods
        s.win(seg,0.5,1.5,0.4,3.2,'door')
    s.roof_shed_u(-9.2,-7,7.9,12.1,3.3,3.95,over=0.12,mat='roof')  # deeper side-entry hoods
    s.roof_shed_u(7,9.2,7.9,12.1,3.95,3.3,over=0.12,mat='roof')
    s.box(-9.2,-9.02,7.9,12.1,2.95,3.32,mat='trim'); s.box(9.02,9.2,7.9,12.1,2.95,3.32,mat='trim')  # hood valances
    s.brackets(((-8.3,8.2),(-8.3,11.8)),3.3,n=4); s.brackets(((8.3,8.2),(8.3,11.8)),3.3,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.6m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
