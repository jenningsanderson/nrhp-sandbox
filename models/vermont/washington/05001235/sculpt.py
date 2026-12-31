#!/usr/bin/env python3
"""Worcester Village School (05001235), Worcester, Washington County, VT.
Evidence: 1892 2.5-story gable-front frame Queen Anne school, 20x35ft, two classrooms (one per floor), double entry, front porch with spindle valence (Section 7).
Evidence: Mixed siding: clapboards, wood shingles, beaded boards; flared shingle band between stories; round-headed attic windows; decorative rafter tails; corbelled brick chimney.
Evidence: Bank of paired windows on west side (1926-41 light-law change); paired 1/1 windows elsewhere. Photos PDF placeholder; text only.
Match: reassigned by documented size: a4f54d86 (79.7m2, 11.8x6.8m) matches 20x35ft plan at 19.2m; larger 346m2 candidate rejected as merged/neighbour. Chosen a4f54d86-ee1d-41d4-a722-8d891e5d053f score 20.8 dist 19.2m.
Footprint problem: weak score (20.8) but size/plan convergence; flagged assumptive
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -7.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="05001235"; NAME='Worcester Village School'; GERS="a4f54d86-ee1d-41d4-a722-8d891e5d053f"
ANG=-7.6; EAVE=6.6; TOTAL=9.6
WALL=[0.93, 0.91, 0.86]; ROOF=[0.42, 0.44, 0.45]; ACCENT=[0.14, 0.18, 0.21]; TEXTURE="clapboard"
ANCHOR=(-72.5481599, 44.372494149999994)
FOOTPRINTS=[
 {'gersId': 'a4f54d86-ee1d-41d4-a722-8d891e5d053f', 'version': 4, 'outline': [[-72.5482275, 44.3725313], [-72.5482388, 44.372471], [-72.5480923, 44.372457], [-72.548081, 44.3725173], [-72.5482275, 44.3725313]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000024d1cb28162352c0411e0b1baf2f46407d193158162352c0adda3521ad2f46401fecb9f1132352c04815c5abac2f4640c6a354c2132352c0dc589aa5ae2f464024d1cb28162352c0411e0b1baf2f4640",-72.5481599,44.372494149999994)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-5.9,5.9,-3.4,3.4,0,6.6)
    s.roof_gable(-5.9,5.9,-3.4,3.4,6.6,9.6,axis='u')
    # stage-2 identity/openings
    W(((-5.9,-3.4),(5.9,-3.4)),[0.125, 0.375, 0.625, 0.875],1.3,1.0,3.0)
    W(((5.9,3.4),(-5.9,3.4)),[0.125, 0.375, 0.625, 0.875],1.3,1.0,3.0)
    W(((-5.9,3.4),(-5.9,-3.4)),[0.167, 0.5, 0.833],1.3,1.0,3.0)
    W(((5.9,-3.4),(5.9,3.4)),[0.167, 0.5, 0.833],1.3,1.0,3.0)
    W(((-5.9,-3.4),(5.9,-3.4)),[0.125, 0.375, 0.625, 0.875],1.3,4.2,6.2)
    W(((5.9,3.4),(-5.9,3.4)),[0.125, 0.375, 0.625, 0.875],1.3,4.2,6.2)
    W(((-5.9,3.4),(-5.9,-3.4)),[0.167, 0.5, 0.833],1.3,4.2,6.2)
    W(((5.9,-3.4),(5.9,3.4)),[0.167, 0.5, 0.833],1.3,4.2,6.2)
    for t in (0.3,0.7): s.win(((-5.9,3.4),(-5.9,-3.4)),t,1.3,0.25,3.0,'door')
    s.roof_hip(-7.6,-5.75,-3.65,3.65,3.25,4.15,0.85); BX(-7.45,-5.85,-3.5,3.5,3.0,3.28,mat='trim')
    for v in (-3.2,-1.1,1.1,3.2): s.column(-7.25,v,0,3.05,r=0.15)
    for t in (0.35,0.65): s.win(((-5.9,3.4),(-5.9,-3.4)),t,1.0,7.15,8.85,'arch')
    # stage-3 materials/refinement
    s.band(-5.9,5.9,-3.4,3.4,3.55,3.9,mat='trim',off=0.09); s.band(-5.9,5.9,-3.4,3.4,6.2,6.6,mat='trim',off=0.1)
    s.chimney(1.5,0,9.1,10.35,w=0.62,mat='roof')
    # stage-5 judge fix: gable-front porch with spindle valence, double entry,
    # flared shingle band between stories, round-headed attic windows
    BX(-7.5,-5.8,-3.55,3.55,0,0.3,mat='trim')
    s.rail(((-7.38,-3.35),(-7.38,3.35)),2.42,3.02,n=30)
    s.rail(((-7.38,-3.35),(-7.38,3.35)),0.32,1.0,n=30)
    s.band(-5.9,5.9,-3.4,3.4,3.35,4.05,mat='roof',off=0.17)
    s.band(-5.9,5.9,-3.4,3.4,0,0.55,mat='trim',off=0.08)
    s.steps(((-5.9,3.4),(-5.9,-3.4)),0.5,w=3.4,top=0.32,n=2)
    for u in (-4.4,-1.5,1.5,4.4):
        s.win(((-5.9,3.42),(5.9,3.42)),(u+5.9)/11.8,0.72,4.35,6.05)
        s.win(((-5.9,3.42),(5.9,3.42)),(u+5.9)/11.8,0.72,1.15,2.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/ridge 9.6m from 2.5 stories; Overture height 3.8m is ML under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
