#!/usr/bin/env python3
"""Fisher, James M., House (86002146), 598 Pioneer Rd., Weiser, Idaho.
Evidence read/viewed: Large two-story detached red-brick residence, basically rectangular, hipped roof with three lower cross gables (front south, east, west, off-center, partial eave returns), common-bond brick, sandstone lintels/sills, 1914 second story over rear kitchen, large symmetrical porch wrapping front and both sides with gable over front steps, Tuscan columns on brick pedestals, white sand-lime brick railing, one-over-one sash, leaded transoms, stained-glass window SW corner, cut shingles in gables. Modern garage west and metal shed rear noncontributing. Photo view from southwest.
MATCH: REJECTED nearest candidate 0 (score 28.0, 12.0m, 91.7m2 7.3x12.6m): too small for one of largest private homes in Weiser with wraparound porch. Chosen candidate 1 score 21.7 dist 18.3m area 244.8m2, nearest defensible <=25m on Pioneer Rd, assumptive flagged. Candidate 2 south strip garage-scale. No duplicate GERS.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg (front facade at low v), v inward.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002146"; NAME='Fisher, James M., House'; GERS="e07c9c64-5e01-4b64-8753-bdaa2db8d920"
ANG=0; EAVE=6.6; TOTAL=9.8
WALL=[0.56, 0.28, 0.21, 1]; ROOF=[0.32, 0.29, 0.26, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.976857470,44.253263730)
FOOTPRINTS=[
 {'gersId': 'e07c9c64-5e01-4b64-8753-bdaa2db8d920', 'version': 2, 'outline': [[-116.9769493, 44.2533458], [-116.9769494, 44.2532576], [-116.9769719, 44.2532576], [-116.976972, 44.2531841], [-116.9767901, 44.253184], [-116.97679, 44.2532371], [-116.9767654, 44.253237], [-116.9767653, 44.2532942], [-116.9768107, 44.2532942], [-116.9768106, 44.2533457], [-116.9769493, 44.2533458]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000068565b56863e5dc01bca9aa26d20464032b6c656863e5dc052bbbabe6a2046401ae725b5863e5dc052bbbabe6a204640e54691b5863e5dc000af2a56682046409fa39fba833e5dc06bef535568204640d44334ba833e5dc02351c3126a20464052370653833e5dc08e91ec116a20464087d79a52833e5dc01ca2c0f16b20464081b80611843e5dc01ca2c0f16b204640b6589b10843e5dc0860ac4a16d20464068565b56863e5dc01bca9aa26d204640",-116.976857470,44.253263730)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.3,5.4,-6.2,3.4,0,6.6)
    s.roof_hip(-7.3,5.4,-6.2,3.4,6.6,9.8,4.2,over=0.35)
    s.walls(-7.3,3.7,3.4,9.1,0,6.2)
    s.roof_gable(-7.3,3.7,3.4,9.1,6.2,8.4,axis='u',over=0.35)
    s.box(-9.1,7.3,-8.8,-6.2,0,0.7,mat='trim')
    s.roof_hip(-9.1,7.3,-8.8,-6.2,3.6,4.45,1.1,over=0.22)
    s.column(-8.80,-8.55,0.7,3.6,0.13)
    s.column(-6.17,-8.55,0.7,3.6,0.13)
    s.column(-3.53,-8.55,0.7,3.6,0.13)
    s.column(-0.90,-8.55,0.7,3.6,0.13)
    s.column(1.73,-8.55,0.7,3.6,0.13)
    s.column(4.37,-8.55,0.7,3.6,0.13)
    s.column(7.00,-8.55,0.7,3.6,0.13)
    s.box(-9.1,-7.3,-6.2,0.0,0,0.7,mat='trim')
    s.roof_hip(-9.1,-7.3,-6.2,0.0,3.6,4.45,1.1,over=0.22)
    s.column(-8.85,-5.90,0.7,3.6,0.13)
    s.column(-8.85,-3.10,0.7,3.6,0.13)
    s.column(-8.85,-0.30,0.7,3.6,0.13)
    s.box(5.4,7.3,-6.2,0.0,0,0.7,mat='trim')
    s.roof_hip(5.4,7.3,-6.2,0.0,3.6,4.45,1.1,over=0.22)
    s.column(7.05,-5.90,0.7,3.6,0.13)
    s.column(7.05,-3.10,0.7,3.6,0.13)
    s.column(7.05,-0.30,0.7,3.6,0.13)
    s.walls(-3.5,1.5,-7.2,-3.5,0,6.6)
    s.roof_gable(-3.5,1.5,-7.2,-3.5,6.6,8.6,axis='v',over=0.35)
    s.win(((-7.3,-6.2),(5.4,-6.2)),0.496,1.2,0.7,3.1,'door')
    s.win(((-7.3,-6.2),(5.4,-6.2)),0.197,1.6,1.1,3.1,'rect')
    s.win(((-7.3,-6.2),(5.4,-6.2)),0.811,1.6,1.1,3.1,'rect')
    s.win(((-7.3,-6.2),(5.4,-6.2)),0.197,1.1,4.3,6.2,'rect')
    s.win(((-7.3,-6.2),(5.4,-6.2)),0.496,1.1,4.3,6.2,'rect')
    s.win(((-7.3,-6.2),(5.4,-6.2)),0.811,1.1,4.3,6.2,'rect')
    s.win(((5.4,-6.2),(5.4,3.4)),0.490,1.2,1.1,3.1,'rect')
    s.win(((5.4,-6.2),(5.4,3.4)),0.490,1.1,4.3,6.2,'rect')
    s.win(((-7.3,3.4),(-7.3,-6.2)),0.490,1.2,1.1,3.1,'rect')
    s.win(((-7.3,3.4),(-7.3,-6.2)),0.490,1.1,4.3,6.2,'rect')
    s.band(-7.3,5.4,-6.2,3.4,3.7,3.95)
    s.chimney(3.5,5.5,7.0,10.2,0.85,mat='wall')
    s.steps(((-9.1,-8.8),(7.3,-8.8)),0.494,w=2.6,top=0.7,n=4)
    s.rail(((-9.1,-8.7),(7.3,-8.7)),0.7,1.5,n=11)
    # stage-5 judge fix
    # east/west cross gables (shingled), sandstone trim, stained/leaded glass
    for sgn,cu in ((1,6.15),(-1,-8.05)):
        s.walls(cu-0.95,cu+0.95,-2.6,1.4,3.6,6.6,mat='wall'); s.roof_gable(cu-0.95,cu+0.95,-2.6,1.4,6.6,8.15,axis='u',over=0.25,gable='roof')
        s.win(((cu+sgn*0.95,-2.6),(cu+sgn*0.95,1.4)),0.5,1.15,4.3,6.2,'rect')
    s.band(-7.3,5.4,-6.2,3.4,0.0,0.65,mat='trim',off=0.12); s.band(-7.3,5.4,-6.2,3.4,6.25,6.6,mat='trim',off=0.12)
    s.win(((-7.3,-6.2),(5.4,-6.2)),0.08,1.05,1.1,3.4,'arch')  # stained-glass SW corner
    for tt in (0.197,0.496,0.811): s.win(((-7.3,-6.2),(5.4,-6.2)),tt,1.25,3.25,3.65,'rect')  # leaded transoms
    for u in (-8.8,-6.17,-3.53,-0.9,1.73,4.37,7.0): s.box(u-0.3,u+0.3,-8.85,-8.25,0,0.95,mat='wall')  # brick pedestals
    s.roof_gable(-2.6,0.8,-9.1,-6.0,3.65,4.85,axis='v',over=0.15,gable='roof')  # gable over front steps
    for tt in (0.16,0.5,0.84):
        s.win(((5.4,-6.2),(5.4,3.4)),tt,1.1,1.1,3.1,'rect'); s.win(((5.4,-6.2),(5.4,3.4)),tt,1.05,4.3,6.2,'rect')
        s.win(((-7.3,3.4),(-7.3,-6.2)),tt,1.1,1.1,3.1,'rect'); s.win(((-7.3,3.4),(-7.3,-6.2)),tt,1.05,4.3,6.2,'rect')
        s.win(((-7.3,9.1),(3.7,9.1)),tt,1.1,1.1,3.1,'rect'); s.win(((-7.3,9.1),(3.7,9.1)),tt,1.05,4.0,5.9,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.8m from nomination form, documented dimensions and photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
