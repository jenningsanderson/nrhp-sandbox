#!/usr/bin/env python3
"""Fletcher, Paris and Anna, House (99000218), Bridport, Addison County, VT.
Evidence: Paris and Anna Fletcher House c.1826 Federal clapboard, rubblestone foundation, earlier 1813-15 kitchen ell rear two-story shallow gable (Sec.7).
Evidence: Two-story Doric portico front treated in antis ~6ft projection, pedimented gable on four attenuated columns plinths, flush-board tympanum, mutule entablature.
Evidence: 2/2 sash replacement, louvered shutters, semi-elliptical louvered fanlight, sidelights, brick store associated separate.
Match: confident (score 33.1 weak, 6.3m). Chosen dd6a43bf-1aff-41ab-8747-08465f5b91d7 score 33.7 dist 6.3m.
Footprint problem: weak score, near point; main+ell merged footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -5.4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="99000218"; NAME='Fletcher, Paris and Anna, House'; GERS="dd6a43bf-1aff-41ab-8747-08465f5b91d7"
ANG=-5.4; EAVE=6.4; TOTAL=9.0
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-73.3130382875, 43.9852653625)
FOOTPRINTS=[
 {'gersId': 'dd6a43bf-1aff-41ab-8747-08465f5b91d7', 'version': 1, 'outline': [[-73.3129921, 43.9853356], [-73.3131888, 43.9853491], [-73.3132009, 43.9852579], [-73.313073, 43.9852491], [-73.3130765, 43.9852228], [-73.3128883, 43.9852098], [-73.3128836, 43.9852452], [-73.3130031, 43.9852534], [-73.3129921, 43.9853356]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000025a0410085452c0d2ca187a1ffe45404e5e09490b5452c04fd257eb1ffe4540faa4c97b0b5452c015504dee1cfe4540ae105663095452c0eb747ba41cfe45405a290472095452c004a3dcc71bfe454044f3a55c065452c06f59cf5a1bfe45401b5def48065452c03f45c4831cfe4540fc82273e085452c0eba28dc81cfe4540025a0410085452c0d2ca187a1ffe4540",-73.3130382875,43.9852653625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-6.4,6.4,-4.4,4.4,0,6.4)
    s.roof_gable(-6.4,6.4,-4.4,4.4,6.4,9.0,axis='u')
    # stage-5: rear kitchen ell lowered to subordinate shallow-gable volume
    s.walls(6.4,13.6,-3.7,3.7,0,3.9); s.roof_gable(6.4,13.6,-3.7,3.7,3.9,5.9,axis='u')
    # stage-2 identity/openings
    W(((-6.4,-4.4),(6.4,-4.4)),[0.167, 0.5, 0.833],1.05,1.1,3.2,'rect')
    W(((6.4,4.4),(-6.4,4.4)),[0.167, 0.5, 0.833],1.05,1.1,3.2,'rect')
    W(((-6.4,4.4),(-6.4,-4.4)),[0.5],1.05,1.1,3.2,'rect')
    W(((6.4,-4.4),(6.4,4.4)),[0.5],1.05,1.1,3.2,'rect')
    W(((-6.4,-4.4),(6.4,-4.4)),[0.167, 0.5, 0.833],1.05,4.4,6.0,'rect')
    W(((6.4,4.4),(-6.4,4.4)),[0.167, 0.5, 0.833],1.05,4.4,6.0,'rect')
    W(((-6.4,4.4),(-6.4,-4.4)),[0.5],1.05,4.4,6.0,'rect')
    W(((6.4,-4.4),(6.4,4.4)),[0.5],1.05,4.4,6.0,'rect')
    W(((6.4,-4.1),(14.6,-4.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.2,'rect')
    W(((14.6,4.1),(6.4,4.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.2,'rect')
    W(((6.4,4.1),(6.4,-4.1)),[0.167, 0.5, 0.833],1.05,1.1,3.2,'rect')
    W(((14.6,-4.1),(14.6,4.1)),[0.167, 0.5, 0.833],1.05,1.1,3.2,'rect')
    W(((6.4,-4.1),(14.6,-4.1)),[0.125, 0.375, 0.625, 0.875],1.05,4.4,5.8,'rect')
    W(((14.6,4.1),(6.4,4.1)),[0.125, 0.375, 0.625, 0.875],1.05,4.4,5.8,'rect')
    W(((6.4,4.1),(6.4,-4.1)),[0.167, 0.5, 0.833],1.05,4.4,5.8,'rect')
    W(((14.6,-4.1),(14.6,4.1)),[0.167, 0.5, 0.833],1.05,4.4,5.8,'rect')
    s.win(((-6.4,4.4),(-6.4,-4.4)),0.5,1.35,0.2,2.9,'door')
    s.box(-8.2,-6.4,-4.4,4.4,0,0.6,mat='wall')
    for v in (-3.9,-1.3,1.3,3.9): s.column(-7.9,v,0.6,6.4,r=0.24)
    s.box(-8.35,-6.3,-4.65,4.65,6.4,6.95,mat='trim'); s.roof_gable(-8.35,-6.3,-4.65,4.65,6.95,8.9,axis='u',over=0.15)
    pass  # stage-5: fanlight/tympanum below
    # stage-3 materials/refinement
    s.chimney(5.8,0,8.2,10.2,w=0.85,mat='accent'); s.chimney(13.5,0,7.8,9.8,w=0.85,mat='accent')
    s.band(-6.4,6.4,-4.4,4.4,5.95,6.4,mat='trim',off=0.12)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: semi-elliptical fanlight, sidelights, shutters, mutules, tympanum
    seg=((-6.4,4.4),(-6.4,-4.4))
    s.win(seg,0.5,1.9,2.95,3.95,'arch')
    for t in (0.41,0.59): s.win(seg,t,0.36,0.3,2.9)
    for t in (0.167,0.833):
        for dt in (-0.045,0.045): POLY(seg,t+dt,0.5,[(-.5,1.1),(.5,1.1),(.5,3.2),(-.5,3.2)],'accent')
    for i in range(15):
        v=-4.2+i*0.6; s.box(-8.42,-8.28,v,v+0.3,6.05,6.4,mat='accent')
    POLY(((-8.35,4.65),(-8.35,-4.65)),0.5,7.6,[(-.5,6.98),(.5,6.98),(0,8.75)],'trim')
    s.win(((-8.35,4.65),(-8.35,-4.65)),0.5,1.5,7.15,8.15,'arch')
    for v in (-3.9,-1.3,1.3,3.9):
        s.box(-8.25,-7.55,v-0.42,v+0.42,0.6,0.95,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 9.0m; Overture height 7.0m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
