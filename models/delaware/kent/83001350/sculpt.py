#!/usr/bin/env python3
"""Poinsett House (DE 6, Kenton).
Evidence: Text K-1315: mid-18th-c. tenant house, "original core is a 2-bay, one-room-plan brick house, 20 feet by 18 feet", Flemish-bond facade; early-19th-c. log wings west: 24x16 ft and 18x16 ft, asbestos-shingle covered; house faces south; front porch Greek Revival, screened-in; rear porch replaced by 1-story shed wing; west chimney removed. Photo p.1 view from South: white-shingled 2-story log wings left, screened porch and taller brick core right, metal roofs. Photo p.2 view from North: brick rear wall 2 windows below, 1 above, cellar bulkhead.
MATCH: Top candidate chosen: exact name "Poinsett House", polygon-overlap 1.00, score 64.1, dist 30.9 m, area 174.7 m2. L footprint = south row (brick east + log wings west, lengths match 20+24+18 ft) plus north-west rear shed extension.
Frame u at 4 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001350"; NAME="Poinsett House"; GERS="cac535b7-d273-4eb0-8e32-76e08403e323"
ANG=4; EAVE=5.4; TOTAL=8.6
# Stage 5: Flemish-bond brick core in accent slot (flat renders ignore wall texture colour);
# white asbestos-shingle log wings in trim slot; windows in dark roof slot.
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.22, 0.22, 0.24, 1]; ACCENT=[0.52, 0.3, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-75.74245592222222, 39.26313764444445)
FOOTPRINTS=[
 {'gersId': 'cac535b7-d273-4eb0-8e32-76e08403e323', 'version': 1, 'outline': [[-75.742555, 39.2631804], [-75.7425442, 39.2630652], [-75.7422971, 39.2630792], [-75.7423019, 39.2631301], [-75.742444, 39.263122], [-75.7424466, 39.2631494], [-75.742478, 39.2631476], [-75.7424815, 39.2631845], [-75.742555, 39.2631804]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000cd1e680586ef52c05f7935e5afa1434068b51bd885ef52c09c5bd71eaca143409a1ab2cb81ef52c001214894aca143408e10d4df81ef52c0ee0b433faea1434022c7d63384ef52c0d76d50fbada14340b081be3e84ef52c0247b29e1aea14340f8ff71c284ef52c0ad0210d2aea14340a41820d184ef52c035289a07b0a14340cd1e680586ef52c05f7935e5afa14340",-75.74245592222222,39.26313764444445)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-8.2,13.3,-7.6,-1.7,0,0.3,mat='trim'); s.box(-8.2,-1.7,-1.8,5.4,0,0.3,mat='trim')  # L slab, notch left open
    s.walls(7.0,13.2,-7.5,-1.8,0,5.8,mat='accent')  # brick core 20x18 ft, east end
    s.roof_gable(7.0,13.2,-7.5,-1.8,5.8,8.0,axis="u",over=0.3,gable='accent')
    s.walls(-0.5,7.0,-7.5,-1.8,0,5.0,mat='trim')  # 24x16 ft white-shingled log wing
    s.roof_gable(-0.5,7.0,-7.5,-1.8,5.0,6.9,axis="u",over=0.3,gable='trim')
    s.walls(-8.1,-0.5,-7.5,-1.8,0,4.8,mat='trim')  # 18x16 ft log kitchen wing
    s.roof_gable(-8.1,-0.5,-7.5,-1.8,4.8,6.6,axis="u",over=0.3,gable='trim')
    s.walls(-8.2,-1.8,-1.8,5.3,0,3.0,mat='trim')  # rear 1-story shed wing (L extension)
    s.roof_shed_v(-8.2,-1.8,-1.8,5.3,3.5,2.8,over=0.25)

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k,mat="roof") for t in ts]
    # log-wing south front per Photo p.1: 4 regular upper, 3 lower (4th bay behind screened porch)
    W((-8.1,-7.5),(7.0,-7.5),[0.12,0.37,0.62],0.9,0.9,2.4); W((-8.1,-7.5),(7.0,-7.5),[0.12,0.37,0.62,0.87],0.85,3.3,4.5)
    W((7.0,-7.5),(13.2,-7.5),[0.3,0.72],0.95,0.9,2.6); W((7.0,-7.5),(13.2,-7.5),[0.3,0.72],0.9,3.8,5.3)  # brick 2-bay facade behind porch
    W((7.0,-1.8),(13.2,-1.8),[0.3,0.72],0.95,0.9,2.6); W((7.0,-1.8),(13.2,-1.8),[0.5],0.9,3.8,5.3)  # brick north wall, Photo p.2
    W((13.2,-7.5),(13.2,-1.8),[0.5],0.9,1.0,2.5); W((13.2,-7.5),(13.2,-1.8),[0.5],0.85,3.8,5.3)
    W((-8.2,5.3),(-1.8,5.3),[0.3,0.7],0.9,0.9,2.3); W((-8.2,-1.8),(-8.2,5.3),[0.5],0.9,0.9,2.3)

def refine(s):
    s.chimney(7.4,-4.65,6.8,8.6,w=0.8,mat='accent')  # interior gable chimney at brick/log junction (west chimney removed)
    s.chimney(12.8,-4.65,6.8,8.4,w=0.8,mat='accent')
    # screened front porch before brick core + east log wing (Photo p.1)
    s.box(3.5,13.2,-9.0,-7.5,0,0.3,mat='trim'); s.roof_shed_v(3.5,13.2,-9.0,-7.5,2.75,3.25,over=0.15)
    for u in (3.8,6.2,8.6,11.0,12.9): s.column(u,-8.85,0.3,2.75,0.08)
    s.rail(((3.5,-8.9),(13.2,-8.9)),0.3,1.05,n=18)
    s.box(9.2,11.0,-1.8,-0.9,0,0.55,mat='roof')  # cellar bulkhead, Photo p.2

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Log-wing eave 5.0 m, brick core eave 5.8/ridge 8.0 m, chimney 8.6 m from Photos pp.1-2 proportions; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
