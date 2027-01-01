#!/usr/bin/env python3
"""Love County Courthouse (84003148), 100 S. 4th St., Marietta.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1910 Georgian-mode courthouse, ~75x75 ft quadrangle, three stories counting half-lowered basement, main entries N and W with concrete steps and four Corinthian columns supporting a portico on each, hipped roof with central rounded four-sided cupola (paired small columns, round clocks recessed on four sides). Photo 1 (front facing SE) viewed.
MATCH: Chosen named 'Love County Courthouse' footprint (score 25.0 name-sim 1.00, 183.9 m from NRHP point, 693.2 m2) over point-in-footprint ML candidate (202.2 m2 at 0 m): nomination 75x75 ft=523 m2 quadrangle plus porticos converges with named footprint; 202 m2 fragment cannot be the courthouse and NRHP point appears displaced ~180 m north. Identity confidence high by exact name; footprint likely includes porticos/additions, identity_held for footprint extent. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 36.36m at -3.0deg, v depth 27.32m, front facade at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003148"; NAME="Love County Courthouse"; GERS="71dbfb36-af93-448a-8dab-e52001fe9de4"
ANG=-3.0; EAVE=10.6; TOTAL=19.0; W=36.36; D=27.32
WALL=[0.72, 0.6, 0.48, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.14, 0.15, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-97.12108416875,33.93697026875)
FOOTPRINTS=[
 {'gersId': '71dbfb36-af93-448a-8dab-e52001fe9de4', 'version': 2, 'outline': [[-97.1211828, 33.9370823], [-97.1212393, 33.9370409], [-97.1212325, 33.9370345], [-97.1212352, 33.9369985], [-97.1212862, 33.9370012], [-97.1212916, 33.9369301], [-97.1212396, 33.9369273], [-97.1212416, 33.936901], [-97.1212644, 33.9368817], [-97.1212104, 33.9368379], [-97.1211754, 33.9368677], [-97.1210521, 33.9368623], [-97.1210341, 33.9368728], [-97.1209952, 33.9368266], [-97.1209354, 33.9368612], [-97.1209509, 33.9368688], [-97.1209506, 33.9368965], [-97.1208995, 33.936896], [-97.1208985, 33.9369736], [-97.120937, 33.9369739], [-97.1209367, 33.9370033], [-97.1209129, 33.9370189], [-97.1209535, 33.9370616], [-97.121021, 33.9370173], [-97.1210366, 33.9370259], [-97.1210364, 33.9370463], [-97.1210116, 33.9370461], [-97.1210114, 33.9370694], [-97.1211194, 33.93707], [-97.1211196, 33.9370538], [-97.1211365, 33.9370539], [-97.1211455, 33.9370473], [-97.1211828, 33.9370823]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000210000009db58075c14758c08a141450f2f740405b1f7b62c24758c0d841caf4f0f7404097adf545c24758c0a35c1abff0f74040f0c74851c24758c056f31c91eff74040319d3127c34758c00828c3a7eff74040e4d1d73dc34758c0aa115553edf74040ba3ebd63c24758c0631dd83bedf740408bba206cc24758c07b4b395fecf74040d20ac2cbc24758c046dc52bdebf74040d8fb43e9c14758c0a013e74deaf740401a057756c14758c0e116e247ebf740402da74e51bf4758c07cad951aebf74040da4ccf05bf4758c08841aa72ebf7404045bea662be4758c0ee821cefe9f740406ffbd467bd4758c017725b11ebf74040fefad7a8bd4758c046521c51ebf740409fdb95a7bd4758c0529e7939ecf7404093a641d1bc4758c069e04735ecf74040abe80fcdbc4758c0929b3cc0eef7404016f88a6ebd4758c050dac0c2eef74040b7d8486dbd4758c03edf60b9eff7404087ca7509bd4758c0f09d3d3cf0f740408db5bfb3bd4758c0312b6fa2f1f740404548ddcebe4758c0a3a4d12ef0f740409ea74b10bf4758c0a300f676f0f7404009e8740fbf4758c03dab1622f1f74040f21b70a7be4758c0142c6920f1f740405d5c99a6be4758c08a8adde3f1f74040507a956bc04758c00708e6e8f1f74040e5396c6cc04758c0d8cb0061f1f7404086764eb3c04758c06d8bd761f1f74040af230ed9c04758c00e277a2af1f740409db58075c14758c08a141450f2f74040",-97.12108416875,33.93697026875)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    MW=min(W*0.74,24.5); MD=min(D*0.84,24.5)
    s.walls(-MW/2,MW/2,-MD/2,MD/2,0,EAVE)
    s.roof_hip(-MW/2,MW/2,-MD/2,MD/2,EAVE,13.6,6.5,over=0.5)
    # Stage 2: openings/features
    MW=min(W*0.74,24.5); MD=min(D*0.84,24.5)
    Fn=((-MW/2,MD/2),(MW/2,MD/2)); Bs=((MW/2,-MD/2),(-MW/2,-MD/2)); Lw=((-MW/2,-MD/2),(-MW/2,MD/2)); Re=((MW/2,MD/2),(MW/2,-MD/2))
    for seg in (Fn,Bs,Lw,Re):
     for t in (0.14,0.32,0.68,0.86):
      s.win(seg,t,1.05,1.5,3.6); s.win(seg,t,1.05,4.6,7.0); s.win(seg,t,1.05,7.9,10.0)
    s.win(Fn,0.5,1.9,0.4,3.6,'door'); s.win(Lw,0.5,1.9,0.4,3.6,'door')
    s.win(Bs,0.5,1.4,0.4,3.4,'door'); s.win(Re,0.5,1.05,4.6,7.0); s.win(Re,0.5,1.05,7.9,10.0)
    # Stage 3: materials/refinement
    MW=min(W*0.74,24.5); MD=min(D*0.84,24.5)
    s.band(-MW/2,MW/2,-MD/2,MD/2,10.25,10.6,mat='trim',off=0.12)
    s.band(-MW/2,MW/2,-MD/2,MD/2,0,1.1,mat='trim',off=0.1)
    for x in (-3.6,-1.2,1.2,3.6): s.column(x,MD/2+2.6,0.5,8.6,0.34)
    s.box(-4.9,4.9,MD/2,MD/2+3.3,8.6,9.35,mat='trim'); s.roof_gable(-4.9,4.9,MD/2,MD/2+3.3,9.35,10.7,axis='v',over=0.25)
    for y in (-3.6,-1.2,1.2,3.6): s.column(-MW/2-2.6,y,0.5,8.6,0.34)
    s.box(-MW/2-3.3,-MW/2,-4.9,4.9,8.6,9.35,mat='trim'); s.roof_gable(-MW/2-3.3,-MW/2,-4.9,4.9,9.35,10.7,axis='u',over=0.25)
    s.steps(((-MW/2,MD/2),(MW/2,MD/2)),0.5,w=4.5,top=0.5,n=3); s.steps(((-MW/2,-MD/2),(-MW/2,MD/2)),0.5,w=4.5,top=0.5,n=3)
    s.cyl(0,0,2.9,13.2,14.1,mat='trim'); s.cyl(0,0,2.35,14.1,16.6,mat='wall')
    for a in (0,1.57,3.14,4.71):  # stage5: paired cupola columns per nomination
     import math as _m
     for d in (-0.28,0.28): s.column(2.05*_m.cos(a)-d*_m.sin(a),2.05*_m.sin(a)+d*_m.cos(a),14.1,16.6,0.13)
    s.win(((-2.35,0),(2.35,0)),0.5,1.15,15.0,16.1,'disc'); s.win(((0,-2.35),(0,2.35)),0.5,1.15,15.0,16.1,'disc')
    # stage5: rounded four-sided dome (tiered, not a plain cone)
    s.cyl(0,0,2.85,16.6,17.15,mat='roof',seg=16); s.cyl(0,0,2.45,17.15,17.75,mat='roof',seg=16)
    s.cyl(0,0,1.85,17.75,18.3,mat='roof',seg=16); s.cone(0,0,1.85,18.3,19.0,mat='roof',seg=16)
    s.column(0,0,19.0,19.7,0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.6m/total 19.0m from nomination form, story count and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
