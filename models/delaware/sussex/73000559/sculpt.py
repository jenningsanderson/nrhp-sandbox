#!/usr/bin/env python3
"""Hazzard House (327 Union St., Milton).
Evidence: NPS Text Section 7 + Photos pp.1-4 viewed (exterior p.1 view from west, p.3 shingle wall detail). Late-18th-c. single-pile hall-and-parlor house, timber on brick foundation, sheathed in shingles, exposed Flemish-bond brick chimney on south wall; 3-bay facade expanded first half 19th c. by two-room double-pile addition + northeast wing; bay window in front/west room, entry transom/sidelights, shallow box returns, three pedimented dormers on facade, large verandah covering newer section and entry. Photo: white shingles, dark shutters, steep gable, round-column verandah, bay window.
MATCH: Chosen top candidate 3310b69f score 90.0 point-in-footprint dist 0.0m area 61.6m2, but Overture class=garage and footprint 8.3x7.6m is TOO SMALL for the enlarged house (verandah/wing/addition not in footprint). Rejected 60db2c74 house 90.4m2 19.9m NE and 3321af14 house 121.2m2 20.2m NW as neighbouring Union St houses (no point/address evidence). Identity assumptive/provisional; footprint_problem too-small. Verandah + NE wing modelled modestly beyond footprint from text/photo, flagged. No Mapillary pano coverage (searched 250m, 0 returned).
Frame u at 110 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000559"; NAME="Hazzard House"; GERS="3310b69f-7144-4f51-8550-6329c2e3acef"
ANG=110; EAVE=5.6; TOTAL=8.0
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.32, 0.29, 0.26, 1]; ACCENT=[0.12, 0.12, 0.13, 1]; TEXTURE="shingle-wall"
ANCHOR=(-75.312430875, 38.78209055)
FOOTPRINTS=[
 {'gersId': '3310b69f-7144-4f51-8550-6329c2e3acef', 'version': 2, 'outline': [[-75.3124059, 38.7821368], [-75.3124878, 38.782114], [-75.3124558, 38.7820443], [-75.312374, 38.7820671], [-75.3124059, 38.7821368]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f5e45075fed352c0c27f040f1d6443408959d4ccffd352c033dfc14f1c644340839c9c46ffd352c0f94212071a644340ba8784effdd352c087e354c61a644340f5e45075fed352c0c27f040f1d644340",-75.312430875,38.78209055)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # Stage-5: elongated facade at documented scale beyond too-small footprint;
    # verandah only over newer section + entry (u<0.8), right section exposed (photo/text)
    s.box(-5.8,5.8,-3.95,3.95,0,0.4,mat='trim')
    s.walls(-5.6,5.6,-3.75,3.75,0.4,5.6)
    s.roof_gable(-5.6,5.6,-3.75,3.75,5.6,8.0,axis='u',over=0.35)
    s.walls(2.0,5.2,-5.5,-3.7,0.4,4.4)  # northeast wing
    s.roof_gable(2.0,5.2,-5.5,-3.7,4.4,5.9,axis='v',over=0.25)
    s.roof_shed_v(-5.6,0.8,3.75,5.35,3.55,3.05,over=0.15)
    s.box(-5.6,0.8,3.75,5.35,0.15,0.4,mat='trim')
    for u in (-5.3,-3.7,-2.1,-0.5,0.55): s.column(u,5.1,0.4,3.15,r=0.14)

    F=((-5.6,3.75),(5.6,3.75)); Bk=((5.6,-3.75),(-5.6,-3.75))
    W(F,[0.48],1.15,0.4,2.7,'door')  # entry under verandah
    W(F,[0.14,0.72,0.90],0.95,1.0,2.6)  # verandah window + exposed right-section pair
    W(F,[0.14,0.32,0.50,0.72,0.90],0.9,3.6,5.1)
    W(Bk,[0.2,0.45,0.7,0.9],0.9,1.0,2.6); W(Bk,[0.2,0.45,0.7,0.9],0.9,3.6,5.1)
    W(((-5.6,-3.75),(-5.6,3.75)),[0.5],0.85,3.8,5.0)
    W(((5.6,3.75),(5.6,-3.75)),[0.5],0.85,1.0,2.6)
    for u in (-3.8,0,3.8): s.dormer(u,3.15,'N',5.75,w=1.05,h=1.25,depth=1.35)
    s.box(-5.0,-2.9,3.75,4.85,0.4,2.9,mat='wall'); s.roof_hip(-5.0,-2.9,3.75,4.85,2.9,3.35,0.45,over=0.12)  # enlarged bay window, front room
    W(((-5.0,4.85),(-2.9,4.85)),[0.5],1.5,0.85,2.65)

    s.band(-5.6,5.6,-3.75,3.75,5.35,5.6,mat='trim',off=0.09)
    s.box(-6.05,-5.55,-0.45,0.45,0.4,8.65,mat='roof')  # exposed Flemish-bond brick south chimney, slimmed (dark-brown palette slot, not black slab)
    s.box(-6.12,-5.48,-0.52,0.52,8.5,8.72,mat='trim')
    for u in (2.46,4.48):  # shutters on exposed right section
        for du in (-0.72,0.72): s.box(u+du-0.24,u+du+0.24,3.78,3.86,0.95,2.65,mat='accent')
    for u in (-4.03,-2.02,0,2.46,4.48):
        for du in (-0.68,0.68): s.box(u+du-0.22,u+du+0.22,3.78,3.86,3.55,5.15,mat='accent')
    s.steps(((-1.2,5.35),(0.8,5.35)),0.5,w=1.6,top=0.4,n=3)
    s.rail(((-5.6,5.3),(-1.1,5.3)),0.4,1.25,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6/ridge 8.0 m from two-story form + dormers in Photos p.1; Overture height 5.19 m noted.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
