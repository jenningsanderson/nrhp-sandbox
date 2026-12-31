#!/usr/bin/env python3
"""Scampini Block (07000160), Barre, Washington County, VT.
Evidence: 1904 Italianate three-story 3x5-bay commercial brick block, granite facade, flat roof, granite foundation (Section 7).
Evidence: West front: dentiled mid cornice on granite pilasters and two polished Tuscan columns flanking recessed central entrance; grey quarry-faced ashlar above; heavy bracketed top cornice.
Evidence: 2nd/3rd story central band of three 1/1 sash flanked by singles, relief granite panels, round-arch 3rd-story flankers; brick side elevations 5 bays. Photos PDF placeholder; text only.
Match: assumptive within merged footprint: 349d210a (2701m2) covers Scampini Block plus neighbours/additions; 3x5-bay block modelled at west portion of footprint. Chosen 349d210a-899e-4859-bffa-66b0bbf0643a score 36.4 dist 3.6m.
Footprint problem: severely merged footprint; internal partition inferred from documented 3x5 bays, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -38.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="07000160"; NAME='Scampini Block'; GERS="349d210a-899e-4859-bffa-66b0bbf0643a"
ANG=-38.6; EAVE=11.4; TOTAL=11.8
WALL=[0.5, 0.3, 0.24]; ROOF=[0.32, 0.31, 0.3]; ACCENT=[0.13, 0.16, 0.19]; TEXTURE="brick"
ANCHOR=(-72.503613825, 44.20202088125)
FOOTPRINTS=[
 {'gersId': '349d210a-899e-4859-bffa-66b0bbf0643a', 'version': 1, 'outline': [[-72.5039989, 44.2020144], [-72.5040499, 44.2019773], [-72.5038587, 44.2018859], [-72.5037992, 44.2019359], [-72.5032301, 44.2016083], [-72.5030444, 44.201793], [-72.5033622, 44.201968], [-72.5033374, 44.2020073], [-72.5033622, 44.2020359], [-72.5032877, 44.2020989], [-72.5034332, 44.202176], [-72.5034533, 44.2021492], [-72.5037497, 44.2023156], [-72.5039134, 44.2021788], [-72.5038935, 44.2021573], [-72.5040474, 44.2020323], [-72.5039989, 44.2020144]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000142e9a84412052c019a99c9bdb1946405503835a422052c067046564da19464086938f383f2052c00303ad65d719464010f0ff3e3e2052c0b5311b09d9194640387705ec342052c0138dff4cce194640e69b23e1312052c0e7c75f5ad4194640bac21616372052c0556b6116da194640a3f611ae362052c0d1860d60db194640bac21616372052c0188ff74fdc194640a9fe9cdd352052c05f077360de1946401f6ee23f382052c09f0436e7e01946400da43094382052c0cf746506e0194640abb7616f3d2052c03dbc427ae51946400941fd1d402052c0e6f8b2fee0194640b0ca85ca3f2052c0e712584ae019464091a80650422052c02a9ec431dc194640142e9a84412052c019a99c9bdb194640",-72.503613825,44.20202088125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="arch"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-14,2,-12,14,0,11.4)
    BX(-14,2,-12,14,11.4,11.8,mat='roof')
    # stage-2 identity/openings
    W(((-14,-12),(2,-12)),[0.1, 0.3, 0.5, 0.7, 0.9],1.35,0.8,3.6)
    W(((2,14),(-14,14)),[0.1, 0.3, 0.5, 0.7, 0.9],1.35,0.8,3.6)
    W(((-14,14),(-14,-12)),[0.167, 0.5, 0.833],1.35,0.8,3.6)
    W(((2,-12),(2,14)),[0.167, 0.5, 0.833],1.35,0.8,3.6)
    W(((-14,-12),(2,-12)),[0.1, 0.3, 0.5, 0.7, 0.9],1.35,4.6,7.0)
    W(((2,14),(-14,14)),[0.1, 0.3, 0.5, 0.7, 0.9],1.35,4.6,7.0)
    W(((-14,14),(-14,-12)),[0.167, 0.5, 0.833],1.35,4.6,7.0)
    W(((2,-12),(2,14)),[0.167, 0.5, 0.833],1.35,4.6,7.0)
    W(((-14,-12),(2,-12)),[0.1, 0.3, 0.5, 0.7, 0.9],1.35,8.2,10.6)
    W(((2,14),(-14,14)),[0.1, 0.3, 0.5, 0.7, 0.9],1.35,8.2,10.6)
    W(((-14,14),(-14,-12)),[0.167, 0.5, 0.833],1.35,8.2,10.6)
    W(((2,-12),(2,14)),[0.167, 0.5, 0.833],1.35,8.2,10.6)
    s.win(((-14,14),(-14,-12)),0.5,1.25,0.25,2.85,'door')
    for v in (-3,3): s.column(-14.85,v,0,4.2,r=0.4)
    BX(-15.2,-13.8,-12,14,4.2,4.7,mat='accent'); BX(-15.2,-13.8,-12,14,10.9,11.5,mat='accent')
    for t in (0.35,0.5,0.65): s.win(((-14,14),(-14,-12)),t,1.3,8.0,11.0)
    # stage-3 materials/refinement
    s.band(-14,2,-12,14,0,0.8,mat='trim',off=0.08); s.band(-14,2,-12,14,7.3,7.7,mat='trim',off=0.09)
    # stage-5 judge fix: granite Italianate front over brick sides, Tuscan
    # columns + recessed entrance, dentiled/bracketed cornices, central
    # three-sash band with round-arch flankers and relief panels
    s.seg((-14,14),(-14,-12),0,11.4,'trim',off=0.13)
    BX(-15.45,-13.85,-5.2,5.2,4.2,4.95,mat='trim')
    s.brackets(((-14.35,13),(-14.35,-11)),10.95,n=13)
    s.brackets(((-14.35,13),(-14.35,-11)),4.35,n=13)
    s.win(((-14,14),(-14,-12)),0.5,2.3,0.2,4.05,'door')
    s.steps(((-14,14),(-14,-12)),0.5,w=3.2,top=0.45,n=3)
    for t in (0.38,0.5,0.62):
        s.win(((-14.16,14),(-14.16,-12)),t,1.45,4.9,7.15,'arch')
        s.win(((-14.16,14),(-14.16,-12)),t,1.45,8.35,10.75,'arch')
    for t in (0.14,0.86):
        s.win(((-14.16,14),(-14.16,-12)),t,1.5,8.2,10.9,'arch')
        s.win(((-14.16,14),(-14.16,-12)),t,1.4,4.9,7.15,'arch')
        s.win(((-14.16,14),(-14.16,-12)),t,1.6,0.7,3.7,'arch')
    for v in (-8.6,-5.4,5.4,8.6): BX(-14.34,-14.12,v-1.05,v+1.05,7.85,10.55,mat='wall')
    for v in (-12.6,12.6): BX(-14.34,-14.1,v-0.55,v+0.55,0,11.4,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.4m flat from 3 tall stories; Overture height 7.9m is merged-mass ML.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
