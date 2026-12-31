#!/usr/bin/env python3
"""Sears--Ferris House (311 W. Third St., Carson City).
Evidence: Sears-Ferris House, 311 W Third. NPS Text Section 7 (McKee 1972) + Photos viewed. 1.5-story, approx 60x60 ft, complex T plan offsets/projections, squared sandstone foundation, beveled siding corner boards, N front square distyle entrance porch in angle between front wall and large bay window, two unfluted Ionic columns + pilaster responds, dentilled entablature, balustraded railings, half-hipped porch roof, secondary porches W rear + E re-entrant, three brick chimneys at/near ridge, main N door diamond pressed glass.
MATCH: Top score 35.3 (>=34), dist 4.7 m, margin 10.5. Accepted; footprint 224 m2 vs 60x60 ft T (projections).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003438"; NAME="Sears--Ferris House"; GERS="151df33c-fae1-4bdb-a95f-a3c605295349"
ANG=0; EAVE=4.8; TOTAL=8.0
WALL=[0.86, 0.8, 0.68, 1]; ROOF=[0.42, 0.37, 0.32, 1]; ACCENT=[0.3, 0.26, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-119.7693139375,39.162389825)
FOOTPRINTS=[
 {'gersId': '151df33c-fae1-4bdb-a95f-a3c605295349', 'version': 2, 'outline': [[-119.7692642, 39.1623858], [-119.7692664, 39.1624791], [-119.7693666, 39.1624777], [-119.7693646, 39.162391], [-119.7693982, 39.1623905], [-119.7693962, 39.1623029], [-119.7692267, 39.1623053], [-119.7692286, 39.1623863], [-119.7692642, 39.1623858]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f33ee99f3bf15dc0db2ad20ec9944340597a23a93bf15dc04a647a1dcc9443409f68684d3df15dc026eabb11cc944340cfec04453df15dc01615713ac99443407ba6f2d13df15dc02e573f36c9944340ab2a8fc93df15dc0e2c56757c694434071ed9f023bf15dc0d6bb896bc69443407709980a3bf15dc0c3e80313c9944340f33ee99f3bf15dc0db2ad20ec9944340",-119.7693139375,39.162389825)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Stage 5 fix: massing re-locked to footprint T (S bar y<0.2 full width,
    # N wing x -4.4..4.2); large bay + distyle porch made legible on N front.
    s.box(-7.4,7.6,-9.7,0.3,0,0.6,mat='trim')  # squared sandstone foundation
    s.box(-4.5,4.3,0.2,10.0,0,0.6,mat='trim')
    s.walls(-7.2,7.4,-9.5,0.2,0.6,4.8)  # main S bar of T
    s.walls(-4.4,4.2,0.2,9.8,0.6,4.8)  # N front wing
    s.roof_gable(-7.2,7.4,-9.5,0.2,4.8,8.0,axis='u',over=0.55)
    s.roof_gable(-4.4,4.2,0.2,9.8,4.8,7.9,axis='v',over=0.55)
    # Large bay window, E half of N front, projecting past front wall
    s.walls(0.9,4.2,9.8,10.7,0.6,4.15,sides='NES')
    s.roof_hip(0.9,4.2,9.8,10.7,4.15,4.95,1.1,over=0.28)
    W((0.9,10.7),(4.2,10.7),[0.22,0.5,0.78],0.85,1.15,3.85,'arch')
    W((4.2,10.7),(4.2,9.8),[0.5],0.7,1.15,3.85,'arch')
    # Square distyle entrance porch in re-entrant angle W of bay
    s.box(-4.3,0.7,9.7,12.0,0.35,0.65,mat='trim')  # porch floor
    for u in (-3.7,-0.1): s.column(u,11.55,0.65,3.95,0.24)  # two unfluted Ionic columns
    for u in (-4.25,0.55): s.box(u-0.22,u+0.22,9.75,10.05,0.65,3.95,mat='trim')  # pilaster responds
    s.box(-4.55,0.95,9.6,12.05,3.95,4.3,mat='trim')  # entablature
    s.brackets(((-4.5,12.12),(0.9,12.12)),3.98,n=14)  # dentils
    s.roof_hip(-4.55,0.95,9.6,12.05,4.3,5.15,1.6,over=0.3)  # half-hipped porch roof
    s.rail(((-4.25,11.55),(-0.1,11.55)),0.65,1.65,n=11)  # balustrade (gap at steps centre implied)
    s.rail(((-4.25,11.55),(-4.25,9.9)),0.65,1.65,n=5)
    s.steps(((-4.3,12.0),(0.7,12.0)),0.5,w=2.2,top=0.65,n=3)
    W((-4.4,9.8),(0.9,9.8),[0.5],1.25,0.7,3.55,'door')  # diamond-glass main door
    s.win(((-4.4,9.8),(4.2,9.8)),0.72,0.95,5.25,6.75,'arch')  # gable window
    # Secondary porches: W rear + E re-entrant
    for v in (-8.6,-5.4): s.column(-8.35,v,0.6,3.5,0.15)
    s.roof_hip(-8.7,-7.2,-9.2,-4.8,3.5,4.25,1.0,over=0.25)
    s.rail(((-8.35,-8.6),(-8.35,-5.4)),0.6,1.55,n=7)
    for v in (1.2,3.6): s.column(5.35,v,0.6,3.5,0.15)
    s.roof_hip(4.2,5.7,0.6,4.2,3.5,4.25,1.0,over=0.25)
    # Window rhythm, both levels, all elevations (regular rectangles)
    W((-7.2,-9.5),(7.4,-9.5),[0.14,0.36,0.58,0.82],1.05,1.25,3.9)
    W((-7.2,-9.5),(-7.2,0.2),[0.3,0.68],1.05,1.25,3.9)
    W((7.4,0.2),(7.4,-9.5),[0.3,0.68],1.05,1.25,3.9)
    W((4.2,0.2),(4.2,9.8),[0.55,0.82],1.05,1.25,3.9)
    W((-4.4,9.8),(-4.4,0.2),[0.3,0.62],1.05,1.25,3.9)
    W((-7.2,0.2),(-4.4,0.2),[0.5],1.0,1.25,3.9); W((4.2,0.2),(7.4,0.2),[0.5],1.0,1.25,3.9)
    for u in (-5.5,-1.5,2.5,6.0): s.dormer(u,-9.35,'S',h_base=4.85,w=0.95,h=1.35,depth=1.1)
    s.band(-7.2,7.4,-9.5,0.2,4.42,4.8,mat='trim',off=0.12)
    s.band(-4.4,4.2,0.2,9.8,4.42,4.8,mat='trim',off=0.12)
    s.chimney(-4,-4.6,7.0,8.85,0.8,mat='accent'); s.chimney(0.1,4.5,7.1,8.95,0.8,mat='accent'); s.chimney(4.8,-4.6,7.0,8.85,0.8,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8 m / ridge 8.0 m 1.5-story steep roof photo proportion; Overture 5.46 m ML between.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
