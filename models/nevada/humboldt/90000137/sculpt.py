#!/usr/bin/env python3
"""US Post Office--Winnemucca Main (4th and Melarkey Sts., Winnemucca).
Evidence: US Post Office--Winnemucca Main (1921, rear extension 1940, Wetmore), 4th/Melarkey Sts, Winnemucca. Evidence: NPS Text Section 7 + Photos pp.1-6 viewed (Photos 1-3). One-story red brick Neo-classical Revival on raised basement, flat symmetrical five-bay south facade, slightly projecting central salient with circular-arched entry flanked small vertical windows, one larger window each end wing, wooden entablature dentiled cornice low parapet, flat tar roof, granite steps/landing, square granite buttresses with cast-iron lanterns, double doors+transom in pilaster architrave, roundels, soldier-course water table, side elevations with small square windows above larger, tall brick chimney rear. Now City Hall use.
MATCH: Chosen 2f0a13a4 named 'Winnemucca City Hall' (319 m2, point-in, score 90) - current-use name for former post office, identity convergent. Anchor = ring vertex-mean.
Frame u at -45 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90000137"; NAME="US Post Office--Winnemucca Main"; GERS="2f0a13a4-1f4d-4d02-a1aa-2d51d1cb45c2"
ANG=-45; EAVE=5.6; TOTAL=8.0
WALL=[0.6, 0.34, 0.27, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.8, 0.78, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-117.7348023125, 40.9724492625)
FOOTPRINTS=[
 {'gersId': '2f0a13a4-1f4d-4d02-a1aa-2d51d1cb45c2', 'version': 2, 'outline': [[-117.7347722, 40.97249], [-117.7348302, 40.9725302], [-117.7348774, 40.9724914], [-117.7348913, 40.972501], [-117.7349357, 40.9724645], [-117.7349478, 40.9724546], [-117.7348761, 40.9724049], [-117.734893, 40.972391], [-117.7347668, 40.9723036], [-117.7347029, 40.9723562], [-117.7346463, 40.9724028], [-117.7347311, 40.9724615], [-117.7347245, 40.9724669], [-117.7347175, 40.9724728], [-117.7347586, 40.9725013], [-117.7347656, 40.9724955], [-117.7347722, 40.97249]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000a340fa81066f5dc0f1d7648d7a7c44403e473f75076f5dc0a9af9dde7b7c444073e4373b086f5dc0155223997a7c44405be78475086f5dc0e529abe97a7c44406c0abf2f096f5dc0b0027cb7797c444019517f62096f5dc021ec6f64797c44402b07c435086f5dc02efc85c3777c4440cc43a67c086f5dc05ef6eb4e777c4440f10b546b066f5dc03be4c171747c4440b0f14f5f056f5dc00b88ff2a767c44402728ea71046f5dc0f844e8b1777c4440aa7697d5056f5dc03f8f519e797c44407ac4e8b9056f5dc0a4f89dcb797c444021938c9c056f5dc0f11f1cfd797c44401b5def48066f5dc0a3682fec7a7c4440748e4b66066f5dc0eb0088bb7a7c4440a340fa81066f5dc0f1d7648d7a7c4440",-117.7348023125,40.9724492625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-11,11,-7,7,0,0.9,mat='trim')  # raised basement
    s.walls(-10.5,10.5,-6.5,6.5,0.9,5.6)
    s.box(-10.8,10.8,-6.8,6.8,5.6,5.95,mat='roof')
    s.walls(-3.5,3.5,-7.3,-6.5,0.9,5.6,sides='ESW')  # central salient south
    W((-3.5,-7.3),(3.5,-7.3),[0.5],1.9,0.95,4.3,'arch')
    W((-3.5,-7.3),(3.5,-7.3),[0.16,0.84],0.8,1.8,4.2)
    W((-10.5,-6.5),(10.5,-6.5),[0.1,0.9],1.35,1.6,4.4)
    W((-10.5,6.5),(-10.5,-6.5),[0.25,0.5,0.75],1.2,1.6,4.4); W((10.5,-6.5),(10.5,6.5),[0.25,0.5,0.75],1.2,1.6,4.4)
    W((-10.5,6.5),(10.5,6.5),[0.18,0.42,0.66,0.88],1.2,1.6,4.4)
    W((-10.5,-6.5),(10.5,-6.5),[0.1,0.9],1.1,4.75,5.35)  # square upper panels
    s.band(-10.5,10.5,-6.5,6.5,5.15,5.6,mat='trim',off=0.1)  # entablature/dentiled cornice
    s.band(-10.5,10.5,-6.5,6.5,0.9,1.35,mat='accent',off=0.07)  # soldier-course water table
    s.win(((-3.5,-7.3),(3.5,-7.3)),0.28,0.6,4.55,5.15,'disc'); s.win(((-3.5,-7.3),(3.5,-7.3)),0.72,0.6,4.55,5.15,'disc')
    s.steps(((-3.5,-7.3),(3.5,-7.3)),0.5,w=3.4,top=0.9,n=4)
    s.column(-2.6,-7.9,0.9,3.4,0.14,mat='accent'); s.column(2.6,-7.9,0.9,3.4,0.14,mat='accent')  # lanterns
    s.chimney(8.5,5.5,5.9,8.0,1.0,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Parapet 5.6, chimney 6.3+ m from Photos 1-3 proportion (one story+raised basement); Overture height 4.5 m noted.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
