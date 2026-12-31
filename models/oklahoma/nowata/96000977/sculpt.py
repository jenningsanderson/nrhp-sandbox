#!/usr/bin/env python3
"""Diamond Point Dependent District No. 44 School (96000977), Jct. of Co. Rds. 409 and 24.5, Nowata.
Evidence read/viewed: 1919 one-room red-brick school, native stone foundation, cross-gabled asphalt roof, brick east/west gables, two-story hipped-roof bell tower on west elevation (louvered enclosure), gable-roofed entry porch on south facade on two brick columns, south facade primary entrance + five 6/6 windows (outer singles, three interior ribbon) with semicircular window above ribbon, rear six paired 6/6 windows, east elevation no windows, brick chimney east, extended eaves. Photos 1-4 viewed.
MATCH: score 36.4 dist3.6m margin12.5; 12.8x12.4m square footprint fits one-room school + tower/porch within. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="96000977"; NAME='Diamond Point Dependent District No. 44 School'; GERS="24b94084-dc68-4641-bbe6-00023c2eadd5"
ANG=0; EAVE=3.6; TOTAL=8.6
WALL=[0.52, 0.27, 0.2, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-95.72036048,36.66316713)
FOOTPRINTS=[{'gersId': '24b94084-dc68-4641-bbe6-00023c2eadd5', 'version': 4, 'outline': [[-95.7204308, 36.6632242], [-95.7204335, 36.6631123], [-95.7202902, 36.6631101], [-95.7202874, 36.6632219], [-95.7204308, 36.6632242]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fe41c9891bee57c03875d487e4544240575c1c951bee57c0a50925dde05442404628113c19ee57c0da92b0cae054424023ae523019ee57c0d93e8974e4544240fe41c9891bee57c03875d487e4544240",-95.72036048,36.66316713)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.4,6.4,-6.2,6.2,0,3.6); s.roof_gable(-6.4,6.4,-6.2,6.2,3.6,6.3,axis='u',over=0.55)  # main cross-gable mass, extended eaves
    s.roof_gable(-3.2,3.2,-6.2,2.0,3.6,5.9,axis='v',over=0.4)  # cross gable over south/ribbon bay
    s.walls(-8.2,-5.0,-1.4,2.6,0,6.1); s.roof_hip(-8.2,-5.0,-1.4,2.6,6.1,8.0,1.1,over=0.35)  # west two-story bell tower, hipped roof
    S=((6.4,-6.2),(-6.4,-6.2))  # south facade
    for t in (0.14,0.38,0.5,0.62,0.86): s.win(S,t,1.05,1.15,2.85)
    s.win(S,0.74,1.1,0.25,2.6,'door')  # entry under porch (west of ribbon in photo)
    s.win(S,0.5,1.3,3.15,3.95,'arch')  # semicircular window above ribbon, approximated arched
    N=((-6.4,6.2),(6.4,6.2))
    for t in (0.14,0.27,0.42,0.55,0.7,0.85): s.win(N,t,1.0,1.15,2.85)  # rear six paired windows
    s.win(((-8.2,2.6),(-8.2,-1.4)),0.5,1.2,4.4,5.7)  # louvered bell opening
    s.win(((-6.4,-1.4),(-6.4,-6.2)),0.5,1.0,1.15,2.85)  # west entry-hall window
    s.box(-6.55,6.55,-6.35,6.35,0,0.55,mat='trim')  # native stone foundation
    s.roof_gable(-4.9,-1.7,-8.3,-6.0,2.9,4.1,axis='v',over=0.25)  # south entry porch gable (weatherboard)
    s.box(-4.75,-4.25,-8.05,-7.55,0,2.9,mat='wall'); s.box(-2.35,-1.85,-8.05,-7.55,0,2.9,mat='wall')  # brick porch columns
    s.chimney(5.2,0.5,4.6,7.0,0.75)  # east brick chimney
    s.steps(S,0.74,w=1.8,top=0.45,n=2)
    # Stage 5 fix (judge largest discrepancy)
    s.walls(-8.6,-4.9,-1.7,2.9,0,6.7); s.roof_hip(-8.6,-4.9,-1.7,2.9,6.7,8.6,1.15,over=0.4)
    s.win(((-8.6,2.9),(-8.6,-1.7)),0.5,1.5,4.7,6.25,'arch'); s.win(((-8.6,-1.7),(-4.9,-1.7)),0.5,1.3,4.7,6.25,'arch'); s.win(((-4.9,2.9),(-8.6,2.9)),0.5,1.3,4.7,6.25,'arch')
    s.win(S,0.5,1.7,3.0,4.05,'disc')
    s.box(-4.85,-4.1,-8.15,-7.4,0,2.95,mat='wall'); s.box(-2.45,-1.7,-8.15,-7.4,0,2.95,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 8.0m from nomination storeys/dimensions + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF (see README for substitute/not-digitized cases)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
