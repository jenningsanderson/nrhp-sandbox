#!/usr/bin/env python3
"""Queensbury Mill (86003362), 1 Market St., Somersworth.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1884/1892 four-story mill, 171ft long E-W: three white clapboard stories over brick basement/foundation (exposed E, arcuated basement windows), low gable factory roof extended eaves/frieze, corner boards, uniform 6/6 sash; east end six bays + small square gable vent + basement doors with hip hood; north 21 bays, rectangular stair tower projecting mid-north rising ~8ft above cornice, flat roof (shortened), paired 4/4 tower sash, loading bays/dock east of tower; west 1892 ell projects north, triple+single windows, two gable vents; tall tapering square brick chimney near middle of south wall. Photos 1 (E+SE, chimney) and 3 (E+NW, tower/ell) viewed.
MATCH: confident: score 115.0, point-in-footprint, name-sim 1.00 'Queensbury Mill', area 971.0m2, 53.4m long vs 171ft=52.1m nomination. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 37.9deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86003362"; NAME="Queensbury Mill"; GERS="af17eec3-583e-46ca-a4ae-5f6c46d7751c"
ANG=37.9; EAVE=12.2; TOTAL=14.0
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.38, 0.2, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-70.86561334000001,43.26529211)
FOOTPRINTS=[
 {'gersId': 'af17eec3-583e-46ca-a4ae-5f6c46d7751c', 'version': 2, 'outline': [[-70.8657548, 43.2652693], [-70.8659291, 43.2651698], [-70.86578, 43.2650313], [-70.8652615, 43.2653272], [-70.865392, 43.2654484], [-70.8654953, 43.2653895], [-70.8655144, 43.2654072], [-70.8656518, 43.2653288], [-70.8656255, 43.2653043], [-70.865729, 43.2652453], [-70.8657548, 43.2652693]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000b916d28668b751c000112c58f4a14540e749e3616bb751c085718115f1a14540fa6184f068b751c04bf5ae8beca145403a3fc57160b751c0a05edf3df6a14540158e209562b751c044639236faa14540df15664664b751c0d4997b48f8a14540e48d829664b751c0bc0ff6dcf8a145404eaeced666b751c0ed574b4bf6a145405a457f6866b751c07cfec57df5a14540b98c9b1a68b751c07775d88ef3a14540b916d28668b751c000112c58f4a14540",-70.86561334000001,43.26529211)
T,_th=uv_transform(ANG)
N=((-28.5,2.6),(24.9,2.6)); S=((24.9,-14.5),(-28.5,-14.5)); E=((24.9,2.6),(24.9,-14.5)); W=((-28.5,-14.5),(-28.5,5.1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-28.5,24.9,-14.5,2.6,0,12.2)  # main mill block
    s.roof_gable(-28.5,24.9,-14.5,2.6,12.2,14.0,axis='u',over=0.45)
    s.walls(-28.5,-10.6,2.6,5.1,0,12.2)  # west ell north projection
    s.roof_shed_v(-28.5,-10.6,2.6,5.1,13.0,12.2,over=0.3)
    s.walls(1.5,9.5,2.6,5.1,0,14.6)  # north stair tower, flat cap
    s.box(1.3,9.7,2.4,5.3,14.6,14.85,mat='roof')
    s.box(-11,1.5,2.6,5.0,0,1.0,mat='accent')  # loading dock zone in footprint step
    for i in range(21):  # north 21 bays, three clapboard floors
        u=-26.2+i*2.45
        if 0<u<11: continue  # tower zone
        for h0,h1 in ((3.8,6.2),(7.0,9.4),(10.0,11.9)): s.win(N,(u+28.5)/53.4,1.05,h0,h1)
    for i in range(19):  # south bays, chimney interrupts near u=4
        u=-25.5+i*2.65
        if abs(u-4)<1.8: continue
        for h0,h1 in ((3.8,6.2),(7.0,9.4),(10.0,11.9)): s.win(S,(24.9-u)/53.4,1.05,h0,h1)
    for v in (-12,-9,-6,-3,0,1.8):  # east six bays (approx spacing in footprint)
        for h0,h1 in ((3.8,6.2),(7.0,9.4),(10.0,11.9)): s.win(E,(2.6-v)/17.1,1.05,h0,h1)
        s.win(E,(2.6-v)/17.1,1.0,0.7,2.6,'arch')
    for v in (-11,-7.5,-4,-0.5,3):  # west triple/single rhythm simplified to five
        for h0,h1 in ((3.8,6.2),(7.0,9.4),(10.0,11.9)): s.win(W,(v+14.5)/19.6,1.05,h0,h1)
    for u in (3.6,7.4):  # tower paired 4/4, three levels
        for h0,h1 in ((4.0,6.0),(7.2,9.2),(10.2,12.0),(12.8,14.2)):
            s.win(((1.5,5.1),(9.5,5.1)),(u-1.5)/8.0,1.0,h0,h1)
    s.win(E,(2.6+11)/17.1,1.8,0.2,2.6,'door')  # east basement doors
    s.band(-28.5,24.9,-14.5,2.6,0,3.2,mat='accent',off=0.09)  # brick basement
    s.band(-28.5,-10.6,2.6,5.1,0,3.2,mat='accent',off=0.09)
    s.band(-28.5,24.9,-14.5,2.6,11.75,12.2,mat='trim',off=0.12)  # frieze/eaves
    s.band(-28.5,24.9,-14.5,2.6,3.2,3.55,mat='trim',off=0.08)  # water table
    s.box(2.9,5.1,-16.0,-14.3,0,19.5,mat='accent')  # tall square brick chimney, south wall
    s.box(2.7,5.3,-16.2,-14.1,19.5,20.0,mat='trim')
    s.win(E,0.5,0.7,12.7,13.4)  # east gable vent
    s.box(22.8,24.9,-12.5,-9.5,2.7,3.0,mat='roof')  # east basement door hood
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.2m/total 14.0m: brick basement + three clapboard stories + low gable from photos; Overture height 9.99m is below eave estimate (sloping site), not used directly. Tower cap 14.6m (~8ft above cornice).",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
