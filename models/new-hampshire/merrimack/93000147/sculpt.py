#!/usr/bin/env python3
"""Pillsbury Memorial Hall (93000147), 93 Main St., Sutton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). Pillsbury Memorial Hall 1891 Richardsonian Romanesque brick town hall, south side Main St Sutton, rectangular hip-roof slate main block perpendicular street, tall 1-story auditorium + 2-story north end, high granite foundation. Circular 2-story NW tower conical slate roof copper pinnacle, granite string courses/shield, 2 windows first 3 second, broad SW exterior chimney. L porch north+east brick semicircular arches (3 north,1 east), entry arches/steps, cross gable over entry, slate porch roof continuous main hip. North entry double doors sidelights/transom, inscribed blocks (lettering not modelled), 4/4 window. East side entry + seven tall 4/4+transom, west seven tall + chimney through eaves, basement windows, south wooden 1-story shed-roof rear addition. Photo1 east+north viewed.
MATCH: Confident: score90.0 dist0.0 area370.4m2 complex outline with circular NW tower arc + L porch + rear addition exactly as described; next candidates rejected neighbouring houses.
Frame: u ENE at 15.3deg, v NNW; main block u -4.5..9.33 v -15.4..5.3, porch north v5.3..8.29/east u9.33..12.57, tower centre (-3.5,5.2) r2.8, rear addition v-17.6..-15.4. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000147"; NAME="Pillsbury Memorial Hall"; GERS="6804edf2-3e57-47ee-953b-69b5b0b260ab"
ANG=15.3; EAVE=5.9; TOTAL=11.8
WALL=[0.52, 0.26, 0.2, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-71.95316346818181,43.33412179545454)
FOOTPRINTS=[
 {'gersId': '6804edf2-3e57-47ee-953b-69b5b0b260ab', 'version': 1, 'outline': [[-71.9530408, 43.3342239], [-71.9531998, 43.3341923], [-71.9531962, 43.3341828], [-71.953203, 43.3341814], [-71.9532135, 43.3341845], [-71.9532249, 43.3341851], [-71.9532359, 43.334183], [-71.9532454, 43.3341785], [-71.9532525, 43.3341721], [-71.9532565, 43.3341643], [-71.9532569, 43.3341561], [-71.9532538, 43.3341481], [-71.9532469, 43.334141], [-71.9532247, 43.334131], [-71.9531687, 43.3339821], [-71.9531322, 43.3339894], [-71.9531231, 43.333965], [-71.953019, 43.3339857], [-71.9530263, 43.3340049], [-71.9530017, 43.3340098], [-71.9530565, 43.3341554], [-71.953018, 43.3341631], [-71.9530408, 43.3342239]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000170000003cf0d69efefc51c0520548d9c7aa454070e3bb3901fd51c09a8933d0c6aa4540f96aa22a01fd51c05f718280c6aa4540bedc274701fd51c03bf7c374c6aa4540c426327301fd51c0412ac58ec6aa4540e7ce02a301fd51c0bea7cd93c6aa4540e1f725d101fd51c089f02f82c6aa4540ff83fef801fd51c05f43705cc6aa45402315c61602fd51c02a5ec026c6aa4540c30c8d2702fd51c0d0fe51e5c5aa4540ed8b3a2902fd51c024a188a0c5aa45406af2391c02fd51c0a1c26c5dc5aa4540db2049ff01fd51c05aa0dd21c5aa4540530f2ca201fd51c036cafacdc4aa454089844ab700fd51c08679eaecbfaa4540eef0321e00fd51c0f71a272ac0aa4540fae307f8fffc51c01b81785dbfaa4540dd5d6743fefc51c0746a1d0bc0aa454096ae0562fefc51c0141a2dacc0aa454013a2d7fafdfc51c091c547d5c0aa454060afb0e0fefc51c01264a99ac5aa4540f59f353ffefc51c0d60341dbc5aa45403cf0d69efefc51c0520548d9c7aa4540",-71.95316346818181,43.33412179545454)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.5,9.33,-15.4,5.3,0,EAVE)
    s.roof_hip(-4.5,9.33,-15.4,5.3,EAVE,9.2,4.6,over=0.45)
    s.cyl(-3.5,5.2,2.8,0,7.4,mat='wall',seg=16)  # circular NW tower
    s.walls(-1.42,7.31,-17.6,-15.4,0,3.6)  # wooden rear addition
    s.roof_shed_v(-1.42,7.31,-17.6,-15.4,3.1,3.9,over=0.2)
    s.walls(-0.78,12.57,5.3,8.29,0,3.9,sides='N')  # north porch outer wall (arched stage2)
    s.walls(9.33,12.57,1.3,8.29,0,3.9,sides='E')  # east porch return
    N=((-4.5,5.3),(9.33,5.3)); E=((9.33,-15.4),(9.33,5.3)); W=((-4.5,5.3),(-4.5,-15.4)); S=((7.31,-17.6),(-1.42,-17.6))
    s.win(N,0.42,1.9,0.7,3.5,'door'); s.win(N,0.82,1.1,1.3,3.4)
    s.win(E,0.82,1.2,0.7,3.2,'door')
    for i in range(7):
        t=0.08+i*0.105; s.win(E,t,1.05,1.5,4.9); s.win(W,0.16+i*0.105,1.05,1.5,4.9)
    for i in range(4): s.win(S,0.16+i*0.23,1.1,1.2,3.0)
    for t in (0.2,0.5,0.8): s.win(E,t,0.95,0.25,1.1); s.win(W,t,0.95,0.25,1.1)
    # porch semicircular arches: north 3, east 1 (dark openings in brick porch wall)
    PN=((-0.78,8.29),(12.57,8.29)); PE=((12.57,1.3),(12.57,8.29))
    for t in (0.30,0.55,0.82): s.win(PN,t,2.3,0.55,3.55,'arch')
    s.win(PE,0.5,2.3,0.9,3.55,'arch')
    # tower windows N/NE/NW approximated on tangent segments
    for seg in (((-5.2,7.55),(-1.8,7.55)),((-6.25,3.6),(-6.25,6.8)),((-0.75,3.6),(-0.75,6.8))):
        s.win(seg,0.5,0.95,4.6,6.5)
    s.win(((-6.25,3.6),(-6.25,6.8)),0.5,0.95,1.6,3.5); s.win(((-0.75,3.6),(-0.75,6.8)),0.5,0.95,1.6,3.5)
    s.band(-4.5,9.33,-15.4,5.3,0,1.05,mat='accent',off=0.1)  # granite foundation
    s.band(-4.5,9.33,-15.4,5.3,5.45,5.9,mat='trim',off=0.16)  # wide eaves/frieze
    s.cone(-3.5,5.2,3.15,7.4,11.15,mat='roof',seg=16)  # conical tower roof
    s.cyl(-3.5,5.2,0.18,11.15,TOTAL,mat='accent',seg=8)  # copper pinnacle
    for z in (1.45,3.65,5.55): s.cyl(-3.5,5.2,2.88,z,z+0.22,mat='accent',seg=16)  # granite string courses
    s.roof_gable(-0.78,12.57,5.3,8.29,3.9,5.15,axis='u',over=0.3)  # porch roof N
    s.roof_gable(9.33,12.57,1.3,8.29,3.9,5.15,axis='v',over=0.3)  # porch roof E return
    s.roof_gable(1.2,5.6,5.3,8.6,4.55,6.0,axis='v',over=0.25)  # cross gable over entry
    s.chimney(-4.85,-6.5,4.2,7.6,0.85,mat='wall')  # west chimney through eaves
    s.chimney(-6.15,3.1,0,8.3,1.0,mat='wall')  # broad tower SW chimney
    s.steps(((-0.78,8.29),(12.57,8.29)),0.42,w=3.4,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 5.9m/hip ridge 9.2m/tower cone+pinnacle total 11.8m from photo proportion vs 13.8m main width.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
