#!/usr/bin/env python3
"""Stewart, James, Jr., House (Whitten Rd., Christina).
Evidence: Text: "brick, five bay late eighteenth century dwelling...larger section three bays wide, double pile, two and a half stories to a gable-roofed attic with linked stuccoed interior chimney at the west end; smaller section to the east two bays, single pile, two stories, lower ridgeline, tall capped interior chimney at eastern end...Flemish bond facade...three bay, one story, hip-roofed facade porch with turned posts...raised basement, flat-arched windows...principal entrance at eastern end of double pile block, secondary entrance immediately to right". Photo p.1 facade from west viewed.
MATCH: Top candidate chosen: exact name "James Stewart, Jr. House", point-in-footprint, score 108.2, dist 0.0 m, area 253.7 m2. Identity confident.
Frame u at 35 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001340"; NAME="Stewart, James, Jr., House"; GERS="c0bd2289-ca33-48b0-a2b7-46747d608dac"
ANG=35; EAVE=7.0; TOTAL=11.0
WALL=[0.5, 0.29, 0.23, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.15, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.68330831, 39.64062)
FOOTPRINTS=[
 {'gersId': 'c0bd2289-ca33-48b0-a2b7-46747d608dac', 'version': 2, 'outline': [[-75.6833432, 39.6407097], [-75.6834653, 39.6406426], [-75.6833647, 39.6405362], [-75.6833158, 39.6405618], [-75.6832917, 39.640537], [-75.6832212, 39.6405755], [-75.6832541, 39.6406103], [-75.6832198, 39.6406312], [-75.6832842, 39.6407087], [-75.6833231, 39.640687], [-75.6833432, 39.6407097]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000006afc1de5bbeb52c070dd83c602d24340dadc3de5bdeb52c053b6a39300d243406a6f4b3fbceb52c0ba731717fdd14340c4753172bbeb52c09008d7edfdd1434035481c0dbbeb52c06170cd1dfdd14340c57b69e5b9eb52c0368fc360fed14340e896676fbaeb52c089fdaf84ffd14340b33e8adfb9eb52c00c66023400d24340e837a7edbaeb52c09f6120be02d243407cc6cf90bbeb52c076fc170802d243406afc1de5bbeb52c070dd83c602d24340",-75.68330831,39.64062)
T,_th=uv_transform(ANG)
def W(s,seg,ts,w,h0,h1,k="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,k)

def massing(s):
    s.box(-9.7,7.5,-5.1,6.0,0,0.9,mat='trim')  # raised basement / stone foundation
    s.walls(-9.5,1.8,-4.9,5.8,0,7.0)  # west double-pile 2.5-story block
    s.roof_gable(-9.5,1.8,-4.9,5.8,7.0,10.2,axis="u",over=0.4)
    s.walls(1.8,7.3,-3.4,3.6,0,6.2)  # east single-pile 2-story block, facade slightly recessed per footprint
    s.roof_gable(1.8,7.3,-3.4,3.6,6.2,8.8,axis="u",over=0.4)
    s.box(-4.1,3.4,-8.4,-4.7,0,0.45,mat='trim')  # porch deck, footprint protrusion
    s.roof_hip(-4.1,3.4,-8.4,-4.7,3.35,4.15,1.6,over=0.25)
def openings(s):
    W(s,((1.8,-4.9),(-9.5,-4.9)),[0.28,0.56,0.84],0.95,3.9,5.9)  # west upper facade
    W(s,((7.3,-3.4),(1.8,-3.4)),[0.22,0.70],0.95,3.9,5.9)  # east upper facade
    W(s,((1.8,-4.9),(-9.5,-4.9)),[0.56,0.84],0.95,1.5,3.5)
    W(s,((1.8,-4.9),(-9.5,-4.9)),[0.10],1.1,0.9,3.3,"door")  # principal door, east end of west block
    W(s,((7.3,-3.4),(1.8,-3.4)),[0.86],1.0,0.9,3.3,"door")  # secondary door immediately right
    W(s,((7.3,-3.4),(1.8,-3.4)),[0.22],0.95,1.5,3.5)
    W(s,((7.3,-4.9),(-9.5,-4.9)),[0.18,0.44,0.66,0.88],0.8,0.25,0.85,"arch")  # raised-basement flat arches
    W(s,((-9.5,5.8),(-9.5,-4.9)),[0.28,0.72],0.9,1.5,3.5)
    W(s,((-9.5,5.8),(-9.5,-4.9)),[0.5],0.85,4.1,5.9)
    W(s,((-9.5,5.8),(-9.5,-4.9)),[0.5],0.7,7.6,8.8)  # west attic window, Photo p.1
    W(s,((7.3,-3.4),(7.3,3.6)),[0.3,0.7],0.9,1.6,3.5)
    W(s,((7.3,-3.4),(7.3,3.6)),[0.3,0.7],0.9,4.0,5.8)
    W(s,((-9.5,5.8),(1.8,5.8)),[0.2,0.5,0.8],0.9,1.6,3.5)
    W(s,((-9.5,5.8),(1.8,5.8)),[0.2,0.5,0.8],0.9,4.0,5.9)
    W(s,((1.8,3.6),(7.3,3.6)),[0.3,0.7],0.9,1.6,3.5)
    W(s,((1.8,3.6),(7.3,3.6)),[0.3,0.7],0.9,4.0,5.8)
def refine(s):
    for u in (-3.9,-1.4,1.1,3.2):
        s.column(u,-8.15,0.45,3.35,0.09)
    s.rail(((-4.0,-8.25),(3.3,-8.25)),0.45,1.25,n=12)
    s.steps(((-4.1,-8.4),(3.4,-8.4)),0.86,w=1.8,top=0.45,n=2)
    s.band(-9.5,1.8,-4.9,5.8,6.75,7.0,mat='trim',off=0.08)
    s.band(1.8,7.3,-3.4,3.6,5.95,6.2,mat='trim',off=0.08)
    s.chimney(-9.0,0.45,8.6,11.0,w=1.0)  # west linked chimney
    s.chimney(6.8,0.1,7.4,9.9,w=0.95)  # east tall capped chimney

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"West eave 7.0/ridge 10.4 m (2.5 stories over raised basement), east eave 6.2/ridge 8.8 m, from Photo p.1 proportions; Overture height 5.29 m is below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
