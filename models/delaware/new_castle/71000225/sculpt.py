#!/usr/bin/env python3
"""Robinson House (71000225).
Evidence: NPS Text Sec.7 + Photos (front from south, portico, blockhouse from southeast, back north dormers). Eastern end stone, western end frame, all painted white; two-and-one-half stories, dormers both ends; Doric portico on front (south) of frame portion; small square two-storey stone blockhouse at southeast, hip/pyramid roof, joined by enclosed porch/connector; dependency at rear merged in footprint. MATCH: top candidate, exact name Robinson House, score 54.1, dist 10.9m, area 296.8m2. Footprint is merged complex: main rectangle u-3..14.2,v-8..7.5 plus SE blockhouse protrusion u-8..-3,v-2.6..3 (u=NW, v=NE). Anchor unverified.
Frame u at 150.7 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="71000225"; NAME="Robinson House"; GERS="04f6f934-f0d8-428b-994c-bb9e4b3833ca"
ANG=150.7; EAVE=6.2; TOTAL=9.8
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.32, 0.33, 0.35, 1]; ACCENT=[0.12, 0.16, 0.14, 1]; TEXTURE="stucco"
ANCHOR=(-75.4418161, 39.8102757)
FOOTPRINTS=[{'gersId': '04f6f934-f0d8-428b-994c-bb9e4b3833ca', 'version': 2, 'outline': [[-75.4417185, 39.8102604], [-75.441771, 39.8102806], [-75.4417402, 39.8103259], [-75.441915, 39.8104017], [-75.4420022, 39.8102791], [-75.4418273, 39.8102033], [-75.4418032, 39.8102373], [-75.4417514, 39.8102173], [-75.4417185, 39.8102604]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('0103000000010000000900000071e2ab1d45dc52c0379fdf9cb6e743408f54dff945dc52c0a8ca5246b7e743400615b07845dc52c007cd53c2b8e743402827da5548dc52c0b80f2f3ebbe74340a57098c349dc52c0f090bd39b7e74340b8fe02e646dc52c03e4ee2bdb4e7434029d1ed8046dc52c0eabf18dbb5e7434095fda9a745dc52c0a3135333b5e7434071e2ab1d45dc52c0379fdf9cb6e74340',-75.4418161,39.8102757)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage 5: footprint depth split -- main house is only the front ~8.3m;
    # the rear strip is the separate one-storey stone dependency (Sec.7),
    # not part of a 13m-deep main block under one oversized gable.
    s.box(-3.2,14.4,-8.2,2.9,0,0.35,mat='trim'); s.box(-1.7,12.7,2.6,7.7,0,0.35,mat='trim'); s.box(-8.2,-2.8,-2.8,3.2,0,0.35,mat='trim')
    s.walls(-3,14.2,-5.5,2.8,0,6.2)  # main house, stone east (low u) + frame west (high u), painted white
    s.roof_gable(-3,14.2,-5.5,2.8,6.2,8.7,axis='u',over=0.45)
    s.walls(-1.5,12.5,2.8,7.5,0,3.3)  # one-storey rear dependency, recessed at both ends
    s.roof_gable(-1.5,12.5,2.8,7.5,3.3,4.2,axis='u',over=0.25)
    s.box(3.8,14.2,-8.1,-5.4,5.15,5.6,mat='roof')  # Doric portico entablature/roof, front of frame portion
    s.box(3.8,14.2,-8.1,-5.4,0,0.35,mat='trim')  # portico deck
    s.walls(-8,-3,-2.6,3,0,5.6)  # square stone blockhouse, SE protrusion
    s.pyramid(-5.5,0.2,2.9,3.2,5.6,8.7)
    s.walls(-3,1.5,-5.5,-2.4,0,3.1)  # enclosed porch/connector toward blockhouse
    s.roof_shed_v(-3,1.5,-5.5,-2.4,2.9,3.5,over=0.2)

def openings(s):
    for u in (-1,1.5): s.win(((u-1,-5.5),(u+1,-5.5)),0.5,0.95,1.1,3.4); s.win(((u-1,-5.5),(u+1,-5.5)),0.5,0.95,4.0,5.9)
    s.win(((5,-5.5),(7,-5.5)),0.5,1.15,0.15,2.9,'door')
    for u in (8.5,11.5): s.win(((u-1,-5.5),(u+1,-5.5)),0.5,0.95,1.1,3.4); s.win(((u-1,-5.5),(u+1,-5.5)),0.5,0.95,4.0,5.9)
    for u in (0,4,8,11): s.win(((u+1,7.5),(u-1,7.5)),0.5,0.9,1.1,2.9)  # dependency rear, one storey, regular bays
    for u in (-1,3,7,11): s.win(((u+1,2.8),(u-1,2.8)),0.5,0.9,4.1,5.8)  # main rear upper, above dependency roof
    s.win(((-3,-3),(-3,1.5)),0.5,0.9,4.0,5.8); s.win(((14.2,1.5),(14.2,-3)),0.5,0.9,1.2,3.3); s.win(((14.2,1.5),(14.2,-3)),0.5,0.9,4.0,5.8)
    s.win(((-6.5,-2.6),(-4.5,-2.6)),0.5,0.7,1.6,2.8); s.win(((-6.5,-2.6),(-4.5,-2.6)),0.5,0.55,4.1,4.9)
    s.win(((-8,1.5),(-8,-1.5)),0.5,0.7,1.6,2.8); s.win(((-8,1.5),(-8,-1.5)),0.5,0.5,4.3,5.0)  # blockhouse loophole under eaves
    s.win(((-4,3),(-7,3)),0.5,0.5,4.3,5.0)
    for u in (0,6,11): s.dormer(u,-4.6,'S',6.45,w=1.1,h=1.35,depth=1.5)
    for u in (0,9): s.dormer(u,1.9,'N',6.45,w=1.1,h=1.35,depth=1.5)

def refine(s):
    for u in (4.3,6.55,8.8,11.05,13.3): s.column(u,-7.8,0.35,5.15,0.27)  # five Doric columns (portico photo)
    s.band(-3,14.2,-5.5,2.8,5.95,6.2,mat='trim',off=0.1)
    s.chimney(-2.2,-1.35,7.2,9.6,w=0.95); s.chimney(13.4,-1.35,7.2,9.6,w=0.95); s.chimney(-7.2,2.2,6.2,9.0,w=0.8)
    s.steps(((5,-5.5),(7,-5.5)),0.5,w=1.8,top=0.4,n=2)


def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2/ridge 9.4m, blockhouse pyramid 8.7m, chimneys 9.8m from 2.5-storey Photos proportions; Overture height 5.81m below ridge, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
