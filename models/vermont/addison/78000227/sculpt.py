#!/usr/bin/env python3
"""Union Meetinghouse (78000227), Ferrisburg, Addison County, VT.
Evidence: Union Meetinghouse Ferrisburg: gable-front 2-story 3-bay brick American bond, ashlar limestone foundation, slate roof (Sec.7).
Evidence: Doorways topped by Gothic sash, triple-hung Gothic-arched side windows with intersecting tracery, stone lug sills.
Evidence: Two-tier frame tower with Gothic-arch openings, exact copy of fire-destroyed original; now Ferrisburg Community Church.
Match: confident (named Ferrisburg Community Church, 8.3m, score 31.7 just below threshold). Chosen 9174f4fd-8191-4941-b699-49b1e00d884f score 31.7 dist 8.3m.
Footprint problem: none; tower modelled at gable front
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -9.3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="78000227"; NAME='Union Meetinghouse'; GERS="9174f4fd-8191-4941-b699-49b1e00d884f"
ANG=-9.3; EAVE=7.4; TOTAL=17.6
WALL=[0.55, 0.3, 0.22]; ROOF=[0.36, 0.38, 0.4]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="brick"
ANCHOR=(-73.2451334, 44.206070249999996)
FOOTPRINTS=[
 {'gersId': '9174f4fd-8191-4941-b699-49b1e00d884f', 'version': 1, 'outline': [[-73.2450405, 44.2059936], [-73.245011, 44.2061214], [-73.2452263, 44.2061469], [-73.2452558, 44.2060191], [-73.2450405, 44.2059936]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000836c59beae4f52c0b8978fff5d1a4640420a9e42ae4f52c0bc00a02f621a46409fa7a6c9b14f52c0fdd58805631a4640e0096245b24f52c0f96c78d55e1a4640836c59beae4f52c0b8978fff5d1a4640",-73.2451334,44.206070249999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-8.7,8.7,-4.8,4.8,0,7.4)  # stage-5: narrow gable-front church body
    s.roof_gable(-8.7,8.7,-4.8,4.8,7.4,11.0,axis='u')
    # stage-2 identity/openings
    W(((-8.7,-4.8),(8.7,-4.8)),[0.125, 0.375, 0.625, 0.875],1.05,1.2,6.2,'gothic')
    W(((8.7,4.8),(-8.7,4.8)),[0.125, 0.375, 0.625, 0.875],1.05,1.2,6.2,'gothic')
    W(((-8.7,4.8),(-8.7,-4.8)),[0.167, 0.5, 0.833],1.05,1.2,6.2,'gothic')
    W(((8.7,-4.8),(8.7,4.8)),[0.167, 0.5, 0.833],1.05,1.2,6.2,'gothic')
    s.win(((-8.7,4.8),(-8.7,-4.8)),0.5,1.35,0.2,2.9,'door')
    s.box(-10.2,-7.6,-1.8,1.8,9.8,13.0,mat='trim'); s.box(-9.9,-7.9,-1.5,1.5,13.0,15.6,mat='trim')
    s.win(((-9.9,-1.5),(-9.9,1.5)),0.5,1.2,13.5,15.1,'gothic')
    # stage-5: flat/ogee louvered top tier, no pyramid cap
    s.box(-10.05,-7.75,-1.65,1.65,15.6,15.85,mat='trim')
    s.cyl(-8.9,0,1.05,15.85,16.9,mat='trim',seg=8); s.cone(-8.9,0,1.05,16.9,17.6,mat='roof',seg=8)
    for t in (0.22,0.78): s.win(((-8.7,4.8),(-8.7,-4.8)),t,1.2,0.3,3.1,'door')
    # stage-3 materials/refinement
    s.band(-8.7,8.7,-4.8,4.8,6.9,7.4,mat='trim',off=0.12); s.band(-8.7,8.7,-4.8,4.8,0,0.8,mat='accent',off=0.08)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: triple-hung Gothic tracery bars, stone lug sills, recessed twin doors
    for seg in [((-8.7,-4.8),(8.7,-4.8)),((8.7,4.8),(-8.7,4.8))]:
        for t in (0.125,0.375,0.625,0.875):
            for z in (2.85,4.55): POLY(seg,t,1.15,[(-.5,z),(.5,z),(.5,z+0.14),(-.5,z+0.14)],'trim')
            POLY(seg,t,0.12,[(-.5,1.2),(.5,1.2),(.5,6.2),(-.5,6.2)],'trim')
            POLY(seg,t,1.5,[(-.5,0.95),(.5,0.95),(.5,1.18),(-.5,1.18)],'trim')
    for t in (0.22,0.78):
        POLY(((-8.7,4.8),(-8.7,-4.8)),t,1.7,[(-.5,0.1),(.5,0.1),(.5,3.5),(-.5,3.5)],'trim')
        s.win(((-8.7,4.8),(-8.7,-4.8)),t,1.15,0.25,3.25,'door')
        s.win(((-8.7,4.8),(-8.7,-4.8)),t,1.15,3.35,4.6,'gothic')
    for seg in [((-9.9,-1.5),(-9.9,1.5)),((-10.2,-1.8),(-10.2,1.8))]:
        for t in (0.3,0.7): s.win(seg,t,0.7,13.4,15.2,'gothic')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m/ridge 11.0m/tower 17.6m; Overture height 19.4m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
