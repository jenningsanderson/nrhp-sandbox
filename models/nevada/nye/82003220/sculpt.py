#!/usr/bin/env python3
"""Brann Boardinghouse (Bryan St., Tonopah).
Evidence: 1906 two-and-a-half-story wood-frame boardinghouse, symmetrical plan/massing, horizontal shiplap, hipped asphalt roof, four centrally located tall gabled dormers with shiplap sides and 1/1 windows, north main facade symmetrical about two doorways (one per level), two-story full-width porch on four routed posts, balcony with slightly hipped roof and wooden balustrade, moulded cornices, boxed eave, 18 rooms.
MATCH: Nearest actual footprint d58b5ce9 22.3 m assumptive (higher-scored candidates are 430+ m road-name artefacts, rejected), 261 m2 irregular outline.
Frame u at 38.37 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -11.49..13.4 m, V -7.8..6.23 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003220"; NAME='Brann Boardinghouse'; GERS="d58b5ce9-0de6-422e-b2cf-a9079d7d3a1d"
ANG=38.37; EAVE=6.6; TOTAL=9.4
U0,U1,V0,V1=-11.49,13.4,-7.8,6.23
WALL=[0.72, 0.64, 0.52, 1]; ROOF=[0.35, 0.3, 0.27, 1]; ACCENT=[0.46, 0.4, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-117.23360948333334, 38.06377619166667)
FOOTPRINTS=[
 {'gersId': 'd58b5ce9-0de6-422e-b2cf-a9079d7d3a1d', 'version': 2, 'outline': [[-117.2334557, 38.0638235], [-117.2335069, 38.063874], [-117.2335259, 38.0638525], [-117.233557, 38.0638832], [-117.2336806, 38.0638055], [-117.2336575, 38.0637827], [-117.2337049, 38.0637529], [-117.233684, 38.0637322], [-117.2337172, 38.0637113], [-117.233658, 38.0636529], [-117.2335696, 38.0637085], [-117.2335965, 38.0637351], [-117.2334557, 38.0638235]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000025242df0f04e5dc0ae9b525e2b084340fbb8ecc6f14e5dc04888f2052d08434037d19d16f24e5dc049a297512c0843401f300f99f24e5dc0c5611f532d0843406bad799ff44e5dc008e753c72a084340c53d963ef44e5dc0794611082a0843408f9a6505f54e5dc03843160e290843404d66bcadf44e5dc0df59716028084340d0a0fc38f54e5dc05df11eb127084340b91caf40f44e5dc0d5e539c725084340bf55e8cdf24e5dc015fda1992708434072fdbb3ef34e5dc0bc0dc5782808434025242df0f04e5dc0ae9b525e2b084340",-117.23360948333334,38.06377619166667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,0.45,mat='accent')
    s.walls(U0,U1,V0,V1,0.45,6.6)
    s.roof_hip(U0,U1,V0,V1,6.6,8.4,5.96,over=0.45)
    # stage 2: openings / identity features
    W(((U0,V0),(U1,V0)),[0.167, 0.333, 0.5, 0.667, 0.833],1.0,1.1,2.9); W(((U1,V1),(U0,V1)),[0.167, 0.333, 0.5, 0.667, 0.833],1.0,1.1,2.9)
    W(((U1,V0),(U1,V1)),[0.25, 0.5, 0.75],1.0,1.1,2.9); W(((U0,V1),(U0,V0)),[0.25, 0.5, 0.75],1.0,1.1,2.9)
    W(((U0,V0),(U1,V0)),[0.167, 0.333, 0.5, 0.667, 0.833],1.0,3.9,5.7); W(((U1,V1),(U0,V1)),[0.167, 0.333, 0.5, 0.667, 0.833],1.0,3.9,5.7)
    W(((U1,V0),(U1,V1)),[0.25, 0.5, 0.75],1.0,3.9,5.7); W(((U0,V1),(U0,V0)),[0.25, 0.5, 0.75],1.0,3.9,5.7)
    s.box(U0,U1,V0-2.2,V0,0,0.32,mat='trim'); s.box(U0,U1,V0-2.2,V0,3.28,3.55,mat='trim')  # stage-5: open porch decks, no enclosing walls
    s.roof_hip(U0,U1,V0-2.0,V0+0.5,6.3,7.1,2.2,over=0.35)
    for u in [U0+1.2,(U0+U1)/2-2.5,(U0+U1)/2+2.5,U1-1.2]:
        s.column(u,V0-1.95,0.32,3.28,0.17,mat='trim'); s.column(u,V0-1.95,3.55,6.3,0.17,mat='trim')
    W(((U0,V0),(U1,V0)),[0.5],1.2,0.05,2.7,'door'); W(((U0,V0),(U1,V0)),[0.5],1.1,3.4,5.9,'door')
    # stage 3: materials / refinement
    s.dormer(-4.8,V0+1.4,'S',6.5,1.65,1.9,depth=2.1); s.dormer(-1.6,V0+1.4,'S',6.5,1.65,1.9,depth=2.1); s.dormer(1.6,V0+1.4,'S',6.5,1.65,1.9,depth=2.1); s.dormer(4.8,V0+1.4,'S',6.5,1.65,1.9,depth=2.1)
    s.rail(((U0,V0-2.0),(U1,V0-2.0)),3.35,4.25,n=18); s.band(U0,U1,V0,V1,6.3,6.6,mat='trim',off=0.08)

    # stage 5 fix: open two-story porch legibility, balcony rails, stacked doors
    s.rail(((U0,V0-2.15),(U1,V0-2.15)),3.55,4.45,n=30)
    s.rail(((U0,V0-2.15),(U0,V0)),3.55,4.45,n=5); s.rail(((U1,V0-2.15),(U1,V0)),3.55,4.45,n=5)
    s.band(U0,U1,V0-2.2,V0,6.05,6.32,mat='trim',off=0.10)
    s.win(((U0,V0),(U1,V0)),0.5,1.25,0.05,2.75,'door'); s.win(((U0,V0),(U1,V0)),0.5,1.15,3.55,6.0,'door')
    s.steps(((U0,V0-2.2),(U1,V0-2.2)),0.5,w=2.0,top=0.32,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2.5 stories + dormers; heights inferred, no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
