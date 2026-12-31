#!/usr/bin/env python3
"""Monkton Town Hall (78000225), Monkton, Addison County, VT.
Evidence: Monkton Town Hall: 1-story wood-frame Greek Revival 3x3-bay 32x45ft, rubblestone foundation, slate gable roof, heavy entablature with partial gable returns (Sec.7).
Evidence: Doric corner pilasters, central six-panel door with Doric pilasters/peaked entablature/globe light, 12/12 windows with peaked frames, triangular gable opening.
Evidence: Square cupola blown down and not replaced; heavy chamfered octagonal interior columns noted.
Match: confident (named Monkton Town Hall, score 52.4, 12.6m). Chosen 5e7e5bd0-778f-4fe4-bfef-8eb20a902d28 score 52.4 dist 12.6m.
Footprint problem: none
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 16.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="78000225"; NAME='Monkton Town Hall'; GERS="5e7e5bd0-778f-4fe4-bfef-8eb20a902d28"
ANG=16.0; EAVE=4.9; TOTAL=8.2
WALL=[0.92, 0.9, 0.85]; ROOF=[0.36, 0.38, 0.4]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-73.12422595, 44.25392535)
FOOTPRINTS=[
 {'gersId': '5e7e5bd0-778f-4fe4-bfef-8eb20a902d28', 'version': 1, 'outline': [[-73.1241597, 44.25399], [-73.1243253, 44.2539615], [-73.1242955, 44.2538572], [-73.1241233, 44.2538927], [-73.1241597, 44.25399]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ccbe863bf24752c06ac18bbe822046402f641af2f44752c0b87878cf812046408fe21c75f44752c054ed89647e204640fb8adaa2f14752c0b998558e7f204640ccbe863bf24752c06ac18bbe82204640",-73.12422595,44.25392535)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-6.85,6.85,-4.9,4.9,0,4.9)  # stage-5: documented 32x45ft
    s.roof_gable(-6.85,6.85,-4.9,4.9,4.9,8.2,axis='u')
    # stage-2 identity/openings
    W(((-6.85,-4.9),(6.85,-4.9)),[0.167, 0.5, 0.833],1.05,1.2,4.2,'rect')
    W(((6.85,4.9),(-6.85,4.9)),[0.167, 0.5, 0.833],1.05,1.2,4.2,'rect')
    W(((-6.85,4.9),(-6.85,-4.9)),[0.167, 0.5, 0.833],1.05,1.2,4.2,'rect')
    W(((6.85,-4.9),(6.85,4.9)),[0.167, 0.5, 0.833],1.05,1.2,4.2,'rect')
    s.win(((6.85,-4.9),(6.85,4.9)),0.5,1.35,0.2,2.9,'door')
    for v in (-4.9,4.9):
        for u in (-6.85,6.85): s.box(u-0.28,u+0.28,v-0.28,v+0.28,0,4.9,mat='trim')
    pass  # stage-5: disc replaced by triangular sunburst below
    # stage-3 materials/refinement
    s.band(-6.85,6.85,-4.9,4.9,4.45,4.9,mat='trim',off=0.13); s.band(-6.85,6.85,-4.9,4.9,0,0.55,mat='accent',off=0.07)
    s.steps(((6.85,-4.9),(6.85,4.9)),0.5,w=2.0,top=0.5,n=2)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: large triangular sunburst gable opening with rays
    POLY(((6.85,-4.9),(6.85,4.9)),0.5,4.6,[(-.5,5.15),(.5,5.15),(0,7.55)],'trim')
    POLY(((6.85,-4.9),(6.85,4.9)),0.5,4.0,[(-.5,5.3),(.5,5.3),(0,7.3)],'accent')
    for dt in (-0.14,-0.07,0.0,0.07,0.14):
        POLY(((6.85,-4.9),(6.85,4.9)),0.5+dt,0.14,[(-.5,5.3),(.5,5.3),(.5,6.9),(-.5,6.9)],'trim')
    # Doric door: pilasters, peaked entablature, globe light
    for v in (-1.05,1.05): s.box(6.8,7.15,v-0.2,v+0.2,0,3.3,mat='trim')
    POLY(((6.85,-4.9),(6.85,4.9)),0.5,2.9,[(-.5,3.25),(.5,3.25),(0,3.95)],'trim')
    s.cyl(7.45,0,0.22,3.35,3.8,mat='trim',seg=10)
    # peaked frames over side 12/12 windows; side rhythm made explicit
    for seg in [((-6.85,-4.9),(6.85,-4.9)),((6.85,4.9),(-6.85,4.9))]:
        for t in (0.167,0.5,0.833):
            POLY(seg,t,1.45,[(-.5,4.25),(.5,4.25),(0,4.75)],'trim')
            POLY(seg,t,0.1,[(-.5,1.2),(.5,1.2),(.5,4.2),(-.5,4.2)],'trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.9m/ridge 8.2m from 1 tall story; Overture height null.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
