#!/usr/bin/env python3
"""Hazen Store (600 Reno Highway, Hazen).
Evidence: Hazen Store (ca.1904, moved 1944-48), 600 Reno Highway, Hazen. Evidence: NPS Text Section 7 + Photos pp.1-6 viewed. Stucco-over-frame vernacular store: rectangular gable-roofed main section, three-tiered false front with small central window, wide canopy on two brick posts over entrance+gas pumps, perpendicular neon sign 'HAZEN MARKET GROCERY' (lettering not modelled), north rear addition hipped-to-shed (living/kitchen), east shed restroom addition with small gabled signal-house-like structure atop, corrugated metal roofs, west dormer, brick chimney east roof, fixed front windows, double-hung elsewhere. Bunkhouse and garage are separate contributing buildings, NOT modelled.
MATCH: FLAGGED reassignment/identity concern: no candidate score>=34 or <=25 m; chosen 49918eae (85 m2, 29.4 m NE, score 10.6, ML only) as nearest footprint, main-gable-section fragment only (additions/canopy not in footprint); all other candidates 261 m+ SW rejected as townsite buildings. Anchor unverified; identity provisional.
Frame u at 5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="01001547"; NAME="Hazen Store"; GERS="49918eae-4839-4eab-8739-631f75e54185"
ANG=5; EAVE=3.6; TOTAL=6.0
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.3, 0.24, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-119.043740275, 39.566654)
FOOTPRINTS=[
 {'gersId': '49918eae-4839-4eab-8739-631f75e54185', 'version': 4, 'outline': [[-119.0438189, 39.5666779], [-119.043812, 39.5666194], [-119.0436616, 39.5666301], [-119.0436686, 39.5666886], [-119.0438189, 39.5666779]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000979cc9edcdc25dc0d8eec3e688c8434008cbd8d0cdc25dc0bb2308fc86c84340d305065acbc25dc0f036ca5587c843402d376277cbc25dc00d02864089c84340979cc9edcdc25dc0d8eec3e688c84340",-119.043740275,39.566654)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-6.5,6.5,-3.2,3.2,0,0.3,mat='trim')
    s.walls(-6.5,6.5,-3.2,3.2,0.3,3.6)
    s.roof_gable(-6.5,6.5,-3.2,3.2,3.6,5.4,axis='u',over=0.35)
    s.walls(6.35,6.6,-3.2,3.2,0.3,4.35,sides='E')  # false front tier 1 (full width)
    s.box(6.35,6.6,-2.25,2.25,4.35,5.15,mat='wall')  # tier 2
    s.box(6.35,6.6,-1.15,1.15,5.15,5.95,mat='wall')  # tier 3
    s.box(6.3,6.72,-3.35,3.35,4.28,4.48,mat='trim'); s.box(6.3,6.72,-2.4,2.4,5.08,5.28,mat='trim'); s.box(6.3,6.72,-1.3,1.3,5.88,6.08,mat='trim')  # tier cornices
    s.walls(-6.5,-3.5,-3.2,3.2,0.3,2.9)  # rear living addition massing
    s.roof_shed_u(-6.5,-3.5,-3.2,3.2,2.9,3.5,over=0.3)
    W((6.5,-3.2),(6.5,3.2),[0.5],1.2,0.35,2.7,'door')
    W((6.5,-3.2),(6.5,3.2),[0.18,0.82],1.3,1.0,2.6); W((6.6,-3.2),(6.6,3.2),[0.5],0.75,4.55,5.35)  # central false-front window
    W((-6.5,-3.2),(6.5,-3.2),[0.25,0.5,0.75],0.95,1.1,2.7); W((-6.5,3.2),(6.5,3.2),[0.3,0.55,0.8],0.95,1.1,2.7)
    s.box(6.5,9.6,-3.4,3.4,3.05,3.22,mat='roof')  # wide canopy
    s.box(9.08,9.52,-3.22,-2.78,0,3.05,mat='wall'); s.box(9.08,9.52,2.78,3.22,0,3.05,mat='wall')  # slim brick canopy posts
    s.box(0.5,3.5,3.2,5.0,0.3,2.7)  # east restroom shed addition
    s.roof_shed_v(0.5,3.5,3.2,5.0,2.95,2.7,over=0.25)
    s.walls(1.45,2.55,3.85,4.75,2.7,3.55); s.roof_gable(1.45,2.55,3.85,4.75,3.55,4.05,axis='v',over=0.15)  # signal-house atop shed
    W((2.55,3.85),(2.55,4.75),[0.5],0.45,2.9,3.4)
    s.box(6.6,9.0,-0.14,0.14,4.35,5.65,mat='accent')  # perpendicular neon sign, lettering not modelled
    s.box(6.6,9.0,-0.2,0.2,5.55,5.72,mat='trim')
    s.dormer(-1.5,-3.2,'S',4.05,w=1.1,h=1.05,depth=1.1)  # small dormer (stage-5 arg fix)
    s.chimney(2.5,1.4,4.6,5.85,0.65,mat='accent')
    s.band(-6.5,6.5,-3.2,3.2,3.35,3.6,mat='trim',off=0.05)
    # stage-5: canopy edge band + rear porch cover read
    s.box(6.5,9.65,-3.45,3.45,2.92,3.08,mat='trim')
    s.box(-7.6,-6.5,-3.3,3.3,2.55,2.72,mat='roof')  # rear porch cover
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6/false-front+sign 6.0 m from Photos 1-2 proportion (canopy, door, truck); Overture height 1.3 m rejected as ML error.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
