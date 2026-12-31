#!/usr/bin/env python3
"""Carson Roller Mill (1913, storage additions 1922), south side of Carson.
Evidence read/viewed: Section 7 + Photos PDF pp.1-6 (1979, SE/NW/SW views):
three-story wood frame, gabled + shed + hipped roofs; main rectangular
structure extended in long shed-roofed grain receiving area on south side and
basement engine room west end; hip-roofed storage additions east end 1922;
stamped sheet metal siding, composite asphalt shingles over wood; simple 1/1
double-hung windows lighting work areas; suspended structure second-story
north side for loading grain into railroad cars (spur north). Photos: tall
gabled main block stepped down to shed wings, small square windows upper
floors, large sliding door south shed, chimney. Interior equipment not modelled.
Match: score 38.1, 1.9m from point, 363.2m2, height 11.67m.
Anchor = ring vertex-mean. Frame u at 15deg (mill long axis), v NW;
railroad/north side at +v, grain shed at -v (south).
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate,
stage-5 fix round addressing the independent judge's largest discrepancy
(no stage-4; re-judge pending). This script builds the final stage-5 model."""
import math, sys
from pathlib import Path
REF="80002915"; NAME='Carson Roller Mill'; GERS="2d152d13-587a-4da2-8929-d8729b999ef2"
ANG=15; EAVE=9.5; TOTAL=12.4
WALL=[0.68, 0.67, 0.63, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.2, 0.22, 0.24, 1]; TEXTURE="clapboard"  # stamped sheet-metal panel seams
ANCHOR=(-101.56414914,46.41837097)
FOOTPRINTS=[
 {"gersId": "2d152d13-587a-4da2-8929-d8729b999ef2", "version": 2, "outline": [[-101.5640367, 46.4183991], [-101.5640813, 46.4185097], [-101.5643432, 46.4184596], [-101.5642858, 46.4183172], [-101.5641902, 46.4183355], [-101.5641716, 46.4182895], [-101.5640647, 46.41831], [-101.5640832, 46.418356], [-101.564111, 46.4183507], [-101.5641237, 46.4183824], [-101.5640367, 46.4183991]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000009a0f632d196459c08296091a8e35474040f273e8196459c08647d1b99135474014eef0321e6459c03f598c1590354740382630421d6459c059ad026b8b354740516e36b11b6459c0bea085048c3547403fd532631b6459c04e61a5828a354740ffd4d3a2196459c07dcb9c2e8b354740460e6cf0196459c0ee0a7db08c354740161406651a6459c01d6107848c35474081994a9a1a6459c06a9cf28d8d3547409a0f632d196459c08296091a8e354740",-101.56414914,46.41837097)
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)

def massing(s):
    s.walls(-3,5.5,-4.6,4.6,0,10.2)                    # tall narrow three-story mill tower-block
    s.roof_gable(-3,5.5,-4.6,4.6,10.2,12.4,axis="u",over=0.3)
    s.walls(-11.5,2,-8.2,-3.5,0,3.6)                   # long low shed-roof grain receiving, south
    s.roof_shed_v(-11.5,2,-8.2,-3.5,3.3,4.9,over=0.3)
    s.walls(5.5,9.3,-5.0,4.2,0,5.6)                    # hip-roof storage addition, east (1922), lower
    s.roof_hip(5.5,9.3,-5.0,4.2,5.6,7.3,inset=2.0,over=0.3)
    s.walls(-11.5,-8,-1,5.5,0,4.6)                     # west engine-room end
    s.roof_shed_u(-11.5,-8,-1,5.5,5.2,4.5,over=0.25)
def identity(s):
    # sparse small 1/1 work-area windows only, per SE/NW/SW photos (no invented grid)
    for u,z0,z1 in ((-1.6,4.9,6.1),(2.4,7.9,9.1),(4.4,2.1,3.3)):
        s.win(((-3,-4.6),(5.5,-4.6)),(u+3)/8.5,0.7,z0,z1)
    for u,z0,z1 in ((0.2,5.1,6.3),(3.6,8.1,9.3)):
        s.win(((5.5,4.6),(-3,4.6)),(5.5-u)/8.5,0.7,z0,z1)
    s.win(((5.5,4.6),(5.5,-4.6)),0.5,0.7,10.5,11.6)    # east gable peak window
    s.win(((-3,-4.6),(-3,4.6)),0.42,0.7,7.9,9.1)       # west gable-end window
    for u in (-9.8,0.6):                               # shed south small windows
        s.win(((-11.5,-8.2),(2,-8.2)),(u+11.5)/13.5,0.7,1.5,2.7)
    s.box(-5.2,-2.8,-8.45,-8.15,0.1,3.3,mat="accent")  # large sliding grain door
    s.win(((9.3,4.2),(9.3,-5.0)),0.5,1.5,0.15,3.0,"door")  # east addition door
    s.win(((9.3,4.2),(9.3,-5.0)),(4.2-1.2)/9.2,0.7,3.6,4.8)
    s.box(-1.5,1.5,4.6,6.4,5.4,8.0,mat="wall")         # suspended loading structure, north
    s.roof_shed_v(-1.5,1.5,4.6,6.4,8.45,7.95,over=0.2)
    s.box(-0.85,0.85,6.4,6.56,5.85,7.45,mat="accent")  # loader opening to spur
    for u in (-1.3,1.3): s.column(u,6.2,2.9,5.4,0.09,mat="trim")  # loader supports
def finish(s):
    s.chimney(-7.0,-6.4,3.6,6.1,0.55,mat="accent")     # stove chimney through south shed roof
    s.band(-3,5.5,-4.6,4.6,9.95,10.25,mat="trim",off=0.07)  # eave trim
    s.steps(((-11.5,-8.2),(2,-8.2)),(0.5+11.5)/13.5,w=1.6,top=0.4,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main three-story block eave 10.2m/ridge 12.4m, narrowed to tower proportions vs Overture height 11.67m; shed/hip wings lower, from 1979 photos. Footprint 363.2m2 diagonal complex; frame u at 15deg along mill axis, massing fitted inside footprint bbox.',photo_credit='NRHP nomination Photos PDF (Kurt Schweigert, 1979)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
