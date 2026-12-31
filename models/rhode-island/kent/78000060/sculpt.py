#!/usr/bin/env python3
"""Stephen Allen House (78000060), West Greenwich, Kent County, RI.
Evidence: c.1787 timber-framed gable-roofed 1.5-storey, five bays wide/two deep, central chimney (granite to ridge, brick above), granite-block foundation; clapboards long overlaid with shingles (photo 1).
Evidence: South entrance altered c.1830 Greek Revival with narrow sidelights; eastern 1.5-storey gabled ell, end chimney, recessed porch on square piers sheltering second entrance; 1-storey sun room north of ell not visible from street.
Evidence: No eaves cornice/fascia; simple window frames; four narrow peaked dormers in north roof slope, semicircular bay on north side.
Match: Chosen candidate 0 (180434a0) score 27.3 dist 12.7m area 173.1m2: nearest footprint <=25m, assumptive flagged; L-plan (west main block + east ell extending north to sun room) converges with Section 7/photo 1. Rejected farther neighbours (55-112m).
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="78000060"; NAME="Stephen Allen House"; GERS="180434a0-3a30-4f28-9f88-a86cc1852d98"
ANG=2; EAVE=3.3; TOTAL=6.6
# stage-5 accent=brick; granite/fieldstone foundation uses roof-grey
WALL=[0.62, 0.55, 0.45]; ROOF=[0.25, 0.23, 0.22]; ACCENT=[0.48, 0.29, 0.22]; TEXTURE="shingle"
ANCHOR=(-71.69102533750001, 41.644497799999996)
FOOTPRINTS=[
 {'gersId': '180434a0-3a30-4f28-9f88-a86cc1852d98', 'version': 4, 'outline': [[-71.6911428, 41.6445282], [-71.6911395, 41.644439], [-71.6910055, 41.6444418], [-71.6910063, 41.6444629], [-71.6909339, 41.6444644], [-71.6909374, 41.6445585], [-71.6910191, 41.6445568], [-71.6910182, 41.6445308], [-71.6911428, 41.6445282]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006ab702af3bec51c0c52c6ae67fd24440535e2ba13bec51c02ba226fa7cd24440cbf6216f39ec51c07396a3117dd244401ef57c7239ec51c01f7ea3c27dd24440a80cd24238ec51c0d7b738cf7dd244405425805138ec51c0eeed96e480d2444054da2ca839ec51c00b3554d680d24440367c66a439ec51c0e2a139fc7fd244406ab702af3bec51c0c52c6ae67fd24440",-71.69102533750001,41.644497799999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # stage-1 massing
    s.walls(-9.7,1.4,-6.2,3.7,0,3.3); s.roof_gable(-9.7,1.4,-6.2,3.7,3.3,6.6,axis="u")
    # stage-5 split ell proper (south) from 1-storey north sun room, lower shallow roof
    s.walls(1.4,7.5,-4.0,3.7,0,2.9); s.roof_gable(1.4,7.5,-4.0,3.7,2.9,5.0,axis="v")
    s.walls(1.4,7.5,3.7,6.5,0,2.55); s.roof_shed_v(1.4,7.5,3.7,6.5,3.35,2.75)
    s.box(-4.75,-3.65,-1.75,-0.65,5.2,6.6,mat="roof"); s.chimney(-4.2,-1.2,6.6,7.4,w=1.1,mat="accent")
    s.chimney(6.6,1.2,3.9,5.7,w=0.8,mat="accent")
    # stage-2 identity/openings
    for u in (-8.2,-6.2,-2.2,-0.2):
        s.win(((u-1,-6.2),(u+1,-6.2)),0.5,0.95,1.0,2.6)
    s.win(((-5.2,-6.2),(-3.2,-6.2)),0.5,1.15,0.15,2.6,"door")
    for u in (-8.2,-4.2,-0.2): s.win(((u-1,3.7),(u+1,3.7)),0.5,0.95,1.0,2.6)
    for v in (-2.5,1.5): s.win(((-9.7,v-1),(-9.7,v+1)),0.5,0.9,1.0,2.6)
    s.win(((3.4,-4.0),(5.4,-4.0)),0.5,1.0,0.15,2.4,"door"); s.win(((5.6,-4.0),(7.4,-4.0)),0.5,0.95,1.0,2.5)
    for u in (-7.5,-5.0,-2.5,0.0): s.dormer(u,3.4,"N",3.9,w=0.85,h=1.25,depth=1.5)
    s.cyl(-1.5,4.15,1.15,0,2.7,seg=10)
    for u in (-5.02,-3.56): s.win(((u,-6.2),(u+0.34,-6.2)),0.5,0.3,0.35,2.5)  # stage-5 sidelights flank door
    # stage-3 materials/refinement
    s.band(-9.7,1.4,-6.2,3.7,0,0.55,mat="roof",off=0.08); s.band(1.4,7.5,-4.0,6.5,0,0.5,mat="roof",off=0.08)
    # stage-5 recessed porch: deck, square piers with capitals, roof under ell eave
    s.box(1.55,7.35,-5.5,-3.95,0,0.38,mat="trim"); s.box(1.4,7.5,-5.6,-3.95,2.5,2.72,mat="roof")
    for u in (1.85,4.35,6.85):
        s.box(u,u+0.3,-5.4,-5.1,0.38,2.5,mat="trim"); s.box(u-0.06,u+0.36,-5.46,-5.04,2.28,2.5,mat="trim")
    s.steps(((3.4,-5.5),(5.4,-5.5)),0.5,w=1.8,top=0.38,n=2)
    for v in (-1.5,1.2): s.win(((7.5,v-0.65),(7.5,v+0.65)),0.5,0.9,0.95,2.45)
    for u in (2.8,4.45,6.1): s.win(((u-0.65,6.5),(u+0.65,6.5)),0.5,0.95,0.8,2.35)
    for u in (-2.35,-1.5,-0.65): s.win(((u-0.32,5.28),(u+0.32,5.28)),0.5,0.55,0.9,2.45)  # north bay windows
    s.steps(((-5.2,-6.2),(-3.2,-6.2)),0.5,w=1.8,top=0.35,n=2)
    s.box(-5.05,-3.35,-6.38,-6.2,2.6,2.85,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.3m/total 6.6m from documented storeys/form and nomination photos; Overture height 3.95292592048645.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
