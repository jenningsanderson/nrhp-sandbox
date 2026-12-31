#!/usr/bin/env python3
"""Addison Baptist Church (78003202), Addison, Addison County, VT.
Evidence: 1816 Addison Baptist Church: large 2-story rectangular post-and-beam clapboard, stone foundation, 3 bays wide x 3 wider bays deep, panelled pilasters, full entablature/pediment (Sec.7).
Evidence: Three-tier tower: cubical clapboard first stage on ridge, flushboard second stage with louvered panels, chamfered tapering square slate spire with ball finial.
Evidence: 1962 rear clapboard gable ell; basement 10-light windows.
Match: confident (named Addison Baptist Church, score 41.1, 23.9m). Chosen 591e65d6-235f-4ab2-b870-a626ac8e3e5b score 41.1 dist 23.9m.
Footprint problem: footprint rectangle merges main block and rear ell zone
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -4.4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="78003202"; NAME='Addison Baptist Church'; GERS="591e65d6-235f-4ab2-b870-a626ac8e3e5b"
ANG=-4.4; EAVE=7.2; TOTAL=17.8
WALL=[0.92, 0.9, 0.85]; ROOF=[0.36, 0.38, 0.4]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-73.30285745, 44.08867775)
FOOTPRINTS=[
 {'gersId': '591e65d6-235f-4ab2-b870-a626ac8e3e5b', 'version': 1, 'outline': [[-73.3029895, 44.0886303], [-73.3027371, 44.0886163], [-73.3027254, 44.0887252], [-73.3029778, 44.0887392], [-73.3029895, 44.0886303]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000262122e645352c0a3f7d73c580b46404cf26d0b605352c03e3267c7570b4640c92a5bda5f5352c0602aec585b0b46407f9afffc635352c0c5ef5cce5b0b46400262122e645352c0a3f7d73c580b4640",-73.30285745,44.08867775)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    # stage-5: main church split from lower 1962 rear ell
    s.walls(-2.0,10.1,-6.0,6.0,0,7.2); s.roof_gable(-2.0,10.1,-6.0,6.0,7.2,10.8,axis='u')
    s.walls(-10.1,-2.0,-5.6,5.6,0,5.0,mat='trim'); s.roof_gable(-10.1,-2.0,-5.6,5.6,5.0,7.4,axis='u')
    # stage-2 identity/openings
    W(((-10.1,-6.0),(10.1,-6.0)),[0.167, 0.5, 0.833],1.05,1.2,3.4,'rect')
    W(((10.1,6.0),(-10.1,6.0)),[0.167, 0.5, 0.833],1.05,1.2,3.4,'rect')
    W(((-10.1,6.0),(-10.1,-6.0)),[0.167, 0.5, 0.833],1.05,1.2,3.4,'rect')
    W(((10.1,-6.0),(10.1,6.0)),[0.167, 0.5, 0.833],1.05,1.2,3.4,'rect')
    W(((-10.1,-6.0),(10.1,-6.0)),[0.167, 0.5, 0.833],1.05,4.6,6.8,'rect')
    W(((10.1,6.0),(-10.1,6.0)),[0.167, 0.5, 0.833],1.05,4.6,6.8,'rect')
    W(((-10.1,6.0),(-10.1,-6.0)),[0.167, 0.5, 0.833],1.05,4.6,6.8,'rect')
    W(((10.1,-6.0),(10.1,6.0)),[0.167, 0.5, 0.833],1.05,4.6,6.8,'rect')
    s.win(((10.1,-6.0),(10.1,6.0)),0.5,1.35,0.2,2.9,'door')
    s.box(7.2,10.1,-2.0,2.0,10.2,12.6,mat='wall'); s.box(7.6,9.8,-1.6,1.6,12.6,14.8,mat='trim')
    s.win(((9.8,-1.6),(9.8,1.6)),0.5,1.0,13.0,14.3,'arch')
    # stage-5: chamfered tapering spire + ball finial
    s.pyramid(8.7,0,1.35,1.35,14.8,16.1,mat='roof'); s.pyramid(8.7,0,0.85,0.85,16.1,17.15,mat='roof')
    s.cyl(8.7,0,0.16,17.15,17.45,mat='trim',seg=10); s.cone(8.7,0,0.3,17.45,17.8,mat='trim',seg=10)
    for v in (-6.0,-2.0,2.0,6.0): s.box(9.85,10.35,v-0.28,v+0.28,0,7.2,mat='trim')
    # stage-3 materials/refinement
    s.band(-10.1,10.1,-6.0,6.0,6.75,7.2,mat='trim',off=0.13); s.band(-10.1,10.1,-6.0,6.0,0,0.7,mat='accent',off=0.07)
    s.steps(((10.1,-6.0),(10.1,6.0)),0.5,w=2.4,top=0.6,n=2)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: panelled pilaster bays, entablature, tall 15/15 over basement windows
    for seg in [((-2.0,-6.0),(10.1,-6.0)),((10.1,6.0),(-2.0,6.0))]:
        for t in (0.02,0.35,0.68,0.98):
            POLY(seg,t,0.55,[(-.5,0.7),(.5,0.7),(.5,6.75),(-.5,6.75)],'trim')
            POLY(seg,t,0.3,[(-.5,1.2),(.5,1.2),(.5,6.2),(-.5,6.2)],'wall')
        for t in (0.185,0.515,0.83):
            s.win(seg,t,1.25,2.1,6.5)
            POLY(seg,t,0.09,[(-.5,2.1),(.5,2.1),(.5,6.5),(-.5,6.5)],'trim')
            POLY(seg,t,1.25,[(-.5,4.25),(.5,4.25),(.5,4.4),(-.5,4.4)],'trim')
            s.win(seg,t,1.1,0.85,1.75)
    s.band(-2.0,10.1,-6.0,6.0,6.45,6.78,mat='trim',off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/ridge 10.8m/spire 17.8m; Overture height 10.8m is ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
