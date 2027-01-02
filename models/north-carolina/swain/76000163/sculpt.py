#!/usr/bin/env python3
"""Oconaluftee Baptist Church / Smokemont Baptist Church (76000163), Cherokee.
Evidence: NPS nomination text + photo viewed. 1912 one-story-with-attic frame church,
weatherboard painted white, gabled sheet-metal roof, main room 50x30ft, extended
steeple/entry 8x8ft rising ~10ft above roof with louvered belfry top 4ft, sheet-metal
pyramid cap and lightning rod, seven windows (9/9 steeple end, flanking 4/4, two 4/4
each side), three doors, central brick chimney. Photo: tower front, tall 9/9 window,
side door in tower, flanking sash.
MATCH: score 52.9 dist 6.1m, sole candidate, OSM name 'Smokemont Baptist Church';
footprint tower protrusion is at south end, modelled there (text orientation ambiguous).
Anchor=footprint vertex-mean. Frame: u east (6deg), v north, tower at -v. No generator."""
import math, sys
from pathlib import Path
REF="76000163"; NAME="Oconaluftee Baptist Church"; GERS="61a80993-ff69-4703-8c28-87f14fbfc263"
ANG=6; EAVE=4.6; TOTAL=11.4
WALL=[0.92, 0.91, 0.88, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-83.30863683, 35.55343719)
FOOTPRINTS=[{'gersId': '61a80993-ff69-4703-8c28-87f14fbfc263', 'version': 4, 'outline': [[-83.3086205, 35.5534024], [-83.3085837, 35.5534055], [-83.3086008, 35.5535421], [-83.3086492, 35.5535381], [-83.3087011, 35.5535338], [-83.308684, 35.5533971], [-83.3086473, 35.5534002], [-83.3086445, 35.5533783], [-83.3086178, 35.5533806], [-83.3086194, 35.5533938], [-83.3086205, 35.5534024]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000003983270c0d354c093c3cce3d5c6414009e5d8d5bfd354c098f6cdfdd5c641403ee1911dc0d354c0c63ab077dac64140f1fb92e8c0d354c0844b2256dac641404f2f42c2c1d354c0841d1032dac641401a33897ac1d354c0c21957b7d5c64140ebdf9ae0c0d354c0c84c58d1d5c64140c765dcd4c0d354c07568a219d5c64140a97ddf64c0d354c0d49eed2cd5c64140507a956bc0d354c09367a89bd5c6414003983270c0d354c093c3cce3d5c64140",-83.30863683,35.55343719)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (nave block, extended steeple tower)
    s.walls(-4.5,4.5,-3.8,11.4,0,EAVE)
    s.roof_gable(-4.5,4.5,-3.8,11.4,EAVE,7.8,axis='v',over=0.35)
    s.walls(-1.4,1.4,-6.4,-3.0,0,9.2)
    s.pyramid(0,-4.7,1.75,2.05,9.2,11.15,mat='roof')
    # Stage 2: openings/features (documented seven windows, three doors)
    Tf=((1.4,-6.4),(-1.4,-6.4)); F=((4.5,-3.8),(-4.5,-3.8))
    E=((4.5,-3.8),(4.5,11.4)); W=((-4.5,11.4),(-4.5,-3.8)); Bk=((-4.5,11.4),(4.5,11.4))
    s.win(Tf,0.5,1.0,1.15,3.65)
    s.win(F,0.16,0.85,1.35,3.15); s.win(F,0.84,0.85,1.35,3.15)
    for t in (0.32,0.68):
        s.win(E,t,0.85,1.35,3.15); s.win(W,t,0.85,1.35,3.15)
    Ts=((1.4,-6.4),(1.4,-3.0))
    s.win(Ts,0.5,1.0,0.15,2.65,'door')
    s.win(Bk,0.5,1.05,0.15,2.65,'door')
    # Stage 3: materials/refinement (louvered belfry, tower bands, chimney, lightning rod)
    for seg in (Tf,((1.4,-6.4),(1.4,-3.0)),((-1.4,-3.0),(-1.4,-6.4))):
        s.win(seg,0.5,1.7,7.85,9.05)
    s.band(-1.4,1.4,-6.4,-3.0,7.55,7.85,mat='trim',off=0.09)
    s.band(-1.4,1.4,-6.4,-3.0,4.35,4.62,mat='trim',off=0.07)
    s.chimney(0,5.5,6.8,8.55,0.7,mat='wall')
    s.column(0,-4.7,11.0,TOTAL,0.035,mat='accent')
    s.steps(Ts,0.5,w=1.6,top=0.32,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 4.6m/ridge 7.8m (Overture height 7.77m), tower total 11.4m: steeple ~10ft above roof per nomination, belfry+cap from photo.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
