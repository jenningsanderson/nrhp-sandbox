#!/usr/bin/env python3
"""Huntridge Theater (1208 E. Charleston Blvd., Las Vegas).
Evidence: Huntridge Theater (1944, 1208 E Charleston Blvd). NPS Text Section 7 + Photos 1-2 viewed: approximately square one-story brick/concrete, flat roof interrupted by tower above marquee, bank of glass front doors emphasized by projecting rectangular piers supporting marquee, curved wall above, 75 ft rectangular fluted tower rising above entrance surmounted by neon 'Huntridge' sign (lettering not modelled), no windows, smooth Moderne walls, rounded facade/corner, small porthole under sign.
MATCH: ACCEPT top: score 38.1 (>=34), 1.9 m, 1235.9 m2, margin 20.9. Footprint 51.9x32.5 m includes auditorium + front block.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000686"; NAME='Huntridge Theater'; GERS="7c35af4c-e376-47cb-bced-2407d02078a2"
ANG=0; EAVE=8.6; TOTAL=22.9
WALL=[0.78, 0.62, 0.5, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-115.13624607222222, 36.15810881666667)
FOOTPRINTS=[
 {'gersId': '7c35af4c-e376-47cb-bced-2407d02078a2', 'version': 2, 'outline': [[-115.1365132, 36.1582064], [-115.1365132, 36.158036], [-115.1364796, 36.158036], [-115.1364796, 36.1579613], [-115.1364241, 36.1579613], [-115.1364241, 36.1580258], [-115.1361391, 36.1580258], [-115.1361391, 36.1579581], [-115.1359359, 36.1579581], [-115.1359359, 36.1580931], [-115.1360101, 36.1580931], [-115.1360101, 36.1582064], [-115.1361514, 36.1582064], [-115.1361514, 36.1582351], [-115.1361589, 36.158246], [-115.1361722, 36.1582517], [-115.1363902, 36.1582517], [-115.1364012, 36.1582064], [-115.1365132, 36.1582064]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000003a5edca1bcc85cc04a02791b401442403a5edca1bcc85cc09bcb0d863a1442408ea4ee14bcc85cc09bcb0d863a1442408ea4ee14bcc85cc04ec46c1338144240b8f8252cbbc85cc04ec46c1338144240b8f8252cbbc85cc04d767d303a1442403d8dc580b6c85cc04d767d303a1442403d8dc580b6c85cc0b4d194f8371442408d367d2cb3c85cc0b4d194f8371442408d367d2cb3c85cc0941c0b653c1442403edbb463b4c85cc0941c0b653c1442403edbb463b4c85cc04a02791b401442407f935cb4b6c85cc04a02791b401442407f935cb4b6c85cc026ca390c41144240cca3d1d3b6c85cc0855ca96741144240f6679a0bb7c85cc0a9047a9741144240ac1ff69dbac85cc0a9047a9741144240a64819ccbac85cc04a02791b401442403a5edca1bcc85cc04a02791b40144240",-115.13624607222222,36.15810881666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-24.2,28.1,-16.9,16.0,0,0.4,mat='trim')
    s.walls(-24.0,27.9,-16.7,10.5,0.4,8.6)  # auditorium block
    s.box(-24.3,28.2,-17.0,10.8,8.6,9.0,mat='trim')  # parapet
    s.box(-23.6,27.5,-16.3,10.1,8.55,8.8,mat='roof')
    s.walls(-14.0,14.0,10.5,15.8,0.4,6.2,sides='NESW')  # lobby/front block
    s.cyl(0,15.2,7.5,6.2,7.4,seg=16)  # curved wall above marquee approx
    s.walls(-2.2,2.2,11.5,15.6,6.2,22.9,sides='NESW')  # 75 ft tower
    s.box(-14.5,14.5,15.8,17.6,4.6,5.3,mat='accent')  # marquee slab (no lettering)
    W((-14.0,15.8),(14.0,15.8),[0.14,0.3,0.5,0.7,0.86],2.2,0.4,4.4,'door')  # glass door bank
    W((-14.0,15.8),(14.0,15.8),[0.08,0.92],1.3,1.2,3.6)  # poster cases approx
    W((-2.2,15.6),(2.2,15.6),[0.5],0.8,8.2,8.9,'disc')  # porthole under sign
    W((27.9,-16.7),(27.9,10.5),[0.12,0.9],1.2,0.4,2.8,'door')  # side exits only; auditorium windowless
    for u in (-13.2,-6.6,6.6,13.2): s.box(u-0.45,u+0.45,15.5,16.15,0.4,6.2,mat='trim')  # marquee piers
    for i in range(5):
        u=-1.6+i*0.8; s.box(u-0.14,u+0.14,15.55,15.85,7.4,22.9,mat='trim')  # tower fluting
    s.band(-24.0,27.9,-16.7,10.5,8.05,8.6,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Auditorium eave 8.6 m (Overture height 8.37 m consistent), tower top 22.9 m = documented 75 ft.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
