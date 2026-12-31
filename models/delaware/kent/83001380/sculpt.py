#!/usr/bin/env python3
"""Mill House (414 NW Front St., Milford).
Evidence: Text K-170: late-18th-c. Georgian brick house, frame rear wing; original block side-hall 3-bay double-pile 2-story, tin gable roof, Flemish-bond facade/common-bond sides, T-shaped gable-end chimney, stone lintels with rusticated wooden keystones, recessed front door with transom, porch/bench recent, rear wing frame full 2 stories, weatherboard under asbestos siding. Photo: 3-bay brick facade, door right, chimney left gable, small porch.
MATCH: REASSIGNED/combined: top candidate e261ec76 (score 35.3, dist 4.7 m, 46.4 m2) is only the frame rear wing (u -12.8..-5.3, v 2.7..9.1 in facade frame); second candidate 4e7aecdc (score 29.8, dist 10.2 m, 120.3 m2) contains the brick main block (v 2.3..9.3 portion, aligned with rear wing) merged with the SE neighbour (v -7.8..2.3, NOT modelled). Both GERS in FOOTPRINTS; identity medium-high by alignment, 31.5 ft lot frontage, and form.
Footprint problem: main footprint merged with SE neighbour; only NW main portion modelled; rear wing is separate ML footprint with small gap. Anchor = primary footprint ring vertex-mean, unverified, never the NRHP point.
Frame u at 30 deg from east, v 90 deg CCW. No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="83001380"; NAME='Mill House'; GERS="4e7aecdc-5035-4a7a-8ed8-82f81d175454"
ANG=30; EAVE=6.0; TOTAL=8.6
WALL=[0.55, 0.33, 0.27, 1]; ROOF=[0.42, 0.44, 0.47, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"  # dark glazing; pale shutters/lintels are trim
ANCHOR=(-75.43411564285714, 38.9131512)
FOOTPRINTS=[
 {'gersId': '4e7aecdc-5035-4a7a-8ed8-82f81d175454', 'version': 4, 'outline': [[-75.4340285, 38.91311], [-75.434129, 38.9132425], [-75.4342135, 38.9132037], [-75.4341724, 38.9131495], [-75.4341485, 38.9131605], [-75.4340891, 38.9130822], [-75.4340285, 38.91311]]},
 {'gersId': 'e261ec76-a2fa-4b52-9391-48c34e4f3c7d', 'version': 4, 'outline': [[-75.4342956, 38.9131649], [-75.4342603, 38.9131155], [-75.4341854, 38.9131478], [-75.4342208, 38.9131973], [-75.4342956, 38.9131649]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000000b42791fc7db52c046d3d9c9e0744340b14f00c5c8db52c09d685721e5744340d47e6b27cadb52c0080bdddbe3744340dab4087bc9db52c0ec6d3315e2744340e146ca16c9db52c0dfbf7971e27443403403a61dc8db52c0a5c7a5e0df7443400b42791fc7db52c046d3d9c9e0744340',-75.43411564285714,38.9131512)
T,_th=uv_transform(ANG)

def massing(s):
    # u = depth toward NW Front St (+u facade), v = width, NW at +v
    s.box(-4.5,4.1,2.2,9.4,0,0.35,mat='trim')
    s.walls(-4.4,4.0,2.3,9.3,0,6.0)  # brick main block, NW portion of merged footprint only
    s.roof_gable(-4.4,4.0,2.3,9.3,6.0,8.6,axis="v",over=0.35)  # tin gable, ridge along facade
    # frame rear wing, full 2 stories: pale weatherboard/asbestos (trim, not brick),
    # extended east across the ML-footprint gap to abut the main block rear wall
    s.walls(-12.8,-4.35,2.7,9.1,0,5.4,mat='trim')
    s.roof_gable(-12.8,-4.35,2.7,9.1,5.4,6.9,axis="u",over=0.3,gable="trim")
def openings(s):
    # facade (+u): 3 bays, recessed door at SE bay (v low), keystoned windows
    s.win(((4.0,9.3),(4.0,2.3)),0.18,1.0,0.9,2.9); s.win(((4.0,9.3),(4.0,2.3)),0.5,1.0,0.9,2.9)
    s.win(((4.0,9.3),(4.0,2.3)),0.84,1.1,0.15,2.8,"door")
    for t in (0.18,0.5,0.84): s.win(((4.0,9.3),(4.0,2.3)),t,1.0,3.8,5.6)
    # NW gable side: single window column near facade (photo), not an invented grid
    s.win(((1.9,9.3),(2.8,9.3)),0.5,0.75,1.0,2.8); s.win(((1.9,9.3),(2.8,9.3)),0.5,0.75,3.8,5.6)
    for u in (-11.5,-8.8,-6.2):  # rear wing sides
        s.win(((u,9.1),(u+0.9,9.1)),0.5,0.9,1.0,2.7); s.win(((u,9.1),(u+0.9,9.1)),0.5,0.9,3.6,5.1)
        s.win(((u,2.7),(u+0.9,2.7)),0.5,0.9,1.0,2.7)
    s.win(((-12.8,9.1),(-12.8,2.7)),0.5,0.95,0.15,2.5,"door")
    for u in (-11.05,-8.35,-5.75):  # dark glazing panels on pale frame wing
        s.box(u-0.4,u+0.4,2.56,2.7,1.0,2.7,mat='accent')
        s.box(u-0.4,u+0.4,9.1,9.24,1.0,2.7,mat='accent'); s.box(u-0.4,u+0.4,9.1,9.24,3.6,5.1,mat='accent')
def refine(s):
    # pale shutters + stone lintels with rusticated keystones on facade (photo/text)
    for v,h0,h1 in ((8.04,0.9,2.9),(5.8,0.9,2.9),(8.04,3.8,5.6),(5.8,3.8,5.6),(3.42,3.8,5.6)):
        for a,b in ((v-0.92,v-0.58),(v+0.58,v+0.92)): s.box(4.0,4.12,a,b,h0,h1,mat='trim')
        s.box(4.0,4.15,v-0.68,v+0.68,h1+0.04,h1+0.27,mat='trim')  # lintel
        s.box(4.0,4.2,v-0.12,v+0.12,h1-0.02,h1+0.42,mat='trim')  # keystone
    s.box(4.0,4.13,2.92,3.92,2.92,3.32,mat='accent')  # door transom panel
    s.box(4.0,4.16,2.86,3.98,3.32,3.46,mat='trim')
    # T-shaped gable-end chimney, NW end: stem into block + cross-bar on gable face
    s.box(-0.75,0.35,8.8,9.45,5.6,9.6,mat='wall'); s.box(-1.05,0.65,9.3,9.78,5.6,9.6,mat='wall')
    s.box(-1.14,0.74,9.24,9.86,9.42,9.6,mat='trim')
    s.box(4.0,5.1,2.6,4.6,0,0.35,mat='trim'); s.roof_shed_u(3.95,5.25,2.5,4.7,3.3,2.95,over=0.05)  # small recent porch at door
    s.column(5.0,2.75,0.35,2.95,0.08); s.column(5.0,4.45,0.35,2.95,0.08)
    s.band(-4.4,4.0,2.3,9.3,5.7,6.0,mat='trim',off=0.08)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0/ridge 8.6 m; Overture heights 5.98/6.16 m support eave, ridge from photo.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
