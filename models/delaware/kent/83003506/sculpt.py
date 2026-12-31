#!/usr/bin/env python3
"""Short's Landing Hotel Complex (NE of Smyrna, Smyrna).
Short's Landing Hotel Complex (NE of Smyrna, Duck Creek), c.1780 brick hotel modelled; complex also has c.1800 frame mansion house, factory and outbuildings, NOT modelled. Evidence: NPS Text Sec.7+continuation + Photos 1,3,5,7,9 viewed (hotel Photo 1; mansion Photos 7,9; well house Photo 5). Hotel: 5-bay 2-story center-hall single-pile brick, Flemish-bond facade with wide belt course, 5-course common bond elsewhere, narrow 2/2 replacement sash retaining original width, modern replacement porches wrapping front and gable end (Photo 1), short 2-story rear kitchen wing added later, interior end chimneys. MATCH: top candidate chosen, exact Overture name 'Short\'s Landing Hotel', score 51.0, dist 146.0 m to tract point, polygon-overlap 1.00, area 199.2 m2. Unnamed 231.4 m2 candidate is the frame mansion house and 159.3 m2 an outbuilding, rejected by name/form. Anchor unverified.
Frame u at 13.4 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83003506"; NAME="Short's Landing Hotel Complex"; GERS="f3cd1158-f3de-4dcb-a505-352fa0fd9a49"
ANG=13.4; EAVE=6.0; TOTAL=9.7
WALL=[0.5,0.29,0.23,1]; ROOF=[0.3,0.29,0.29,1]; ACCENT=[0.14,0.16,0.19,1]; TEXTURE="brick"
ANCHOR=(-75.53663586, 39.34696745)
FOOTPRINTS=[
 {'gersId': 'f3cd1158-f3de-4dcb-a505-352fa0fd9a49', 'version': 2, 'outline': [[-75.536743, 39.3469803], [-75.5367242, 39.3469181], [-75.5366679, 39.3469222], [-75.5366572, 39.3468911], [-75.5365096, 39.3469181], [-75.5365342, 39.3470073], [-75.5365847, 39.346999], [-75.5365913, 39.3470302], [-75.5366786, 39.3470155], [-75.5366679, 39.3469927], [-75.536743, 39.3469803]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000d8d64fff59e252c09a6db8d969ac4340317e75b059e252c0fbf1f2cf67ac434008d451c458e252c0d1a057f267ac43406dca709758e252c001e374ed66ac43405d7f5c2c56e252c0fbf1f2cf67ac4340e08b8a9356e252c0947c36bc6aac43402d825a6757e252c0525f96766aac43405c34098357e252c0b7dc4f7c6bac4340a3dd32f158e252c040daff006bac434008d451c458e252c0b239bd416aac4340d8d64fff59e252c09a6db8d969ac4340",-75.53663586,39.34696745)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage-5 re-derivation: main block is the central single-pile band of the
    # outline (13.5 x 6.0 m, 5-bay facade south); the short rear kitchen wing
    # sits BEHIND it on the north strip; the south/east strips are the wrap
    # porch (front + east gable end, Photo 1), not a front wing.
    s.box(-8.6,5.1,-3.7,2.5,0,0.3,mat='trim'); s.box(-1.9,5.1,2.4,5.9,0,0.3,mat='trim')
    s.box(-8.6,9.4,-7.7,-3.6,0,0.25,mat='trim'); s.box(5.0,9.4,-3.6,2.3,0,0.25,mat='trim')  # porch/residual outline slab, no volume
    s.walls(-8.5,5.0,-3.6,2.4,0,6.0)  # brick hotel main block, single-pile, facade south
    s.roof_gable(-8.5,5.0,-3.6,2.4,6.0,9.1,axis="u",over=0.35)
    s.walls(-1.8,5.0,2.4,5.8,0,4.8)  # short 2-story REAR kitchen wing (north strip, behind facade)
    s.roof_gable(-1.8,5.0,2.4,5.8,4.8,6.8,axis="u",over=0.3)
    s.box(-8.5,7.0,-5.6,-3.6,0,0.45,mat='trim')  # wrap porch deck, front
    s.roof_shed_v(-8.5,7.0,-5.6,-3.5,3.15,3.75,over=0.15)
    s.box(5.0,7.0,-3.6,2.4,0,0.45,mat='trim')  # wrap porch deck, east gable end
    s.roof_shed_u(5.0,7.0,-5.6,2.4,3.75,3.15,over=0.15)
def openings(s):
    W=lambda seg,ts,w,h0,h1,k="rect": [s.win(seg,t,w,h0,h1,k) for t in ts]
    seg=((-8.5,-3.6),(5.0,-3.6))  # 5-bay south facade
    W(seg,[0.5],1.1,0.15,2.65,"door")
    W(seg,[0.12,0.31,0.69,0.88],0.78,0.9,2.9); W(seg,[0.12,0.31,0.5,0.69,0.88],0.78,3.8,5.6)  # narrow 2/2
    W(((5.0,-3.6),(5.0,2.4)),[0.5],0.95,0.15,2.5,"door")  # east gable door under wrap porch (Photo 1)
    W(((5.0,-3.6),(5.0,2.4)),[0.5],0.78,3.8,5.6)
    W(((-8.5,2.4),(-8.5,-3.6)),[0.5],0.78,0.9,2.9); W(((-8.5,2.4),(-8.5,-3.6)),[0.5],0.78,3.8,5.6)  # west gable
    for u in (-8.5,5.0): W(((u,-3.6),(u,2.4)),[0.38,0.62],0.6,6.8,7.7)  # attic pair, gable ends (Photo 1)
    W(((-8.5,2.4),(-1.8,2.4)),[0.3,0.7],0.78,0.9,2.9); W(((-8.5,2.4),(-1.8,2.4)),[0.3,0.7],0.78,3.8,5.6)  # rear wall west of wing
    W(((-1.8,5.8),(5.0,5.8)),[0.25,0.55,0.85],0.78,0.9,2.7); W(((-1.8,5.8),(5.0,5.8)),[0.25,0.55,0.85],0.78,3.2,4.5)  # rear wing north face
    W(((5.0,2.4),(5.0,5.8)),[0.5],0.78,0.9,2.7); W(((5.0,2.4),(5.0,5.8)),[0.5],0.78,3.2,4.5)  # rear wing east face
def refine(s):
    s.band(-8.5,5.0,-3.6,2.4,3.25,3.55,mat='trim',off=0.08)  # wide belt course
    s.band(-8.5,5.0,-3.6,2.4,5.78,6.0,mat='trim',off=0.09)
    for u in (-7.8,4.3): s.chimney(u,-0.6,6.0,9.7,w=0.95)  # interior end chimneys
    s.chimney(4.2,4.1,4.8,7.4,w=0.75)  # rear wing chimney
    for u in (-8.2,-5.5,-2.8,-0.1,2.6,5.3,6.8): s.column(u,-5.4,0.45,3.15,0.1)  # front porch columns
    for v in (-2.5,-0.5,1.5,2.2): s.column(6.8,v,0.45,3.15,0.1)  # east-end porch columns
    s.rail(((-8.5,-5.5),(7.0,-5.5)),0.45,1.25,n=24)
    s.rail(((6.9,-5.5),(6.9,2.4)),0.45,1.25,n=12)
    s.steps(((-8.5,-3.6),(5.0,-3.6)),0.5,w=1.9,top=0.45,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Hotel eave 6.0/ridge 9.1 m, chimneys 9.7 m from Photo 1 proportions (5-bay 2-story); rear kitchen wing eave 4.8/ridge 7.0. Overture height 4.33 m is below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
