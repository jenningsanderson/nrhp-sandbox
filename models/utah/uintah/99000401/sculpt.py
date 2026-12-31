#!/usr/bin/env python3
"""Fenn--Bullock House (388 W 100 N, Vernal).
Evidence: Fenn/Bullock House (c.1901): one-and-a-half-story wood-frame drop-siding side-passage house on stone foundation, narrow gable end south to street; south facade steps forward through hipped-roof octagonal bay (three 1/1 sashes, recessed panels below) attached to larger gabled bay with triangular pediment and coupled window, main gable with octagon shingles and lattice, recessed Eastlake wrap porch south-to-east on three columns + two engaged with spindled frieze/balustrade, brick chimneys center wing and west.
MATCH: Score 34.4 with margin, 5.6 m, 95 m2, 7.0x15.0 m narrow N-S plan convergent with side-passage gable-to-street; larger neighbours west/east rejected.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="99000401"; NAME='Fenn--Bullock House'; GERS="a58979a9-94be-4ca4-8d19-c6dc40f4ca8d"
ANG=0; EAVE=4.8; TOTAL=7.8
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.36, 0.3, 0.27, 1]; ACCENT=[0.5, 0.42, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-109.53589790000001, 40.45725768333333)
FOOTPRINTS=[
 {'gersId': 'a58979a9-94be-4ca4-8d19-c6dc40f4ca8d', 'version': 1, 'outline': [[-109.535907, 40.457277], [-109.5359342, 40.4572767], [-109.5359352, 40.457181], [-109.535852, 40.45718], [-109.535852, 40.4573157], [-109.535907, 40.4573157], [-109.535907, 40.457277]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a3acdf4c4c625bc0431b800d883a4440b573f5be4c625bc085dcfb0a883a44409d3127c34c625bc021ad31e8843a4440c2df2f664b625bc05131cedf843a4440c2df2f664b625bc043b92352893a4440a3acdf4c4c625bc043b92352893a4440a3acdf4c4c625bc0431b800d883a4440",-109.53589790000001,40.45725768333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-3.1594,3.8878,-8.5871,6.4132,0,0.6,mat='trim')  # stone foundation
    s.walls(-2.8594,3.5878,-6.3871,6.1132,0.6,4.8)  # main side-passage block
    s.roof_gable(-2.8594,3.5878,-6.3871,6.1132,4.8,7.8,axis='v',over=0.45)  # ridge N-S, gable south
    s.walls(-2.4594,3.1878,-7.6871,-5.9871,0.6,4.6); s.roof_gable(-2.4594,3.1878,-7.6871,-5.9871,4.6,6.6,axis='v',over=0.35)  # projecting gabled bay
    s.cyl(0.35,-7.6871,1.9,0.6,3.4,seg=8); s.cone(0.35,-7.6871,2.2,3.4,4.6,seg=8)  # octagonal bay, hipped roof approx
    s.roof_hip(0.8,5.2878,-8.1871,-3.3871,3.3,4.1,1.2,over=0.3)  # wrap porch roof SE
    for v in (-7.6871,-5.7871,-3.8871): s.column(4.9878,v,0.6,3.3,0.1)
    W((3.1878,-7.6871),(-2.4594,-7.6871),[0.38,0.62],0.82,3.65,5.25)  # coupled pediment window, two sash
    W((-0.65,-9.55),(1.35,-9.55),[0.5],0.95,1.05,3.05); W((1.35,-9.55),(2.05,-8.35),[0.5],0.8,1.05,3.05); W((-1.35,-8.35),(-0.65,-9.55),[0.5],0.8,1.05,3.05)  # octagonal bay three 1/1 sashes on flat/angled faces
    W((3.5878,-6.3871),(3.5878,6.1132),[0.35,0.7],1.0,1.1,3.1); W((-2.8594,6.1132),(-2.8594,-6.3871),[0.35,0.7],1.0,1.1,3.1); W((3.5878,-6.3871),(3.5878,6.1132),[0.35,0.7],0.95,3.75,5.15); W((-2.8594,6.1132),(-2.8594,-6.3871),[0.35,0.7],0.95,3.75,5.15)  # regular side sash both levels
    W((3.5878,-6.3871),(3.5878,6.1132),[0.18],1.1,0.6,2.9,'door')  # recessed entrance
    s.rail(((4.9878,-7.8871),(4.9878,-3.5871)),0.6,1.5,n=10); s.rail(((2.2,-7.8871),(4.9878,-7.8871)),0.6,1.5,n=7); s.brackets(((5.1878,-8.1871),(5.1878,-3.3871)),3.25,n=7); s.brackets(((0.8,-8.35),(5.1878,-8.35)),3.25,n=7)  # spindled balustrade/frieze, wrap south-to-east
    s.chimney(0.3,1.5,6.6,8.2,0.8,mat='accent'); s.chimney(-2.3594,-2.0,5.6,7.0,0.7,mat='accent')
    s.band(-2.8594,3.5878,-6.3871,6.1132,0.6,1.05,mat='trim',off=0.06)  # water-table siding
    s.pyramid(0.35,-6.85,2.55,1.05,6.35,7.35)  # triangular pediment over gabled bay
    for u in (-0.65,0.35,1.35): s.box(u-0.38,u+0.38,-9.72,-9.5,0.62,1.02,mat='trim')  # recessed panels below bay sash
    s.box(-1.15,1.85,-6.55,-6.32,5.55,6.25,mat='trim')  # lattice/octagon-shingle gable panel suggestion
    for v in (-7.6871,-5.7871,-3.8871): s.box(4.85,5.13,v-0.14,v+0.14,3.05,3.32,mat='trim')  # porch column capitals
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8/ridge 7.8 m 1.5-story photo proportion; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
