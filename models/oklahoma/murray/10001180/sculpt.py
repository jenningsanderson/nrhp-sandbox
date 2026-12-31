#!/usr/bin/env python3
"""Travertine Nature Center (10001180), E of SHWY 177, Sulphur.
Evidence: Section 7 read; Photos PDF not digitized but nomination Text PDF embeds 2010 photos (viewed pp.42-46): 1968-69 Park Service Modern/Wrightian one-story irregular sandstone+wood, low-pitched metal-shingle cross-gabled roof broad overhangs, oversize rectangular stone chimney on facade, full-width front porch, full-height/ribbon/clerestory windows, double glazed slab doors, straddles Travertine Creek under arched north end, tall stone restroom screen wall. Irregular footprint approximated as two overlapping wings in 55deg frame.
MATCH: exact-name candidate score 25 (name-sim 1.00) dist 74.8m from NRHP point, only other candidate 220m/35m2 rejected; identity by name, identity_held flag; area 1147m2 irregular. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 55deg, u -28.0..32.0m, v -19.0..18.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="10001180"; NAME='Travertine Nature Center'; GERS="632baa03-cf7f-4962-bf60-d939bac83048"
ANG=55; EAVE=3.7; TOTAL=6.0
U0=-28.00; U1=32.00; V0=-19.00; V1=18.00
WALL=[0.72, 0.6, 0.46, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.25, 0.3, 0.32, 1]; TEXTURE="stone"
ANCHOR=(-96.94934109,34.50398091)
FOOTPRINTS=[{'gersId': '632baa03-cf7f-4962-bf60-d939bac83048', 'version': 2, 'outline': [[-96.9494515, 34.5040484], [-96.9496702, 34.5038873], [-96.9495579, 34.5037837], [-96.949508, 34.5038205], [-96.9494576, 34.5037741], [-96.9493799, 34.5038314], [-96.9492989, 34.5037568], [-96.9491907, 34.5038365], [-96.9493249, 34.5039602], [-96.9491621, 34.5040801], [-96.9491939, 34.5041094], [-96.9491053, 34.5041746], [-96.9491708, 34.504235], [-96.949261, 34.5041685], [-96.9492732, 34.5041797], [-96.9494515, 34.5040484]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000010000000d76839d0c33c58c0f2cc70a88440414017bf8465c73c58c0542f09617f404140248a7f8ec53c58c002e1f9fb7b40414095d233bdc43c58c0f646ad307d404140133ccfe9c33c58c0320972ab7b404140b47ee9a3c23c58c055d91c8c7d4041403e682c50c13c58c09d91521a7b404140b68a598abf3c58c0fb03e5b67d404140d2b139bdc13c58c029be90c48140414092866412bf3c58c03f085cb2854041400384c597bf3c58c0974d25a88640414075fd2724be3c58c0a83c15cb884041405d14e236bf3c58c0d13fc1c58a404140929735b1c03c58c03196e99788404140083e61e4c03c58c04f67ddf588404140d76839d0c33c58c0f2cc70a884404140",-96.94934109,34.50398091)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-18,32,-19,6,0,EAVE); s.roof_gable(-18,32,-19,6,EAVE,TOTAL,axis='u',over=1.1)
    s.walls(-28,2,3,18,0,EAVE); s.roof_gable(-28,2,3,18,EAVE,5.6,axis='u',over=1.1)
    for t in (0.12,0.28,0.44,0.6,0.76,0.9): s.win(((-18,-19),(32,-19)),t,3.2,0.4,3.3)  # full-height ribbon glazing SE
    s.win(((-18,-19),(32,-19)),0.52,2.4,0.15,3.1,'door')
    for t in (0.2,0.45,0.7,0.9): s.win(((-28,18),(2,18)),t,2.6,0.6,3.2)
    s.win(((32,-19),(32,6)),0.5,4.5,0.15,3.4,'arch')  # creek arch, north end
    s.chimney(4,-13,3.0,7.2,2.2)  # oversize facade chimney
    s.box(-14,26,-21.6,-19,3.25,3.45,mat='roof')  # full-width front porch roof
    for u in range(-12,26,6): s.column(u,-21.3,0,3.25,0.09,mat='trim')
    s.box(-28,-20,18,18.5,0,3.4,mat='wall')  # stone screen wall
    #STAGE5 fix: oversize chimney, creek arch, screen wall, clerestory
    s.chimney(4,-13,2.6,8.0,3.3)  # oversize facade chimney, enlarged
    s.box(2.2,5.8,-14.9,-11.1,7.55,8.0,mat='trim')
    for v in (-19.6,6.6): s.box(30.6,32.6,v-0.7,v+0.7,0,4.4,mat='wall')  # creek-arch piers
    s.win(((32.55,-19),(32.55,6)),0.5,5.4,0.1,3.7,'arch')  # creek arch, prouder
    s.box(-29,-19,17.8,18.7,0,4.1,mat='wall'); s.box(-29.2,-18.8,17.65,18.85,4.1,4.35,mat='trim')  # restroom screen wall + cap
    s.box(-18,32,-19.35,-18.9,3.35,3.68,mat='accent')  # clerestory band under SE eave
    for u in range(-12,26,6): s.column(u,-21.3,0,3.25,0.15)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 6.0m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok2-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
