#!/usr/bin/env python3
"""School House and Town Hall (88001045), Leicester, Addison County, VT.
Evidence: Leicester School House and Town Hall c.1858: two-story wood clapboard late Greek Revival, main block 26x36ft gable facing green, 1-story ell 14x25ft offset 2ft west (Sec.7).
Evidence: Massive frontispiece wide paneled pilasters, raking box cornice gable returns, original slate main roof, 6/6 sash, fieldstone foundations.
Match: confident (named Leicester Town Hall, score 43.0, 1.3m). Chosen 85aadc12-54d6-4e1e-898c-363aea831892 score 39.4 dist 0.6m.
Footprint problem: merged main+ell footprint partition inferred
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 88.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="88001045"; NAME='School House and Town Hall'; GERS="85aadc12-54d6-4e1e-898c-363aea831892"
ANG=88.6; EAVE=6.2; TOTAL=9.0
WALL=[0.92, 0.9, 0.85]; ROOF=[0.36, 0.38, 0.4]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-73.10856703333333, 43.86623111666666)
FOOTPRINTS=[
 {'gersId': '85aadc12-54d6-4e1e-898c-363aea831892', 'version': 1, 'outline': [[-73.1085166, 43.8661371], [-73.1085131, 43.8662445], [-73.1085664, 43.8662454], [-73.1085643, 43.8663099], [-73.1086181, 43.8663109], [-73.1086237, 43.8661389], [-73.1085166, 43.8661371]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ae049ceff14652c0182d9b94ddee454001ecede0f14652c081eb8a19e1ee4540725c7cc0f24652c0bca71721e1ee4540d780adb7f24652c0bb59283ee3ee45403cd05499f34652c08cd58b46e3ee454083c4d1b0f34652c08fa5b4a3ddee4540ae049ceff14652c0182d9b94ddee4540",-73.10856703333333,43.86623111666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-7.6,3.2,-4.0,4.0,0,6.2)
    s.roof_gable(-7.6,3.2,-4.0,4.0,6.2,9.0,axis='u')
    s.walls(3.2,10.8,-3.7,0.6,0,3.6)
    s.roof_gable(3.2,10.8,-3.7,0.6,3.6,5.6,axis='u')
    # stage-2 identity/openings
    W(((-7.6,-4.0),(3.2,-4.0)),[0.167, 0.5, 0.833],1.05,1.1,3.0,'rect')
    W(((3.2,4.0),(-7.6,4.0)),[0.167, 0.5, 0.833],1.05,1.1,3.0,'rect')
    W(((-7.6,4.0),(-7.6,-4.0)),[0.167, 0.5, 0.833],1.05,1.1,3.0,'rect')
    W(((3.2,-4.0),(3.2,4.0)),[0.167, 0.5, 0.833],1.05,1.1,3.0,'rect')
    W(((-7.6,-4.0),(3.2,-4.0)),[0.167, 0.5, 0.833],1.05,4.0,5.8,'rect')
    W(((3.2,4.0),(-7.6,4.0)),[0.167, 0.5, 0.833],1.05,4.0,5.8,'rect')
    W(((-7.6,4.0),(-7.6,-4.0)),[0.167, 0.5, 0.833],1.05,4.0,5.8,'rect')
    W(((3.2,-4.0),(3.2,4.0)),[0.167, 0.5, 0.833],1.05,4.0,5.8,'rect')
    W(((3.2,-3.7),(10.8,-3.7)),[0.167, 0.5, 0.833],1.05,1.0,2.8,'rect')
    W(((10.8,0.6),(3.2,0.6)),[0.167, 0.5, 0.833],1.05,1.0,2.8,'rect')
    W(((3.2,0.6),(3.2,-3.7)),[0.25, 0.75],1.05,1.0,2.8,'rect')
    W(((10.8,-3.7),(10.8,0.6)),[0.25, 0.75],1.05,1.0,2.8,'rect')
    s.win(((-7.6,4.0),(-7.6,-4.0)),0.5,1.35,0.2,2.9,'door')
    for v in (-1.9,1.9): s.box(-8.15,-7.3,v-0.55,v+0.55,0,6.2,mat='trim')  # stage-5: massive paneled pilasters
    s.box(-8.05,-7.35,-2.3,2.3,5.6,6.2,mat='trim'); s.win(((-7.6,4.0),(-7.6,-4.0)),0.5,1.1,6.9,8.1)
    # stage-3 materials/refinement
    s.chimney(-2.0,0,8.2,10.2,w=0.85,mat='accent'); s.band(-7.6,3.2,-4.0,4.0,5.75,6.2,mat='trim',off=0.12)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: pilaster panels, raking cornice/gable returns, 6/6 sash
    seg=((-7.6,4.0),(-7.6,-4.0))
    for t in (0.262,0.738):
        for z0,z1 in ((0.7,2.6),(3.1,5.0)):
            POLY(seg,t,0.62,[(-.5,z0),(.5,z0),(.5,z1),(-.5,z1)],'accent')
    POLY(seg,0.5,4.9,[(-.5,6.25),(.5,6.25),(0,8.75)],'trim')
    POLY(seg,0.5,4.2,[(-.5,6.45),(.5,6.45),(0,8.45)],'wall')
    for t in (0.167,0.833):
        for z0,z1 in ((1.1,3.2),(4.4,6.0)):
            POLY(seg,t,0.09,[(-.5,z0),(.5,z0),(.5,z1),(-.5,z1)],'trim')
            POLY(seg,t,1.05,[(-.5,(z0+z1)/2),(.5,(z0+z1)/2),(.5,(z0+z1)/2+0.12),(-.5,(z0+z1)/2+0.12)],'trim')
    for sseg in [((-7.6,-4.0),(3.2,-4.0)),((3.2,4.0),(-7.6,4.0))]:
        POLY(sseg,0.5,10.8,[(-.5,5.95),(.5,5.95),(.5,6.25),(-.5,6.25)],'trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 9.0m; Overture height 8.5m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
