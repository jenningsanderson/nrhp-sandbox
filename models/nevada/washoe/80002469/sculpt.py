#!/usr/bin/env python3
"""Nevada-California-Oregon Railroad Depot (325 E. 4th St., Reno).
Evidence: 1910 two-story red brick depot, low-pitch hip roof in red Spanish tile, wide eaves on large paired wooden brackets, shed dormers front/sides, Roman arches at lower door/window openings, concrete quoins/keystones/imposts/sills, curvilinear mission gable at front entrance (Section 7; photo looking NE).
MATCH: ACCEPT top: score 40.4, 24.6 m, name-sim 1.00, 508 m2.
Frame u at 13 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 3 of 3 (1 massing, 2 openings/features, 3 materials candidate)."""
import math, sys
from pathlib import Path
REF="80002469"; NAME="Nevada-California-Oregon Railroad Depot"; GERS="52389c69-5663-466e-a68c-11990bba15e2"
ANG=13; EAVE=7.2; TOTAL=9.6
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.62, 0.3, 0.2, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-119.8095523125, 39.53108799375)
FOOTPRINTS=[
 {'gersId': '52389c69-5663-466e-a68c-11990bba15e2', 'version': 3, 'outline': [[-119.8094669, 39.5310939], [-119.809492, 39.5311806], [-119.8094761, 39.5311834], [-119.8095014, 39.5312706], [-119.8097028, 39.5312356], [-119.8096771, 39.5311471], [-119.8096583, 39.5311504], [-119.8096326, 39.5310618], [-119.8096463, 39.5310594], [-119.8096212, 39.5309728], [-119.8095804, 39.5309799], [-119.809574, 39.530974], [-119.8094716, 39.5309918], [-119.8094671, 39.5310007], [-119.8094217, 39.5310086], [-119.8094475, 39.5310973], [-119.8094669, 39.5310939]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001100000073ac414ecef35dc074cd89e2fac34340ea9788b7cef35dc084a2d4b9fdc343403119d874cef35dc0cc9651d1fdc343403dc4f5decef35dc0c429ceac00c44340b25eb12bd2f35dc0483c3487ffc343407d34e6bfd1f35dc0c0eecfa0fcc34340d6db0b71d1f35dc0f0a07ebcfcc34340a1b14005d1f35dc0d49343d5f9c34340f4f4b63ed1f35dc0df9d21c1f9c343407d0970d5d0f35dc06488adeaf6c34340e35e4f2ad0f35dc0abaa3c26f7c34340486c770fd0f35dc05e83bef4f6c343409c42f861cef35dc0dbb80f8af7c34340086c184fcef35dc09953b8d4f7c343400e8bac90cdf35dc08772fd16f8c343400e15e3fccdf35dc0383f0ffffac3434073ac414ecef35dc074cd89e2fac34340",-119.8095523125,39.53108799375)
T,_th=uv_transform(ANG)
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Mission gable + disc at entrance, shed dormers front+sides, Roman arches lower/rect upper, paired brackets 3 eaves, concrete quoins kept.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    s.box(-8.68,8.71,-11.25,18.13,0,0.45,mat='trim')
    s.walls(-8.43,8.46,-11,17.88,0.45,7.2); s.roof_hip(-8.43,8.46,-11,17.88,7.2,9.6,inset=4.73,over=.6)  # wide eaves, Spanish tile
    for seg in [((-8.43,-11),(8.46,-11)),((8.46,-11),(8.46,17.88)),((-8.43,17.88),(-8.43,-11))]:
        s.brackets(seg,7.15,n=12)  # large paired eave brackets (dense pairs)
    W((-8.43,-11),(8.46,-11),[.12,.31,.69,.88],1.42,.9,3.22,'arch')  # Roman arches lower only
    W((-8.43,-11),(8.46,-11),[.12,.31,.5,.69,.88],1.3,4.77,6.59)  # upper rect
    for seg in [((8.46,-11),(8.46,17.88)),((-8.43,17.88),(-8.43,-11))]:
        W(seg[0],seg[1],[.12,.37,.63,.88],1.4,.9,3.22,'arch'); W(seg[0],seg[1],[.12,.37,.63,.88],1.3,4.77,6.59)
    W((8.46,17.88),(-8.43,17.88),[.25,.5,.75],1.4,.9,3.22,'arch')
    # curvilinear mission gable at front entrance
    s.walls(-2.2,2.2,-11.35,-11,0,7.6,sides='S'); s.box(-2.2,2.2,-11.4,-11.05,7.6,8.5,mat='trim')
    s.box(-1.3,1.3,-11.4,-11.05,8.5,9.3,mat='trim'); W((-2.2,-11.4),(2.2,-11.4),[.5],.8,7.8,8.9,'disc')
    W((-8.43,-11),(8.46,-11),[.5],1.9,.45,3.3,'arch')  # mission-arch entrance
    for u in (-4.5,0,4.5):  # shed dormers front (not gable dormers)
        s.walls(u-.8,u+.8,-10.9,-9.2,6.6,7.9,sides='EW'); s.roof_shed_v(u-.8,u+.8,-10.9,-9.2,7.9,8.5,over=.15)
        W((u-.8,-10.9),(u+.8,-10.9),[.5],1.0,6.9,7.7)
    for v in (0,8):  # shed dormers sides
        s.walls(7.6,8.6,v-.8,v+.8,6.6,7.9,sides='NS'); s.roof_shed_u(7.6,8.6,v-.8,v+.8,8.5,7.9,over=.15)
        W((8.6,v-.8),(8.6,v+.8),[.5],1.0,6.9,7.7)
    for (u,v) in [(-8.43,-11),(8.46,-11),(-8.43,17.88),(8.46,17.88)]:
        s.box(u-.28,u+.28,v-.28,v+.28,.45,7.2,mat='trim')  # concrete quoins
    s.band(-8.43,8.46,-11,17.88,.95,1.18,mat='trim',off=.06); s.steps(((-8.43,-11),(8.46,-11)),.5,w=3,top=.45,n=4)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2 m, total 9.6 m from Section 7 story count/dimensions + photo proportion; Overture height 6.3850274085998535 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[3, 3, 2.5, 3.5, 2.5],"stage":5}))
if __name__=="__main__":
    main()
