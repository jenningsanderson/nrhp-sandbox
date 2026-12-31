#!/usr/bin/env python3
"""Peoples Bank and Loan Building (96000637), SW corner of Spruce and 3rd Sts., Lewisville.
Evidence: NPS nomination Text PDF Section 7 read; Photos PDF not digitized, no Mapillary panoramas within 400m. 1915 single-storey Classical Revival brick/terra-cotta bank, rectangular plan, recessed east porch, brick pilasters + two Ionic columns in antis, concrete entablature inscribed Peoples Bank and Loan Company, pediment with dentil course and 1915 date, raised brick parapet above pediment, quoins + transom at double-leaf entry, tall windows flanking, north elevation 8 tall windows (2 brick-filled), west small central window, south party wall, tar roof, concrete foundation.
MATCH: assumptive nearest <=25m with matching roads, identity_held: candidate score 20.2, dist 19.8m, area 322.6 m2, SW of Spruce/3rd corner as addressed, east front to Spruce, long north elevation; NE candidate across Spruce and SE candidate spanning Spruce explicitly rejected. Anchor = footprint ring vertex-mean.
Frame: u east at -1.8deg (23.94m), v north (13.48m); front east. No procedural generator."""
import sys
from pathlib import Path
REF="96000637"; NAME="Peoples Bank and Loan Building"; GERS="4b4c53ad-8d13-4561-9302-4254b115420a"
ANG=-1.8; EAVE=5.6; TOTAL=5.6
WALL=[0.55, 0.34, 0.26, 1]; ROOF=[0.23, 0.22, 0.21, 1]; ACCENT=[0.82, 0.76, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-93.57795972,33.35675630)
FOOTPRINTS=[{'gersId': '4b4c53ad-8d13-4561-9302-4254b115420a', 'version': 4, 'outline': [[-93.5778288, 33.3568139], [-93.5780861, 33.3568206], [-93.5780906, 33.3566987], [-93.5778334, 33.356692], [-93.5778288, 33.3568139]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f7aba525fb6457c00da1ef13acad40406b71d75cff6457c001c5234cacad40400048b76fff6457c04b83914da8ad404056e2f038fb6457c0575f5d15a8ad4040f7aba525fb6457c00da1ef13acad4040",-93.57795972,33.35675630)
T,_th=uv_transform(ANG)
def make(): return UVSculptor(PTS,T,_th)

# Footprint uv (u=east along -1.8deg, v=north): 23.94 x 13.48 m rectangle.
# Front (east, Spruce St) face u=+11.97; north long elevation v=+6.74;
# south party wall v=-6.74 blank; west face u=-11.97 small central window.
U=11.97; V=6.74
def massing(s):
    # Stage-5 fix (judge largest discrepancy): east porch genuinely recessed
    # 1.4 m behind the front plane between antae at v=+-5.15, so the Ionic
    # columns in antis stand proud of the recessed back wall and read.
    s.walls(-U,U,-V,V,0,5.6,sides="NSW")
    s.seg((U,-V),(U,-5.15),0,5.6)          # east front, south of porch
    s.seg((U,5.15),(U,V),0,5.6)            # east front, north of porch
    s.seg((U-1.4,-5.15),(U-1.4,5.15),0,5.6)  # recessed porch back wall
    s.seg((U-1.4,-5.15),(U,-5.15),0,5.6)   # porch south return (anta)
    s.seg((U,5.15),(U-1.4,5.15),0,5.6)     # porch north return (anta)
    s.box(U-1.4,U+0.10,-5.15,5.15,0,0.18,mat='trim')  # porch floor
    s.box(-U+0.25,U-0.25,-V+0.25,V-0.25,5.25,5.42,mat='roof')  # built-up tar roof
    s.band(-U,U,-V,V,5.32,5.6,mat='wall',off=0.06)             # raised brick parapet
def openings(s):
    F=((U-1.4,-V),(U-1.4,V))               # recessed porch back wall
    s.win(F,0.5,1.8,0.25,3.3,'door')       # double-leaf, transom above
    s.win(F,0.5,1.8,3.4,4.0,mat='roof')
    s.win(F,0.24,1.25,0.9,3.9,mat='roof'); s.win(F,0.76,1.25,0.9,3.9,mat='roof')  # tall flanking windows, dark glazing
    N=((-U,V),(U,V))                       # north: 8 tall, 2 brick-filled
    for i in range(8):
        t=(i+0.5)/8
        if i in (2,5): s.win(N,t,1.15,0.9,3.9,mat='wall')   # filled (positions inferred)
        else: s.win(N,t,1.15,0.9,3.9,mat='roof')
    s.win(((-U,V),(-U,-V)),0.5,0.9,2.2,3.4,mat='roof')  # west single small central window
    # south party wall: blank, no openings
def refinement(s):
    # Classical Revival pedimented porch on east front. Stage-5 fix: columns
    # at u=U-0.25, proud of the recessed back wall (U-1.4) between the
    # pilasters; pediment apex 5.45 m lowered below the raised brick
    # parapet (5.6 m), as Section 7 states the parapet rises above it.
    for v in (-4.6,4.6):                   # brick pilasters, concrete base/capital
        s.box(U-0.15,U+0.28,v-0.45,v+0.45,0,4.3,mat='wall')
        s.box(U-0.15,U+0.34,v-0.55,v+0.55,0,0.55,mat='trim')
        s.box(U-0.15,U+0.34,v-0.55,v+0.55,3.9,4.3,mat='trim')
    for v in (-2.1,2.1): s.column(U-0.25,v,0.18,4.3,0.30,mat='trim')  # Ionic columns in antis, in the recess
    s.box(U-1.4,U+0.30,-5.15,5.15,4.3,4.75,mat='trim')  # entablature / inscription band + porch ceiling
    s.band(U-1.4,U+0.30,-5.15,5.15,4.75,4.92,mat='trim',off=0.05)  # dentil/cornice course
    s.roof_gable(U-1.4,U+0.18,-5.15,5.15,4.92,5.45,axis='u',over=0.12,mat='trim',gable='trim')  # pediment, apex below parapet
    s.box(U+0.18,U+0.26,-0.7,0.7,5.02,5.32,mat='wall')  # 1915 date tablet in tympanum (numerals not modelled)
    for v in (-1.25,1.25):                  # quoins flanking entrance, on recessed back wall
        for h in (0.55,1.45,2.35,3.25): s.box(U-1.45,U-1.24,v-0.28,v+0.28,h,h+0.55,mat='trim')
    s.steps(((U,-V),(U,V)),0.5,w=2.6,top=0.25,n=1)

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 5.6m above pediment apex 5.45m (stage-5 fix): inferred from single-storey bank form in Section 7 (Overture height 4.66m); brick/terra-cotta colours inferred, not stated.',photo_credit="NRHP nomination Text PDF Section 7 (Photos PDF not digitized; no Mapillary panoramas found)")
def build():
    s=make(); massing(s); openings(s); refinement(s); return s
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
