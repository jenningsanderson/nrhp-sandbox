#!/usr/bin/env python3
"""Steele, Herbert and Eliza, House (16000406), W. Scott Lake Dr., Scott City.
Evidence read/viewed: NPS nomination Section 7 + photos (see README). Ca.1894 two-level limestone house built into east-facing slope: west elevation one story, east two stories, square plan 30x30 ft, eaves 25 ft above grade at rear, wood-shingled deck-on-hip roof with boxed eaves, central brick chimney removed (cap at peak). Yellow-white limestone: lower random rubble with smooth coursed quoins, large canted water table, upper smooth-cut courses with two rough contrasting bands, protruding flat stone lintels. West main facade symmetrical four bays (window, historic 2-light door, modern slab door, window), centred shed-roof porch (now concrete slab, steel posts) sheltering both doors. North/south lower windows (north 2, south 3); east rear three bays each level with centre lower door. Springhouse 8 ft square 30 ft north and pond are separate contributing resources, not modelled. Photos embedded in Text PDF (historic west elevation, floor plans) viewed; Photos PDF is not-digitized placeholder PNG.
MATCH: Chosen named 'Steele Home Museum' GERS score 103.5 point-in-footprint, dist 0.0 m, area 45.9 m2, name-sim 0.54, margin 103.5. Identity confident, BUT footprint is a 9.2x5.0 m rotated rectangle vs nomination 30x30 ft (9.1x9.1 m): west facade length correct, E-W depth about half. Flagged footprint too-small; model rooted in footprint with depth compressed, heights from nomination. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 9.2m at 76deg, v depth 5.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="16000406"; NAME="Steele, Herbert and Eliza, House"; GERS="40c22ac0-3559-46ce-9299-9a282406f666"
ANG=76; EAVE=5.2; TOTAL=7.6; W=9.2; D=5.0
WALL=[0.85, 0.79, 0.62, 1]; ROOF=[0.48, 0.4, 0.32, 1]; ACCENT=[0.28, 0.22, 0.17, 1]; TEXTURE="ashlar"
ANCHOR=(-100.91856419999999,38.673325750000004)
FOOTPRINTS=[
 {'gersId': '40c22ac0-3559-46ce-9299-9a282406f666', 'version': 1, 'outline': [[-100.9185488, 38.6732802], [-100.9185239, 38.6733608], [-100.9185796, 38.6733713], [-100.9186045, 38.6732907], [-100.9185488, 38.6732802]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000ecf1e780c93a59c0ad05ac0b2e5643400ac67718c93a59c04634cbaf3056434075311702ca3a59c052c8df0731564340575d876aca3a59c0b999c0632e564340ecf1e780c93a59c0ad05ac0b2e564340",-100.91856419999999,38.673325750000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (two stone levels, deck-on-hip roof)
    s.walls(-4.6,4.6,-2.5,2.5,0,2.6)
    s.walls(-4.6,4.6,-2.5,2.5,2.6,5.2)
    # stage-5 slope legibility: grade wedges rising to west (+v, one story above grade; east -v two stories)
    for u in (-4.65,4.65):
        s.B.g.triangle("trim",P(T(u,2.6),2.6),P(T(u,-2.6),0.0),P(T(u,2.6),0.0))
    s.box(-4.6,4.6,2.5,2.75,0,2.6,mat='trim')  # west grade bank against lower level
    s.roof_hip(-4.6,4.6,-2.5,2.5,5.2,7.3,inset=2.2,over=0.4)
    s.box(-1.6,1.6,-0.7,0.7,7.3,7.6,mat='roof')
    # Stage 2: openings/features (west front at +v, east rear at -v)
    Wd=((4.6,2.5),(-4.6,2.5)); E=((-4.6,-2.5),(4.6,-2.5))
    Lf=((-4.6,2.5),(-4.6,-2.5)); Rt=((4.6,-2.5),(4.6,2.5))
    s.win(Wd,0.14,1.05,2.95,4.95); s.win(Wd,0.86,1.05,2.95,4.95)
    s.win(Wd,0.38,1.15,2.65,4.95,'door'); s.win(Wd,0.62,1.15,2.65,4.95,'door')
    for t in (0.18,0.82): s.win(E,t,0.9,3.0,4.9); s.win(E,t,0.9,0.6,2.3)
    s.win(E,0.5,0.9,3.0,4.9); s.win(E,0.5,1.05,0.15,2.35,'door')
    for t in (0.22,0.5,0.78): s.win(Lf,t,0.8,0.6,2.3)
    for t in (0.3,0.7): s.win(Rt,t,0.85,0.6,2.3)
    # Stage 3: materials/refinement
    s.band(-4.6,4.6,-2.5,2.5,2.45,2.85,mat='trim',off=0.1)
    s.band(-4.6,4.6,-2.5,2.5,3.6,3.76,mat='trim',off=0.04)  # stage-5 contrasting bands lightened/thinned
    s.band(-4.6,4.6,-2.5,2.5,4.5,4.66,mat='trim',off=0.04)
    s.band(-4.6,4.6,-2.5,2.5,4.95,5.2,mat='trim',off=0.08)
    s.box(-3.3,3.3,2.5,4.35,2.55,2.75,mat='trim')
    s.roof_shed_v(-3.3,3.3,2.45,4.4,5.3,4.8,over=0.12)
    for u in (-3.05,-1.0,1.0,3.05): s.column(u,4.15,2.75,4.85,r=0.09,mat='accent')
    s.box(-0.35,0.35,-0.35,0.35,7.55,7.75,mat='trim')
    s.steps(Wd,0.5,w=2.6,top=2.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m upper level above west grade; total 7.6m approx 25-ft rear eave-to-grade scale from nomination, deck-hip peak estimated from photos.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
