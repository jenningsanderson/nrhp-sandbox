#!/usr/bin/env python3
"""Bargen, Isaac, House (86001285), 1215 Mountain Lake Rd., Mountain Lake.
Evidence read/viewed: NPS nomination Text (Section 7/description) + Photos PDF, cache-mn3.
1888 Queen Anne-inspired pattern-book farmhouse facing south, irregular massing, intersecting offset gabled roof, prominent corner tower, clapboards, diamond-pattern shingles in gables, wide frieze, cut-stone foundation, painted cedar-shingle roof (green, per shed-roof note); projecting gabled front entrance with returned eaves and Eastlake spool work between porch posts, 1/1 double-hung windows, tower wood panels/cross pieces above second-floor window and small eave brackets, shallow rectangular bays south and east (hipped and mansard roofs), early lean-to shed at east back door with green metal roof. Photo 1 viewed: white house, steep tower roof centre-left, gable+bay left, entrance porch centre, lower wing right.
MATCH: Chosen score 39.2, dist 0.8 m, area 154.2 m2, 13.1x12.9 m stepped plan; margin 26.9 over 12.3. Score just above 34 threshold, nearest by far; identity confidence moderate-high.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86001285"; NAME="Bargen, Isaac, House"; GERS="24d21fb5-8b55-4e57-9619-f0118593682a"
ANG=0.0; EAVE=6.3; TOTAL=10.8
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.3, 0.42, 0.34, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-94.92477096,43.93502747)
FOOTPRINTS=[
 {'gersId': '24d21fb5-8b55-4e57-9619-f0118593682a', 'version': 4, 'outline': [[-94.9248256, 43.9349723], [-94.9246621, 43.9349755], [-94.9246664, 43.9350894], [-94.924795, 43.9350869], [-94.9247936, 43.9350483], [-94.9248284, 43.9350476], [-94.9248256, 43.9349723]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000003ba0b65730bb57c03c951d2cadf7454072d6f1a92dbb57c0d787f546adf7454072edfabb2dbb57c00beb6b02b1f7454047205ed72fbb57c0823573edb0f7454035e37ed12fbb57c01757a6a9aff745405e1a756330bb57c0051ac7a3aff745403ba0b65730bb57c03c951d2cadf74540",-94.92477096,43.93502747)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # STAGE1
    s.walls(-4.6,5.5,-6.1,6.5,0,6.3)  # main two-story block (notch NW simplified)
    s.roof_gable(-1.5,5.5,-6.1,6.5,6.3,8.7,axis='u',over=0.4)  # intersecting gable, ridge E-W
    s.walls(-4.6,-0.8,-6.1,2.2,0,6.3)  # west front gable block
    s.roof_gable(-4.6,-0.8,-6.1,2.2,6.3,8.9,axis='v',over=0.4)
    s.walls(-0.8,1.8,-6.4,-3.6,0,7.8)  # corner tower
    s.pyramid(0.5,-5.0,1.55,1.65,7.8,10.8,mat='roof')  # steep tower roof
    s.walls(5.5,8.7,-5.7,1.0,0,3.4)  # lower east wing / lean-to side
    s.roof_shed_u(5.5,8.7,-5.7,1.0,4.4,3.4)
    # STAGE2
    F=((-4.6,-6.1),(5.5,-6.1))
    s.win(F,0.16,1.05,1.1,3.1); s.win(F,0.16,1.05,4.1,6.0)
    s.win((( -0.8,-6.4),(1.8,-6.4)),0.5,1.0,1.2,3.2); s.win(((-0.8,-6.4),(1.8,-6.4)),0.5,1.0,4.2,6.4)
    s.win(F,0.78,1.05,1.1,3.1); s.win(F,0.78,1.05,4.1,6.0)
    for t in (0.2,0.5,0.8):
        s.win(((5.5,-6.1),(5.5,6.5)),t,1.0,1.1,3.1); s.win(((5.5,-6.1),(5.5,6.5)),t,1.0,4.1,6.0)
        s.win(((-4.6,2.2),(-4.6,-6.1)),t,1.0,1.1,3.1)
    s.win(((5.5,-5.7),(8.7,-5.7)),0.5,1.0,1.0,2.8)
    # STAGE3
    s.box(2.2,4.4,-7.6,-6.0,0.35,3.3,mat='wall')  # projecting entrance porch
    s.roof_gable(2.2,4.4,-7.6,-6.0,3.3,4.5,axis='v',over=0.25)
    s.win(((2.2,-7.6),(4.4,-7.6)),0.5,1.15,0.35,2.75,'door')
    for u in (2.35,4.25): s.column(u,-7.45,0.35,3.3,0.09,mat='trim')  # Eastlake porch posts
    s.box(-4.3,-1.1,-6.85,-6.05,0.5,3.5,mat='wall')  # south bay
    s.roof_hip(-4.3,-1.1,-6.85,-6.05,3.5,4.3,0.7,over=0.15)
    s.win(((-4.3,-6.85),(-1.1,-6.85)),0.5,1.6,1.0,3.1)
    s.box(-0.7,1.7,-6.55,-6.38,6.55,7.55,mat='trim')  # tower cross-panel band
    s.box(0.35,0.65,-6.62,-6.36,6.55,7.55,mat='accent')
    s.band(-4.6,5.5,-6.1,6.5,0,0.55,mat='trim',off=0.09)  # cut-stone foundation
    s.band(-4.6,5.5,-6.1,6.5,5.85,6.3,mat='trim',off=0.08)  # wide frieze
    s.steps(((2.2,-7.6),(4.4,-7.6)),0.5,w=1.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3m/total 10.8m from nomination description + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
