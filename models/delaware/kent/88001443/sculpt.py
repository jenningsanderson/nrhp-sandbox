#!/usr/bin/env python3
"""Palmer Home (115 American Ave., Dover).
Evidence: NPS Text Sec.7 + Photos pp.1,3,5 viewed. 1907 eight-bay 2.5-story gable-roofed brick Colonial Revival home for the aged, moulded cornice with returns, paired partially-exterior brick chimneys at each main gable end, exterior chimney on rear wing gable, four pedimented 6/6 dormers on facade, 6/6 sash, Palladian window over main entrance, hip-roofed front porch with Doric columns/square balustrade, pedimented cross gable over entrance, brick water table/belt course/quoins; 1930 two-story flat-roofed south/east addition repeating detail; rear (west/south) 2.5-story wing with screened porch (Photo p.5). MATCH: top candidate, dist 4.1m, 446m2 complex OSM polygon = main block (u-14.1..8.4,v2.2..12.3) + west rear wing (u-13.3..-1.7,v-15.3..2.2); east flat wing modelled u5..8.5. Front porch projects beyond footprint (not in OSM polygon), documented. Anchor unverified.
Frame u at 15 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001443"; NAME='Palmer Home'; GERS="d4aa2aed-133c-41ac-88c7-2ff97bf4a5cd"
ANG=15; EAVE=7.2; TOTAL=10.6
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.18, 0.22, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-75.52497052222222, 39.16388775555556)
FOOTPRINTS=[
 {'gersId': 'd4aa2aed-133c-41ac-88c7-2ff97bf4a5cd', 'version': 2, 'outline': [[-75.5248742, 39.1639124], [-75.5249145, 39.164017], [-75.5251643, 39.1639593], [-75.5250734, 39.1637229], [-75.5249408, 39.1637535], [-75.5249982, 39.1639026], [-75.5249509, 39.1639135], [-75.5249442, 39.1638962], [-75.5248742, 39.1639124]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000e8e0f48997e152c056b4de14fb9443408eacfc3298e152c0787e5182fe944340b661b94a9ce152c002b04b9efc944340f83f76cd9ae152c09b8d3adff494434082154ca198e152c0828debdff59443405edd0c9299e152c05c5da9c2fa9443405ee0a8cb98e152c0bbef181efb94434064ce8eaf98e152c02778f98cfa944340e8e0f48997e152c056b4de14fb944340",-75.52497052222222,39.16388775555556)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-14.2,8.6,2.1,12.4,0,0.35,mat='trim'); s.box(-13.4,-1.6,-15.4,2.3,0,0.35,mat='trim')
    s.walls(-14.1,5.0,2.2,12.3,0,7.2)  # eight-bay main block
    s.roof_gable(-14.1,5.0,2.2,12.3,7.2,10.4,axis="u",over=0.4)
    s.walls(5.0,8.5,0.5,12.3,0,7.4)  # 1930 flat-roofed south/east addition
    s.box(4.9,8.6,0.4,12.4,7.4,7.65,mat='roof')
    s.walls(-13.3,-1.7,-15.3,2.2,0,6.8)  # rear wing
    s.roof_gable(-13.3,-1.7,-15.3,2.2,6.8,9.4,axis="v",over=0.35)
    s.roof_gable(-6.2,-2.8,10.8,12.6,7.2,9.0,axis="v",over=0.25)  # pedimented cross gable over entrance
    s.box(-13.0,4.6,12.3,14.1,0,0.35,mat='trim')  # front porch deck (beyond footprint)
    s.roof_hip(-13.0,4.6,12.2,14.2,3.6,4.5,inset=1.2,over=0.25)
def openings(s):
    bays=[-12.6,-10.2,-7.8,-5.4,-3.0,-0.6,1.8,4.0]
    for u in bays:
        s.win(((u-0.45,12.3),(u+0.45,12.3)),0.5,0.9,1.0,2.7)
        s.win(((u-0.45,12.3),(u+0.45,12.3)),0.5,0.9,4.2,6.0)
    s.win(((-4.9,12.3),(-4.1,12.3)),0.5,1.5,4.0,6.2,"arch")  # Palladian over entrance
    s.win(((-5.1,12.3),(-3.9,12.3)),0.5,1.2,0.35,2.9,"door")
    for u in (6.2,7.6):
        s.win(((u-0.4,12.3),(u+0.4,12.3)),0.5,0.85,1.0,2.7); s.win(((u-0.4,12.3),(u+0.4,12.3)),0.5,0.85,4.2,6.0)
    for v in (2.5,5.5,8.5,11.0):
        s.win(((8.5,v-0.4),(8.5,v+0.4)),0.5,0.85,1.0,2.7); s.win(((8.5,v-0.4),(8.5,v+0.4)),0.5,0.85,4.2,6.0)
    for u in (-11.5,-8.5,-5.5,-2.5,1.0,4.0):  # rear main windows
        s.win(((u+0.45,2.2),(u-0.45,2.2)),0.5,0.9,1.0,2.7); s.win(((u+0.45,2.2),(u-0.45,2.2)),0.5,0.9,4.2,6.0)
    for v in (-12.5,-9.0,-5.5,-2.0):  # rear wing sides
        s.win(((-13.3,v+0.4),(-13.3,v-0.4)),0.5,0.85,1.0,2.6); s.win(((-13.3,v+0.4),(-13.3,v-0.4)),0.5,0.85,4.0,5.8)
        s.win(((-1.7,v-0.4),(-1.7,v+0.4)),0.5,0.85,1.0,2.6); s.win(((-1.7,v-0.4),(-1.7,v+0.4)),0.5,0.85,4.0,5.8)
    for u in (-9.5,-7.5,-5.5):  # rear wing south gable end, round-arch attic
        s.win(((u+0.4,-15.3),(u-0.4,-15.3)),0.5,0.85,1.0,2.6); s.win(((u+0.4,-15.3),(u-0.4,-15.3)),0.5,0.85,4.0,5.8)
    s.win(((-8.0,-15.3),(-7.0,-15.3)),0.5,0.8,7.0,8.3,"arch")
    s.win(((-14.1,6.2),(-14.1,8.2)),0.5,1.1,1.0,2.7,"arch"); s.win(((-14.1,6.2),(-14.1,8.2)),0.5,1.1,4.2,6.0,"arch")
    s.win(((-14.1,6.7),(-14.1,7.7)),0.5,0.7,7.6,8.8,"arch")
def refine(s):
    for u in (-11.4,-7.8,-1.8,2.8): s.dormer(u,11.3,'N',7.5,w=1.3,h=1.7,depth=1.6)
    # paired partially-exterior chimneys flanking the central double windows
    # at each main gable end (Text Sec.7; Photos pp.1,3), full height
    for u in (-14.05,4.95):
        for v in (4.7,9.8): s.chimney(u,v,0,10.6,w=0.95)
    s.chimney(-7.5,-15.0,6.0,9.9,w=1.0)  # rear wing gable chimney
    for u in (-12.6,-10.2,-7.8,-5.4,-3.0,-0.6,1.8,4.2): s.column(u,13.9,0.35,3.6,0.13)
    s.rail(((-13.0,14.0),(-5.6,14.0)),0.35,1.15,n=18); s.rail(((-3.4,14.0),(4.6,14.0)),0.35,1.15,n=18)
    s.steps(((-5.4,14.1),(-3.6,14.1)),0.5,w=1.8,top=0.35,n=2)
    s.band(-14.1,8.5,0.5,12.3,3.55,3.8,mat='trim',off=0.07)  # belt course
    s.band(-14.1,5.0,2.2,12.3,6.95,7.2,mat='trim',off=0.09)
    s.band(-13.3,-1.7,-15.3,2.2,3.4,3.62,mat='trim',off=0.07)
    # screened rear porch, Photo p.5: low knee wall, slender posts/mullions and
    # segmented screen panels under a flat roof -- not a solid block
    s.box(-3.2,-0.8,-13.5,-9.5,0,0.8,mat='trim')  # knee wall
    s.box(-3.35,-0.65,-13.65,-9.35,2.75,2.95,mat='roof')  # porch roof slab
    for u in (-3.15,-2.0,-0.85):  # posts, south/north faces
        for v in (-13.45,-9.55): s.box(u-0.07,u+0.07,v-0.07,v+0.07,0.8,2.75,mat='trim')
    for v in (-12.2,-10.8):  # posts, east face
        s.box(-0.92,-0.78,v-0.07,v+0.07,0.8,2.75,mat='trim')
    for v0,v1 in ((-13.4,-12.25),(-12.15,-10.85),(-10.75,-9.6)):  # east screen panels
        s.box(-0.88,-0.82,v0,v1,0.85,2.7,mat='accent')
    for u0,u1 in ((-3.1,-2.05),(-1.95,-0.9)):  # south/north screen panels
        s.box(u0,u1,-13.52,-13.46,0.85,2.7,mat='accent')
        s.box(u0,u1,-9.54,-9.48,0.85,2.7,mat='accent')
    s.band(-14.1,8.5,0.5,12.3,0.35,0.68,mat='wall',off=0.1)  # brick water table
    for u,v,su,sv in ((-14.1,12.3,1,-1),(-14.1,2.2,1,1),(8.5,12.3,-1,-1),(8.5,0.5,-1,1)):  # brick quoins, alternating long/short
        for i in range(7):
            h0=0.7+i*0.95; a,b=(0.58,0.34) if i%2==0 else (0.34,0.58)
            s.box(min(u,u+su*a),max(u,u+su*a),v-0.07,v+0.07,h0,h0+0.48,mat='wall')
            s.box(u-0.07,u+0.07,min(v,v+sv*b),max(v,v+sv*b),h0,h0+0.48,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2/ridge 10.4m main (2.5 story, Photos pp.1,3), flat east wing 7.4m, rear wing eave 6.8/ridge 9.4m, chimneys 10.6m; Overture height 5.99m below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
