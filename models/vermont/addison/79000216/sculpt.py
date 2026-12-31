#!/usr/bin/env python3
"""Strong, Samuel Paddock, House (79000216), Vergennes, Addison County, VT.
Evidence: Samuel Paddock Strong House: T-plan post-and-beam nogged brick, clapboard, slate gable roofs; 2.5-story main mass flanked by symmetrical 1.5-story 3-bay wings (Sec.7).
Evidence: Greek Revival corner pilasters with Greek fret, plain entablature/denticulated cornice, pedimented gable front with triangular glazed tympanum light.
Evidence: Original 6/6 sash with functional louvered shutters; wings same detailing simplified. Now Strong House Inn.
Match: matched (named Strong House Inn, score 37.2, 16.8m). Chosen d3390fbb-bea4-43b3-847e-27a4bbbc9d72 score 37.2 dist 16.8m.
Footprint problem: merged footprint main+wings+rear volumes; partition inferred
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -29.8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="79000216"; NAME='Strong, Samuel Paddock, House'; GERS="d3390fbb-bea4-43b3-847e-27a4bbbc9d72"
ANG=-29.8; EAVE=6.8; TOTAL=9.8
WALL=[0.92, 0.9, 0.85]; ROOF=[0.36, 0.38, 0.4]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-73.26126790833334, 44.16138885833333)
FOOTPRINTS=[
 {'gersId': 'd3390fbb-bea4-43b3-847e-27a4bbbc9d72', 'version': 1, 'outline': [[-73.2610731, 44.1614006], [-73.261422, 44.161545], [-73.2614782, 44.1614936], [-73.2614079, 44.1614606], [-73.261417, 44.1614463], [-73.2612988, 44.1613936], [-73.2612708, 44.1614053], [-73.261215, 44.1613657], [-73.2612906, 44.1612993], [-73.2611496, 44.1612279], [-73.2610587, 44.1613003], [-73.2611332, 44.1613281], [-73.2610731, 44.1614006]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000006297f26bb55052c003475dc6a81446401d1d5723bb5052c089eaad81ad1446407c670f0fbc5052c0b44181d2ab144640a05a33e8ba5052c0d84baebdaa14464094675e0ebb5052c0b547b945aa144640fb1e9a1eb95052c050e4a48ba8144640965929a9b85052c05673caeda8144640618e1ebfb75052c01b199aa1a7144640247035fcb85052c0112f9974a514464043d7cfacb65052c0f4d9a61da314464086b58c2fb55052c0e1aafc7ca514464097790668b65052c081b63066a61446406297f26bb55052c003475dc6a8144640",-73.26126790833334,44.16138885833333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-6.0,6.0,-10.7,8.9,0,6.8)
    s.roof_gable(-6.0,6.0,-10.7,8.9,6.8,9.8,axis='v')
    # stage-5: symmetrical 1.5-story wings flanking the main mass, same front plane
    s.walls(-18.0,-6.0,-10.7,-3.9,0,4.4); s.roof_gable(-18.0,-6.0,-10.7,-3.9,4.4,6.6,axis='u')
    s.walls(6.0,18.0,-10.7,-3.9,0,4.4); s.roof_gable(6.0,18.0,-10.7,-3.9,4.4,6.6,axis='u')
    # stage-2 identity/openings
    W(((-6.0,-10.7),(6.0,-10.7)),[0.167, 0.5, 0.833],1.05,1.1,3.2,'rect')
    W(((6.0,8.9),(-6.0,8.9)),[0.167, 0.5, 0.833],1.05,1.1,3.2,'rect')
    W(((-6.0,8.9),(-6.0,-10.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,3.2,'rect')
    W(((6.0,-10.7),(6.0,8.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,3.2,'rect')
    W(((-6.0,-10.7),(6.0,-10.7)),[0.167, 0.5, 0.833],1.05,4.4,6.4,'rect')
    W(((6.0,8.9),(-6.0,8.9)),[0.167, 0.5, 0.833],1.05,4.4,6.4,'rect')
    W(((-6.0,8.9),(-6.0,-10.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.4,6.4,'rect')
    W(((6.0,-10.7),(6.0,8.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.4,6.4,'rect')
    W(((-6.0,1.3),(-6.0,8.9)),[0.25, 0.75],1.05,1.0,3.0,'rect')
    W(((-6.0,1.3),(-6.0,8.9)),[0.25, 0.75],1.05,3.6,4.8,'rect')
    W(((6.0,-0.5),(6.0,-10.7)),[0.25, 0.75],1.05,1.0,3.0,'rect')
    W(((6.0,-0.5),(6.0,-10.7)),[0.25, 0.75],1.05,3.6,4.8,'rect')
    s.win(((-6.0,-10.7),(6.0,-10.7)),0.5,1.35,0.2,2.9,'door')
    pass  # stage-5: disc replaced by triangular tympanum light below
    for u in (-5.7,5.7): s.box(u-0.28,u+0.28,-10.9,-10.4,0,6.8,mat='trim')
    # stage-3 materials/refinement
    for u in (-3,3): s.chimney(u,-1.0,9.0,10.8,w=0.85,mat='accent')
    s.band(-6.0,6.0,-10.7,8.9,6.35,6.8,mat='trim',off=0.12)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: 3-bay wing fronts, Greek fret pilasters, dentils, shutters, tympanum
    for seg in [((-18.0,-10.7),(-6.0,-10.7)),((6.0,-10.7),(18.0,-10.7))]:
        for t in (0.167,0.5,0.833):
            s.win(seg,t,1.05,1.0,3.1)
            for dt in (-0.045,0.045): POLY(seg,t+dt,0.5,[(-.5,1.0),(.5,1.0),(.5,3.1),(-.5,3.1)],'accent')
        for t in (0.25,0.5,0.75): s.win(seg,t,0.85,3.65,4.55)
    for u in (-5.7,5.7):
        for z in (1.4,2.6,3.8,5.0):
            s.box(u-0.34,u+0.34,-10.98,-10.82,z,z+0.34,mat='accent')
    for i in range(24):
        u=-5.75+i*0.5; s.box(u,u+0.24,-10.95,-10.8,6.05,6.32,mat='trim')
    POLY(((-6.0,-10.7),(6.0,-10.7)),0.5,3.4,[(-.5,7.15),(.5,7.15),(0,8.85)],'trim')
    POLY(((-6.0,-10.7),(6.0,-10.7)),0.5,2.8,[(-.5,7.3),(.5,7.3),(0,8.55)],'accent')
    for t in (0.167,0.833):
        for dt in (-0.04,0.04): POLY(((-6.0,-10.7),(6.0,-10.7)),t+dt,0.5,[(-.5,1.1),(.5,1.1),(.5,3.2),(-.5,3.2)],'accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 9.8m from 2.5 stories; Overture height 9.4m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
