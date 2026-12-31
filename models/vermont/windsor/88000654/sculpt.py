#!/usr/bin/env python3
"""Damon Hall (88000654), Hartland, Windsor County, VT.
Evidence: Damon Hall town hall, rectangular c.40x90ft, longer dimension parallel Route 12, slate hip roof deeply projecting eaves modillion cornice (Section 7).
Evidence: Three-bay main southeast facade central gabled entrance portico stuccoed columns, pedimented wall dormer triptych window above.
Evidence: Seven-bay southwest facade brick piers, pedimented gable oculus, central slate gabled dormer paired sash. Photos viewed.
Match: confident (named Hartland Town Hall, point-in-footprint, score 102.8); footprint 26.8x13.8m matches 90x40ft. Chosen 92f5154b-0bca-45a0-8eec-e577e208f0d1 score 102.8 dist 0.0m.
Footprint problem: none major
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -33.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="88000654"; NAME='Damon Hall'; GERS="92f5154b-0bca-45a0-8eec-e577e208f0d1"
ANG=-33.6; EAVE=8.4; TOTAL=12.2
WALL=[0.55, 0.3, 0.22]; ROOF=[0.42, 0.44, 0.48]; ACCENT=[0.62, 0.58, 0.52]; TEXTURE="brick"
ANCHOR=(-72.399636625, 43.5414546)
FOOTPRINTS=[
 {'gersId': '92f5154b-0bca-45a0-8eec-e577e208f0d1', 'version': 3, 'outline': [[-72.3997261, 43.5415731], [-72.3998219, 43.5414695], [-72.3995471, 43.5413361], [-72.3994514, 43.5414397], [-72.3997261, 43.5415731]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e3b6c71c951952c05972704452c54540602e98ae961952c0072461df4ec545408cedff2d921952c075d256804ac54540dad59a9c901952c0c62066e54dc54540e3b6c71c951952c05972704452c54540",-72.399636625,43.5414546)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-13.4,13.4,-6.9,6.9,0,8.4)
    s.roof_hip(-13.4,13.4,-6.9,6.9,8.4,12.2,4.4)
    # openings / identity features
    W(((-13.4,-6.9),(13.4,-6.9)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.1,3.8)
    W(((13.4,6.9),(-13.4,6.9)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.1,3.8)
    W(((-13.4,6.9),(-13.4,-6.9)),[0.167, 0.5, 0.833],1.05,1.1,3.8)
    W(((13.4,-6.9),(13.4,6.9)),[0.167, 0.5, 0.833],1.05,1.1,3.8)
    W(((-13.4,-6.9),(13.4,-6.9)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,5.0,7.9)
    W(((13.4,6.9),(-13.4,6.9)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,5.0,7.9)
    W(((-13.4,6.9),(-13.4,-6.9)),[0.167, 0.5, 0.833],1.05,5.0,7.9)
    W(((13.4,-6.9),(13.4,6.9)),[0.167, 0.5, 0.833],1.05,5.0,7.9)
    s.win(((13.4,-6.9),(13.4,6.9)),0.5,1.5,0.25,3.4,'door')
    # materials / refinement
    s.band(-13.4,13.4,-6.9,6.9,7.7,8.4,mat='trim',off=0.13)

    # stage-5 fix: portico + triptych dormer on short front, oculus gable
    s.box(13.4,16.3,-2.9,2.9,4.75,5.15,mat='trim')
    s.roof_gable(13.4,16.3,-2.9,2.9,5.15,7.3,axis='u',gable='trim',over=0.16)
    for v in (-2.45,2.45):
        s.column(15.85,v,0,4.75,r=0.27,mat='trim')
        s.box(15.55,16.15,v-0.3,v+0.3,4.35,4.75,mat='trim')
        s.box(15.55,16.15,v-0.3,v+0.3,0,0.5,mat='accent')
    for dv in (-1.7,1.7):
        s.win(((13.42,-6.9),(13.42,6.9)),0.5+dv/13.8,0.5,0.6,3.2)
    s.steps(((16.35,-2.2),(16.35,2.2)),0.5,w=3.0,top=0.55,n=4)
    s.box(13.35,14.15,-2.3,2.3,8.1,11.0,mat='wall')
    s.roof_gable(13.3,14.6,-2.3,2.3,11.0,12.15,axis='u',gable='trim',over=0.12)
    for t in (0.2,0.5,0.8):
        s.win(((14.18,-2.3),(14.18,2.3)),t,0.92,8.55,10.65,'arch' if t==0.5 else 'rect')
    s.walls(-3.1,3.1,-7.5,-6.2,0,8.4)
    s.roof_gable(-3.1,3.1,-7.5,-1.5,8.4,11.5,axis='v',over=0.2)
    s.win(((-3.1,-7.54),(3.1,-7.54)),0.5,1.25,9.15,10.45,'disc')
    s.win(((-3.1,-7.54),(3.1,-7.54)),0.5,1.6,5.0,7.9)
    s.dormer(7.6,-6.5,'S',9.0,w=2.3,h=2.0,depth=1.8)
    s.dormer(-7.6,-6.5,'S',9.0,w=2.3,h=2.0,depth=1.8)
    for u in (-11.5,-7.7,-3.85,3.85,7.7,11.5):
        s.box(u-0.32,u+0.32,-7.18,-6.82,0,8.4,mat='wall')
    for seg in (((-13.4,-7.05),(13.4,-7.05)),((13.4,7.05),(-13.4,7.05)),
                ((-13.55,6.9),(-13.55,-6.9)),((13.55,-6.9),(13.55,6.9))):
        s.brackets(seg,8.35,n=20)
    s.band(-13.4,13.4,-6.9,6.9,7.55,7.85,mat='accent',off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.4m/hip 12.2m; Overture height 14.2m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
