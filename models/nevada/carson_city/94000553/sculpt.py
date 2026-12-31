#!/usr/bin/env python3
"""Dat So La Lee House (331 W. Proctor St., Carson City).
Evidence: Dat So La Lee House, 331 W Proctor (c.1914, Abram Conn for Louisa Keyser). NPS Text Section 7 + Photos viewed. One-story gable-roof vernacular board-and-batten cottage, fronts N on W Proctor set back ~40 ft, smaller scale than neighbours, rectangular footprint shed-roof additions all sides except E, concrete-block foundation, plain vertical boards/battens, asphalt shingle gable+shed roofs, rear porch enclosed, original double-hung replaced aluminium sliders, front/rear doors original.
MATCH: Assumptive flagged: top score 17.1, dist 22.9 m (<=25 m), margin only 1.0 over 9ebcf4f5 S; chosen f270ea27 (310 m2, 11x30 m) is oversize/long - includes additions, model is cottage + sheds in N portion, placement provisional. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94000553"; NAME="Dat So La Lee House"; GERS="f270ea27-05a7-4771-8618-ea8cecedc5c0"
ANG=0; EAVE=3.2; TOTAL=5.2
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.36, 0.3, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-119.7684874125,39.16545435)
FOOTPRINTS=[
 {'gersId': 'f270ea27-05a7-4771-8618-ea8cecedc5c0', 'version': 1, 'outline': [[-119.7684617, 39.1655899], [-119.7685746, 39.1655894], [-119.7685724, 39.1653149], [-119.76847, 39.1653154], [-119.7684706, 39.1653928], [-119.7684439, 39.1653929], [-119.7684449, 39.1655198], [-119.7684612, 39.1655197], [-119.7684617, 39.1655899]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a16efb792ef15dc02286c20c3295434052e2845330f15dc03ac8900832954340eda64a4a30f15dc05085e40929954340417dcb9c2ef15dc03843160e2995434000bc4f9f2ef15dc0377f5d972b954340e2d3522f2ef15dc0cc3e34982b954340cb9184332ef15dc094ebb7c02f954340ad8fe2772ef15dc0ff2be1bf2f954340a16efb792ef15dc02286c20c32954340",-119.7684874125,39.16545435)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Stage 5: shrunk to cottage+sheds in N portion of oversize 11x30 m
    # footprint (model y 3..15, S part left empty; flag kept), vertical
    # board-and-batten strips on all walls, small scale vs neighbours.
    s.box(-5.2,3.4,3.2,15.1,0,0.45,mat='trim')
    s.walls(-4.6,2.8,6.2,13.4,0.45,3.2)  # cottage core 7.4x7.2, fronts N
    s.roof_gable(-4.6,2.8,6.2,13.4,3.2,5.2,axis='v',over=0.45)
    s.walls(-5.9,-4.6,6.2,13.4,0.45,2.65); s.roof_shed_u(-5.9,-4.6,6.2,13.4,2.65,3.1,over=0.22)
    s.walls(-4.6,2.8,3.6,6.2,0.45,2.65); s.roof_shed_v(-4.6,2.8,3.6,6.2,2.65,3.1,over=0.22)
    s.walls(-4.6,2.8,13.4,15.0,0.45,2.65); s.roof_shed_v(-4.6,2.8,13.4,15.0,3.1,2.65,over=0.22)
    # battens: thin vertical trim strips, regular spacing
    for i in range(13):
        x=-4.6+0.62*i
        s.box(x-0.045,x+0.045,14.98,15.1,0.45,2.65,mat='trim')
        s.box(x-0.045,x+0.045,3.5,3.62,0.45,2.65,mat='trim')
    for i in range(12):
        y=6.2+0.62*i
        s.box(2.78,2.9,y-0.045,y+0.045,0.45,3.2,mat='trim')
        s.box(-6.0,-5.88,y-0.045,y+0.045,0.45,2.65,mat='trim')
    W((-4.6,15.0),(2.8,15.0),[0.5],1.05,0.55,2.55,'door')
    W((-4.6,15.0),(2.8,15.0),[0.18,0.82],1.1,1.15,2.4)
    W((2.8,6.2),(2.8,13.4),[0.28,0.62],1.1,1.15,2.55)
    W((-5.9,13.4),(-5.9,6.2),[0.32,0.68],1.05,1.1,2.35)
    W((2.8,3.6),(-4.6,3.6),[0.5],1.05,0.55,2.55,'door')
    W((2.8,3.6),(-4.6,3.6),[0.18,0.82],1.05,1.1,2.35)
    s.steps(((-4.6,15.0),(2.8,15.0)),0.5,w=1.7,top=0.45,n=2)
    s.band(-4.6,2.8,6.2,13.4,2.92,3.2,mat='trim',off=0.09)
    s.chimney(0.6,9.8,4.4,5.85,0.55,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2 m / ridge 5.2 m one-story cottage photo proportion; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
