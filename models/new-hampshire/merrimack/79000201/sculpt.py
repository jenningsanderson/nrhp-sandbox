#!/usr/bin/env python3
"""Center Meetinghouse (79000201), NH 103, Newbury.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for digitization).
Center Meetinghouse: rectangular gabled facade, 2-story central projecting pavilion, two doors louvered fans, rectangular windows above, louvered fan tympanum, flanking large windows louvered fans/blinds echoed 3 per side, decorative bracketed cornice, 2-stage square tower round-headed louvered windows, open belfry balustrade, domed roof. Photo 1 viewed (pavilion+tower).
MATCH: Nearest 962a0d76 32.8m 171m2 20.7x8.9m meetinghouse-scale at NH103/103A junction; REJECTED 35d3755e Newbury Town Offices 539m2. 25-50m with size/form/road convergence, assumptive identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -6deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000201"; NAME="Center Meetinghouse"; GERS="962a0d76-25e1-466c-889a-1aa27c52971c"
ANG=-6; EAVE=6.5; TOTAL=16.0
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.25, 0.25, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-72.034820800,43.321626883)
FOOTPRINTS=[{'gersId': '962a0d76-25e1-466c-889a-1aa27c52971c', 'version': 4, 'outline': [[-72.0348049, 43.3216482], [-72.034951, 43.3216588], [-72.0349609, 43.3215861], [-72.0347073, 43.3215679], [-72.0346966, 43.3216463], [-72.0348041, 43.321654], [-72.0348049, 43.3216482]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000065cf543e3a0252c09ce8a9c42ba945409a7d1ea33c0252c03d3c951d2ca94540e188a4cc3c0252c0912cbbbb29a94540ad9bf7a4380252c0c1f80e2329a9454013921678380252c090b0b9b42ba9454012d1f93a3a0252c0555051f52ba9454065cf543e3a0252c09ce8a9c42ba94540",-72.034820800,43.321626883)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-10.9,9.8,-5.7,3.2
F=((-10.9,3.2),(9.8,3.2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-10.9,9.8,-5.7,2.5,0,6.5); s.roof_gable(-10.9,9.8,-5.7,2.5,6.5,9.8,axis='v',over=0.35)
    s.walls(-3.2,3.2,2.5,4.6,0,7.4); s.roof_gable(-3.2,3.2,2.5,4.6,7.4,9.6,axis='v',over=0.25)
    for t in (0.35,0.65): s.win(((-3.2,4.6),(3.2,4.6)),t,1.2,0.3,3.0,'arch'); s.win(((-3.2,4.6),(3.2,4.6)),t,1.1,4.2,6.6)
    s.win(((-3.2,4.6),(3.2,4.6)),0.5,1.5,7.8,8.9,'arch')
    for t in (0.12,0.88): s.win(F,t,1.7,1.4,5.6,'arch')
    for seg in (((-10.9,-5.7),(-10.9,2.5)),((9.8,2.5),(9.8,-5.7))):
     for t in (0.25,0.5,0.75): s.win(seg,t,1.5,1.4,5.6,'arch')
    s.box(-1.9,1.9,-0.6,3.2,8.8,12.6,mat='wall')
    for seg in (((-1.9,3.2),(1.9,3.2)),((1.9,-0.6),(-1.9,-0.6))): s.win(seg,0.5,1.1,9.6,12.0,'arch')
    s.box(-2.2,2.2,-0.9,3.5,12.6,12.95,mat='trim')
    for u in (-1.7,1.7):
     for v in (-0.4,3.0): s.column(u,v,12.95,14.6,0.14)
    s.box(-2.0,2.0,-0.7,3.3,14.6,14.9,mat='trim'); s.cone(0,1.3,2.2,14.9,16.2,seg=10)
    s.band(-10.9,9.8,-5.7,2.5,6.1,6.5,mat='trim',off=0.1); s.brackets(((-10.9,2.8),(9.8,2.8)),6.1,n=14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 16.0m from nomination form, stated dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
