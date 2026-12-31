#!/usr/bin/env python3
"""Meeks--Green Farmstead (Approximately 40 N. 400 West, Parowan).
Evidence: Meeks/Green Farmstead, Parowan: c.1851 hewn log cabin 20x16.25 ft, half-dovetail notching, filler strips/little chinking, stone/wood piers, south primary elevation central door flanked by evenly spaced 6/6 double-hung windows, west adobe firebox, later floorless vertical-plank rear lean-to 12x30 ft open west, north door to lean-to. Granary c.1910 north, shed, log barn c.1910 northwest are separate farmstead buildings NOT modelled. Text Section 7 + Photos pp.1-4 viewed.
MATCH: REASSIGNED: top candidate 72298e2d (534 m2) is merged farmstead/lot outline west; chosen 0cb52368 (14.0 m, score 26.0, 55 m2, 6.5x8.8 m) at southeast matches cabin 20x16.25 ft + rear lean-to depth and SE site position. Identity held (farmstead).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='94000295'; NAME='Meeks--Green Farmstead'; GERS='0cb52368-4d3f-4459-adc9-20481589b4ef'
ANG=0; EAVE=2.7; TOTAL=4.6
WALL=[0.48, 0.38, 0.28, 1]; ROOF=[0.52, 0.5, 0.48, 1]; ACCENT=[0.4, 0.32, 0.24, 1]; TEXTURE='board'
ANCHOR=(-112.83626815, 37.84268305)
FOOTPRINTS=[
 {'gersId': '0cb52368-4d3f-4459-adc9-20481589b4ef', 'version': 4, 'outline': [[-112.8363054, 37.8427216], [-112.8363033, 37.8426433], [-112.8362309, 37.8426445], [-112.836233, 37.8427228], [-112.8363054, 37.8427216]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb('01030000000100000005000000f79d150786355cc0ffd0274ddeeb42405cc246fe85355cc0c5d853bcdbeb4240e6d99bce84355cc0bfd364c6dbeb424080b56ad784355cc0f9cb3857deeb4240f79d150786355cc0ffd0274ddeeb4240',-112.83626815,37.84268305)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.walls(-3.3,3.3,-4.4,1.2,0.4,2.7)
    s.roof_gable(-3.3,3.3,-4.4,1.2,2.7,4.6,axis='u',over=0.4)
    s.walls(-3.3,3.3,1.2,4.4,0.4,2.3)
    s.roof_shed_v(-3.3,3.3,1.2,4.4,2.75,2.35,over=0.3)
 
    W((-3.3,-4.4),(3.3,-4.4),[0.22,0.78],0.95,0.9,2.3)
    W((-3.3,-4.4),(3.3,-4.4),[0.5],1.0,0.4,2.35,'door')
    W((3.3,-4.4),(3.3,4.4),[0.35],0.85,0.9,2.1)
    W((-3.3,-4.4),(-3.3,4.4),[0.6],0.9,0.4,2.2,'door')
    W((-3.3,4.4),(3.3,4.4),[0.5],1.0,0.8,2.0)
 
    for h in (0.85,1.3,1.75,2.2):
        s.seg((-3.3,-4.43),(3.3,-4.43),h,h+0.07,'accent',0.02)
        s.seg((3.33,-4.4),(3.33,1.2),h,h+0.07,'accent',0.02)
    s.band(-3.3,3.3,-4.4,1.2,2.45,2.72,mat='trim',off=0.07)
    s.steps(((-3.3,-4.4),(3.3,-4.4)),0.5,w=1.5,top=0.4,n=2)

    # stage-5: cabin raised on stone/wood piers, floor plate only (no slab)
    s.box(-3.45,3.45,-4.55,4.55,0.32,0.46,mat='trim')
    for u in (-3.0,0,3.0):
        for v in (-4.1,-1.6,1.0,4.1): s.box(u-0.32,u+0.32,v-0.32,v+0.32,0,0.36,mat='accent')
    # west adobe firebox at gable end with its own stack (not a roof chimney)
    s.box(-4.25,-3.3,-2.65,-0.55,0.4,2.75,mat='accent'); s.box(-4.05,-3.5,-2.15,-1.05,2.75,4.35,mat='accent')
    s.box(-4.18,-3.37,-2.28,-0.92,4.2,4.42,mat='trim')
    # half-dovetail corner notching + log courses/filler strips all cabin walls
    for u,v in ((-3.3,-4.4),(3.3,-4.4),(-3.3,1.2),(3.3,1.2)):
        for i,h in enumerate((0.65,1.1,1.55,2.0,2.45)):
            d=0.16 if i%2 else 0.3; s.box(u-d,u+d,v-d,v+d,h,h+0.24,mat='wall')
    for h in (0.85,1.3,1.75,2.2):
        s.seg((-3.3,1.23),(3.3,1.23),h,h+0.07,'trim',0.02)
        s.seg((-3.33,-4.4),(-3.33,1.2),h,h+0.07,'trim',0.02)
    # lean-to: vertical-plank strips, open west panel, north door; south 6/6 surrounds
    for u in (-2.75,-1.65,-0.55,0.55,1.65,2.75):
        s.box(u-0.07,u+0.07,4.38,4.56,0.4,2.3,mat='trim')
    s.seg((-3.3,1.2),(-3.3,4.4),0.45,2.25,'accent',0.04)
    W((-3.3,4.4),(3.3,4.4),[0.78],0.95,0.4,2.25,'door')
    W((3.3,1.2),(3.3,4.4),[0.5],0.85,0.9,2.0)
    for u in (-1.85,1.85): s.box(u-0.68,u+0.68,-4.58,-4.36,2.32,2.55,mat='trim')
    s.steps(((-3.3,-4.4),(3.3,-4.4)),0.5,w=1.7,top=0.46,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 2.7/ridge 4.6 m from photos (1-story log cabin on piers); Overture height 1.3 m rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
