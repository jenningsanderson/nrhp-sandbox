#!/usr/bin/env python3
"""Clemenceau Public School (86002149), 1 N. Willard St., Cottonwood.
Evidence: 1924 Clemenceau Public School, Spanish Colonial Revival, 1&2 stories 200x100ft, flat roof single chimney, parapet with cap/tile cornice projection, grouped metal casements, 4 main entry doors off-center, open porch arcade of 7 piers with terra-cotta trim, brick-concrete, terracotta emblem/date/name. Arcade photo viewed.
MATCH: score90 point-in, 1669.7m2 T plan. identity confident: point-in-footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -45.9deg from east, explicit modelled-wall ranges in build(); openings on those walls.
No procedural generator; dimensions/features hand-specified from nomination+photos."""
import math, sys
from pathlib import Path
REF="86002149"; NAME="Clemenceau Public School"; GERS="cca5e539-d800-448e-9546-441c206f7a9f"
ANG=-45.9; EAVE=7.6; TOTAL=8.4
WALL=[0.58, 0.34, 0.26, 1]; ROOF=[0.45, 0.3, 0.22, 1]; ACCENT=[0.88, 0.78, 0.64, 1]; TEXTURE="brick"
ANCHOR=(-112.02663093,34.74021554)
FOOTPRINTS=[{'gersId': 'cca5e539-d800-448e-9546-441c206f7a9f', 'version': 3, 'outline': [[-112.0269003, 34.7404496], [-112.027038, 34.7403408], [-112.0264265, 34.7398184], [-112.0262887, 34.7399273], [-112.0265307, 34.740134], [-112.026404, 34.7402341], [-112.0265316, 34.7403431], [-112.0266583, 34.740243], [-112.0269003, 34.7404496]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000002a3009bcb8015cc00b2b700dc75e4140f46f97fdba015cc07ef2c17cc35e4140db4fc6f8b0015cc0517d8c5eb25e414047b0ccb6ae015cc0737511f0b55e4140c235d2adb2015cc02e54feb5bc5e4140f31e679ab0015cc02771b1fdbf5e4140e09398b1b2015cc0dd280d90c35e4140afaa03c5b4015cc0e50b5a48c05e41402a3009bcb8015cc00b2b700dc75e4140",-112.02663093,34.74021554)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W_(seg,t,w,h0,h1,kind="rect"): s.win(seg,t,w,h0,h1,kind)
    # Stage 5 fix: 1-storey wings vs 2-storey centre read clearly; deep 7-pier
    # arcade with arches between piers; grouped casements, no generic 2-storey grid.
    # one-storey long wing
    s.walls(-35.9,44.7,-17.1,0.3,0,4.6)
    s.box(-35.85,44.65,-17.05,0.25,4.6,4.9,mat='trim')
    s.band(-35.9,44.7,-17.1,0.3,4.25,4.75,mat='accent',off=0.14)
    s.band(-35.9,44.7,-17.1,0.3,3.85,4.1,mat='trim',off=0.08)
    # two-storey central block
    s.walls(-3.9,13.0,0.3,16.3,0,EAVE)
    s.box(-3.85,12.95,0.35,16.25,EAVE,7.9,mat='trim')
    s.band(-3.9,13.0,0.3,16.3,7.2,7.7,mat='accent',off=0.14)
    s.band(-3.9,13.0,0.3,16.3,4.35,4.65,mat='trim',off=0.09)
    # deep open porch arcade, seven piers, arched openings between piers
    s.box(-3.9,13.0,16.3,19.1,0,0.35,mat='trim'); s.box(-4.15,13.25,16.3,19.35,4.4,4.8,mat='accent')
    piers=[-3.2,-0.5,2.2,4.9,7.6,10.3,12.4]
    for u in piers: s.box(u-0.36,u+0.36,18.55,19.15,0.35,4.4,mat='wall')
    for a,b in zip(piers[:-1],piers[1:]):
        W_(((a+0.36,18.85),(b-0.36,18.85)),0.5,1.55,0.9,4.15,'arch')
    F=((-3.9,16.3),(13.0,16.3))
    for t in (0.18,0.38,0.62,0.82): W_(F,t,1.5,0.35,3.3,'door')
    for t in (0.28,0.5,0.72): W_(F,t,1.6,1.3,3.7,'arch')
    # grouped metal casements upstairs: three groups of three lights
    for c in (0.25,0.5,0.75):
        for dt in (-0.055,0,0.055): W_(F,c+dt,0.78,5.0,6.9)
    # wing openings: single-storey grouped casements only
    for seg in (((-35.9,0.3),(-3.9,0.3)),((13.0,0.3),(44.7,0.3)),((44.7,-17.1),(-35.9,-17.1))):
     for t in (0.1,0.26,0.42,0.58,0.74,0.9):
      for dt in (-0.022,0.022): W_(seg,t+dt,1.05,1.15,3.55)
    for seg in (((-35.9,-17.1),(-35.9,0.3)),((44.7,0.3),(44.7,-17.1))):
     for t in (0.3,0.7): W_(seg,t,1.7,1.15,3.55)
    # central block side grouped casements, both storeys
    for seg in (((-3.9,0.3),(-3.9,16.3)),((13.0,16.3),(13.0,0.3))):
        for t in (0.3,0.7): W_(seg,t,1.6,1.2,3.6); W_(seg,t,1.6,5.0,6.9)
    s.chimney(28.0,-8.0,4.6,6.6,0.9,mat='accent')
    s.box(1.5,7.6,16.35,16.62,6.95,7.5,mat='accent')  # terra-cotta emblem/date/name band
    s.steps(F,0.5,w=4.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.4m from nomination storeys/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
