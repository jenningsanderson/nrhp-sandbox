#!/usr/bin/env python3
"""Christensen, Paul C., House (Off UT 10, Castle Dale).
Evidence: Christensen House: one-and-a-half-story gable-roof brick T-plan house, beveled three-part bay on east gable facade (single sash sides, paired sash center with Victorian mullion), fish-scale shingling upper half-story, hip-roof porch with long slender Tuscan columns on north side of facade, monumental gable dormer with fishscale shingles on rear stem roof, chimneys with distinctive brick coursing at each end of T stem, one-story shed/hip rear extension.
MATCH: Point-in-footprint, score 90, 154 m2, 15.8x9.8 m long E-W, east gable facade; convergent.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="80003899"; NAME='Christensen, Paul C., House'; GERS="0029c378-3921-4cfd-8263-616795080362"
ANG=0; EAVE=4.9; TOTAL=8.2
WALL=[0.58, 0.32, 0.24, 1]; ROOF=[0.34, 0.29, 0.26, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-111.01922035, 39.213791625)
FOOTPRINTS=[
 {'gersId': '0029c378-3921-4cfd-8263-616795080362', 'version': 2, 'outline': [[-111.0191285, 39.2138352], [-111.0193114, 39.2138362], [-111.0193122, 39.213748], [-111.0191293, 39.2137471], [-111.0191285, 39.2138352]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fa7abe6639c15bc0e75dabf35e9b434029dce1653cc15bc0b8d90efc5e9b43407cda3c693cc15bc0efca2e185c9b43404e79196a39c15bc0b30ea2105c9b4340fa7abe6639c15bc0e75dabf35e9b4340",-111.01922035,39.213791625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-7.9221,7.9221,-4.9218,4.9273,0,0.6,mat='trim')  # rock/concrete foundation
    s.walls(1.5,7.5221,-4.5218,4.5273,0.6,4.9)  # east gable facade block
    s.roof_gable(1.5,7.5221,-4.5218,4.5273,4.9,8.2,axis='u',over=0.45)  # ridge E-W
    s.walls(-5.3221,1.5,-3.2,3.2,0.6,4.6); s.roof_gable(-5.3221,1.5,-3.2,3.2,4.6,7.4,axis='u',over=0.4)  # T stem west
    s.walls(-7.6221,-5.3221,-3.6,3.6,0.6,3.1); s.roof_hip(-7.6221,-5.3221,-3.6,3.6,3.1,4.4,1.0,over=0.3)  # rear extension
    s.prism([(7.5221,-2.3),(8.65,-1.45),(8.65,1.45),(7.5221,2.3)],0.6,3.55,mat='wall',cap='roof')  # beveled three-part bay: three flat faces
    s.box(7.45,8.78,-2.42,2.42,3.55,3.82,mat='trim')  # bay cornice
    W((8.65,-1.45),(8.65,1.45),[0.32,0.68],0.78,1.05,3.35)  # paired centre sash
    W((7.5221,-2.3),(8.65,-1.45),[0.5],0.72,1.05,3.35); W((8.65,1.45),(7.5221,2.3),[0.5],0.72,1.05,3.35)  # single side sash on bevel faces
    W((7.5221,-4.5218),(7.5221,4.5273),[0.5],1.5,3.9,5.6)  # upper paired sash in fishscale gable
    s.roof_hip(1.5,7.5221,4.5273,6.6273,3.4,4.2,1.3,over=0.3)  # north hip porch
    for u in (2.0,3.9,5.8,7.2): s.column(u,6.3273,0.6,3.4,0.14)  # Tuscan porch columns
    s.box(1.5,7.5221,4.5273,6.6273,0.35,0.62,mat='trim')  # porch deck
    W((1.5,4.5273),(7.5221,4.5273),[0.3],1.1,0.6,3.0,'door'); W((1.5,4.5273),(7.5221,4.5273),[0.68],1.05,1.1,3.2)
    W((-5.3221,-3.2),(1.5,-3.2),[0.3,0.7],1.0,1.1,3.2); W((-5.3221,3.2),(1.5,3.2),[0.5],1.0,1.1,3.2)
    s.dormer(-2.5,-3.2,'S',4.7,w=3.1,h=2.25,depth=2.0)  # monumental rear dormer, enlarged
    s.chimney(6.8,0,7.2,8.8,0.85,mat='wall'); s.chimney(-4.5221,0,6.6,8.0,0.85,mat='wall')
    s.band(1.5,7.5221,-4.5218,4.5273,3.5,3.85,mat='trim',off=0.08)  # fishscale break band
    s.walls(1.5,7.5221,-4.5218,4.5273,3.85,4.92,mat='roof')  # fish-scale shingle upper half-story band, distinct from brick
    W((-5.3221,-3.2),(1.5,-3.2),[0.3,0.7],1.0,3.7,4.9); W((-5.3221,3.2),(1.5,3.2),[0.3,0.7],1.0,3.7,4.9)  # regular upper sash
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.9/ridge 8.2 m 1.5-story photo proportion; Overture 2.7 m ML rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
