#!/usr/bin/env python3
"""Hope Lutheran Church (1898-1902), west of ND 49 south of Lake Tschida, Elgin vicinity.
Evidence read/viewed: Section 7 + Photos PDF pp.1-6 (1991): rectangular
single-story gabled, troweled cement plaster over native sandstone slabs
23in thick, no basement; side walls 34'3in, south wall 24'3in, three-sided
sanctuary/apse north 11'7in behind pulpit, 9ft angled walls; three evenly
spaced 2/2 double-hung windows each side (34.5x63.5in), single identical
window in apse; wood-frame gables lap-sided extending slightly for beadboard
soffit, eave returns, simple decorative truss on gabled (south) end, plain
wooden cross at peak; cedar shingles, small brick chimney centre of gable,
metal ridge caps; entry vestibule (vorhausl) REMOVED 1956 - not modelled,
contemporary double doors south; cemetery/parsonage/barn not modelled.
Footprint south bump read as entry platform/ML, modelled as low slab only.
Match: point-in-footprint, named 'Stone Church', 111.0m2.
Anchor = ring vertex-mean. Frame u east, v north; entry south, apse north.
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate,
stage-5 fix round addressing the independent judge's largest discrepancy
(no stage-4; re-judge pending). This script builds the final stage-5 model."""
import math, sys
from pathlib import Path
REF="91001924"; NAME='Hope Lutheran Church'; GERS="8ed1689f-9500-44f2-a73d-eb84e8d30a2b"
ANG=0; EAVE=3.9; TOTAL=7.4
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.25, 0.24, 0.22, 1]; TEXTURE="stucco"  # whitewashed plaster
ANCHOR=(-101.86220302000001,46.50018072)
FOOTPRINTS=[
 {"gersId": "8ed1689f-9500-44f2-a73d-eb84e8d30a2b", "version": 1, "outline": [[-101.8622335, 46.5001419], [-101.862233, 46.5001135], [-101.8621719, 46.500114], [-101.8621725, 46.5001424], [-101.8621525, 46.5001426], [-101.8621544, 46.500245], [-101.8621827, 46.5002612], [-101.8622254, 46.5002608], [-101.8622531, 46.5002441], [-101.8622512, 46.5001417], [-101.8622335, 46.5001419]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000000016bd52e7759c0feed57a6044047400c2252d32e7759c0e0641bb803404740ef810cd32d7759c0c9224dbc03404740adc090d52d7759c0e6ab89aa0440474089eaad812d7759c00f2b37ac044047408f06a6892d7759c0677e35070840474054eb58002e7759c096ba1a8f08404740f4b171b32e7759c043bcbf8b08404740fa57a0272f7759c02cc2a8ff07404740f43ba81f2f7759c0d46eaaa40440474000016bd52e7759c0feed57a604404740",-101.86220302000001,46.50018072)
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)

def massing(s):
    s.walls(-3.7,3.7,-4.3,7.0,0,3.9)                   # sandstone nave, cement plaster
    s.roof_gable(-3.7,3.7,-4.3,7.0,3.9,6.8,axis="v",over=0.32)  # cedar gable, shallow soffit overhang
    s.box(-0.16,0.16,-4.55,7.25,6.78,6.92,mat="trim")  # metal ridge cap
    s.prism([(-3.7,7.0),(3.7,7.0),(1.7,8.9),(-1.7,8.9)],0,3.7,mat="wall")  # three-sided apse
    s.roof_hip(-3.7,3.7,7.0,8.9,3.7,5.55,inset=1.7,over=0.24)  # apse roof, hipped breaks, clipped eaves
    # no entry slab: vorhausl removed 1956, doors at grade (single step in finish)
def identity(s):
    for v in (-1.8,1.4,4.6):                           # three 2/2 windows each side
        s.win(((3.7,7.0),(3.7,-4.3)),(7.0-v)/11.3,0.88,1.35,2.95)
        s.win(((-3.7,-4.3),(-3.7,7.0)),(v+4.3)/11.3,0.88,1.35,2.95)
    s.box(-0.88,0.88,-4.46,-4.28,0.12,2.78,mat="trim")  # light/white south double doors
    s.box(-0.05,0.05,-4.52,-4.44,0.12,2.78,mat="accent")  # centre seam
    for u in (-0.44,0.44):
        s.win(((u-0.3,-4.5),(u+0.3,-4.5)),0.5,0.42,1.85,2.27,"disc")  # diamond-light approx
    s.win(((1.7,8.9),(-1.7,8.9)),0.5,0.88,1.35,2.95)          # apse window
def finish(s):
    s.box(-0.07,0.07,-4.45,-4.3,6.8,7.45,mat="trim")   # plain wooden cross, south peak
    s.box(-0.45,0.45,-4.45,-4.3,7.12,7.26,mat="trim")
    # decorative triangular gable truss: tie beam, king post, diagonal struts (stepped)
    s.box(-1.7,1.7,-4.48,-4.32,4.55,4.72,mat="trim")
    s.box(-0.09,0.09,-4.48,-4.32,4.72,6.2,mat="trim")
    for i in range(4):
        s.box(-1.55+i*0.36,-1.19+i*0.36,-4.48,-4.32,4.78+i*0.3,4.95+i*0.3,mat="trim")
        s.box(1.19-i*0.36,1.55-i*0.36,-4.48,-4.32,4.78+i*0.3,4.95+i*0.3,mat="trim")
    s.band(-3.7,3.7,-4.3,7.0,3.72,3.95,mat="trim",off=0.1)     # eave returns/soffit line
    s.chimney(0,1.4,6.55,7.35,0.42,mat="accent")       # small brick chimney, centre gable
    s.steps(((-3.7,-4.3),(3.7,-4.3)),0.5,w=2.0,top=0.16,n=1)  # single step only

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Single-story stone church: eave 3.9m/ridge 6.8m/cross 7.4m from Section 7 dims (side walls 34'3in, south wall 24'3in, windows 34.5x63.5in) + 1991 photos; no Overture height.",photo_credit='NRHP nomination Photos PDF (Lauren McCroskey, 1991)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
