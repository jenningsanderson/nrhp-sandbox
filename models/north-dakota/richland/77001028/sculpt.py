#!/usr/bin/env python3
"""Post Office, Main and 3rd Sts., Christine.
Evidence: Old Post Office, Main & 3rd, Christine. Section 7 + Photos 1-3: 25x67ft, 1.5 stories, clapboard frame, cement foundation, two brick chimneys at ridge, asphalt gable roof, flat-top false front with modillioned cornice/acanthus brackets, sealed centre door between paired second-floor facade windows, storefront framework large windows/paneled bases/carved posts, rear lean-to, east hip porch with slender columns. Facade south, footprint 9.3x20m point-in (25ft width + porch).
Match: certain: point-in-footprint score 90, dims 25x67ft converge. GERS 2a334194-ff96-4019-979b-42ced8562924 v1, score 90.0, 0.0m from NRHP point, 168.7m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-96.806254725, 46.574921525), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='77001028'; NAME='Post Office'; GERS='2a334194-ff96-4019-979b-42ced8562924'
ANG=0; EAVE=6.8; TOTAL=8.6
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.2, 0.24, 0.3, 1]; TEXTURE='clapboard'
ANCHOR=(-96.806254725,46.574921525)
FOOTPRINTS=[
 {"gersId": '2a334194-ff96-4019-979b-42ced8562924', "version": 1, "outline": [[-96.8062148, 46.5748914], [-96.8062147, 46.5749629], [-96.806234, 46.5749629], [-96.806234, 46.5750062], [-96.8063359, 46.5750063], [-96.8063361, 46.5748256], [-96.8062342, 46.5748255], [-96.8062341, 46.5748914], [-96.8062148, 46.5748914]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000047e3f505993358c036e0980a964947407c838a05993358c0e8f461629849474017bb7d56993358c0e8f461629849474017bb7d56993358c0a5ff9bcd99494740ce05e4019b3358c03abf72ce9949474063c5ba029b3358c0a873a0e293494740ac7a5457993358c014b4c9e193494740e11ae956993358c036e0980a9649474047e3f505993358c036e0980a96494740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-6,1.6,-10.5,9.4,0,6.8)
    s.roof_gable(-6,1.6,-10.5,9.4,6.8,8.6,axis="v",over=0.35)
    s.walls(-6,1.6,-10.9,-10.5,0,7.6)
    s.walls(1.6,3.1,-3.3,4.6,0,3.4)
    s.roof_hip(1.6,3.1,-3.3,4.6,3.4,4.6,1.2)

def identity(s):
    row(s,((-6,-10.9),(1.6,-10.9)),[0.18,0.38,0.62,0.82],1.2,4.2,6.4)
    s.win(((-6,-10.9),(1.6,-10.9)),0.28,2.4,0.8,3.6)
    s.win(((-6,-10.9),(1.6,-10.9)),0.72,1.8,0.8,3.6)
    s.win(((-6,-10.9),(1.6,-10.9)),0.52,1.1,0.3,3.2,"door")
    row(s,((-6,-10.5),(-6,9.4)),[0.2,0.45,0.7,0.9],1.1,1.6,3.8)
    row(s,((-6,-10.5),(-6,9.4)),[0.2,0.45,0.7,0.9],1.1,4.6,6.4)
    row(s,((1.6,9.4),(1.6,-10.5)),[0.15,0.85],1.1,4.6,6.4)

def finish(s):
    s.band(-6,1.6,-10.9,-10.5,7.15,7.65,mat="trim",off=0.12)
    s.brackets(((-6,-11.05),(1.6,-11.05)),7.15,n=8)
    s.chimney(-2.2,-4,8.0,9.6,0.65,mat="wall")
    s.chimney(-2.2,5,8.0,9.6,0.65,mat="wall")
    for v in (-2.5,0.5,3.5): s.column(2.9,v,0.3,3.4,0.11)
    s.steps(((-6,-10.9),(1.6,-10.9)),0.52,w=1.8,top=0.4,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m, false-front/ridge 8.6m from Photos.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
