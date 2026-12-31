#!/usr/bin/env python3
"""Townsend, Jabez, House (86003107), E. Harrisville and Cherry Hill Rds., Harrisville.
Evidence read/seen: NPS Text (Harrisville survey IP-4) + Photos p.1 viewed. 1853 1.5-story sidehall Greek Revival, gable-end-to-street, faces east at SE corner East Harrisville/Cherry Hill Rds, red clapboard white trim, shouldered architraves over 6/6 windows and principal entry, large upstairs dormer, rear ell and freestanding garage added. Photo: dark red main gable section with upper window, large lower window, recessed entry, side dormer, ell/garage beyond.
MATCH assumptive identity_held: nearest candidate 01eaabbe dist20.3m score19.7, 50.9m2 7.4x6.9m = main gable block only; rear ell/garage in photo lie outside this footprint and are not modelled; ML height 3.0m is low for 1.5 stories, flagged. Next candidates 62.7m+ rejected as farther/smaller. Anchor=footprint ring vertex-mean.
Frame: u at 2.0deg (east-ish), v north-ish. No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="86003107"; NAME="Townsend, Jabez, House"; GERS="01eaabbe-b94c-4d28-b094-1424a346c728"
ANG=2.0; EAVE=3.3; TOTAL=6.1
WALL=[0.45, 0.16, 0.13, 1]; ROOF=[0.27, 0.25, 0.24, 1]; ACCENT=[0.92, 0.91, 0.88, 1]; TEXTURE="clapboard"
ANCHOR=(-72.03702205,42.930002875)
FOOTPRINTS=[
 {'gersId': '01eaabbe-b94c-4d28-b094-1424a346c728', 'version': 4, 'outline': [[-72.0370661, 42.9299703], [-72.036975, 42.9299727], [-72.036978, 42.9300354], [-72.0370691, 42.9300331], [-72.0370661, 42.9299703]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000094d27d4a5f0252c02b604c440977454041f163cc5d0252c01f566e5809774540fa2af9d85d0252c0a78f65660b7745404c0c13575f0252c048591a530b77454094d27d4a5f0252c02b604c4409774540",-72.03702205,42.930002875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # MASSING: main gable block in fragment footprint
    s.walls(-3.72,3.72,-3.47,3.47,0,3.3)
    s.roof_gable(-3.72,3.72,-3.47,3.47,3.3,6.1,axis='u',over=0.35)
    # Stage-5: documented rear (west) ell + freestanding garage beyond the
    # 50.9m2 fragment footprint; placement inferred from photo (ell/garage
    # beyond main block), footprintProblem remains fragment.
    s.walls(-10.2,-3.72,-2.6,2.6,0,2.9)
    s.roof_gable(-10.2,-3.72,-2.6,2.6,2.9,5.0,axis='u',over=0.3)
    s.walls(-14.8,-11.0,1.0,5.2,0,2.6)
    s.roof_gable(-14.8,-11.0,1.0,5.2,2.6,4.4,axis='v',over=0.3)
    # OPENINGS
    F=((3.72,-3.47),(3.72,3.47))
    s.win(F,0.28,1.05,0.15,2.45,'door')
    s.win(F,0.68,1.05,1.0,2.45)
    s.win(F,0.5,0.9,3.9,5.2)
    for seg in (((3.72,-3.47),(-3.72,-3.47)),((-3.72,3.47),(3.72,3.47))):
        for t in (0.3,0.7): s.win(seg,t,0.9,1.0,2.4)
    s.dormer(0,-2.85,'S',3.65,w=2.6,h=1.45,depth=1.7)  # large upstairs dormer, enlarged
    # ell openings, regular rhythm
    for seg in (((-3.72,-2.6),(-10.2,-2.6)),((-10.2,2.6),(-3.72,2.6))):
        for t in (0.3,0.7): s.win(seg,t,0.85,1.0,2.35)
    s.win(((-3.72,-2.6),(-10.2,-2.6)),0.5,0.95,0.15,2.35,'door')
    s.win(((-10.2,2.6),(-10.2,-2.6)),0.5,0.8,3.5,4.6)
    # garage door south + window
    s.win(((-14.8,1.0),(-11.0,1.0)),0.5,2.4,0.1,2.3,'door')
    s.win(((-11.0,1.0),(-11.0,5.2)),0.5,0.8,1.1,2.2)
    # REFINEMENT
    for u,v in ((-3.72,-3.47),(-3.72,3.47),(3.72,-3.47),(3.72,3.47)):
        s.box(u-0.11,u+0.11,v-0.11,v+0.11,0,3.3,mat='trim')
    s.band(-3.72,3.72,-3.47,3.47,3.02,3.3,mat='trim',off=0.08)
    s.band(-3.72,3.72,-3.47,3.47,0,0.4,mat='roof',off=0.06)  # granite, not white
    s.box(3.72,3.9,-2.25,-0.85,2.45,2.72,mat='trim')  # shouldered architraves
    s.box(3.72,3.9,0.55,1.95,2.45,2.72,mat='trim')
    s.chimney(-2.6,0,5.2,6.9,w=0.8,mat='wall')  # brick (red wall mat), not white
    s.chimney(-7.0,0,4.4,5.9,w=0.7,mat='wall')
    s.steps(F,0.28,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 6.1m from 1.5-story Greek Revival form and photo proportion; ML height not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
