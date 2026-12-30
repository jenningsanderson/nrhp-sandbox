#!/usr/bin/env python3
"""Oats Park Grammar School (167 E. Park St., Fallon).
Evidence: Oats Park Grammar School (1914-15, wings 1921, DeLongchamps), 167 E Park St, Fallon. Evidence: NPS Text Section 7 + Photos pp.1-6 viewed (1990 front/south/entrance). One-story symmetrically massed hip-roofed brick school, full concrete basement (painted schoolhouse red), projecting pedimented pavilion centred on west facade, raised concrete steps, pair slightly projecting rectangular wings north/south ends, regular fenestration: nine-light basement groups, 6/6, 9/1 and 1/1 double-hung with six-light transoms first story, recessed portal squared pilasters fanlight cast-cement ornament, cream filled pediment inscribed Oats Park School (lettering not modelled), floor ~12,435 sq ft/floor, ceilings 15-18 ft. 1946 gymnasium east is excluded from nomination, NOT modelled.
MATCH: Chosen ba1cc4d5 named 'Oats Park Arts Center' (2,186 m2, point-in, score 105.6) BUT flagged merged: outline includes excluded 1946 gymnasium east wing; model is historic school block only (west ~25x55 m portion), gymnasium omitted. Anchor unverified (merged outline).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90000715"; NAME="Oats Park Grammar School"; GERS="ba1cc4d5-9862-4d04-adc9-8d0646d76b80"
ANG=0; EAVE=7.6; TOTAL=10.6
WALL=[0.58, 0.34, 0.27, 1]; ROOF=[0.38, 0.34, 0.31, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-118.76825905833334, 39.47345300833333)
FOOTPRINTS=[
 {'gersId': 'ba1cc4d5-9862-4d04-adc9-8d0646d76b80', 'version': 2, 'outline': [[-118.7683676, 39.4737027], [-118.7686426, 39.473707], [-118.7686558, 39.4732071], [-118.7683548, 39.4732023], [-118.7683516, 39.4733239], [-118.7680948, 39.4733199], [-118.7680934, 39.4733725], [-118.7680161, 39.4733713], [-118.7680121, 39.4735258], [-118.7680755, 39.4735268], [-118.7680739, 39.4735861], [-118.7683705, 39.4735907], [-118.7683676, 39.4737027]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000096534cef2cb15dc07143424aa2bc4340ff53bb7031b15dc07171546ea2bc43405eb818a831b15dc0155edd0c92bc4340606e9cb92cb15dc02c7299e491bc4340137530ac2cb15dc02475a7e095bc4340928e177728b15dc0e38519bf95bc43408051387128b15dc0b329577897bc43404b13002d27b15dc0b82e466e97bc4340ab1b391c27b15dc0f767507e9cbc4340f756242628b15dc0c8e3b3869cbc4340515a6e1f28b15dc08bab25789ebc4340842d76fb2cb15dc04a18bc9e9ebc434096534cef2cb15dc07143424aa2bc4340",-118.76825905833334,39.47345300833333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-24,2,-27,27,0,1.6,mat='accent')  # red-painted concrete basement
    s.walls(-23,1,-26,26,1.6,7.6)  # main block N-S
    s.roof_hip(-23,1,-26,26,7.6,10.2,9.0,over=0.6)
    s.walls(-26,-23,-7,7,0.0,7.8,sides='WES')  # projecting pedimented pavilion west
    s.roof_gable(-26,-20,-7,7,7.8,10.6,axis='u',over=0.5)
    s.walls(-23,2.5,19,27,1.6,7.4); s.walls(-23,2.5,-27,-19,1.6,7.4)  # projecting end wings
    s.roof_hip(-23,2.5,19,27,7.4,9.4,4.0,over=0.5); s.roof_hip(-23,2.5,-27,-19,7.4,9.4,4.0,over=0.5)
    W((-26,7),(-26,-7),[0.5],2.4,1.65,4.9,'door'); W((-26,7),(-26,-7),[0.5],2.0,5.05,6.6,'arch')  # portal + fanlight
    W((-23,26),(-23,-26),[0.1,0.22,0.34,0.66,0.78,0.9],1.5,2.6,6.4)
    W((-23,26),(-23,-26),[0.1,0.22,0.34,0.66,0.78,0.9],1.3,0.45,1.45)  # basement nine-light groups
    W((1,-26),(1,26),[0.12,0.28,0.44,0.6,0.76,0.9],1.5,2.6,6.4)
    W((-23,26),(1,26),[0.25,0.5,0.75],1.5,2.6,6.4); W((1,-26),(-23,-26),[0.25,0.5,0.75],1.5,2.6,6.4)
    s.box(-26.3,-26.0,-3.4,3.4,7.95,9.45,mat='trim')  # cream pediment panel, lettering not modelled
    s.box(-26.35,-25.95,-2.55,-2.0,1.6,6.9,mat='trim'); s.box(-26.35,-25.95,2.0,2.55,1.6,6.9,mat='trim')  # squared portal pilasters
    s.steps(((-26,7),(-26,-7)),0.5,w=3.4,top=1.6,n=6)
    s.band(-23,1,-26,26,7.25,7.6,mat='trim',off=0.09)
    s.chimney(-11,14,9.2,10.8,0.9,mat='wall'); s.chimney(-11,-14,9.2,10.8,0.9,mat='wall')
    # stage-5: transom rows over regular sash, raised basement band, wing cornices
    W((-23,26),(-23,-26),[0.1,0.22,0.34,0.66,0.78,0.9],1.35,6.55,7.15)
    W((1,-26),(1,26),[0.12,0.28,0.44,0.6,0.76,0.9],1.35,6.55,7.15)
    s.band(-24,2,-27,27,1.35,1.65,mat='trim',off=0.08)  # basement water table
    s.band(-23,2.5,19,27,7.1,7.4,mat='trim',off=0.08); s.band(-23,2.5,-27,-19,7.1,7.4,mat='trim',off=0.08)
    W((-26,-7),(-23,-7),[0.5],1.2,2.6,6.4); W((-23,7),(-26,7),[0.5],1.2,2.6,6.4)  # pavilion side sash
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6 (basement+15-18 ft ceilings stated)/pediment 10.6 m; Overture height 5.6 m noted as ML under-read.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
