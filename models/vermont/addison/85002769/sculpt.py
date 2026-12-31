#!/usr/bin/env python3
"""South Starksboro Friends Meeting House and Cemetery (85002769), Starksboro, Addison County, VT.
Evidence: South Starksboro Friends Meeting House: rectangular 1-story clapboard wood frame, centre entrance in three-bay west gable front, sheet-metal roof, brick chimney (Sec.7).
Evidence: Two 9/9 front windows, entablature three-level projecting cornice, rear gable no first-floor openings, narrow clapboards.
Evidence: c.1871 seven-foot front entrance-hall addition; cemetery adjacent not modelled.
Match: confident (named South Starksboro Friends Meeting House, score 47.0, 14.3m). Chosen 0b4972e7-c5c7-4ff6-acb2-9adf8900a974 score 47.0 dist 14.3m.
Footprint problem: none; cemetery not in footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 13.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="85002769"; NAME='South Starksboro Friends Meeting House and Cemetery'; GERS="0b4972e7-c5c7-4ff6-acb2-9adf8900a974"
ANG=13.9; EAVE=4.2; TOTAL=7.0
WALL=[0.92, 0.9, 0.85]; ROOF=[0.58, 0.6, 0.62]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-73.0143644, 44.1675768)
FOOTPRINTS=[
 {'gersId': '0b4972e7-c5c7-4ff6-acb2-9adf8900a974', 'version': 1, 'outline': [[-73.0144612, 44.1675997], [-73.0144349, 44.167524], [-73.0142676, 44.1675539], [-73.0142939, 44.1676296], [-73.0144612, 44.1675997]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e643abeeec4052c0e2282fe873154640f2da5b80ec4052c0c6a52a6d711546401dd9a6c2e94052c09c68fc67721546401142f630ea4052c0b8eb00e374154640e643abeeec4052c0e2282fe873154640",-73.0143644,44.1675768)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-6.9,6.9,-4.3,4.3,0,4.2)
    s.roof_gable(-6.9,6.9,-4.3,4.3,4.2,7.0,axis='u')
    # stage-2 identity/openings
    W(((-6.9,-4.3),(6.9,-4.3)),[0.167, 0.5, 0.833],1.05,1.1,3.4,'rect')
    W(((6.9,4.3),(-6.9,4.3)),[0.167, 0.5, 0.833],1.05,1.1,3.4,'rect')
    W(((-6.9,4.3),(-6.9,-4.3)),[0.167, 0.5, 0.833],1.05,1.1,3.4,'rect')
    W(((6.9,-4.3),(6.9,4.3)),[0.167, 0.5, 0.833],1.05,1.1,3.4,'rect')
    s.win(((-6.9,4.3),(-6.9,-4.3)),0.5,1.35,0.2,2.9,'door')
    s.box(-8.6,-6.9,-2.2,2.2,0,3.4,mat='wall'); s.roof_gable(-8.6,-6.9,-2.2,2.2,3.4,4.8,axis='u',over=0.12)
    s.win(((-6.9,4.3),(-6.9,-4.3)),0.5,0.9,5.0,6.2)
    # stage-3 materials/refinement
    s.chimney(5.5,0,6.2,8.0,w=0.75,mat='accent'); s.band(-6.9,6.9,-4.3,4.3,0,0.5,mat='accent',off=0.07)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: entrance-hall addition fenestrated, 3-level cornice, 9/9 front sash
    s.win(((-8.6,-2.2),(-8.6,2.2)),0.5,1.35,0.2,2.9,'door')
    for seg in [((-8.6,-2.2),(-6.9,-2.2)),((-6.9,2.2),(-8.6,2.2))]:
        s.win(seg,0.5,0.9,1.1,2.7)
    POLY(((-8.6,-2.2),(-8.6,2.2)),0.5,3.2,[(-.5,3.35),(.5,3.35),(0,4.55)],'trim')
    for z,off in ((3.85,0.1),(4.02,0.16),(4.19,0.22)):
        s.band(-6.9,6.9,-4.3,4.3,z,z+0.15,mat='trim',off=off)
    seg=((-6.9,4.3),(-6.9,-4.3))
    for t in (0.167,0.833):
        s.win(seg,t,1.25,1.15,3.55)
        for dz in (1.95,2.75): POLY(seg,t,1.25,[(-.5,dz),(.5,dz),(.5,dz+0.11),(-.5,dz+0.11)],'trim')
        POLY(seg,t,0.09,[(-.5,1.15),(.5,1.15),(.5,3.55),(-.5,3.55)],'trim')
    s.steps(((-8.6,-2.2),(-8.6,2.2)),0.5,w=2.0,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m/ridge 7.0m; Overture height 8.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
