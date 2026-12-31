#!/usr/bin/env python3
"""Mordington (S of Frederica on Canterbury Rd., Frederica).
Evidence: NPS Text Sec.7 + Photos p.1 (south front + east wing), p.3 (brick smokehouse, not modelled). 'two-and-a-half-story brick house block is extended by a lower frame and brick wing to the east... Flemish-bond brick... Wooden keystones in splayed brick lintels surmount each of the twelve-over-twelve windows. A three-brick-wide belt course surrounds the house... denticulated box cornice... west chimney enclosed within the brick wall... other end chimney, partially exposed'. Three-bay double-pile main block, oriented south.
MATCH: Top candidate accepted: dist 0.1 m, score 39.9, 99.9 m2 rectangle 10.2x9.8 m = main block only. Stage-5: rebuilt 50-ft east wing modelled at documented scale east of the footprint (footprint problem: wing excluded); smokehouse not modelled. Identity confident by point proximity + double-pile size; no Overture name.
Frame u at 21.6 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="73000494"; NAME="Mordington"; GERS="20d69d9f-9051-46eb-b106-ce055a49569c"
ANG=21.6; EAVE=6.2; TOTAL=10.2
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.15, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-75.49380232499999, 38.96866075)
FOOTPRINTS=[
 {'gersId': '20d69d9f-9051-46eb-b106-ce055a49569c', 'version': 4, 'outline': [[-75.4938779, 38.9686853], [-75.4938356, 38.9686025], [-75.4937267, 38.9686362], [-75.4937691, 38.968719], [-75.4938779, 38.9686853]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000e62d0db29bdf52c0d7ce41e1fd7b43406fe6a1009bdf52c07429ae2afb7b43405e6adf3799df52c0615c6045fc7b43409f11b6e999df52c0c501f4fbfe7b4340e62d0db29bdf52c0d7ce41e1fd7b4340",-75.49380232499999,38.96866075)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-5.05,5.05,-4.9,4.9,0,6.2)  # 2.5-story double-pile brick main block
    s.roof_gable(-5.05,5.05,-4.9,4.9,6.2,9.4,axis="u",over=0.35)  # steep shingle gable, ridge E-W
    # Stage-5: documented rebuilt east wing, 50 ft = 15.2 m (Sec.7),
    # lower frame wing (light siding, Photo p.1) extending east beyond
    # the too-small main-block-only footprint; dormered steep roof.
    s.walls(5.05,20.3,-4.3,2.7,0,3.4,mat='trim')
    s.roof_gable(5.05,20.3,-4.3,2.7,3.4,6.0,axis="u",over=0.3)
    for u in (8.6,12.7,16.8): s.dormer(u,-3.9,"S",3.55,w=1.05,h=1.35,depth=1.5)
    # awning porch along the wing's south face near the main block (p.1)
    s.roof_shed_v(5.3,13.2,-5.7,-4.3,2.85,3.3,over=0.12)
    for u in (5.6,8.2,10.8,13.0): s.column(u,-5.45,0,2.85,0.09)

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-5.05,-4.9),(5.05,-4.9),[0.163,0.5],1.1,1.0,2.9)  # south front ground 12/12, west+center bays
    W((-5.05,-4.9),(5.05,-4.9),[0.837],1.2,0.15,3.1,"door")  # front door, east bay (Photo p.1, beside wing)
    W((-5.05,-4.9),(5.05,-4.9),[0.837],1.2,3.15,3.75,"arch")  # fanlight over door
    W((-5.05,-4.9),(5.05,-4.9),[0.163,0.5,0.837],1.1,3.9,5.7)  # south upper three bays
    W((5.05,4.9),(-5.05,4.9),[0.163,0.837],1.1,1.0,2.9)  # north ground flanking
    W((5.05,4.9),(-5.05,4.9),[0.5],1.15,0.15,3.0,"door")  # north doorway (second main doorway)
    W((5.05,4.9),(-5.05,4.9),[0.163,0.5,0.837],1.1,3.9,5.7)  # north upper
    W((5.05,-4.9),(5.05,4.9),[0.28,0.72],0.8,6.7,7.9)  # east gable attic, flanking chimney
    W((-5.05,4.9),(-5.05,-4.9),[0.28,0.72],0.8,6.7,7.9)  # west gable attic
    # east wing openings, regular rhythm (Photo p.1 south face)
    for u in (7.2,10.6,14.6,18.4):
        s.win(((u-0.5,-4.3),(u+0.5,-4.3)),0.5,0.95,1.0,2.75)
    s.win(((8.4,-4.3),(9.5,-4.3)),0.5,1.0,0.15,2.7,"door")  # wing south door under awning
    for u in (8.6,12.7,16.8):
        s.win(((u+0.5,2.7),(u-0.5,2.7)),0.5,0.95,1.0,2.75)  # wing north windows
    s.win(((20.3,-1.3),(20.3,-0.3)),0.5,0.85,1.0,2.7)  # wing east gable ground
    s.win(((20.3,-1.2),(20.3,-0.4)),0.5,0.7,4.1,5.1)  # wing east attic

def refine(s):
    s.band(-5.05,5.05,-4.9,4.9,3.55,3.78,mat='trim',off=0.08)  # three-brick belt course
    s.band(-5.05,5.05,-4.9,4.9,5.92,6.2,mat='trim',off=0.1)  # denticulated box cornice
    s.chimney(-4.65,0,6.0,10.2,w=1.15)  # west chimney enclosed in wall
    s.chimney(4.8,0,6.0,10.2,w=1.15)  # east end chimney, partially exposed
    s.roof_gable(2.45,4.35,-5.55,-4.85,3.8,4.45,axis="v",over=0.12)  # pedimented door surround (Photo p.1)
    s.steps(((-5.05,-4.9),(5.05,-4.9)),0.837,w=1.8,top=0.3,n=2)
    # wooden keystones in splayed lintels (Sec.7) + white shutters (p.1),
    # south front, regular across all three bays / both floors
    for u in (-3.4,0.0,3.4):
        for h0,h1 in ((1.0,2.9),(3.9,5.7)):
            if u>3 and h0<2: continue  # east-bay ground is the door
            s.box(u-0.72,u+0.72,-5.02,-4.9,h1+0.04,h1+0.3,mat='trim')
            s.box(u-0.11,u+0.11,-5.06,-4.9,h1+0.04,h1+0.42,mat='trim')
            s.box(u-0.95,u-0.62,-5.0,-4.9,h0,h1,mat='trim'); s.box(u+0.62,u+0.95,-5.0,-4.9,h0,h1,mat='trim')
    s.band(5.05,20.3,-4.3,2.7,3.18,3.4,mat='trim',off=0.07)  # wing eave band


def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2 m (2.5 stories), ridge 9.4 m, chimney top 10.2 m from Photo p.1 proportions; Overture height 5.15 m is below eave+roof, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
