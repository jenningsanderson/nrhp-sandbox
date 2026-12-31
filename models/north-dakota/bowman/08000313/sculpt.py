#!/usr/bin/env python3
"""Emma Petznick and Otto Schade House (1919), 406 W. Divide, Bowman.
Evidence read/viewed: nomination Section 7 + photographs bound in Text PDF
(Photos PDF itself not digitized - placeholder): long low Prairie School
house, wood frame on concrete basement, low-pitch front gable, smaller offset
gables over south porch and north kitchen entry, west side gable over bump-out
with poured-concrete chimney (brick caps, stepped shoulders), lower walls
brown lapped siding belled over foundation, upper yellow wood shingles, porch
offset to west corner covering ~60% of front, enclosed with multi-pane
windows over brick-capped concrete knee wall and square concrete columns,
entry facing east with sidelights, brackets/bargeboard, window heads flush
under eaves. MATCH REASSIGNMENT: top candidate 668724a0 (36.4 m2, point-in)
rejected as garage/shed-scale fragment; chosen 1b7508b0 (160.8 m2, 10.6 m,
north side of Divide Ave) by size/address-side convergence - footprint is
longer/narrower than the documented plan, identity/footprint flagged
held-candidate. Anchor = footprint ring vertex-mean.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08000313"; NAME="Emma Petznick and Otto Schade House"; GERS="1b7508b0-5120-4515-abfc-dd7f65b71a31"
ANG=0; EAVE=3.55; TOTAL=5.05
WALL=[0.78, 0.66, 0.42, 1]; ROOF=[0.36, 0.32, 0.28, 1]; ACCENT=[0.38, 0.27, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-103.40124093333333,46.18410161666667)
FOOTPRINTS=[
 {'gersId': '1b7508b0-5120-4515-abfc-dd7f65b71a31', 'version': 3, 'outline': [[-103.401257, 46.1840789], [-103.401257, 46.1840604], [-103.401139, 46.1840604], [-103.401139, 46.1840789], [-103.4010874, 46.1840789], [-103.4010874, 46.1841268], [-103.4012416, 46.1841268], [-103.4012416, 46.1841379], [-103.4013026, 46.1841379], [-103.4013026, 46.1841268], [-103.401418, 46.1841268], [-103.401418, 46.1840789], [-103.401257, 46.1840789]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000a112d731aed959c01cb1bbe58f174740a112d731aed959c08d3e8b4a8f1747409c89e942acd959c08d3e8b4a8f1747409c89e942acd959c01cb1bbe58f1747409c757c6aabd959c01cb1bbe58f1747409c757c6aabd959c098288c7791174740dd723ff1add959c098288c7791174740dd723ff1add959c0213aa9d4911747402fb319f1aed959c0213aa9d4911747402fb319f1aed959c098288c7791174740a6811fd5b0d959c098288c7791174740a6811fd5b0d959c01cb1bbe58f174740a112d731aed959c01cb1bbe58f174740",-103.40124093333333,46.18410161666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage 1 massing: long low main block, south porch, north bay, west bay
    s.walls(-9.0,7.0,-3.4,3.4,0,3.55)
    s.walls(-9.0,0.6,-5.7,-3.4,0,3.15)                      # enclosed south porch
    s.walls(-2.0,5.0,3.4,5.3,0,3.3)                         # north kitchen bay
    s.walls(-10.3,-9.0,-1.6,1.6,0,3.55)                     # west chimney bay
    s.roof_gable(-9.0,7.0,-3.4,3.4,3.55,5.05,axis="u",over=0.85)
    s.roof_gable(-9.0,0.6,-5.7,-3.4,3.15,4.25,axis="v",over=0.7)
    s.roof_gable(-2.0,5.0,3.4,5.3,3.3,4.35,axis="v",over=0.65)
    s.roof_gable(-10.3,-8.6,-1.6,1.6,3.55,4.45,axis="u",over=0.55)
    # identity: porch windows, east entry, east/north/west window rhythm
    for xx in (-7.8,-6.0,-4.2,-2.4,-0.7):
        s.win(((0.6,-5.7),(-9.0,-5.7)),(0.6-xx)/9.6,1.35,1.15,2.85)
    s.win(((0.6,-5.7),(0.6,-3.4)),0.5,1.15,0.35,2.75,"door")   # entry faces east
    for yy in (-2.4,-0.9,0.6,2.1):
        s.win(((7.0,-3.4),(7.0,3.4)),(yy+3.4)/6.8,0.95,1.35,3.25)
    s.win(((-2.0,5.3),(5.0,5.3)),0.72,1.0,0.35,2.6,"door")
    for xx in (-0.8,1.2):
        s.win(((-2.0,5.3),(5.0,5.3)),(xx+2.0)/7.0,1.0,1.35,3.1)
    for yy in (-2.55,2.55):
        s.win(((-10.3,1.6),(-10.3,-1.6)),0.5,0.8,2.15,3.25)
        s.win(((-9.0,3.4),(-9.0,-3.4)),(3.4-yy)/6.8,0.85,1.5,3.1)
    s.steps(((0.6,-5.7),(0.6,-3.4)),0.5,w=2.0,top=0.55,n=3)
    # materials/refinement: two-tone siding bands, concrete porch pillars/
    # knee wall, stepped chimney, eave brackets, basement windows
    s.band(-9.0,7.0,-3.4,3.4,0,1.65,mat="accent",off=0.08)  # brown lapped siding
    s.band(-2.0,5.0,3.4,5.3,0,1.65,mat="accent",off=0.08)
    s.band(-9.0,0.6,-5.7,-3.4,0,1.05,mat="trim",off=0.1)    # concrete knee wall
    for xx in (-8.7,-4.2,0.3):
        s.box(xx-0.34,xx+0.34,-6.0,-5.45,0,3.15,mat="trim")  # square concrete columns
        s.box(xx-0.42,xx+0.42,-6.05,-5.4,2.55,2.85,mat="accent")
    s.box(-10.75,-9.55,-0.85,0.85,0,5.3,mat="trim")         # poured concrete chimney
    s.box(-10.6,-9.7,-0.68,0.68,5.3,6.15,mat="trim")
    s.box(-10.8,-9.5,-0.9,0.9,4.35,4.58,mat="accent")   # brick caps on shoulders
    s.box(-10.66,-9.64,-0.74,0.74,5.95,6.15,mat="accent")
    s.brackets(((-9.4,-4.15),(7.4,-4.15)),3.5,n=14)
    s.brackets(((-9.4,4.15),(7.4,4.15)),3.5,n=14)
    s.brackets(((-9.2,-6.25),(0.8,-6.25)),3.1,n=9)
    for yy in (-1.8,1.8):
        s.win(((7.0,-3.4),(7.0,3.4)),(yy+3.4)/6.8,0.85,0.25,0.85)

    # stage-5 fix round (judge largest discrepancy; regression-checked vs stage-3)
    for xx in (1.6,3.1,4.6,6.1):                            # south main sash run
        s.win(((7.0,-3.4),(-9.0,-3.4)),(7.0-xx)/16.0,1.05,1.35,3.25)
    for xx in (-7.6,-5.9,-4.2,5.9):                         # north regular rhythm
        s.win(((-9.0,3.4),(7.0,3.4)),(xx+9.0)/16.0,1.0,1.35,3.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.55m/ridge 5.05m from nomination photos (single story, low pitch); no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
