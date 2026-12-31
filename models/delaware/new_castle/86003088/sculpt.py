#!/usr/bin/env python3
"""Eastburn, J., Barn (Pleasant Hill Rd. SW of Corner Ketch Rd., Newark).
Evidence: Text Sec.7 + Photo 18 (barn from west) viewed. 'The barn is the only contributing building on this site... bi-level, stone structure with a frame front wall and a recessed stable wall. The walls on three sides are constructed of light-colored fieldstone with large, roughly dressed, rectangular fieldstone quoins. The frame wall has been re-sided with board and batten... The barn measures 37 feet by 52 feet. It stands in its original form with very few alterations... shed roof on the southeast long wall, which was added in the 1930's to shelter sheep.' Upper tripartite plan entered via large double doors; solitary northeast gable-end door; central double doors in lower level. Photo 18: blank stone SW gable, dark gable roof, white double doors in NW frame front wall, low white shed roof SE.
MATCH: Top candidate chosen: score 111.7, point-in-footprint, name 'J. Eastburn Barn', 279.9 m2. Footprint main rectangle ~16.2x11.7 m matches 52x37 ft text dimensions, plus SE sheep-shed strip. Identity confident.
Frame u at 44 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above. Uncertainties: SE shed length/height inferred from footprint strip+Photo 18; lower-level door positions partly inferred; quoins suggested by corner bands only."""
import math, sys
from pathlib import Path
REF="86003088"; NAME="Eastburn, J., Barn"; GERS="ca1dec36-b962-44ac-9065-e1135c1450c1"
ANG=44; EAVE=6.2; TOTAL=9.0
WALL=[0.58, 0.54, 0.47, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.32, 0.26, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-75.73155158333333, 39.73550951666667)
FOOTPRINTS=[
 {'gersId': 'ca1dec36-b962-44ac-9065-e1135c1450c1', 'version': 2, 'outline': [[-75.7314289, 39.7355263], [-75.731557, 39.7356305], [-75.7317043, 39.7355234], [-75.7315979, 39.7354521], [-75.7315925, 39.7353985], [-75.7314289, 39.7355263]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000060000005a3629bbcfee52c087eccdb925de43403b8a73d4d1ee52c056b8e52329de4340edb5453ed4ee52c0ab387aa125de4340a094ff7fd2ee52c024a35e4b23de4340ee5f5969d2ee52c08483bd8921de43405a3629bbcfee52c087eccdb925de4340",-75.73155158333333,39.73550951666667)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-7.3,8.9,-1.8,9.9,0,6.2)  # 52x37 ft stone barn, ridge NE-SW (u)
    s.roof_gable(-7.3,8.9,-1.8,9.9,6.2,9.0,axis="u",over=0.4)
    s.box(-7.3,8.9,9.82,10.02,2.7,6.2,mat='accent')  # NW frame front wall, board-and-batten
    # SE sheep shed (stage-5): low lean-to on the footprint's trapezoidal strip
    # (diagonal SW end to (-11.0,-6.4)), not a full-length tall rectangle.
    s.prism([(-7.26,-1.81),(-11.04,-6.39),(8.84,-5.96),(8.9,-1.8)],0,1.9,mat='trim')
    _a,_b,_c,_d=(-11.04,-6.39),(8.84,-5.96),(8.9,-1.8),(-7.26,-1.81)
    s.B.g.triangle('trim',P(s.T(*_a),1.95),P(s.T(*_b),1.95),P(s.T(*_c),3.2))
    s.B.g.triangle('trim',P(s.T(*_a),1.95),P(s.T(*_c),3.2),P(s.T(*_d),3.2))
    s.B.g.triangle('trim',P(s.T(*_b),1.9),P(s.T(*_c),3.2),P(s.T(*_c),1.9))  # NE triangular end
    s.B.g.triangle('trim',P(s.T(*_a),1.9),P(s.T(*_d),3.2),P(s.T(*_d),1.9))  # SW diagonal triangular end
def openings(s):
    s.win((( -0.9,10.02),(2.5,10.02)),0.5,3.2,2.8,5.9,"door")  # large double doors, NW front
    s.win(((-1.1,10.02),(2.7,10.02)),0.5,3.4,0.15,2.6,"door")  # lower central double doors
    for u in (-5.2,5.8): s.win(((u-0.55,10.02),(u+0.55,10.02)),0.5,1.0,0.15,2.4,"door")
    s.win(((8.9,3.4),(8.9,4.6)),0.5,1.05,0.15,2.5,"door")  # solitary NE gable door
    s.win(((8.9,3.5),(8.9,4.5)),0.5,0.85,4.3,5.9)  # NE loft window, inferred
    for u in (-6.0,0.8,6.2):  # SE shed openings, within low shed wall
        s.win(((u+0.55,-6.2),(u-0.55,-6.2)),0.5,1.0,0.15,1.65,"door")
def refine(s):
    s.band(-7.3,8.9,-1.8,9.9,2.55,2.82,mat='trim',off=0.08)  # sill line, recessed stable wall
    for u in range(-7,9,2):  # battens on frame front
        s.box(u-0.07,u+0.07,9.98,10.12,2.7,6.2,mat='wall')
    for u,v in ((-7.3,-1.8),(-7.3,9.9),(8.9,-1.8),(8.9,9.9)):  # quoin corners
        s.box(u-0.17,u+0.17,v-0.17,v+0.17,0,6.2,mat='trim')  # narrower quoin suggestion

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2/ridge 9.0 m from Photo 18 proportions over 37 ft width; Overture height 5.14 m below eave, not used as total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
