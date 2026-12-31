#!/usr/bin/env python3
"""Adams County Courthouse (87001599), Michigan St., Council, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-tranche1-1).
2.5-story courthouse raised basement, three bays either side centered entrance, dark red brick, hipped metal roof scalloped eaves, concrete foundation, 1/1 sash, entry 4/1 flanking double doors, dormer round arch, Tuscan columns curved pediment, relieving arches lozenge insets. Photo from northwest.
MATCH: NO EXTANT FOOTPRINT: historic courthouse at 107 Michigan St was demolished in November 2017; corrected candidates are all 309-400 m from the (erroneous, ranger-station-area) NRHP point and the top candidate db8ef6f9 is the named Latter-day Saints church - none is the courthouse, and the previously chosen fb6c192f east of US 95 does not verify by address/centroid. Evidence model kept at documented size, re-rooted to the historic site coordinate for 107 Michigan St (-116.438504, 44.727522); gers_id/overture_version null, FOOTPRINTS empty. Flagged demolished/no extant footprint. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Anchor = historic-site coordinate (-116.438504000, 44.727522000), never the NRHP point.
Frame: u width 17.69m at 90deg, v depth 10.83m, front facade at +v; model centre offset OU=0.0 OV=0.0 within footprint envelope.
Anchor = historic-site coordinate (-116.438504000, 44.727522000), never the NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87001599"; NAME="Adams County Courthouse"; GERS="demolished-no-extant-footprint"
ANG=90; EAVE=8.0; TOTAL=10.4; W=17.69; D=10.83
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.45, 0.44, 0.43, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-116.438504000,44.727522000)
FOOTPRINTS=[]  # demolished 2017 - no extant Overture footprint
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=[[-5.415,-8.845],[5.415,-8.845],[5.415,8.845],[-5.415,8.845]]  # evidence-plan rectangle (no extant footprint)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))  # openings offset from model centre
    # Stage-6 QUALITY ONLY (demolished 2017, gers null/no footprint cap stands):
    # curved pediment rebuilt as clean half-disc over entablature, rear glazed.
    s.walls(-W2,W2,-0.5,D2,0,EAVE)
    s.walls(-W2,-1.5,-D2,-0.5,0,EAVE)
    s.roof_hip(-W2,W2,-0.5,D2,EAVE,TOTAL,3.4,over=0.55)
    s.roof_hip(-W2,-1.5,-D2,0.4,EAVE,TOTAL-0.35,2.6,over=0.5)
    for t in (0.1,0.23,0.36,0.64,0.77,0.9):
        s.win(F,t,1.05,2.15,4.15,mat='roof'); s.win(F,t,1.05,5.15,7.25,mat='roof')
        s.win(F,t,0.85,0.55,1.45,mat='roof')
        s.box(-W2+W*t-0.66,-W2+W*t+0.66,D2,D2+0.14,4.18,4.4,mat='trim')  # relieving arch
    # Entry: panel, columns, entablature, half-disc pediment cap above it.
    s.box(-2.35,2.35,D2,D2+0.55,1.35,4.55,mat='wall')
    entry=((-2.35,D2+0.55),(2.35,D2+0.55))
    s.win(entry,0.5,1.75,1.35,3.9,'door')
    for t in (0.17,0.83): s.win(entry,t,0.82,2.0,3.85,mat='roof')
    for u in (-1.8,1.8): s.column(u,D2+1.05,1.35,4.55,0.26)  # Tuscan columns
    s.box(-2.6,2.6,D2,D2+1.35,4.55,4.98,mat='trim')  # entablature
    s.win(((-2.3,D2+0.72),(2.3,D2+0.72)),0.5,4.6,2.68,7.28,'disc',mat='trim')
    s.box(-2.62,2.62,D2+0.55,D2+1.0,1.35,4.98,mat='wall')  # mask disc below cap
    s.win(((-2.35,D2+1.0),(2.35,D2+1.0)),0.5,1.75,1.35,3.9,'door')  # door on mask face
    for t in (0.17,0.83): s.win(((-2.35,D2+1.0),(2.35,D2+1.0)),t,0.82,2.0,3.85,mat='roof')
    s.box(-2.6,2.6,D2+0.55,D2+1.38,4.55,4.98,mat='trim')
    s.steps(F,0.5,w=3.2,top=1.35,n=6)
    for seg,ts in ((((-W2,-D2),(-W2,D2)),(0.15,0.38,0.62,0.85)),(((W2,D2),(W2,-0.5)),(0.25,0.5,0.75))):
        for t in ts: s.win(seg,t,1.05,2.15,4.15,mat='roof'); s.win(seg,t,1.05,5.15,7.25,mat='roof')
    rear=((-1.5,-D2),(-W2,-D2))
    for t in (0.2,0.5,0.8):
        s.win(rear,t,1.05,2.15,4.15,mat='roof'); s.win(rear,t,1.05,5.15,7.25,mat='roof')
        s.win(rear,t,0.85,0.55,1.45,mat='roof')
    for t in (0.3,0.7): s.win(((-1.5,-0.5),(-1.5,-D2)),t,1.0,2.15,4.15,mat='roof')
    s.band(-W2,W2,-0.5,D2,0,1.55,mat='accent',off=0.07)
    s.dormer(0,D2-0.3,'N',EAVE+0.2,w=2.2,h=1.6,depth=1.7)
    s.win(((-1.1,D2-0.3),(1.1,D2-0.3)),0.5,1.0,EAVE+0.45,EAVE+1.65,'arch',mat='roof')
    s.brackets(((-W2,D2+0.45),(W2,D2+0.45)),EAVE+0.02,n=15)
    s.brackets(((-W2-0.45,-D2),(-W2-0.45,D2)),EAVE+0.02,n=9)
    s.brackets(((W2+0.45,D2),(W2+0.45,-0.5)),EAVE+0.02,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 10.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
