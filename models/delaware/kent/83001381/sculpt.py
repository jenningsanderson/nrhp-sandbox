#!/usr/bin/env python3
"""Old Fire House (Church Ave., Milford).
Evidence: Text K-1692: built 1925 fire house/community center, 2-story brick, square with projecting 2-story entrance wing and stair tower on west side, flat roof with solar panels (1979), 12/12 windows replaced single-light, three vehicle doors north retained, two west doors filled brick/glass, Flemish bond, brick corbelled cornice capped pre-cast concrete, pre-cast door surrounds/signboards/keystones. Photo: projecting entrance wing with tall stair window and arched parapet centrepiece, main block upper windows, wide ground openings, long side elevation with regular windows.
MATCH: COMBINED split footprint: top candidate fbdfe2fc (score 36.5, dist 3.5 m, 126.4 m2) is the projecting entrance wing; second f75d3fa4 (score 33.7, dist 6.3 m, 195.7 m2) is the square main block east/south of it; together 322 m2 matching photo scale. Third candidate (489.6 m2) is neighbouring merged complex, rejected. Identity high by form+corner siting.
Footprint problem: ML split wing/main into two footprints; main outline stepped (forecourt notch NE of south block left open); orientation of vehicle doors inferred. Anchor = primary footprint ring vertex-mean, unverified, never the NRHP point.
Frame u at 10 deg from east, v 90 deg CCW. No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="83001381"; NAME='Old Fire House'; GERS="fbdfe2fc-f9ce-4b27-aa34-f46c2915b839"
ANG=10; EAVE=7.2; TOTAL=8.8
WALL=[0.52, 0.31, 0.26, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.78, 0.76, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-75.43037244, 38.914536680000005)
FOOTPRINTS=[
 {'gersId': 'fbdfe2fc-f9ce-4b27-aa34-f46c2915b839', 'version': 4, 'outline': [[-75.430427, 38.9145774], [-75.4303997, 38.9144602], [-75.4302906, 38.9144756], [-75.4303179, 38.9145928], [-75.430427, 38.9145774]]},
 {'gersId': 'f75d3fa4-ce4d-4ae6-ae39-dc4347d22a70', 'version': 4, 'outline': [[-75.4302955, 38.9144849], [-75.4302746, 38.9143789], [-75.4301686, 38.9143915], [-75.4301734, 38.914416], [-75.4301132, 38.9144232], [-75.4301407, 38.9145631], [-75.4302062, 38.9145552], [-75.4301947, 38.9144969], [-75.4302955, 38.9144849]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000002f14b01d8cdb52c092544bdf1075434053ed2eab8bdb52c02f3f26080d754340aeb195e189db52c0b87e55890d7543408ad816548adb52c01b947a60117543402f14b01d8cdb52c092544bdf10754340',-75.43037244,38.914536680000005)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-3.9,5.7,-7.9,5.3,0,7.2)  # projecting entrance wing / stair tower, front +v
    s.box(-4.05,5.85,-8.05,5.45,7.2,7.75,mat='wall')  # parapet
    s.box(-3.7,5.5,-7.7,5.1,7.55,7.8,mat='roof')  # flat roof behind parapet
    # compact square main block abutting the wing (notch in ML outline filled:
    # photo/text show one square block, front face continuous with wing junction)
    s.walls(5.6,20.3,-18.8,-0.6,0,7.2)
    s.box(5.45,20.45,-18.95,-0.45,7.2,7.75,mat='wall')  # parapet
    s.box(5.8,20.1,-18.6,-0.8,7.55,7.8,mat='roof')  # flat roof behind parapet
def openings(s):
    s.win(((-3.9,5.3),(5.7,5.3)),0.5,1.4,0.15,2.9,"door")  # entrance
    s.win(((-3.9,5.3),(5.7,5.3)),0.5,1.3,3.4,6.6)  # tall stair-tower window
    for t in (0.16,0.84): s.win(((-3.9,5.3),(5.7,5.3)),t,0.95,4.2,6.2)
    for v in (-5.5,-1.5,2.5):  # wing west side, filled vehicle doors below
        s.win(((-3.9,v),(-3.9,v+1.0)),0.5,1.0,4.2,6.2)
    for v in (-5.0,0.5): s.win(((-3.9,v),(-3.9,v+2.6)),0.5,2.4,0.3,3.1)  # filled west doors, glass upper
    for u in (8.5,12.3,16.1):  # main north face: 3 regular bays, upper windows over
        s.win(((u-0.45,-0.6),(u+0.45,-0.6)),0.5,0.95,4.2,6.2)
        s.win(((u-1.3,-0.6),(u+1.3,-0.6)),0.5,2.4,0.25,3.2)  # three retained vehicle doors (text)
    for v in (-16.5,-13.5,-10.5,-7.5,-4.5,-1.8):  # long east side, regular bays
        s.win(((20.3,v),(20.3,v+0.9)),0.5,0.9,4.2,6.2); s.win(((20.3,v),(20.3,v+0.9)),0.5,0.9,1.1,3.0)
    for u in (8.0,11.0,14.0,17.0): s.win(((u,-18.8),(u+0.9,-18.8)),0.5,0.95,4.2,6.2); s.win(((u,-18.8),(u+0.9,-18.8)),0.5,0.95,1.1,3.0)
def refine(s):
    s.band(-3.9,5.7,-7.9,5.3,6.75,7.2,mat='trim',off=0.14)  # corbelled cornice, concrete cap line
    s.band(5.6,20.3,-18.8,-0.6,6.75,7.2,mat='trim',off=0.14)
    # stepped arched parapet centrepiece, ~1/3 of wing front width (photo)
    s.box(-0.85,2.65,5.3,5.78,7.7,8.32,mat='wall')
    s.box(-0.45,2.25,5.3,5.78,8.32,8.62,mat='wall')
    s.box(0.05,1.75,5.3,5.78,8.62,8.8,mat='trim')
    s.box(-0.9,2.7,5.32,5.6,3.05,3.45,mat='trim')  # signboard / door surround head
    # prominent tilted solar-panel frames above parapet (photo): panel + support legs
    for u,v0,v1 in ((7.0,-7.2,-4.4),(11.5,-7.2,-4.4),(16.0,-7.2,-4.4),(-2.2,-1.6,1.2)):
        for i in range(4):  # stepped tilted panel plane, high edge at back (v0)
            top=8.15+i*0.27; s.box(u,u+3.4,v1-(i+1)*0.7,v1-i*0.7,top-0.12,top,mat='roof')
        for uu in (u+0.25,u+3.15):
            s.box(uu-0.07,uu+0.07,v0+0.15,v0+0.3,7.8,8.9,mat='accent')
            s.box(uu-0.07,uu+0.07,v1-0.3,v1-0.15,7.8,8.05,mat='accent')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2/parapet 7.75 m, centrepiece 8.8 m from 2-story civic photo; Overture heights 6.17/5.49 m are below parapet.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
