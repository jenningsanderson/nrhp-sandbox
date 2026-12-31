#!/usr/bin/env python3
"""Green Meadow. Evidence: NPS Text Sec.7 + Photos ph01,03,05 viewed (rear/east ph01 looking west, front ph03 looking NE; barn ph05 NOT modelled). Two-story five-bay brick dwelling approx 50x19 ft, interior brick chimneys both gable ends, exterior stucco over brick, projecting belt course under stucco dividing floors, front (south) symmetrically fenestrated five-bay with central door+transom, cornice oversize dentils, steep gable roof asphalt with three south dormers (ph03). Two-story gable-roofed brick-and-frame ell 43x19 ft abuts rear projecting north from NE corner, equally divided by central chimney into brick (south, abuts main) and frame (north) sections; screened porch east side (ph01). MATCH: top candidate exact name Green Meadow score 49.5 dist 15.5m area 206.8; footprint main u-13.4..3.1 v-8.8..-2.3, ell u-1.8..4.5 v-2.3..10.4, east block = porch/smokehouse merged. Anchor unverified.
Frame u at 10.5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001132"; NAME="Green Meadow"; GERS="92ae04f0-ebb8-4d58-ae44-c20bb0225100"
ANG=10.5; EAVE=6.0; TOTAL=10.0
WALL=[0.72, 0.66, 0.58, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.16, 0.17, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-75.61372639, 39.448388030000004)
FOOTPRINTS=[
 {'gersId': '92ae04f0-ebb8-4d58-ae44-c20bb0225100', 'version': 2, 'outline': [[-75.6137413, 39.4483645], [-75.6138744, 39.4483453], [-75.6138605, 39.4482879], [-75.6136721, 39.4483151], [-75.613685, 39.4483683], [-75.6136343, 39.4483756], [-75.613648, 39.4484319], [-75.6136825, 39.448427], [-75.6136972, 39.4484875], [-75.6137686, 39.4484772], [-75.6137413, 39.4483645]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b00000017ed968947e752c0fc17080264b9434081f6d9b749e752c05c68f86063b9434099f38c7d49e752c0a4d8767f61b94340eefd576746e752c0c866a26362b94340ee42739d46e752c01488e82164b943400c8dccc845e752c08529255f64b943405fd0420246e752c0d87d6c3766b9434029e8f69246e752c05bd2510e66b9434065e99ed046e752c01895d40968b94340f31318fc47e752c036806db367b9434017ed968947e752c0fc17080264b94340",-75.61372639,39.448388030000004)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-13.6,3.3,-9.0,-2.1,0,0.4,mat='trim'); s.box(-2.0,4.7,-2.5,10.6,0,0.35,mat='trim')
    s.walls(-13.4,3.1,-8.8,-2.3,0,6.0)  # main block, facade south v=-8.8
    s.roof_gable(-13.4,3.1,-8.8,-2.3,6.0,9.4,axis="u",over=0.45)  # steep roof, ph03
    s.walls(-1.8,4.5,-2.3,4.0,0,5.7)  # ell brick section abutting main
    s.walls(-1.8,4.5,4.0,10.4,0,5.7,mat='trim')  # ell frame section (pale, ph01)
    s.roof_gable(-1.8,4.5,-2.3,10.4,5.7,8.2,axis="v",over=0.4)
    s.box(4.5,7.3,-2.6,3.3,0,0.3,mat='trim')  # screened porch deck, east footprint block
def openings(s):
    for u in (-11.2,-8.0,-2.4,0.9):  # south facade windows both floors
        s.win(((u-0.55,-8.8),(u+0.55,-8.8)),0.5,0.9,1.1,3.1); s.win(((u-0.55,-8.8),(u+0.55,-8.8)),0.5,0.9,3.9,5.7)
    s.win(((-5.75,-8.8),(-4.55,-8.8)),0.5,1.1,0.35,2.8,"door"); s.win(((-5.7,-8.8),(-4.6,-8.8)),0.5,0.9,3.9,5.7)
    for u0 in (-13.4,3.1):  # gable ends
        for v in (-7.2,-3.9):
            s.win(((u0,v-0.55),(u0,v+0.55)),0.5,0.85,1.1,2.9); s.win(((u0,v-0.55),(u0,v+0.55)),0.5,0.85,3.9,5.6)
    for v in (0.8,6.5,9.2):  # ell east/west windows
        for u0 in (-1.8,4.5):
            s.win(((u0,v-0.55),(u0,v+0.55)),0.5,0.85,1.1,2.8); s.win(((u0,v-0.55),(u0,v+0.55)),0.5,0.85,3.8,5.3)
    s.win(((0.8,10.4),(1.9,10.4)),0.5,0.9,0.35,2.5,"door")  # ell north door, inferred
    for u in (-10.5,-5.15,0.2): s.dormer(u,-8.15,'S',6.35,w=1.0,h=1.35,depth=1.5)  # three south dormers ph03
def refine(s):
    s.roof_shed_u(4.5,7.3,-2.6,3.3,3.2,2.75,over=0.2)  # screened porch shed roof ph01
    for v in (-2.2,0.4,3.0): s.column(7.05,v,0.3,2.8,0.09)
    s.band(-13.4,3.1,-8.8,-2.3,3.35,3.6,mat='trim',off=0.08)  # belt course under stucco
    s.band(-13.4,3.1,-8.8,-2.3,5.75,6.05,mat='trim',off=0.12)  # dentil cornice
    s.chimney(-12.9,-5.55,6.0,10.0,0.9,mat='wall'); s.chimney(2.6,-5.55,6.0,10.0,0.9,mat='wall')
    s.chimney(1.35,4.0,5.7,8.9,0.85,mat='wall')  # ell central chimney dividing brick/frame
    s.steps(((-5.75,-8.8),(-4.55,-8.8)),0.5,w=1.9,top=0.4,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0/ridge 9.4m steep roof + dormers ph03, chimneys 10.0. Overture height 4.76m below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
