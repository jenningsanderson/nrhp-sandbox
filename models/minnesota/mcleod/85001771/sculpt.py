#!/usr/bin/env python3
"""Goodnow, Merton S., House (85001771), 446 S. Main St., Hutchinson. Evidence: 1913 Purcell & Elmslie Prairie house, 1.5 story, dark brown brick first floor, pale yellow stucco upper, medium cross-gabled roof wide overhanging eaves projecting beams, 1-story glazed sun porch front, south entry wing Richardsonian arch leaded 'G' door, two dormers south roof, brick belt course linking first-floor windows, grouped windows, rear concrete-block garage + detached garage. Photo looking northwest viewed. MATCH: Nearest be0b02f3 score31.2 dist8.8m area293.3m2 bbox27.5x15.1m assumptive <=25m identity_held; footprint merged house+garage west, model house east + lower garage. Anchor=footprint ring vertex-mean, never NRHP point. Frame u at -5.0deg, footprint extent 27.9x16.3m, front per body comments. No procedural generator; explicit dimensions from evidence."""
import math,sys
from pathlib import Path
REF="85001771"; NAME='Goodnow, Merton S., House'; GERS="be0b02f3-3a1d-4d27-9246-9a6d15dfec11"
ANG=-5.0; EAVE=5.4; TOTAL=8.6; W=27.95; D=16.26; CU=-3.20; CV=0.86
WALL=[0.42, 0.3, 0.22, 1]; ROOF=[0.3, 0.26, 0.22, 1]; ACCENT=[0.85, 0.78, 0.55, 1]; TEXTURE="brick"
ANCHOR=(-94.36962202,44.88679899)
FOOTPRINTS=[{'gersId':'be0b02f3-3a1d-4d27-9246-9a6d15dfec11','version':4,'outline':[[-94.3698335, 44.8868567], [-94.3698174, 44.8867616], [-94.3697208, 44.8867692], [-94.3697155, 44.8867388], [-94.3696135, 44.8867464], [-94.3696135, 44.8867692], [-94.3695438, 44.886773], [-94.3695438, 44.8867958], [-94.3694848, 44.8867996], [-94.3694955, 44.8868529], [-94.3695384, 44.886849], [-94.3695438, 44.8868757], [-94.3698335, 44.8868567]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor,footprint_from_wkb,uv_transform,ModelSpec,write_model
PTS=footprint_from_wkb("0103000000010000000d000000c6dd205aab9757c0875e358584714640799f9916ab9757c0a0ac736781714640a9296e81a99757c0d08c34a781714640c154336ba99757c0120c31a8807146403faa61bfa79757c041ecf1e7807146403faa61bfa79757c0d08c34a78171464022dc099ba69757c0e7fc14c78171464022dc099ba69757c0769d5786827146409f1793a3a59757c08e0d38a6827146403a2174d0a59757c06fee5465847146406fa76384a69757c0c2be9d448471464022dc099ba69757c0fd8e972485714640c6dd205aab9757c0875e358584714640",-94.36962202,44.88679899)
_T0,_th=uv_transform(ANG)
T=lambda u,v:_T0(u+CU,v+CV)  # centre model on footprint uv bbox centre
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-3,11,-5.5,5.5,0,EAVE)  # house east portion
    s.roof_gable(-3,11,-5.5,5.5,EAVE,TOTAL,axis='u',over=0.85)
    s.roof_gable(1,7,-6.2,6.2,5.9,8.3,axis='v',over=0.7)  # cross gable
    s.walls(-13.5,-4.5,-4,3.5,0,3.4); s.roof_gable(-13.5,-4.5,-4,3.5,3.4,5.2,axis='u',over=0.5)  # garage west
    s.walls(4.5,9.5,5.5,8.0,0,3.1)  # sun porch front (north)
#S2
    for t in (0.15,0.35,0.62,0.85): s.win(((-3,5.5),(11,5.5)),t,1.5,1.0,3.1); s.win(((11,-5.5),(-3,-5.5)),t,1.4,1.0,3.1)
    for u in (0,4,8): s.win(((u-1.1,8.0),(u+1.1,8.0)),0.5,1.9,0.7,2.85)  # sun porch glazing
    s.win(((0.5,-6.2),(3.5,-6.2)),0.5,1.5,0.25,2.9,'arch')  # Richardsonian entry south
    for t in (0.25,0.55,0.8): s.win(((11,5.5),(11,-5.5)),t,1.3,3.6,5.1)
    s.dormer(1.5,-4.6,'S',4.6,w=1.2,h=1.35); s.dormer(6.5,-4.6,'S',4.6,w=1.2,h=1.35)
#S3
    s.band(-3,11,-5.5,5.5,3.15,3.5,mat='accent',off=0.1)  # stucco/brick belt (pale upper suggestion)
    s.walls(-3,11,-5.5,5.5,3.5,5.4,mat='accent')  # pale stucco upper story overlay
    for u in (-2,1,4,7,10): s.box(u-0.11,u+0.11,5.4,6.55,5.15,5.42,mat='trim'); s.box(u-0.11,u+0.11,-6.55,-5.4,5.15,5.42,mat='trim')  # projecting beams
    s.roof_shed_v(4.3,9.7,5.3,8.35,3.9,3.15,over=0.15)
    s.chimney(4,0,7.6,9.4,0.95)
    s.steps(((0.5,-6.2),(3.5,-6.2)),0.5,w=2.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 8.6m from nomination form, photo proportion and footprint extent; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
