#!/usr/bin/env python3
"""English Church (80000318), Old Church Rd., Claremont.
Evidence read/viewed: NPS nomination Text (Section 7) + Photos PDF. Union (English) Church: rectangular frame gable-roof church, six arched windows each side, square tower on west end rising above ridge, arched tower windows at three levels, octagonal open belfry with heavy cornice, lattice balustrade, elongated pyramidal corner turrets, octagonal wooden ogee dome with tall mast/spire, eight posts with curved frieze boards, clapboarded white; extended 25ft 1820, chimney at east end in photo. Photos west facade and southern elevation viewed.
MATCH: Chosen 1f5a7a62 'Union Church' score42.3 with margin (name is documented common name of English Church), 295.8m2; footprint tower notch west + long body matches nomination exactly. REJECTED f938610b Old St Mary's Catholic Church and nearer unnamed fragments. Confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 9deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000318"; NAME="English Church"; GERS="1f5a7a62-e6f3-4421-81d3-5b8f5a8f0b79"
ANG=9; EAVE=6.6; TOTAL=19.5
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.9, 0.88, 0.84, 1]; TEXTURE="clapboard"
ANCHOR=(-72.371367887,43.38375325)
FOOTPRINTS=[
 {'gersId': '1f5a7a62-e6f3-4421-81d3-5b8f5a8f0b79', 'version': 2, 'outline': [[-72.3711393, 43.3837223], [-72.3711646, 43.3838338], [-72.3714308, 43.3838019], [-72.3714236, 43.3837698], [-72.3714772, 43.3837634], [-72.3714674, 43.3837202], [-72.3714242, 43.3837254], [-72.371416, 43.3836892], [-72.3711393, 43.3837223]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a9f00cbfc01752c07a9ff4cf1db14540b59b2a29c11752c0b90c497721b1454089aeb085c51752c04352b06b20b145409bbd7d67c51752c0a3186a5e1fb145406b4d4e48c61752c06d33ba281fb14540eea1331fc61752c044e856be1db145405afc016ac51752c080d2f5e91db14540834d9d47c51752c009ea4aba1cb14540a9f00cbfc01752c07a9ff4cf1db14540",-72.371367887,43.38375325)
T,_th=uv_transform(ANG)
F=((-8.6,-2.3),(-8.6,2.5))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.0,17.7,-6.3,6.2,0,EAVE)
    s.roof_gable(-5.0,17.7,-6.3,6.2,EAVE,10.4,axis='u',over=0.35)
    s.walls(-8.6,-4.2,-2.3,2.5,0,13.4)  # west tower
    s.box(-9.0,-3.8,-2.7,2.9,13.4,13.85,mat='trim')  # belfry cornice/balustrade deck
    for seg in (((-5.0,-6.3),(17.7,-6.3)),((17.7,6.2),(-5.0,6.2))):
     for t in (0.14,0.29,0.44,0.59,0.74,0.89): s.win(seg,t,1.05,1.7,5.4,'arch')
    s.win(F,0.5,1.35,0.25,3.0,'door')
    for h0,h1 in ((4.2,6.2),(8.0,10.0),(11.2,13.0)): s.win(F,0.5,0.9,h0,h1,'arch')
    for seg in (((-8.6,-2.3),(-4.2,-2.3)),((-4.2,2.5),(-8.6,2.5))):
     for h0,h1 in ((4.2,6.2),(8.0,10.0),(11.2,13.0)): s.win(seg,0.5,0.85,h0,h1,'arch')
    s.win(((17.7,6.2),(17.7,-6.3)),0.5,1.2,2.2,5.6,'arch')  # east stained window
    for a in range(8):
     import math as _m; s.column(-6.4+2.05*_m.cos(a*_m.pi/4),0.1+2.05*_m.sin(a*_m.pi/4),13.85,16.1,0.11)  # octagonal belfry posts
    s.cyl(-6.4,0.1,2.35,16.1,16.45,mat='trim',seg=8)
    s.cone(-6.4,0.1,2.45,16.45,18.7,mat='roof',seg=8)  # ogee dome approximated
    s.column(-6.4,0.1,18.7,TOTAL,0.045)  # mast/spire
    for du,dv in ((-2.35,-2.35),(2.35,-2.35),(2.35,2.35),(-2.35,2.35)): s.pyramid(-6.4+du,0.1+dv,0.16,0.16,13.85,15.0,mat='trim')
    s.chimney(16.2,0,9.4,11.6,0.75)
    s.steps(F,0.5,w=2.0,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/ridge 10.4m/tower 13.4m/dome+mast 19.5m from photo proportions (tower above ridge, belfry/dome/mast).",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
