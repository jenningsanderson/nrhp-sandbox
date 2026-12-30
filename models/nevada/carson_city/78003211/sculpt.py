#!/usr/bin/env python3
"""Lakeview House (U.S. 395 S of E. Lake Blvd., Carson City).
Evidence: Lakeview House (watermaster's house), US 395 S of E Lake Blvd. NPS Text Section 7 + Photos viewed. Frame, white, L-shaped plan long axis N-S, faces E, stone ashlar foundation (skirt N), shiplap + water table, 1/1 double-hung single/paired, covered porch E entry continuing around N end, turned columns, shallow hipped porch roof, scrollwork frieze, railing, wood-shingle gable roofs over wings, boxed eave/frieze, two brick chimneys at ridge.
MATCH: Assumptive flagged: top score 30.6, dist 9.4 m (<=25 m), margin 30.6, ML-only footprint 111 m2 rotated to road; frame u at -53 deg along footprint long axis, porch on +v (NE/E) side.
Frame u at -53 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78003211"; NAME="Lakeview House"; GERS="6fe8f356-0bc0-4526-a6dc-ab926fb56db6"
ANG=-53; EAVE=4.9; TOTAL=7.0
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.3, 0.28, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-119.804603775,39.20810535)
FOOTPRINTS=[
 {'gersId': '6fe8f356-0bc0-4526-a6dc-ab926fb56db6', 'version': 4, 'outline': [[-119.8046316, 39.2081832], [-119.8046929, 39.2081472], [-119.804576, 39.2080275], [-119.8045146, 39.2080635], [-119.8046316, 39.2081832]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000000d589157ff35dc0cfc941bfa59a4340b334a61680f35dc082604491a49a434060c9552c7ef35dc0969526a5a09a4340e409ce2a7df35dc0e3fe23d3a19a434000d589157ff35dc0cfc941bfa59a4340",-119.804603775,39.20810535)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Round 1: footprint lock + massing
    s.box(-7.6,7.6,-4.6,6.6,0,0.7,mat='trim')
    s.walls(-7,7,-4,4,0.7,4.9)  # main L bar (stage 5: lowered eave)
    s.walls(-7,-2.5,4,7.5,0.7,4.9)  # L wing to +v
    s.roof_gable(-7,7,-4,4,4.9,7.0,axis='u',over=0.4)  # split/lowered wing roofs
    s.roof_gable(-7,-2.5,4,7.5,4.9,6.55,axis='v',over=0.4)
    # Round 2: openings / identity features
    for u in (-6,-3,0,3,6):
        s.box(u-0.2,u+0.2,5.4,5.8,0.7,1.05,mat='trim'); s.column(u,5.6,1.05,3.35,0.16)  # turned columns w/ bases
        s.box(u-0.2,u+0.2,5.4,5.8,3.35,3.6,mat='trim')
    s.roof_hip(-7.4,7.4,4.0,6.1,3.6,4.15,1.2,over=0.25)  # shallow hipped porch roof
    for v in (5.0,6.8): s.column(-7.6,v,0.7,3.6,0.16)  # porch wraps N end (-u)
    s.box(-8.25,-6.8,3.9,7.9,3.6,3.88,mat='roof')  # N-end wrap porch roof
    W((-7,4),(7,4),[0.5],1.15,0.8,3.3,'door'); W((-7,4),(7,4),[0.16,0.32,0.68,0.84],0.95,1.4,3.7)
    W((7,-4),(-7,-4),[0.18,0.42,0.66,0.88],0.95,1.4,3.7)
    W((7,-4),(7,4),[0.5],0.95,1.4,3.7); W((-7,4),(-7,-4),[0.5],0.95,1.4,3.7)
    W((-7,7.5),(-2.5,7.5),[0.3,0.7],0.95,1.4,3.7)
    s.rail(((-6.8,5.6),(6.8,5.6)),0.7,1.65,n=20)
    s.steps(((-7.4,6.1),(7.4,6.1)),0.5,w=2.2,top=0.7,n=3)
    # Round 3: materials / refinement (candidate, pending judge)
    s.band(-7,7,-4,4,4.5,4.9,mat='trim',off=0.11)
    s.brackets(((-7,5.85),(7,5.85)),3.55,n=14)  # scrollwork frieze approx
    s.chimney(-3.5,0,6.3,7.9,0.75,mat='accent'); s.chimney(3.5,0,6.3,7.9,0.75,mat='accent')
    # Stage 5: porch deck/frieze/railing wrap, L-junction corner boards
    s.box(-7.4,7.4,4.0,6.1,0.42,0.7,mat='trim'); s.box(-8.2,-7.0,4.0,7.8,0.42,0.7,mat='trim')
    s.seg((-7.4,6.05),(7.4,6.05),3.28,3.58,mat='trim',off=0.06)  # scroll frieze band
    s.rail(((-7.6,7.6),(-7.6,4.2)),0.7,1.65,n=6)
    for u,v in ((-2.5,4.0),(-7.0,7.5)): s.box(u-0.18,u+0.18,v-0.18,v+0.18,0.7,4.9,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.9 m / ridge 7.0 m (stage 5 lowered) (bedrooms up) photo proportion; Overture 6.25 m ML between.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
