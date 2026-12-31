#!/usr/bin/env python3
"""Winnemucca Hotel (95 S. Bridge St., Winnemucca).
Evidence: Winnemucca Hotel (1863-1920s, four sections), 95 S Bridge St, Winnemucca. Evidence: NPS Text Section 7 + Photos pp.1-6 viewed (Photos 1-3). Earliest 1863 section 2.5-story frame, stone foundation, composition siding over shiplap, medium-pitched end-gabled roof boxed eaves, double-hung windows, inset east-corner entrance; 1872 two-story red-brick north section, hipped roof, second-story bay windows at each end, central entrance; 1875 adobe/stucco two-story rear section facing First St, flat roof, evenly spaced double-hung, handball-court rear wall above roofline with painted sign (lettering not modelled); late-1920s two-story red-brick section, flat roof behind false front, central entrance. Vernacular commercial.
MATCH: Chosen 7020e601 (199 m2, point-in, score 90) BUT flagged fragmented: four-section hotel is far larger than 199 m2 / 16.8x15.0 m frame extents; model compresses four sections into fragment extents, absolute size provisional, footprint fit low. Rejected Riverside Grocery 77689ff6 by name. Anchor unverified.
Frame u at -45 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05000471"; NAME="Winnemucca Hotel"; GERS="7020e601-3eac-48c5-b0c5-45497f540c89"
ANG=-45; EAVE=6.8; TOTAL=10.4
WALL=[0.55, 0.34, 0.26, 1]; ROOF=[0.34, 0.3, 0.28, 1]; ACCENT=[0.22, 0.2, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-117.73834431428573, 40.97428752142857)
FOOTPRINTS=[
 {'gersId': '7020e601-3eac-48c5-b0c5-45497f540c89', 'version': 2, 'outline': [[-117.7384168, 40.9743098], [-117.7384671, 40.9742652], [-117.7383508, 40.9741905], [-117.7383151, 40.9742222], [-117.7382916, 40.9742072], [-117.7382389, 40.974254], [-117.7382623, 40.974269], [-117.7382462, 40.9742834], [-117.7383283, 40.9743361], [-117.7383187, 40.9743446], [-117.7383529, 40.9743665], [-117.7383974, 40.974327], [-117.7384075, 40.9743335], [-117.7384268, 40.9743163], [-117.7384168, 40.9743098]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f00000049b48938426f5dc00e96fb2eb67c444001eb820b436f5dc0c1d0d9b8b47c44406ebeb623416f5dc075c93846b27c44402629fa8d406f5dc0c2042450b37c4440563a692b406f5dc08dc34fd2b27c4440a4085f4e3f6f5dc0a4ffe55ab47c4440aa9784b03f6f5dc0d940bad8b47c44405d59fd6c3f6f5dc091048651b57c4440868d57c5406f5dc0f6679a0bb77c44409da1139d406f5dc06104e852b77c4440089a852c416f5dc0b4e89d0ab87c4440e41c2be7416f5dc00e4e44bfb67c4440c0e78711426f5dc0d8f2caf5b67c44405b1f7b62426f5dc0d83a8265b67c444049b48938426f5dc00e96fb2eb67c4440",-117.73834431428573,40.97428752142857)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-8,8,-7,7,0,0.6,mat='trim')
    s.walls(-8,0,-6,4,0.6,6.8)  # 1863 frame section
    s.roof_gable(-8,0,-6,4,6.8,10.4,axis='v',over=0.45)
    s.walls(0,8,-6,1,0.6,6.6)  # 1872 brick section
    s.roof_hip(0,8,-6,1,6.6,8.8,2.2,over=0.45)
    s.walls(-6,4,4,7.5,0.6,6.4)  # 1875 adobe rear section
    s.box(-6.3,4.3,3.8,7.8,6.4,6.75,mat='roof')
    s.walls(4,8,1,6,0.6,6.6)  # 1920s false-front section
    s.box(3.8,8.2,0.8,6.2,6.6,6.95,mat='roof'); s.walls(4,8,5.8,6.2,6.6,8.0,sides='N'); s.box(4.9,7.1,5.95,6.25,8.0,8.55,mat='wall')  # stepped false front
    W((-8,-6),(8,-6),[0.12,0.28,0.56,0.72,0.88],1.0,1.3,3.4); W((-8,-6),(8,-6),[0.12,0.28,0.44,0.62,0.8],1.0,4.2,6.1)
    W((-8,-6),(8,-6),[0.44],1.25,0.65,3.2,'door'); W((-8,-6),(8,-6),[0.94],1.1,0.65,3.1,'door')
    W((-8,4),(-8,-6),[0.3,0.7],1.0,1.3,3.4); W((-8,4),(-8,-6),[0.3,0.7],1.0,4.2,6.1)
    W((-6,7.5),(4,7.5),[0.16,0.38,0.6,0.82],1.0,1.3,3.4); W((-6,7.5),(4,7.5),[0.16,0.38,0.6,0.82],1.0,4.2,6.0)
    s.box(0.6,2.4,-6.85,-6.0,3.8,6.3,mat='trim'); s.box(5.6,7.4,-6.85,-6.0,3.8,6.3,mat='trim')  # projecting 2nd-story end bays
    s.roof_hip(0.6,2.4,-6.85,-6.0,6.3,6.85,0.5,over=0.15); s.roof_hip(5.6,7.4,-6.85,-6.0,6.3,6.85,0.5,over=0.15)
    W((0.6,-6.85),(2.4,-6.85),[0.5],1.1,4.25,5.95); W((5.6,-6.85),(7.4,-6.85),[0.5],1.1,4.25,5.95)
    W((0.6,-6.0),(0.6,-6.85),[0.5],0.55,4.25,5.95); W((7.4,-6.85),(7.4,-6.0),[0.5],0.55,4.25,5.95)
    s.box(-6,4,7.5,7.9,6.4,8.8,mat='trim')  # handball-court rear wall above roofline
    s.box(-5.2,3.2,7.9,8.02,7.0,8.25,mat='accent')  # painted-sign panel, lettering not modelled
    s.band(-8,8,-6,4,6.45,6.8,mat='trim',off=0.07)
    s.chimney(-4,0,8.8,10.7,0.75,mat='accent'); s.chimney(6,3,6.9,8.2,0.7,mat='accent')
    s.box(-1.6,0.4,-6.3,-6.05,3.35,3.95,mat='accent')  # sign board
    s.steps(((-8,-6),(8,-6)),0.44,w=1.9,top=0.6,n=3)
    # stage-5: separate the four sections materially (frame/adobe read vs brick)
    for h in (1.6,2.6,3.6,4.6,5.6): s.seg((-8,-6.03),(0,-6.03),h,h+0.14,'trim',0.02)  # 1863 frame siding courses
    s.seg((-6,7.53),(4,7.53),0.6,6.4,'trim',0.02)  # 1875 adobe/stucco rear face
    for u in (0,4): s.box(u-0.16,u+0.16,-6.18,-5.95,0.6,6.7,mat='accent')  # section divider pilasters
    s.band(4,8,1,6,7.55,7.85,mat='trim',off=0.08)  # false-front cornice
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8/ridge 10.4 m from Photos 1-3 proportion (2.5-story gable); Overture height 4.0 m rejected.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
