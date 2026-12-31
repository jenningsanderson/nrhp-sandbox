#!/usr/bin/env python3
"""Bell Farmhouse (401 Nottingham Rd., Newark).
Evidence: Text: "two-story, gable-roofed brick dwelling, three-bay center-hall-plan, original two-story ell to the rear...Italianate scroll braces at cornice...massive Doric-columned wrap-around porch...two diamond-pane windows on east endwall...seven-course common bond, six-over-six sash, molded two-panel shutters first floor, louvered second...symmetrical three-bay facade, transom-topped center door, two brick interior end chimneys through each endwall...rear wing two stories, slightly lower, interior end chimney at south endwall". Photos pp.1,3 viewed (north front facade; east facade with diamond windows, brackets, porch).
MATCH: Top candidate chosen: exact name "Bell Farmhouse", score 59.6, dist 5.4 m, area 275.6 m2. Identity confident.
Frame u at -20 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001344"; NAME="Bell Farmhouse"; GERS="090ec224-db4d-4c5d-9896-46bc06476230"
ANG=-20; EAVE=6.6; TOTAL=10.3
WALL=[0.52, 0.31, 0.25, 1]; ROOF=[0.36, 0.37, 0.38, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-75.77012959999999, 39.68760255)
FOOTPRINTS=[
 {'gersId': '090ec224-db4d-4c5d-9896-46bc06476230', 'version': 2, 'outline': [[-75.7699848, 39.6876642], [-75.7701826, 39.6877197], [-75.7702124, 39.6876569], [-75.7701733, 39.6876458], [-75.7702083, 39.6875693], [-75.7701785, 39.6875612], [-75.7701837, 39.6875312], [-75.7700966, 39.6875051], [-75.770053, 39.6875894], [-75.7700228, 39.6875827], [-75.7699848, 39.6876642]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000b29a536e47f152c0a4d0686105d84340b0bcf5ab4af152c05028fa3207d84340513ef3284bf152c0332f2c2405d8434027f0f3844af152c0aa1d0fc704d84340e5e6c0174bf152c0e79d544502d843404565c39a4af152c0cfff610102d8434063da92b04af152c0657db90501d84340b1f03f4349f152c0a72ac82a00d84340f3cb608c48f152c0c309f1ed02d8434029cbb50d48f152c0cfe5bcb502d84340b29a536e47f152c0a4d0686105d84340",-75.77012959999999,39.68760255)
T,_th=uv_transform(ANG)
def W(s,seg,ts,w,h0,h1,k="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,k)

def massing(s):
    s.box(-6.2,6.2,-0.2,9.2,0,0.35,mat='trim')
    s.walls(-6.0,6.0,0.0,9.0,0,6.6)  # main block, north facade v=9
    s.roof_gable(-6.0,6.0,0.0,9.0,6.6,9.7,axis="u",over=0.45)
    s.walls(-4.0,2.0,-9.0,0.0,0,5.8)  # rear ell, slightly lower
    s.roof_gable(-4.0,2.0,-9.0,0.0,5.8,8.4,axis="v",over=0.4)
    s.box(-7.2,7.6,9.0,10.8,0,0.4,mat='trim')  # wrap porch deck, front
    s.box(6.0,7.6,-1.0,10.8,0,0.4,mat='trim')  # wrap porch deck, east
    s.box(-7.4,7.8,8.9,11.0,3.35,3.65,mat='roof')
    s.box(5.9,7.8,-1.2,11.0,3.35,3.65,mat='roof')
def openings(s):
    W(s,((-6.0,9.0),(6.0,9.0)),[0.18,0.82],1.05,1.25,3.45)
    W(s,((-6.0,9.0),(6.0,9.0)),[0.18,0.5,0.82],1.05,4.05,5.95)
    W(s,((-6.0,9.0),(6.0,9.0)),[0.5],1.2,0.35,3.5,"door")  # transom-topped centre door
    W(s,((6.0,0.0),(6.0,9.0)),[0.3,0.7],1.0,4.05,5.95)
    W(s,((6.0,0.0),(6.0,9.0)),[0.7],1.5,1.25,3.45)  # east bay/triple window, Photo p.3
    W(s,((6.0,0.0),(6.0,9.0)),[0.38],0.95,1.9,2.7)  # diamond-pane window (glazing pattern not modelled)
    W(s,((-6.0,9.0),(-6.0,0.0)),[0.3,0.7],1.0,1.25,3.45)
    W(s,((-6.0,9.0),(-6.0,0.0)),[0.3,0.7],1.0,4.05,5.95)
    W(s,((2.0,-9.0),(2.0,0.0)),[0.3,0.7],0.95,1.25,3.3)
    W(s,((2.0,-9.0),(2.0,0.0)),[0.3,0.7],0.95,3.9,5.5)
    W(s,((-4.0,0.0),(-4.0,-9.0)),[0.3,0.7],0.95,1.25,3.3)
    W(s,((-4.0,0.0),(-4.0,-9.0)),[0.3,0.7],0.95,3.9,5.5)
    W(s,((2.0,-9.0),(-4.0,-9.0)),[0.5],1.05,0.35,3.2,"door")
    W(s,((2.0,-9.0),(-4.0,-9.0)),[0.5],0.9,3.9,5.5)
def refine(s):
    for u in (-7.0,-4.7,-2.35,0.0,2.35,4.7,7.0):
        s.column(u,10.55,0.4,3.35,0.13)  # Doric porch columns
    for v in (0.0,3.0,6.0,9.0):
        s.column(7.35,v,0.4,3.35,0.13)
    s.rail(((-7.1,10.65),(7.5,10.65)),0.4,1.2,n=16)
    s.rail(((7.5,10.65),(7.5,-0.9)),0.4,1.2,n=12)
    s.steps(((-7.2,10.8),(7.6,10.8)),0.5,w=2.0,top=0.4,n=2)
    s.band(-6.0,6.0,0.0,9.0,6.25,6.6,mat='trim',off=0.12)
    s.brackets(((-6.0,9.15),(6.0,9.15)),6.25,n=14)  # Italianate scroll braces
    s.brackets(((6.15,0.0),(6.15,9.0)),6.25,n=10)
    for u in (-3.84,3.84):  # white shutters, facade
        for h0,h1 in ((1.25,3.45),(4.05,5.95)):
            s.box(u-0.9,u-0.58,9.0,9.14,h0,h1,mat='trim')
            s.box(u+0.58,u+0.9,9.0,9.14,h0,h1,mat='trim')
    for u,v in ((-5.4,2.4),(-5.4,6.6),(5.4,2.4),(5.4,6.6)):
        s.chimney(u,v,7.6,10.3,w=0.85)  # paired interior end chimneys
    s.chimney(-1.0,-8.4,6.8,9.1,w=0.85)  # ell south chimney

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.6/ridge 9.7 m, ell eave 5.8/ridge 8.4 m from Photos pp.1,3; Overture height 5.47 m below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
