#!/usr/bin/env python3
"""NAMCO Block (91001615), Windsor, Windsor County, VT.
Evidence: NAMCO Block: four-story flat-roof brick structure bow fronts concrete detail, nine identical buildings symmetrical facade central entrance flanked bow fronts (Section 7).
Evidence: Wood-frame porches full height at end of each wing, courtyards between rear wings.
Evidence: Photos viewed; bay rhythm from nine-unit repetition.
Match: confident (named, point-in-footprint, score 115); footprint 105x19m rectangle. Chosen 13a14723-ce08-4a87-a27e-1c11656c8874 score 115.0 dist 0.0m.
Footprint problem: footprint simplifies bow fronts/courtyards; bows modelled as cylinders projecting, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -25.1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="91001615"; NAME='NAMCO Block'; GERS="13a14723-ce08-4a87-a27e-1c11656c8874"
ANG=-25.1; EAVE=12.6; TOTAL=13.0
WALL=[0.55, 0.3, 0.22]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.62, 0.58, 0.52]; TEXTURE="brick"
ANCHOR=(-72.38925345, 43.475598375000004)
FOOTPRINTS=[
 {'gersId': '13a14723-ce08-4a87-a27e-1c11656c8874', 'version': 1, 'outline': [[-72.3886178, 43.475468], [-72.3897872, 43.4758806], [-72.3898945, 43.4757249], [-72.3887143, 43.47532], [-72.3886178, 43.475468]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002f69311ddf1852c0b325ab22dcbc454090190346f21852c083e6cea7e9bc4540fa980f08f41852c04ab2b38de4bc4540347ff1b1e01852c03f912749d7bc45402f69311ddf1852c0b325ab22dcbc4540",-72.38925345,43.475598375000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-52.8,52.6,-9.3,9.9,0,12.6)
    s.box(-52.8,52.6,-9.3,9.9,12.6,13.0,mat='roof')
    # openings / identity features
    W(((-52.8,-9.3),(52.6,-9.3)),[0.019, 0.056, 0.093, 0.13, 0.167, 0.204, 0.241, 0.278, 0.315, 0.352, 0.389, 0.426, 0.463, 0.5, 0.537, 0.574, 0.611, 0.648, 0.685, 0.722, 0.759, 0.796, 0.833, 0.87, 0.907, 0.944, 0.981],0.95,0.85,2.75)
    W(((52.6,9.9),(-52.8,9.9)),[0.019, 0.056, 0.093, 0.13, 0.167, 0.204, 0.241, 0.278, 0.315, 0.352, 0.389, 0.426, 0.463, 0.5, 0.537, 0.574, 0.611, 0.648, 0.685, 0.722, 0.759, 0.796, 0.833, 0.87, 0.907, 0.944, 0.981],0.95,0.85,2.75)
    W(((-52.8,9.9),(-52.8,-9.3)),[0.167, 0.5, 0.833],0.95,0.85,2.75)
    W(((52.6,-9.3),(52.6,9.9)),[0.167, 0.5, 0.833],0.95,0.85,2.75)
    W(((-52.8,-9.3),(52.6,-9.3)),[0.019, 0.056, 0.093, 0.13, 0.167, 0.204, 0.241, 0.278, 0.315, 0.352, 0.389, 0.426, 0.463, 0.5, 0.537, 0.574, 0.611, 0.648, 0.685, 0.722, 0.759, 0.796, 0.833, 0.87, 0.907, 0.944, 0.981],0.95,3.75,5.65)
    W(((52.6,9.9),(-52.8,9.9)),[0.019, 0.056, 0.093, 0.13, 0.167, 0.204, 0.241, 0.278, 0.315, 0.352, 0.389, 0.426, 0.463, 0.5, 0.537, 0.574, 0.611, 0.648, 0.685, 0.722, 0.759, 0.796, 0.833, 0.87, 0.907, 0.944, 0.981],0.95,3.75,5.65)
    W(((-52.8,9.9),(-52.8,-9.3)),[0.167, 0.5, 0.833],0.95,3.75,5.65)
    W(((52.6,-9.3),(52.6,9.9)),[0.167, 0.5, 0.833],0.95,3.75,5.65)
    W(((-52.8,-9.3),(52.6,-9.3)),[0.019, 0.056, 0.093, 0.13, 0.167, 0.204, 0.241, 0.278, 0.315, 0.352, 0.389, 0.426, 0.463, 0.5, 0.537, 0.574, 0.611, 0.648, 0.685, 0.722, 0.759, 0.796, 0.833, 0.87, 0.907, 0.944, 0.981],0.95,6.65,8.55)
    W(((52.6,9.9),(-52.8,9.9)),[0.019, 0.056, 0.093, 0.13, 0.167, 0.204, 0.241, 0.278, 0.315, 0.352, 0.389, 0.426, 0.463, 0.5, 0.537, 0.574, 0.611, 0.648, 0.685, 0.722, 0.759, 0.796, 0.833, 0.87, 0.907, 0.944, 0.981],0.95,6.65,8.55)
    W(((-52.8,9.9),(-52.8,-9.3)),[0.167, 0.5, 0.833],0.95,6.65,8.55)
    W(((52.6,-9.3),(52.6,9.9)),[0.167, 0.5, 0.833],0.95,6.65,8.55)
    s.win(((-52.8,-9.3),(52.6,-9.3)),0.5,1.25,0.25,2.85,'door')
    for i in range(9):
     u=-46.7+i*11.7; s.cyl(u,-9.3,2.6,0,12.6,mat='wall',seg=12)
     s.win(((u-1.2,-11.6),(u+1.2,-11.6)),0.5,1.4,0.3,3.4,'door')
    for i in range(8):
     u=-40.8+i*11.7; s.box(u-2.4,u+2.4,9.9,12.3,0,12.6,mat='wall')
    # materials / refinement
    s.band(-52.8,52.6,-9.3,9.9,11.9,12.6,mat='trim',off=0.14)

    # stage-5 fix: fourth row, bow sash, end porches, courtyard, entrance
    for i in range(27):
        t=0.019+i*0.037
        s.win(((-52.8,-9.32),(52.6,-9.32)),t,0.95,9.55,11.45)
        s.win(((52.6,9.92),(-52.8,9.92)),t,0.95,9.55,11.45)
    for i in range(9):
        u=-46.7+i*11.7
        for h0,h1 in ((3.75,5.65),(6.65,8.55),(9.55,11.45)):
            s.win(((u-1.15,-11.82),(u+1.15,-11.82)),0.5,1.3,h0,h1)
        s.band(u-2.7,u+2.7,-11.95,-6.6,12.15,12.6,mat='trim',off=0.08)
    for h in (3.15,6.05,8.95,11.85):
        s.box(-52.8,52.6,-9.48,-9.28,h,h+0.28,mat='trim')
        s.box(-52.8,52.6,9.82,10.02,h,h+0.28,mat='trim')
    for sgn in (-1,1):
        u0=sgn*52.7
        for lvl in range(4):
            h=3.1+lvl*2.9
            s.box(min(u0,u0+sgn*2.4),max(u0,u0+sgn*2.4),-8.6,8.6,h,h+0.28,mat='trim')
            s.rail(((u0+sgn*2.3,-8.4),(u0+sgn*2.3,8.4)),h+0.28,h+1.15,n=18)
        for v in (-8.2,-2.8,2.8,8.2):
            s.column(u0+sgn*2.25,v,0,12.3,r=0.15,mat='trim')
    for i in range(8):
        u=-40.8+i*11.7
        for h0,h1 in ((0.85,2.75),(3.75,5.65),(6.65,8.55),(9.55,11.45)):
            for du in (-1.3,1.3):
                s.win(((u-2.4,12.32),(u+2.4,12.32)),0.5+du/4.8,0.85,h0,h1)
        s.box(u-2.55,u+2.55,9.9,12.45,12.35,12.65,mat='roof')
    s.box(-3.4,3.2,-11.0,-9.25,0,4.4,mat='trim')
    s.win(((-3.4,-11.04),(3.2,-11.04)),0.5,2.2,0.2,3.5,'door')
    s.box(-3.7,3.5,-11.12,-9.2,4.4,5.0,mat='accent')
    s.steps(((-3.4,-11.3),(3.2,-11.3)),0.5,w=3.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 12.6m flat from 4 stories; Overture height 14.8m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
