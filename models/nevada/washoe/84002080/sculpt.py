#!/usr/bin/env python3
"""McCarthy-Platt House (1000 Plumas St., Reno).
Evidence: One-and-half-story Colonial Revival (1925 DeLongchamps remodel), first story rough-cut stone, second round/square shingles, semi-circular portico four Tuscan columns conical roof, small rounded corner turret conical roof, four gables Palladian windows, rear shed addition (Section 7; photo looking east).
MATCH: REASSIGNED/marginal: top candidate 'The Plumas House' 182 m2, name-sim 0.67, 25.9 m (just over 25 m, score 30.8); nearer 22.1 m candidate rejected as unnamed/larger. Flagged threshold-marginal, anchor unverified.
Frame u at 77 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 5 fix (1 massing, 2 openings/features, 3 materials candidate, 4 judge gate, 5 fix)."""
import math, sys
from pathlib import Path
REF="84002080"; NAME="McCarthy-Platt House"; GERS="830d809f-0e4f-432a-9a0a-a25ec4e3fc30"
ANG=77; EAVE=4.8; TOTAL=7.6
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.92, 0.88, 0.78, 1]; TEXTURE="stone"
ANCHOR=(-119.81235976666666, 39.514973616666666)
FOOTPRINTS=[
 {'gersId': '830d809f-0e4f-432a-9a0a-a25ec4e3fc30', 'version': 3, 'outline': [[-119.8124032, 39.5149197], [-119.8123864, 39.5149176], [-119.8123504, 39.5149192], [-119.8123493, 39.5149049], [-119.8122805, 39.5149081], [-119.8122816, 39.5149223], [-119.8122296, 39.5149247], [-119.8122368, 39.5150187], [-119.8122807, 39.5150167], [-119.8122818, 39.5150312], [-119.8123388, 39.5150286], [-119.812338, 39.5150182], [-119.8123808, 39.5150162], [-119.8123863, 39.5150205], [-119.812398, 39.515022], [-119.8124085, 39.5150179], [-119.8124139, 39.5150098], [-119.8124122, 39.5150008], [-119.8124033, 39.5149942], [-119.8124013, 39.5149679], [-119.8124106, 39.5149649], [-119.8124215, 39.5149541], [-119.8124238, 39.5149406], [-119.8124171, 39.514928], [-119.8124032, 39.5149197]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000190000009ccafd69fef35dc077c883e3e8c14340c5ed8623fef35dc04111e6d1e8c143401f39888cfdf35dc08f0a52dfe8c143406c1beb87fdf35dc06b065d67e8c143406dab5967fcf35dc006f93482e8c1434020c9f66bfcf35dc0953d53f9e8c14340f635dc91fbf35dc08933750de9c14340e4260fb0fbf35dc00aaafc21ecc14340026b3068fcf35dc069b23511ecc14340b488cd6cfcf35dc0b735d88aecc1434067d1e05bfdf35dc099c00875ecc1434013d38558fdf35dc022ecca1decc143407ef9090cfef35dc081f4030decc14340fb8d1b23fef35dc081221631ecc143407e552e54fef35dc03a5cab3decc14340849f3880fef35dc063ad461becc1434036d4de96fef35dc04c0f54d7ebc14340c577bd8ffef35dc0f9b4d48bebc14340662a696afef35dc099507754ebc1434096ae0562fef35dc0b27ed877eac143401f7b0789fef35dc0410bae5eeac143404e44bfb6fef35dc076381504eac143407edf64c0fef35dc0fa30d692e9c1434084cd4aa4fef35dc0b8e52329e9c143409ccafd69fef35dc077c883e3e8c14340",-119.81235976666666,39.514973616666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-5.40,5.92,-9.11,2.43,0,0.45,mat='trim')  # foundation/plinth
    s.walls(-5.21,5.72,-8.94,2.26,0.45,4.8)  # main block rooted in footprint
    s.roof_gable(-5.21,5.72,-8.94,2.26,4.8,7.2,axis='u',over=0.4)
    W((-5.21,-8.94),(5.72,-8.94),[0.12, 0.5, 0.88],1.25,1.67,4.02,'rect')  # front floor 1
    W((5.72,2.26),(-5.21,2.26),[0.12, 0.5, 0.88],1.09,1.67,4.02,'rect')  # rear floor 1 (documented rhythm)
    W((5.72,-8.94),(5.72,2.26),[0.12, 0.5, 0.88],0.95,1.67,4.02,'rect')  # side E floor 1
    W((-5.21,2.26),(-5.21,-8.94),[0.12, 0.5, 0.88],0.95,1.67,4.02,'rect')  # side W floor 1
    W((-5.21,-8.94),(5.72,-8.94),[0.5],1.40,0.45,3.10,'door')  # main entrance front centre
    s.column(-4.12,-10.44,0.45,3.1,r=0.18)  # porch column
    s.column(-1.20,-10.44,0.45,3.1,r=0.18)  # porch column
    s.column(1.71,-10.44,0.45,3.1,r=0.18)  # porch column
    s.column(4.63,-10.44,0.45,3.1,r=0.18)  # porch column
    s.cone(0.25,-10.44,2.26,3.10,4.90,seg=14)  # semi-circular portico conical roof
    s.rail(((-4.12,-10.44),(4.63,-10.44)),0.55,1.35,n=8)
    s.cyl(-4.90,-8.67,0.99,0.45,4.40,mat='wall',seg=8)  # octagonal corner tower/turret
    s.cone(-4.90,-8.67,1.24,4.40,6.60,seg=8)  # peaked turret roof
    s.dormer(-2.37,-8.47,'S',4.10,w=1.15,h=1.35,depth=1.02)  # front dormer 1
    s.dormer(0.25,-8.47,'S',4.10,w=1.15,h=1.35,depth=1.02)  # front dormer 2
    s.dormer(2.88,-8.47,'S',4.10,w=1.15,h=1.35,depth=1.02)  # front dormer 3
    s.band(-5.21,5.72,-8.94,2.26,4.38,4.72,mat='trim',off=0.07)  # cornice/frieze band
    s.brackets(((-5.21,-8.94),(5.72,-8.94)),4.75,n=6)  # eave brackets/dentils front
    # stage-5: stone first story / shingle second split, Palladian dormer windows
    s.band(-5.21,5.72,-8.94,2.26,0.45,2.55,mat='accent',off=0.05)  # rough-cut stone first story
    W((-5.21,-8.94),(5.72,-8.94),[0.28,0.50,0.72],0.95,4.25,5.35,'arch')  # Palladian gable windows
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8 m, total 7.6 m from Section 7 story count/dimensions + photo proportion; Overture height None (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
