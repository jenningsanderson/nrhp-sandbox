#!/usr/bin/env python3
"""James McColley House (414 NW Front St. (nomination: 500-502 NW Front St.), Milford).
Evidence: Text K-193: 500-502 NW Front St, SW corner Front/Maple, lot 77 ft on Front x 112 ft Maple; "2-story, 5-bay building with double center entrances", west section brick (center passage + 2 bays), remainder frame, gable roof both halves with center cross gable pierced by lancet window, interior gable-end chimneys (west massive corbelled, east smaller), box cornice partial returns paired brackets, 2/2 sash no shutters, porch middle 3 bays tin roof turned posts sawn brackets spindle balustrade, two rear gable wings each central chimney, 1-story enclosed porch central yard. Photo p.1: white 5-bay facade, cross gable lancet, porch middle bays screened at east, both chimneys, neighbor house close east.
MATCH: REASSIGNED: top candidate 105.1 m2 dist 3.6 m north-east is too small for 5-bay house + rear wings and sits toward Maple Ave corner/neighbor; east 231 m2 candidate likewise across/neighbor. Chosen 2nd candidate 288.8 m2, score 29.5, dist 10.5 m, west of NRHP point on SW-corner lot, rectangle 23.2x12.5 m = ML merge of main block + rear wings + porch (and possibly east neighbor strip). Model occupies west/central part; east strip left unmodelled.
Frame u at -11 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001354"; NAME="James McColley House"; GERS="af97acef-3b8f-40e4-8e1a-ea693a1217c6"
ANG=-11; EAVE=6.0; TOTAL=9.6
WALL=[0.91, 0.89, 0.85, 1]; ROOF=[0.34, 0.33, 0.33, 1]; ACCENT=[0.16, 0.17, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-75.43505632, 38.912855359999995)
FOOTPRINTS=[
 {'gersId': 'af97acef-3b8f-40e4-8e1a-ea693a1217c6', 'version': 4, 'outline': [[-75.4349397, 38.9128829], [-75.4352026, 38.9129243], [-75.4352312, 38.912814], [-75.4349684, 38.9127727], [-75.4349397, 38.9128829]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000dace520dd6db52c0f049cc58d97443409688015cdadb52c0a21c16b4da744340ba8cf6d3dadb52c05caad216d7744340c832b385d6db52c03f975fbcd5744340dace520dd6db52c0f049cc58d9744340",-75.43505632,38.912855359999995)
T,_th=uv_transform(ANG)

def massing(s):
    # stage-5: tight foundation plinths under modelled volumes only; east merged strip (neighbour, photo) left unmodelled, no slab into it
    s.box(-12.6,4.6,-1.1,5.2,0,0.35,mat='roof'); s.box(-10.6,-4.4,-7.6,-0.9,0,0.35,mat='roof'); s.box(-0.6,4.6,-7.6,-0.9,0,0.35,mat='roof')
    s.walls(-12.5,4.5,-1.0,5.1,0,6.0)  # main 5-bay block, facade north v=5.1 (west brick / east frame, one palette)
    s.roof_gable(-12.5,4.5,-1.0,5.1,6.0,8.8,axis="u",over=0.35)
    s.walls(-10.5,-4.5,-7.5,-1.0,0,4.2); s.roof_gable(-10.5,-4.5,-7.5,-1.0,4.2,6.4,axis="v",over=0.3)  # west rear wing
    s.walls(-0.5,4.5,-7.5,-1.0,0,4.2); s.roof_gable(-0.5,4.5,-7.5,-1.0,4.2,6.4,axis="v",over=0.3)  # east rear wing
    s.walls(-4.5,-0.5,-5.5,-1.0,0,2.9); s.roof_shed_v(-4.5,-0.5,-5.5,-1.0,2.6,3.2)  # enclosed porch, central yard

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-12.5,5.1),(4.5,5.1),[0.12,0.88],0.95,0.9,2.8); W((-12.5,5.1),(4.5,5.1),[0.12,0.31,0.5,0.69,0.88],0.9,3.9,5.5)  # 5-bay facade
    W((-12.5,5.1),(4.5,5.1),[0.43,0.57],1.05,0.35,2.8,"door")  # double center entrances
    W((-12.5,5.1),(-12.5,-1.0),[0.35,0.75],0.85,0.9,2.7); W((-12.5,5.1),(-12.5,-1.0),[0.35,0.75],0.85,3.9,5.5)
    W((4.5,-1.0),(4.5,5.1),[0.4,0.75],0.85,0.9,2.7); W((4.5,-1.0),(4.5,5.1),[0.55],0.85,3.9,5.5)
    W((-10.5,-7.5),(-4.5,-7.5),[0.3,0.7],0.9,0.9,2.5); W((-0.5,-7.5),(4.5,-7.5),[0.3,0.7],0.9,0.9,2.5)
    W((-4.5,-5.5),(-0.5,-5.5),[0.5],1.3,0.9,2.4)

def refine(s):
    s.band(-12.5,4.5,-1.0,5.1,5.7,6.0,mat='trim',off=0.09)  # box cornice
    s.brackets(((-12.5,5.1),(4.5,5.1)),5.7,n=14)  # paired decorative brackets
    # center cross gable with lancet window (front slope)
    s.dormer(-4.0,5.1,"N",5.9,w=2.6,h=2.2,depth=3.2)
    s.chimney(-12.0,2.05,7.6,9.6,w=1.05,mat='roof'); s.chimney(4.0,2.05,7.6,9.3,w=0.8,mat='roof')  # dark brick, west massive corbelled / east smaller (photo)
    s.chimney(-7.5,-4.25,5.4,7.0,w=0.7,mat='roof'); s.chimney(2.0,-4.25,5.4,7.0,w=0.7,mat='roof')  # rear wing brick chimneys
    s.box(-12.5,-4.0,5.08,5.16,0.35,5.7,mat='trim')  # west brick section facade (whitewashed, text) vs frame east; seam at centre passage
    s.win(((-5.3,5.18),(-2.7,5.18)),0.5,0.7,6.55,8.05,"gothic")  # cross-gable lancet (photo/text)
    # porch over middle three bays: tin roof, turned posts, spindle balustrade
    s.box(-8.2,0.2,5.1,7.0,0,0.4,mat='trim'); s.roof_shed_v(-8.2,0.2,5.1,7.0,3.45,3.05,over=0.15)
    for u in (-7.9,-5.8,-3.7,-1.6,0.0): s.column(u,6.85,0.4,3.05,0.09)
    s.rail(((-8.2,6.95),(0.2,6.95)),0.4,1.15,n=16)
    for u in (-2.65,-0.8): s.win(((-8.2,6.92),(0.2,6.92)),(u+8.2)/8.4,1.85,1.15,3.0)  # screened east porch section above rail (photo)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0/ridge 8.8 m, chimneys 9.6 m from Photo p.1; Overture height 5.85 m near eave, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
