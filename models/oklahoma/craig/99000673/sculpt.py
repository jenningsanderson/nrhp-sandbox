#!/usr/bin/env python3
"""First Methodist-Episcopal Church, South (99000673), 314 W. Candian Ave., Vinita.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok3-0). 1920-22 Classical Revival church, brown brick/gray granite, 57x98ft original, 2.5 stories, tall parapet + east pediment concealing low pyramidal shingle roof, recessed central portico bay with four Ionic engaged stone columns + six small stained-glass windows, flanking doorways with stone label molds/steps/balustrades, wide cornice/frieze, stone water table, 'FIRST METHODIST CHURCH' panel (lettering not modelled), 1956 two-story education wing north. Photo 1 viewed.
MATCH: Chosen 9a5e0428 score90 point-in area1012.5m2 L footprint = original block (u-14..16, v-23.2..-5, ~30x18m vs 98x57ft) + education wing (u8..24, v-5..22); wing modelled lower/plain, original is the modelled building. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u -14.0..16.0m at -25deg, v -23.2..-5.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99000673"; NAME="First Methodist-Episcopal Church, South"; GERS="9a5e0428-08a5-487a-8321-ef473773f86d"
ANG=-25; EAVE=11.0; TOTAL=13.0; U0=-14.0; U1=16.0; V0=-23.2; V1=-5.0
WALL=[0.42, 0.3, 0.24, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.8, 0.78, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-95.15823035,36.63833912)
FOOTPRINTS=[
 {'gersId': '9a5e0428-08a5-487a-8321-ef473773f86d', 'version': 2, 'outline': [[-95.1583206, 36.6383661], [-95.1583402, 36.6383373], [-95.1584284, 36.6381826], [-95.1580919, 36.6380594], [-95.1580037, 36.6382246], [-95.1582193, 36.6383006], [-95.1581997, 36.6383347], [-95.1581539, 36.638319], [-95.1580657, 36.6384972], [-95.1581964, 36.6385391], [-95.1582585, 36.6384186], [-95.1583434, 36.6384422], [-95.1583728, 36.6383871], [-95.1583206, 36.6383661]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e0000001ed2b9ec21ca57c00230f9fab55142401829ef3e22ca57c092a86109b55142407d30dfb023ca57c029f0a9f7af514240cd107d2d1eca57c0e4f32feeab51424068098dbb1cca57c05840fc57b151424025c6d74320ca57c0330285d5b35142402b6fa2f11fca57c0743392f3b4514240080f89311fca57c02db5de6fb4514240a30799bf1dca57c0364bb846ba5142401316cbe31fca57c0d0db33a6bb514240197442e820ca57c03d1460b3b751424066225b4c22ca57c072b15879b8514240dc24abc722ca57c01a5822abb65142401ed2b9ec21ca57c00230f9fab5514240",-95.15823035,36.63833912)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,11.7,mat='wall'); s.pyramid(1,-14,13,7.5,11.7,TOTAL)
    s.walls(8,24.3,-5,22.1,0,7.2); s.box(8,24.3,-5,22.1,7.2,7.7,mat='roof')
    # Stage 2: openings/features
    F=((U0,V1),(U1,V1))
    for t in (0.08,0.92): s.win(F,t,1.8,1.0,4.2,'door'); s.win(F,t,1.0,5.0,7.0)
    for u in (-5,-3,-1,1,3,5): s.win(F,(u-U0)/(U1-U0),0.88,4.8,8.6,mat='roof')  # six stained-glass windows
    for seg in (((U0,V0),(U0,V1)),((U1,V1),(U1,V0))):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.1,4.6,9.2); s.win(seg,t,0.9,1.0,2.6)
    # Stage 3: materials/refinement
    for u in (-6,-2,2,6): s.column(u,V1+0.42,2.8,10.4,0.47,mat='trim')
    s.box(-8,8,V1,V1+0.55,10.4,11.0,mat='trim'); s.box(-5,5,V1,V1+0.4,11.7,13.0,mat='trim')
    s.band(U0,U1,V0,V1,3.1,3.45,mat='trim',off=0.09); s.band(U0,U1,V0,V1,10.5,11.0,mat='trim',off=0.13)
    s.steps(F,0.08,w=2.6,top=1.0,n=4); s.steps(F,0.92,w=2.6,top=1.0,n=4)

    # Stage 5 fix (judge: recessed portico/Ionic columns/pediment/six
    # stained windows did not read; pyramid exposed): tall parapet raised
    # to conceal the pyramidal roof, front pediment, recess strips between
    # enlarged engaged columns, six dark stained windows, flanking dark
    # doorways with label molds, balustrades, dentil cornice.
    s.band(U0,U1,V0,V1,11.0,12.62,mat='wall',off=.2)
    s.band(U0,U1,V0,V1,12.62,12.82,mat='trim',off=.26)
    s.roof_gable(-8.6,8.6,V1-.75,V1+.75,12.6,13.95,axis='v',over=.1,mat='trim',gable='wall')
    for u in (-4,0,4): s.box(u-.38,u+.38,V1,V1+.16,2.8,10.42,mat='roof')
    s.box(-8.2,8.2,V1,V1+.62,10.42,11.05,mat='trim')
    for u in (-11.6,13.6):
        s.box(u-.92,u+.92,V1,V1+.16,1.0,4.22,mat='roof')
        s.box(u-1.18,u+1.18,V1,V1+.3,4.22,4.58,mat='trim')
        s.rail(((u-1.75,V1+1.35),(u+1.75,V1+1.35)),1.0,1.85,n=9)
    s.brackets(((U0,V1),(U1,V1)),10.48,n=21)
    s.band(U0,U1,V0,V1,0.55,0.95,mat='trim',off=.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 13.0m from nomination stories + photo proportion; Overture height noted in README, not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
