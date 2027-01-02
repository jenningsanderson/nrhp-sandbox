#!/usr/bin/env python3
"""Clay County Courthouse (75001250), Main St., Hayesville.
Evidence: NPS cache-shared Text/Photos are identical 22151-byte not-digitized placeholders; NC HPO nomination CY0001 text read via search extract, no photos viewed. 1887-89 two-story T-plan vernacular Italianate brick courthouse, cross-gable roof, front central square tower projecting half its width with entry through it; five-bay main facade, double door with three-light fanlight, flanking first-level bays blank, segmental-arched end-bay windows (2/2 first, taller 4/2 second), sawtooth brick band + dentil course between floors, stuccoed scored water table; wooden tower stages above gable with scalloped shingles, pent roofs on brackets/pendants, louvered vents, sharply pitched cross-gable cap with circular vents; wide molded cornice/frieze on scallop brackets with pierced circles/acorn pendants; T crosspiece ends two bays, stem five bays long x three wide, circular louvered gable ventilators. Front taken as SE (-v in 55-degree footprint frame, facing town square/Main St) - flagged inference. Footprint 445m2 is larger than historic T alone (later addition/merged area at NE in footprint frame); historic block modelled in SW portion, footprint too-big flagged.
MATCH: score>=34 with margin; nearest candidate, no name in Overture. Identity strong by 3.6m proximity on courthouse square, but footprint includes more than 1888 T-plan block. Chosen GERS 615f8daf-703e-4274-b2da-91d9224b374b v2, score 36.4, dist 3.6m, area 445.3m2, margin 11.4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 55deg from east, dimensions explicit in build() from footprint extents + evidence.
No procedural generator; individual specification."""
import math, sys
from pathlib import Path
REF="75001250"; NAME="Clay County Courthouse"; GERS="615f8daf-703e-4274-b2da-91d9224b374b"
ANG=55; EAVE=7.8; TOTAL=14.6
WALL=[0.58, 0.3, 0.22, 1]; ROOF=[0.23, 0.25, 0.28, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-83.81773499285714, 35.04584771428571)
FOOTPRINTS=[{'gersId': '615f8daf-703e-4274-b2da-91d9224b374b', 'version': 2, 'outline': [[-83.8175549, 35.0459397], [-83.8176873, 35.0460165], [-83.8177018, 35.0459998], [-83.8178094, 35.0458754], [-83.8178291, 35.0458868], [-83.817881, 35.0458268], [-83.8178302, 35.0457974], [-83.817838, 35.0457884], [-83.8177728, 35.0457506], [-83.817762, 35.0457631], [-83.8177061, 35.0457307], [-83.8176625, 35.0457811], [-83.8176822, 35.0457925], [-83.8175726, 35.0459192], [-83.8175549, 35.0459397]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000d08bc9d152f454c0458b225ae1854140b1f61cfd54f454c0c74961dee38541405738ee3955f454c0af4f4a52e385414021d73cfd56f454c07058bf3edf854140e58ddd4f57f454c0b7a8609edf85414044c18c2958f454c0e2a30fa7dd85414098ab7a5457f454c0f49e6fb0dc85414044db317557f454c0a144f064dc854140bce3b96356f454c0dd62d927db854140577a6d3656f454c08aeeb490db854140574ff74b55f454c02b76ea80da854140992a189554f454c030a3b327dc8541405de1b8e754f454c077f35487dc854140c4c6061c53f454c016212baee0854140d08bc9d152f454c0458b225ae1854140",-83.81773499285714,35.04584771428571)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # stage1 massing: T-plan crosspiece (u) + stem (+v), central front tower
    s.walls(-11,7,-9.5,-1.5,0,EAVE)
    s.walls(-6,2,-1.5,9.5,0,EAVE)
    s.walls(-4,0,-11,-7,0,9.2)  # brick tower, first two levels
    # later/merged area in the NE of the 445m2 footprint (not part of the
    # documented 1888 T-plan): plain footprint-rooted mass only, height/roof
    # inferred below the historic eave, no openings or detail invented
    s.walls(7,17.7,-7.5,7.1,0,6.0)  # merged east block
    s.roof_gable(7,17.7,-7.5,7.1,6.0,6.7,axis='v',over=0.3)
    s.walls(2,7,-1.5,7.1,0,6.0)  # merged block north of crosspiece, east of stem
    s.roof_gable(2,7,-1.5,7.1,6.0,6.7,axis='u',over=0.3)
    s.roof_gable(-11,7,-9.5,-1.5,EAVE,10.2,axis='u',over=0.55)
    s.roof_gable(-6,2,-1.5,9.5,EAVE,10.2,axis='v',over=0.55)
    s.walls(-3.7,-0.3,-10.7,-7.3,9.2,11.0,mat='trim')  # wood tower stage 1, scalloped shingles
    s.pyramid(-2,-9,2.3,2.3,11.0,11.55)  # pent roof 1
    s.walls(-3.5,-0.5,-10.5,-7.5,11.0,12.9,mat='trim')  # taller wood stage 2
    s.pyramid(-2,-9,2.2,2.2,12.9,13.4)  # pent roof 2
    s.roof_gable(-3.5,-0.5,-10.5,-7.5,13.4,TOTAL,axis='u',over=0.25)
    # STAGE2
    F=((-11,-9.5),(7,-9.5)); E=((7,-9.5),(7,-1.5)); W=((-11,-1.5),(-11,-9.5))
    TF=((-4,-11),(0,-11))
    for t in (0.1,0.9): s.win(F,t,1.25,1.5,3.9,'arch')  # end bays only, flanking blank
    for i in range(5):
        t=(i+0.5)/5
        if i!=2: s.win(F,t,1.3,4.7,7.2,'arch')  # taller second-story 4/2
    s.win(TF,0.5,1.9,0.25,3.4,'door'); s.win(TF,0.5,1.7,3.55,4.15,'arch')  # fanlight
    s.win(TF,0.5,1.25,4.7,7.2,'arch')
    # crosspiece west end only: east end is internal to the merged mass
    for t in (0.28,0.72):
        s.win(W,t,1.2,1.5,3.9,'arch'); s.win(W,t,1.25,4.7,7.2,'arch')
    s.win(W,0.5,1.35,8.35,9.55,'disc')  # circular gable ventilator
    seg=((-6,9.5),(-6,-1.5))  # stem west side; east side internal to merged mass
    for i in range(5):
        t=(i+0.5)/5; s.win(seg,t,1.15,1.5,3.9,'arch'); s.win(seg,t,1.2,4.7,7.2,'arch')
    RB=((-6,9.5),(2,9.5))
    for t in (0.2,0.5,0.8): s.win(RB,t,1.15,1.5,3.9,'arch'); s.win(RB,t,1.2,4.7,7.2,'arch')
    s.win(RB,0.5,1.3,8.35,9.55,'disc')
    for seg in (TF,((-4,-7),(-4,-11)),((0,-11),(0,-7))):
        s.win(seg,0.5,0.85,11.35,12.65)  # louvered tower vent
    # STAGE3
    s.band(-11,7,-9.5,-1.5,0,1.15,mat='trim',off=0.09)  # stuccoed water table
    s.band(-11,7,-9.5,-1.5,4.25,4.62,mat='trim',off=0.1)  # sawtooth band + dentil course
    s.band(-6,2,-1.5,9.5,4.25,4.62,mat='trim',off=0.1)
    s.band(-11,7,-9.5,-1.5,7.35,7.85,mat='trim',off=0.16)  # wide cornice/frieze
    s.brackets(F,7.35,n=16); s.brackets(E,7.35,n=7); s.brackets(W,7.35,n=7)
    s.box(-3.2,-0.8,-11.7,-11.0,0,0.35,mat='trim'); s.steps(((-3.2,-11.7),(-0.8,-11.7)),0.5,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m inferred from two tall stories (second taller than first); tower cap 14.6m inferred from three-story tower description; Overture height 8.08m not used as total.",photo_credit="NRHP nomination substitute text (NC HPO/NARA; NPS PDF not digitized, no photos viewed)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
