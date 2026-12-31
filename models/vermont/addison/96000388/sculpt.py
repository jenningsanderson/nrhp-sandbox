#!/usr/bin/env python3
"""Cotton Free Library (96000388), Weybridge, Addison County, VT.
Evidence: Cotton Free Library Weybridge: one-story 3x3-bay Colonial Revival rock-faced concrete block, hipped green slate roof projecting eaves, 30x40ft (Sec.7).
Evidence: Projecting monumental gable-front portico east, circular marble tympanum window, paired Tuscan/Doric columns, 3/1 windows, double entrance doors.
Evidence: Raised concrete-block foundation, rock-faced watertable, concrete-block chimney corbelled cap.
Match: confident (named Weybridge Public Library, score 43.5, 9.3m). Chosen 76b9aab3-9bcb-4fb1-a0b5-79bced7a668a score 55.1 dist 9.9m.
Footprint problem: none
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 6.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="96000388"; NAME='Cotton Free Library'; GERS="76b9aab3-9bcb-4fb1-a0b5-79bced7a668a"
ANG=6.5; EAVE=4.6; TOTAL=7.4
WALL=[0.62, 0.6, 0.57]; ROOF=[0.32, 0.45, 0.38]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="ashlar"
ANCHOR=(-73.21561075, 44.06494405)
FOOTPRINTS=[
 {'gersId': '76b9aab3-9bcb-4fb1-a0b5-79bced7a668a', 'version': 1, 'outline': [[-73.2155456, 44.0649927], [-73.2156895, 44.0649809], [-73.2156759, 44.0648954], [-73.215532, 44.0649072], [-73.2155456, 44.0649927]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fdb2c57fcb4d52c0477d48ae51084640cc2555dbcd4d52c0ad2e4c4b5108464043424aa2cd4d52c09654127e4e08464074cfba46cb4d52c031a30ee14e084640fdb2c57fcb4d52c0477d48ae51084640",-73.21561075,44.06494405)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-6.1,6.1,-4.6,4.6,0,4.6)
    s.roof_hip(-6.1,6.1,-4.6,4.6,4.6,7.4,2.9)
    # stage-2 identity/openings
    W(((-6.1,-4.6),(6.1,-4.6)),[0.167, 0.5, 0.833],1.05,1.4,3.8,'rect')
    W(((6.1,4.6),(-6.1,4.6)),[0.167, 0.5, 0.833],1.05,1.4,3.8,'rect')
    W(((-6.1,4.6),(-6.1,-4.6)),[0.167, 0.5, 0.833],1.05,1.4,3.8,'rect')
    W(((6.1,-4.6),(6.1,4.6)),[0.167, 0.5, 0.833],1.05,1.4,3.8,'rect')
    s.win(((6.1,-4.6),(6.1,4.6)),0.5,1.35,0.2,2.9,'door')
    s.box(6.1,9.0,-2.8,2.8,0,0.7,mat='wall')
    for v in (-2.4,-1.5,1.5,2.4): s.column(8.6,v,0.7,4.6,r=0.24)
    s.box(6.0,9.1,-3.0,3.0,4.6,5.05,mat='trim'); s.roof_gable(6.0,9.1,-3.0,3.0,5.05,6.7,axis='u',over=0.18)
    s.win(((9.1,-3.0),(9.1,3.0)),0.5,1.1,5.3,6.3,'disc')
    # stage-3 materials/refinement
    s.chimney(-4.5,0,6.6,8.6,w=0.8,mat='accent'); s.band(-6.1,6.1,-4.6,4.6,0,1.0,mat='accent',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/hip 7.4m; Overture height 6.4m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
