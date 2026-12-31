#!/usr/bin/env python3
"""Washoe County Library--Sparks Branch (814 Victorian St., Sparks).
Evidence: 1931 one-story Mediterranean Revival brick library on high basement, Flemish bond dark/light red, brick quoins, wide beltcourse basement/main, pilaster strips separating bays, low-pitch red-tile hipped roof overhanging bracketed eaves, symmetrical facade central gabled pavilion, semicircular arched entrance twinned L-shaped staircases (Section 7; photo front/side).
MATCH: ACCEPT top: score 34.0, 6.0 m, name 'Sparks Heritage Museum', 288 m2.
Frame u at 41 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 5 fix (1 massing, 2 openings/features, 3 materials candidate, 4 judge gate, 5 fix)."""
import math, sys
from pathlib import Path
REF="92000116"; NAME="Washoe County Library--Sparks Branch"; GERS="4b9a6032-d0fa-4ec6-b70e-c7d00338b5e8"
ANG=41; EAVE=5.4; TOTAL=7.4
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.62, 0.3, 0.2, 1]; ACCENT=[0.92, 0.88, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-119.75341077857142, 39.53509545714286)
FOOTPRINTS=[
 {'gersId': '4b9a6032-d0fa-4ec6-b70e-c7d00338b5e8', 'version': 4, 'outline': [[-119.7533831, 39.5351515], [-119.7533829, 39.5351897], [-119.7534928, 39.5351923], [-119.753494, 39.535153], [-119.7535316, 39.5351544], [-119.7535301, 39.5350424], [-119.7534304, 39.535038], [-119.7534299, 39.5350436], [-119.7534025, 39.535044], [-119.7533873, 39.5350442], [-119.7533873, 39.5350387], [-119.7532996, 39.5350386], [-119.7533002, 39.5350546], [-119.7532992, 39.5351514], [-119.7533831, 39.5351515]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000fbf6bf6d37f05dc0e27327d87fc443406737e96c37f05dc0f953991881c443406071dd3939f05dc017c9682e81c44340ddeee53e39f05dc09badbce47fc443402aa09adc39f05dc0bf277bf07fc443404e0350d639f05dc097fcf4447cc44340fbf3233438f05dc0020f0c207cc4434007150b3238f05dc091f7054f7cc44340618e1ebf37f05dc0e4f560527cc4434031ae5d7f37f05dc00e750e547cc4434031ae5d7f37f05dc0144ceb257cc44340c185860f36f05dc07f8c14257cc443407fc40a1236f05dc085494cab7cc443409706d90d36f05dc04db450d77fc44340fbf6bf6d37f05dc0e27327d87fc44340",-119.75341077857142,39.53509545714286)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-8.06,7.77,-6.21,7.91,0,0.45,mat='trim')  # foundation/plinth
    s.walls(-7.88,7.59,-6.06,7.76,0.45,5.4)  # main block rooted in footprint
    s.roof_hip(-7.88,7.59,-6.06,7.76,5.4,7.4,inset=4.03,over=0.45)
    W((-7.88,-6.06),(7.59,-6.06),[0.12, 0.31, 0.5, 0.69, 0.88],1.15,1.84,4.51,'rect')  # front floor 1 rectangular sash (photo)
    W((7.59,7.76),(-7.88,7.76),[0.12, 0.5, 0.88],1.01,1.84,4.51,'arch')  # rear floor 1 (documented rhythm)
    W((7.59,-6.06),(7.59,7.76),[0.12, 0.5, 0.88],0.95,1.84,4.51,'arch')  # side E floor 1
    W((-7.88,7.76),(-7.88,-6.06),[0.12, 0.5, 0.88],0.95,1.84,4.51,'arch')  # side W floor 1
    W((-7.88,-6.06),(7.59,-6.06),[0.5],1.30,0.45,3.10,'door')  # main entrance front centre
    s.roof_gable(-2.78,2.49,-6.06,0.16,5.15,7.15,axis='v',over=0.3)  # front cross-gable 1 (half-timbered gable zone)
    W((-2.78,-6.06),(2.49,-6.06),[0.5],0.95,4.50,5.75,'rect')  # gable window
    s.steps(((-7.88,-6.06),(7.59,-6.06)),0.5,w=2.16,top=0.45,n=4)
    s.band(-7.88,7.59,-6.06,7.76,4.98,5.32,mat='trim',off=0.07)  # cornice/frieze band
    s.box(-8.08,-7.68,-6.23,-5.88,0.45,5.40,mat='trim')  # corner quoin/pilaster
    s.box(7.39,7.79,-6.23,-5.88,0.45,5.40,mat='trim')  # corner quoin/pilaster
    s.box(-8.08,-7.68,7.58,7.93,0.45,5.40,mat='trim')  # corner quoin/pilaster
    s.box(7.39,7.79,7.58,7.93,0.45,5.40,mat='trim')  # corner quoin/pilaster
    s.band(-7.88,7.59,-6.06,7.76,0.95,1.18,mat='trim',off=0.06)  # sill/string band
    s.brackets(((-7.88,-6.06),(7.59,-6.06)),5.35,n=9)  # eave brackets/dentils front
    # stage-5: central gabled pavilion, semicircular arched entrance, twin stairs, pilasters
    s.walls(-2.78,2.49,-6.95,-6.06,0.45,6.20)  # central pavilion
    W((-2.78,-7.02),(2.49,-7.02),[0.5],1.70,0.45,4.60,'arch')  # arched entrance
    s.steps(((-2.78,-8.20),(2.49,-8.20)),0.28,w=2.40,top=0.90,n=5)  # twin stair L
    s.steps(((-2.78,-8.20),(2.49,-8.20)),0.72,w=2.40,top=0.90,n=5)  # twin stair R
    for _u in (-6.20,-3.60,3.30,5.90):
        s.box(_u-0.22,_u+0.22,-6.28,-5.92,0.45,5.40,mat='trim')  # pilaster strip / quoin
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4 m, total 7.4 m from Section 7 story count/dimensions + photo proportion; Overture height 7.50372838973999 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
