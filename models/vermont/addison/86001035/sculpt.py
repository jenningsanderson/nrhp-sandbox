#!/usr/bin/env python3
"""Cornwall Town Hall (86001035), Cornwall, Addison County, VT.
Evidence: Cornwall Town Hall 1880: 2.5-story 3x4-bay Italianate clapboard gable-front, slate roof, twin ridge chimneys, full entablature with returns, pierced ornament, 2/2 sash peaked lintels/shutters (Sec.7 via county survey).
Evidence: c.1905 rear 1-story shed addition.
Match: reassigned: named Cornwall Town Hall footprint a84646ba from neighbouring record candidates; top candidate was church/other. Chosen a84646ba-ba5d-42da-9693-651b1cf85320 score 15.0 dist 184.1m.
Footprint problem: weak match reassessed by name
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -4.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="86001035"; NAME='Cornwall Town Hall'; GERS="a84646ba-ba5d-42da-9693-651b1cf85320"
ANG=-4.5; EAVE=6.8; TOTAL=10.0
WALL=[0.92, 0.9, 0.85]; ROOF=[0.36, 0.38, 0.4]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-73.209330725, 43.96131915)
FOOTPRINTS=[
 {'gersId': 'a84646ba-ba5d-42da-9693-651b1cf85320', 'version': 1, 'outline': [[-73.2091858, 43.9613615], [-73.2094646, 43.9613774], [-73.2094756, 43.9612767], [-73.2091969, 43.961261], [-73.2091858, 43.9613615]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006872d64c634d52c01711c5e40dfb4540ddaa35de674d52c0880e266a0efb4540d7d3580c684d52c012746a1d0bfb45402cfb647b634d52c0cbf5b6990afb45406872d64c634d52c01711c5e40dfb4540",-73.209330725,43.96131915)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-5.7,5.7,-7.8,7.8,0,6.8)
    s.roof_gable(-5.7,5.7,-7.8,7.8,6.8,10.0,axis='v')
    # stage-2 identity/openings
    W(((-5.7,-7.8),(5.7,-7.8)),[0.167, 0.5, 0.833],1.05,1.1,3.2,'rect')
    W(((5.7,7.8),(-5.7,7.8)),[0.167, 0.5, 0.833],1.05,1.1,3.2,'rect')
    W(((-5.7,7.8),(-5.7,-7.8)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.2,'rect')
    W(((5.7,-7.8),(5.7,7.8)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.2,'rect')
    W(((-5.7,-7.8),(5.7,-7.8)),[0.167, 0.5, 0.833],1.05,4.4,6.4,'rect')
    W(((5.7,7.8),(-5.7,7.8)),[0.167, 0.5, 0.833],1.05,4.4,6.4,'rect')
    W(((-5.7,7.8),(-5.7,-7.8)),[0.125, 0.375, 0.625, 0.875],1.05,4.4,6.4,'rect')
    W(((5.7,-7.8),(5.7,7.8)),[0.125, 0.375, 0.625, 0.875],1.05,4.4,6.4,'rect')
    s.win(((-5.7,-7.8),(5.7,-7.8)),0.5,1.35,0.2,2.9,'door')
    s.walls(-5.7,5.7,7.8,10.2,0,3.2); s.roof_shed_v(-5.7,5.7,7.8,10.2,3.2,2.7)  # stage-5: rear shed addition walled
    for u in (-5.4,5.4): s.box(u-0.25,u+0.25,-8.0,-7.5,0,6.8,mat='trim')
    s.win(((-5.7,-7.8),(5.7,-7.8)),0.5,1.0,7.6,8.8,'disc')
    # stage-3 materials/refinement
    for v in (-5,5): s.chimney(0,v,9.2,11.0,w=0.85,mat='accent')
    s.band(-5.7,5.7,-7.8,7.8,6.35,6.8,mat='trim',off=0.13)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: pierced ornament, peaked lintels, shutters, frontispiece, rear addition
    seg=((-5.7,-7.8),(5.7,-7.8))
    for t in (0.167,0.5,0.833):
        for z in (3.25,6.45): POLY(seg,t,1.5,[(-.5,z),(.5,z),(0,z+0.45)],'trim')
        for dt in (-0.05,0.05): POLY(seg,t+dt,0.5,[(-.5,1.1),(.5,1.1),(.5,3.2),(-.5,3.2)],'accent')
    for i in range(11):
        u=-5.0+i*1.0; s.cyl(u,-7.95,0.17,6.15,6.5,mat='trim',seg=10)
    s.brackets(((-5.7,-7.95),(5.7,-7.95)),6.35,n=12)
    for u in (-1.6,1.6): s.box(u-0.32,u+0.32,-8.05,-7.6,0,6.8,mat='trim')
    s.box(-2.0,2.0,-8.1,-7.55,6.35,6.8,mat='trim')
    for t in (0.25,0.5,0.75): s.win(((-5.7,10.2),(5.7,10.2)),t,1.0,1.0,2.6)
    s.win(((-5.7,10.2),(5.7,10.2)),0.5,1.2,0.15,2.7,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 10.0m from 2.5 stories.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
