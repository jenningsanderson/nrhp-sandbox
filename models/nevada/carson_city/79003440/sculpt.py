#!/usr/bin/env python3
"""Carson City Post Office (401 N. Carson St., Carson City).
Evidence: Carson City Post Office (former U.S. Post Office/Courthouse, 1888-91, M.E. Bell), 401 N Carson. NPS Text Section 7 + Photos viewed. 85x73 ft, 3.5 stories + basement, T-plan major axis E-W, faces W, granite ashlar foundation/water table, moulded red brick stretcher bond, belt courses/corbeling, yellow sandstone trim/lintels, entry behind four-bay arcade, ten granite steps spanning arcade, complex gabled+hipped sheet-metal roofs, conical roof clock tower.
MATCH: REASSIGNED: top c18b50ee (5598 m2, 91x71 m merged complex) rejected; chosen 499dcce5 'Paul Laxalt State Building' (558 m2, 24x27 m) size-convergent with 85x73 ft nomination and at 401 N Carson. Score 18.2/dist 21.8 in tranche because NRHP point falls in merged polygon; name/address/dimension convergence governs. Flagged.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003440"; NAME="Carson City Post Office"; GERS="499dcce5-42ac-497a-9b06-fda3dfde5209"
ANG=0; EAVE=11.5; TOTAL=17.5
WALL=[0.66, 0.36, 0.28, 1]; ROOF=[0.38, 0.4, 0.42, 1]; ACCENT=[0.82, 0.72, 0.52, 1]; TEXTURE="brick"
ANCHOR=(-119.76651062222221,39.16620797777777)
FOOTPRINTS=[
 {'gersId': '499dcce5-42ac-497a-9b06-fda3dfde5209', 'version': 2, 'outline': [[-119.7666706, 39.1663152], [-119.7666709, 39.166073], [-119.7664684, 39.1660729], [-119.7664683, 39.1661317], [-119.7663959, 39.1661316], [-119.7663958, 39.1662585], [-119.7664704, 39.1662586], [-119.7664703, 39.1663151], [-119.766585, 39.1663152], [-119.7666706, 39.1663152]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a0000008073902111f15dc0f26904d149954340df92d22211f15dc0d2df4be141954340b7da79d10df15dc03e2075e041954340ed7a0ed10df15dc0192ab5cd43954340779263a10cf15dc0846adecc43954340ac32f8a00cf15dc04c1762f5479543408856ddd90df15dc0e1d638f647954340bdf671d90df15dc05daa2dd049954340ab2688ba0ff15dc0f26904d1499543408073902111f15dc0f26904d149954340",-119.76651062222221,39.16620797777777)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Stage 5 fix: prominent clock tower, four-bay W arcade + spanning steps,
    # separate gable (W bar) / hip (E-W bar) roof masses, footprint T kept.
    s.box(-13.9,10.0,-14.9,11.9,0,1.0,mat='trim')  # granite ashlar foundation (footprint bbox)
    s.walls(-13.8,3.6,-14.9,11.9,1.0,11.5)  # W front bar (73 ft, N-S)
    s.walls(3.6,9.9,-8.4,5.6,1.0,11.5)  # E stem of T
    s.roof_gable(-13.8,3.6,-14.9,11.9,11.5,14.7,axis='v',over=0.55)  # gabled W bar
    s.roof_hip(3.6,9.9,-8.4,5.6,11.5,14.3,3.2,over=0.5)  # hipped E stem
    # Clock tower: full-height square tower at NW corner, wider/taller than stage 3
    s.walls(-14.6,-9.6,7.4,12.4,1.0,15.6)
    s.band(-14.6,-9.6,7.4,12.4,11.05,11.5,mat='accent',off=0.16)
    s.band(-14.6,-9.6,7.4,12.4,14.9,15.6,mat='accent',off=0.22)  # corbelled tower cornice
    s.brackets(((-14.85,7.4),(-14.85,12.4)),14.95,n=8)
    s.cone(-12.1,9.9,3.65,15.6,17.45,seg=16)  # conical clock-tower roof
    s.cyl(-12.1,9.9,0.16,17.45,18.1,mat='trim',seg=8)  # finial
    for seg in (((-14.6,7.4),(-14.6,12.4)),((-14.6,12.4),(-9.6,12.4))):
        s.win(seg,0.5,1.7,12.3,14.7,'disc')  # clock dials W + N
        s.win(seg,0.5,1.15,8.9,11.0,'arch'); s.win(seg,0.5,1.15,5.8,8.3,'arch')
    # Four-bay entry arcade on W front, piers + arches + spanning granite steps
    for v in (-8.6,-4.3,0.0,4.3,8.6): s.box(-16.3,-15.5,v-0.45,v+0.45,1.0,5.9,mat='accent')
    s.box(-16.45,-13.8,-9.4,9.4,5.9,6.55,mat='accent')  # arcade entablature
    s.brackets(((-16.55,-9.4),(-16.55,9.4)),5.92,n=16)
    for v in (-6.45,-2.15,2.15,6.45):
        s.win(((-15.95,v-2.15),(-15.95,v+2.15)),0.5,3.1,1.15,5.85,'arch')
    W((-13.8,-7.5),(-13.8,7.5),[0.5],2.1,1.1,4.9,'door')
    W((-13.8,-7.5),(-13.8,7.5),[0.18,0.82],1.3,1.7,4.7,'arch')
    s.steps(((-16.45,-9.4),(-16.45,9.4)),0.5,w=15.0,top=1.0,n=10)  # ten granite steps spanning arcade
    # Fenestration: arched ground, rectangular upper, sandstone lintels (trim)
    for lvl,kind in (((1.8,4.7),'arch'),((6.9,9.3),'rect'),((9.85,11.15),'rect')):
        W((-13.8,-14.9),(-13.8,7.4),[0.12,0.34,0.62,0.86],1.2,lvl[0],lvl[1],kind)
        W((-13.8,11.9),(3.6,11.9),[0.18,0.42,0.66,0.88],1.2,lvl[0],lvl[1],kind)
        W((3.6,-14.9),(-13.8,-14.9),[0.14,0.38,0.62,0.86],1.2,lvl[0],lvl[1],kind)
        W((3.6,5.6),(9.9,5.6),[0.3,0.7],1.2,lvl[0],lvl[1],kind)
        W((9.9,-8.4),(3.6,-8.4),[0.3,0.7],1.2,lvl[0],lvl[1],kind)
        W((9.9,-8.4),(9.9,5.6),[0.28,0.55,0.8],1.2,lvl[0],lvl[1],kind)
    for h in (5.35,9.45,11.05):  # belt courses / corbeling, both masses
        s.band(-13.8,3.6,-14.9,11.9,h,h+0.42,mat='accent',off=0.15)
        s.band(3.6,9.9,-8.4,5.6,h,h+0.42,mat='accent',off=0.15)
    s.chimney(7.0,-1.4,13.4,15.2,0.95,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.5 m 3.5 stories; clock tower conical total 17.5 m photo proportion; candidate Overture height 14.56 m between.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
