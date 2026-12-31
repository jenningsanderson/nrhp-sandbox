#!/usr/bin/env python3
"""Larson, Lars Peter, House (Off UT 155, Cleveland).
Evidence: Larson House: one-and-a-half-story Shingle Style pattern-book house, poured concrete foundation, tan brick first floor common bond, unpainted shingle frame upper level, moulded cornice between stories, block form with gables facing each direction, shed-roof front porch on Tuscan columns extending into conical corner tower, complicated double-gabled dormer on primary elevation (hipped projection turning to gable, double casement + semicircular window), indented rear porch turned supports.
MATCH: Nearest footprint 24.5 m, 197 m2, 12.5x15.8 m, Overture height 5.7 m convergent with 1.5-story house; western candidates rejected. Score 15.5, identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="80003902"; NAME='Larson, Lars Peter, House'; GERS="b4a3f5a1-8e73-4f90-99a0-1a0d8aed62d5"
ANG=0; EAVE=5.0; TOTAL=9.6
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.3, 0.25, 0.22, 1]; ACCENT=[0.24, 0.26, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-110.8474711, 39.346849500000005)
FOOTPRINTS=[
 {'gersId': 'b4a3f5a1-8e73-4f90-99a0-1a0d8aed62d5', 'version': 5, 'outline': [[-110.8473984, 39.346778], [-110.8473993, 39.346921], [-110.8475434, 39.346921], [-110.8475433, 39.346778], [-110.8473984, 39.346778]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b2ab7fc63bb65bc0747cb43863ac4340d00946ca3bb65bc0d7a546e867ac4340343cac263eb65bc0d7a546e867ac434069dc40263eb65bc0747cb43863ac4340b2ab7fc63bb65bc0747cb43863ac4340",-110.8474711,39.346849500000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-6.224,6.2585,-7.9036,7.9036,0,0.65,mat='trim')  # concrete foundation
    s.walls(-5.624,5.6585,-7.3036,7.3036,0.65,3.2)  # tan brick first floor
    s.walls(-5.624,5.6585,-7.3036,7.3036,3.2,5.0,mat='roof')  # unpainted dark shingle upper, distinct from tan brick
    s.roof_gable(-5.624,5.6585,-7.3036,7.3036,5.0,8.8,axis='v',over=0.55)  # main steep gable
    s.roof_gable(-5.624,5.6585,-3.5,3.5,5.0,7.8,axis='u',over=0.45)  # cross gable
    s.cyl(4.4585,6.1036,2.05,0.65,3.2,seg=14); s.cyl(4.4585,6.1036,2.05,3.2,5.3,mat='roof',seg=14)  # conical corner tower, brick below/shingle above
    s.cone(4.4585,6.1036,2.5,5.3,9.6,seg=14)  # tall conical cap
    s.roof_shed_u(5.6585,7.7585,-6.9036,4.5036,3.9,3.1,over=0.3)  # shed front porch east
    for v in (-5.5,-2.5,0.5,3.2): s.column(7.4585,v,0.65,3.1,0.16)  # Tuscan columns
    s.rail(((7.4585,-6.7),(7.4585,4.3)),0.65,1.55,n=12)  # porch balustrade wrapping to tower
    W((5.6585,-7.3036),(5.6585,7.3036),[0.3,0.62],1.1,1.1,3.0); W((5.6585,-7.3036),(5.6585,7.3036),[0.45],1.1,0.65,3.0,'door')
    W((-5.624,7.3036),(5.6585,7.3036),[0.3,0.65],1.05,1.1,3.0); W((-5.624,-7.3036),(5.6585,-7.3036),[0.35,0.7],1.05,1.1,3.0)
    W((-5.624,7.3036),(-5.624,-7.3036),[0.4,0.7],1.0,1.1,3.0)
    s.dormer(4.8585,-0.9,'E',5.3,w=1.7,h=1.9,depth=1.9); s.dormer(4.8585,1.15,'E',5.3,w=1.5,h=1.65,depth=1.7)  # double-gabled dormer: paired projections
    s.band(-5.624,5.6585,-7.3036,7.3036,3.05,3.35,mat='trim',off=0.09)  # moulded cornice between stories
    s.chimney(-2.0,-3.0,7.2,8.9,0.85,mat='wall')
    s.win(((4.98,-1.9),(4.98,2.1)),0.5,0.85,7.3,8.1,'disc')  # semicircular dormer window
    W((6.35,4.6),(6.35,7.6),[0.5],0.9,1.1,3.0); W((6.35,4.6),(6.35,7.6),[0.5],0.9,3.6,5.0)  # tower sash both levels
    W((5.6585,-7.3036),(5.6585,7.3036),[0.18,0.82],1.0,3.6,4.9)  # upper shingle-story sash, regular
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.0/ridge 8.8 m steep Shingle photo proportion; Overture 5.7 m is eave-ish ML.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
