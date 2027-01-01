#!/usr/bin/env python3
"""Fort Ashby (South St., Fort Ashby).
Evidence: Fort Ashby blockhouse/barracks 1755: 36 ft square hewn-log building, stone foundations, basement, first floor divided by central passage, one large second-story room, projecting second story long decayed, inside-centre chimney 16.5 ft wide, logs 8-9in thick 12-20in wide, dovetail corners, wrought-iron strap hinges. Photo: dark log gable front, centre door flanked by windows, small attic window, steep shingle gable, stone foundation.
MATCH: Point-in-footprint score 90, 144.1 m2 12.6x11.5 m vs 36 ft (11 m) square; accepted.
Frame u at 129 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="70000657"; NAME='Fort Ashby'; GERS="f58c80d7-773a-4614-baad-d74d1c16fba6"
ANG=129; EAVE=5.6; TOTAL=8.7
WALL=[0.38, 0.27, 0.18, 1]; ROOF=[0.28, 0.26, 0.24, 1]; ACCENT=[0.15, 0.17, 0.19, 1]; TEXTURE="board-and-batten"
ANCHOR=(-78.76546185, 39.505279200000004)
FOOTPRINTS=[
 {'gersId': 'f58c80d7-773a-4614-baad-d74d1c16fba6', 'version': 4, 'outline': [[-78.7653637, 39.5052673], [-78.7654553, 39.5053557], [-78.76556, 39.5052911], [-78.7654684, 39.5052027], [-78.7653637, 39.5052673]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ea4207b8fbb053c07e9e5099acc0434031033a38fdb053c0712cde7eafc043400cc85eeffeb053c0ddbaf660adc04340c6072c6ffdb053c0ea2c697baac04340ea4207b8fbb053c07e9e5099acc04340",-78.76546185,39.505279200000004)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # Stage-5: upper story flush (decayed projection not inset), plan
    # shrunk to documented 36 ft square (11.0 m) within too-big trace,
    # log bands clipped to wall faces, chimney as stone mass along ridge,
    # dovetail corner blocks and strap hinges. No second-story side
    # windows added: none evidenced in text/front photo.
    s.box(-5.5,5.5,-5.5,5.5,0,0.8,mat='trim')
    s.walls(-5.5,5.5,-5.5,5.5,0.8,5.6)
    s.roof_gable(-5.5,5.5,-5.5,5.5,5.6,8.2,axis='v',over=0.3)
    W(((-5.5,5.5),(5.5,5.5)),[0.25,0.75],0.95,1.5,2.9); W(((-5.5,5.5),(5.5,5.5)),[0.5],1.0,0.8,3.0,'door')
    W(((-5.5,5.5),(5.5,5.5)),[0.5],0.7,6.0,6.9)
    W(((5.5,-5.5),(5.5,5.5)),[0.3,0.7],0.9,1.5,2.9); W(((-5.5,5.5),(-5.5,-5.5)),[0.3,0.7],0.9,1.5,2.9)
    W(((5.5,-5.5),(-5.5,-5.5)),[0.3,0.7],0.9,1.5,2.9)
    for h in (1.2,1.65,2.1,2.55,3.0,3.45,3.9,4.35,4.8,5.25): s.band(-5.5,5.5,-5.5,5.5,h,h+0.08,mat='accent',off=0.03)
    # gable log banding front/back, narrowing to ridge
    for v in (-5.5,5.5):
        for h in (5.95,6.4,6.85,7.3):
            half=5.5*(8.2-h)/2.6
            s.seg((-half,v),(half,v),h,h+0.08,mat='accent',off=0.03)
    # dovetail corner blocks, alternating
    for cu,cv in ((-5.5,-5.5),(5.5,-5.5),(5.5,5.5),(-5.5,5.5)):
        for i,h in enumerate((1.0,1.9,2.8,3.7,4.6)):
            s.box(cu-0.22,cu+0.22,cv-0.22,cv+0.22,h,h+0.42,mat='wall' if i%2 else 'accent')
    # strap hinges on front door
    for h in (1.2,2.5): s.box(-0.48,0.1,5.5,5.58,h,h+0.09,mat='accent')
    # inside-centre chimney 16.5 ft wide: stone mass along ridge
    s.box(-0.5,0.5,-2.5,2.5,6.6,8.55,mat='roof')
    s.box(-0.62,0.62,-2.62,2.62,8.55,8.72,mat='accent')
    s.steps(((-5.5,5.5),(5.5,5.5)),0.5,w=1.8,top=0.8,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6 m / total 8.2 m from nomination description + photo proportion; Overture height 3.9875547885894775 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
