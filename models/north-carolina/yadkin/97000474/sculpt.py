#!/usr/bin/env python3
"""Durrett--Jarratt House (97000474), near Enon.
Evidence: NPS PDFs not digitized (placeholder); NC HPO nomination text read (Section 7):
ca.1820 two-story four-bay Federal frame house, molded weatherboard, gable asphalt roof,
brick foundation, exterior-end brick chimneys (single east, pair west with service room),
north/south elevations identical (two center doors flanked by 9/9 sash, four 9/6 above),
full-length shed-roofed south porch on square posts, one-story dining-room and kitchen
additions projecting west with gable roofs and brick chimney.
MATCH: score 40.0 dist 0.0m margin 40.0; ML footprint blob covers main block+porch+west
additions, modelled in those parts. Anchor=footprint vertex-mean.
Frame: u east along facades (8deg), v north, south front at -v. No generator."""
import math, sys
from pathlib import Path
REF="97000474"; NAME="Durrett--Jarratt House"; GERS="8131bd5e-d46a-41e0-b811-7f3d64f03fce"
ANG=8; EAVE=6.2; TOTAL=8.6
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.36, 0.35, 0.36, 1]; ACCENT=[0.15, 0.17, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-80.49956996, 36.11897847)
FOOTPRINTS=[{'gersId': '8131bd5e-d46a-41e0-b811-7f3d64f03fce', 'version': 4, 'outline': [[-80.4997149, 36.1190168], [-80.4996836, 36.1189288], [-80.4995433, 36.1189613], [-80.4995338, 36.1189344], [-80.4994619, 36.1189511], [-80.4994804, 36.1190031], [-80.4995597, 36.1189847], [-80.4995821, 36.1190476], [-80.4997149, 36.1190168]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000bb343454fb1f54c058d647f13b0f42403e16ecd0fa1f54c0b946150f390f4240e61b7684f81f54c0ad7eb61f3a0f4240c88f9d5cf81f54c0482f0f3e390f424046860b2ff71f54c05f2926ca390f42408dbfa37cf71f54c0b24f5b7e3b0f424093793fc9f81f54c0b89c01e43a0f4240b04a3327f91f54c06a55a6f33c0f4240bb343454fb1f54c058d647f13b0f4240",-80.49956996,36.11897847)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (main block, south porch, west additions)
    s.walls(-1.5,9.0,-3.2,4.2,0,EAVE)
    s.roof_gable(-1.5,9.0,-3.2,4.2,EAVE,TOTAL,axis='u',over=0.4)
    s.box(-1.5,9.0,-5.0,-3.2,3.05,3.28,mat='roof')
    s.walls(-7.5,-1.5,-3.0,2.5,0,3.4)
    s.roof_gable(-7.5,-1.5,-3.0,2.5,3.4,4.9,axis='u',over=0.3)
    s.walls(-12.8,-7.5,-0.5,4.0,0,3.2)
    s.roof_gable(-12.8,-7.5,-0.5,4.0,3.2,4.6,axis='u',over=0.3)
    # Stage 2: openings/features (identical north/south four-bay facades)
    Sf=((9.0,-3.2),(-1.5,-3.2)); N=((-1.5,4.2),(9.0,4.2))
    E=((9.0,-3.2),(9.0,4.2))
    for seg in (Sf,N):
        s.win(seg,0.12,0.95,0.95,2.85); s.win(seg,0.88,0.95,0.95,2.85)
        s.win(seg,0.38,1.1,0.15,2.85,'door'); s.win(seg,0.62,1.1,0.15,2.85,'door')
        for t in (0.12,0.38,0.62,0.88):
            s.win(seg,t,0.9,3.85,5.65)
    s.win(E,0.22,0.9,0.95,2.85); s.win(E,0.78,0.9,0.95,2.85)
    s.win(E,0.22,0.85,3.85,5.65); s.win(E,0.78,0.85,3.85,5.65)
    s.win(E,0.50,0.6,6.55,7.45)
    Ds=((-1.5,-3.0),(-7.5,-3.0)); Ks=((-7.5,-0.5),(-12.8,-0.5))
    s.win(Ds,0.30,0.9,0.95,2.6); s.win(Ds,0.70,0.9,0.95,2.6)
    s.win(Ks,0.35,0.9,0.95,2.5); s.win(Ks,0.70,0.9,0.95,2.5)
    # Stage 3: materials/refinement (porch posts, end chimneys, cornice, foundation band)
    for u in (-1.2,1.3,3.8,6.3,8.7):
        s.box(u-0.11,u+0.11,-4.95,-4.73,0,3.05,mat='trim')
    s.chimney(9.15,0.5,0,9.1,0.85,mat='wall')
    s.chimney(-1.65,-2.1,0,9.0,0.8,mat='wall'); s.chimney(-1.65,3.1,0,9.0,0.8,mat='wall')
    s.chimney(-7.65,-0.25,0,5.6,0.75,mat='wall')
    s.band(-1.5,9.0,-3.2,4.2,5.9,6.2,mat='trim',off=0.08)
    s.band(-1.5,9.0,-3.2,4.2,0.02,0.55,mat='accent',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.6m inferred from two-story Federal form in NC HPO Section 7; no NPS photos digitized, Overture height 4.26m is ML artefact not used.",photo_credit="NPS PDFs not digitized; NC HPO nomination text")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
