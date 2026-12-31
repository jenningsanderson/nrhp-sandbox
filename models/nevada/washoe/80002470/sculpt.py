#!/usr/bin/env python3
"""Rainier Brewing Company Bottling Plant (310 Spokane St., Reno).
Evidence: 1905 brick bottling plant graduated two-story front to low rear storage shed, main section ~35x70 ft, segmental arches, stringcourses/banded second floor, flat roof low parapet with corbeling, two-story brick chimney north side, one-story rear half metal roof, loading platforms N/S (Section 7; photo looking ENE).
MATCH: ACCEPT top: score 37.0, 3.0 m, 384 m2 (includes rear shed/platforms; model main graduated block).
Frame u at 83 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 3 of 3 (1 massing, 2 openings/features, 3 materials candidate)."""
import math, sys
from pathlib import Path
REF="80002470"; NAME="Rainier Brewing Company Bottling Plant"; GERS="eae5051e-9d30-4422-8982-9432cba86a53"
ANG=83; EAVE=7.0; TOTAL=7.6
WALL=[0.7, 0.48, 0.36, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-119.80032060555556, 39.53157445)
FOOTPRINTS=[
 {'gersId': 'eae5051e-9d30-4422-8982-9432cba86a53', 'version': 3, 'outline': [[-119.8001391, 39.5315493], [-119.8001903, 39.5317065], [-119.8003551, 39.5316743], [-119.8003493, 39.5316565], [-119.8004633, 39.5316343], [-119.8004513, 39.5315974], [-119.8004636, 39.531595], [-119.8004413, 39.5315266], [-119.8003709, 39.5315404], [-119.8003644, 39.5315206], [-119.800329, 39.5315275], [-119.8003346, 39.5315448], [-119.8003123, 39.5315491], [-119.8003099, 39.5315417], [-119.8002853, 39.5315465], [-119.8002804, 39.5315315], [-119.8001669, 39.5315536], [-119.8001639, 39.5315445], [-119.8001391, 39.5315493]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000000eb0a07a35f35dc019dbb5ce09c44340e444605136f35dc00a4966f50ec44340f5eb980439f35dc0d54f49e70dc44340183845ec38f35dc0581af8510dc443407dc96bca3af35dc047f7bd970cc443409be216983af35dc0bfd133620bc44340dce8adcb3af35dc0cbdb114e0bc443408977256e3af35dc01ffa491009c44340e30ade4639f35dc05a400d8409c443407eb89a2b39f35dc03d13f5dd08c443409642209738f35dc05bb6d61709c44340dd369dae38f35dc0ef2df6a809c443408ac5145138f35dc0ef5b08cd09c4434090ca034738f35dc0e9faf48e09c443400dbed5df37f35dc0d1e638b709c443404f6848cb37f35dc09ca5643909c44340deb53aef35f35dc01909c8f209c44340267ca5e235f35dc031ef71a609c443400eb0a07a35f35dc019dbb5ce09c44340",-119.80032060555556,39.53157445)
T,_th=uv_transform(ANG)
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Rebuilt documented plan: 2-story front half, 1-story rear metal shed, rear shed, north chimney, loading platforms, banded stringcourses, corbelled parapet; generic quoins/scroll removed.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    # documented 35x70ft main: front half 2-story, rear half 1-story; centred in fp
    s.box(-5.6,5.6,-11,11,0,.45,mat='trim')
    s.walls(-5.35,5.35,-10.7,0,.45,7.0)  # 2-story front section
    s.box(-5.55,5.55,-10.9,.2,7.0,7.55,mat='trim'); s.brackets(((-5.35,-10.7),(5.35,-10.7)),7.5,n=10)  # corbelled parapet
    s.walls(-5.35,5.35,0,10.7,.45,3.8); s.roof_shed_v(-5.35,5.35,0,10.7,4.5,3.8,over=.25)  # 1-story rear, metal roof
    s.walls(-3.5,3.5,10.7,13,.45,3.2); s.box(-3.7,3.7,10.6,13.2,3.2,3.5,mat='roof')  # rear storage shed
    W((-5.35,-10.7),(5.35,-10.7),[.18,.82],1.5,.9,3.14,'arch'); W((-5.35,-10.7),(5.35,-10.7),[.5],1.8,.45,3.1,'arch')
    W((-5.35,-10.7),(5.35,-10.7),[.18,.5,.82],1.4,4.64,6.41,'arch')  # segmental arches
    for seg in [((5.35,-10.7),(5.35,0)),((-5.35,0),(-5.35,-10.7))]:
        W(seg[0],seg[1],[.25,.55,.85],1.3,.9,3.14,'arch'); W(seg[0],seg[1],[.25,.55,.85],1.3,4.64,6.41,'arch')
    for seg in [((5.35,0),(5.35,10.7)),((-5.35,10.7),(-5.35,0))]:
        W(seg[0],seg[1],[.25,.55,.85],1.3,.9,3.0,'arch')
    for h in (3.56,4.35,6.58): s.band(-5.35,5.35,-10.7,0,h,h+.19,mat='trim',off=.055)  # banded 2nd floor stringcourses
    s.chimney(5.6,-5,0,9.2,1.0,mat='wall')  # two-story brick chimney, north side
    s.box(5.35,7.6,-9,9,0,.9,mat='trim'); s.box(-7.6,-5.35,-9,9,0,.9,mat='trim')  # loading platforms N/S
    s.roof_shed_u(5.35,7.8,-9,0,3.6,3.1,over=.15)
    for u in (-4.5,0,4.5): s.column(7.4,u,.9,3.1,.1)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0 m, total 7.6 m from Section 7 story count/dimensions + photo proportion; Overture height 2.8302881717681885 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[2.5, 3, 2.5, 3, 2],"stage":5}))
if __name__=="__main__":
    main()
