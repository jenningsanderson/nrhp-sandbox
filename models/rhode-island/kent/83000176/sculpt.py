#!/usr/bin/env python3
"""Waterman, John R., House (83000176), Warwick, Kent County, RI.
Evidence: ca.1800 Federal, rectangular 2.5-story gable-roofed timber-framed shingle-clad, paired brick interior chimneys, fieldstone foundation, side porch/sunroom, rear ell to two-car garage, barn NW. Five-bay south facade, central doorway fluted pilasters, Gothic-arch transom, consoles/shelf hood. Photo ph-3 south front: 5 bays both floors, sunroom left, paired chimneys; ph-1 interior parlor.
Match: Chosen 248f8926 score29.0 dist11.0m area182.4 nearest <=25m, assumptive flagged; complex footprint (main south block + rear ell/garage NE + side sunroom W) converges in plan parts with text. Rejected 7ec7d8d6 (202.7m2 rectangle E, long axis NNE, neighbour), 47dda47d (115.9m2 N), b405560e (234.7m2 NE). Identity: assumptive, footprint merged/complex; main facade 8.3m in footprint is tight for five bays - flagged.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -10 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="83000176"; NAME="Waterman, John R., House"; GERS="248f8926-e5bc-48c9-9228-7bb311803f77"
ANG=-10; EAVE=6.2; TOTAL=8.9
WALL=[0.52, 0.52, 0.49]; ROOF=[0.30, 0.29, 0.27]; ACCENT=[0.46, 0.33, 0.27]; TEXTURE="clapboard"
ANCHOR=(-71.39487178, 41.72113753)
FOOTPRINTS=[
 {'gersId': '248f8926-e5bc-48c9-9228-7bb311803f77', 'version': 4, 'outline': [[-71.394933, 41.7211283], [-71.3949491, 41.7210583], [-71.3948501, 41.7210457], [-71.3948329, 41.7211206], [-71.3947818, 41.721114], [-71.3947612, 41.7212035], [-71.3948592, 41.721216], [-71.3948686, 41.7211752], [-71.3949348, 41.7211836], [-71.3949471, 41.7211301], [-71.394933, 41.7211283]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000001dc70f9546d951c02b5ca0ee4ddc44406b0597d846d951c033816ca34bdc4440a1945a3945d951c0f135ba394bdc4440a13836f144d951c067bc08ae4ddc44409603e21a44d951c00858ab764ddc4440b4ee7ac443d951c06021736550dc444095a1855f45d951c00cad4ece50dc4440e8cdf28645d951c0d7570d784fdc444059839c9c46d951c0ae3484be4fdc44409a8933d046d951c0a3d4b9fd4ddc44401dc70f9546d951c02b5ca0ee4ddc4440",-71.39487178,41.72113753)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing: main south block, rear ell/garage NE, side sunroom W
    s.walls(-4.8,3.5,-9.7,-0.6,0,6.2); s.roof_gable(-4.8,3.5,-9.7,-0.6,6.2,8.9,axis="u")
    # stage-5: ell (near house) + lower garage, stepped junction
    s.walls(-0.5,7.8,-1.3,3.2,0,3.2); s.roof_gable(-0.5,7.8,-1.3,3.2,3.2,4.6,axis="v")
    s.walls(-0.5,7.8,3.2,8.8,0,2.7); s.roof_gable(-0.5,7.8,3.2,8.8,2.7,4.0,axis="v")
    s.band(-0.5,7.8,-1.3,3.2,2.95,3.22,mat="trim",off=0.07)
    s.walls(-6.0,-4.8,-1.9,4.1,0,3.0); s.roof_shed_u(-6.0,-4.8,-1.9,4.1,2.6,3.3)
    # STAGE2
    for u in (-3.75,-2.2,0.9,2.45):  # symmetric about door u=-0.65
        s.win(((-4.8,-9.7),(3.5,-9.7)),(u+4.8)/8.3,0.85,1.15,3.15,mat="roof"); s.win(((-4.8,-9.7),(3.5,-9.7)),(u+4.8)/8.3,0.85,3.95,5.85,mat="roof")
    s.win(((-4.8,-9.7),(3.5,-9.7)),0.5,0.85,3.95,5.85,mat="roof"); s.win(((-4.8,-9.7),(3.5,-9.7)),0.5,1.15,0.45,2.75,"door",mat="roof")
    s.win(((-4.8,-9.7),(3.5,-9.7)),0.5,0.9,2.85,3.45,"gothic",mat="roof")
    for v in (-7.5,-4.5,-1.8):
        s.win(((3.5,-9.7),(3.5,-0.6)),(v+9.7)/9.1,0.9,1.15,3.15,mat="roof"); s.win(((3.5,-9.7),(3.5,-0.6)),(v+9.7)/9.1,0.9,3.95,5.85,mat="roof")
        s.win(((-4.8,-0.6),(-4.8,-9.7)),(v+9.7)/9.1,0.9,3.95,5.85,mat="roof")
    s.win(((-6.0,-1.9),(-6.0,4.1)),0.5,5.2,0.8,2.5,mat="roof")  # continuous sunroom glazing
    s.win(((-6.0,-1.9),(-4.8,-1.9)),0.5,1.0,0.8,2.5,mat="roof")
    for v in (-0.5,1.1,2.7): s.box(-6.08,-5.98,v-0.06,v+0.06,0.7,2.6,mat="trim")
    for v in (-0.2,1.8): s.win(((7.8,-1.3),(7.8,3.2)),(v+1.3)/4.5,1.0,0.9,2.6,mat="roof")
    for v in (4.6,7.0): s.win(((7.8,3.2),(7.8,8.8)),(v-3.2)/5.6,0.9,0.9,2.3,mat="roof")
    for v in (0.2,2.2): s.win(((-0.5,3.2),(-0.5,-1.3)),(v+1.3)/4.5,0.9,0.9,2.6,mat="roof")
    s.win(((-0.5,3.2),(-0.5,-1.3)),0.72,1.0,0.3,2.5,"door",mat="roof")  # rear ell entrance
    for u in (1.8,5.5): s.win(((-0.5,8.8),(7.8,8.8)),(u+0.5)/8.3,2.4,0.2,2.4,"door",mat="roof")  # two-car garage
    s.chimney(-2.6,-5.1,7.6,9.7,w=0.85,mat="accent"); s.chimney(1.9,-5.1,7.6,9.7,w=0.85,mat="accent")
    s.steps(((-4.8,-9.7),(3.5,-9.7)),0.5,w=1.8,top=0.45,n=3)
    # STAGE3
    s.band(-4.8,3.5,-9.7,-0.6,5.95,6.22,mat="trim",off=0.09); s.band(-4.8,3.5,-9.7,-0.6,0,0.55,mat="accent",off=0.07)
    for u in (-1.35,0.05): s.box(u-0.14,u+0.14,-9.92,-9.68,0.45,3.0,mat="trim")
    s.box(-1.55,0.25,-10.05,-9.65,3.45,3.65,mat="trim")
    # stage-5 consoles under shelf hood
    for u in (-1.4,0.1): s.box(u-0.11,u+0.11,-9.95,-9.68,3.0,3.45,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 8.9m from 2.5 stories in photo; Overture h4.33 rejected as ML under-read of merged complex.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
