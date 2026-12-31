#!/usr/bin/env python3
"""Portal Ranger Station (93000517), Forest Rd. 42A SW of Portal, Coronado NF, Portal.
Evidence: 1934-35 Portal office (standard plan B-3): rectangular wood with riverbed rock veneer, concrete foundation, medium gable asphalt tile, brackets, decorative half-timbers in gable, open porch SE gabled roof on half-concrete/half-rock pillars, two panelled doors 6 panes, 6/1 sash concrete sills/headers (Section 7 + photo). Complex, modelled office/visitor-center building only.
MATCH: nearest 151.8m2 at 23.8m named 'Cave Creek Visitor Information Center' = office in later use; assumptive. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.3m at -125.2deg, v depth 12.4m, front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000517"; NAME="Portal Ranger Station"; GERS="c03fbb58-3a65-4117-ae6c-daf92b724588"
ANG=-125.22; EAVE=3.4; TOTAL=5.6; W=12.3; D=12.4; OX=0.0
WALL=[0.58, 0.52, 0.46, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.35, 0.25, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-109.16229302,31.89883928)
FOOTPRINTS=[
 {'gersId': 'c03fbb58-3a65-4117-ae6c-daf92b724588', 'version': 1, 'outline': [[-109.1623094, 31.8989166], [-109.1623842, 31.898826], [-109.1622767, 31.898762], [-109.1622018, 31.8988525], [-109.1623094, 31.8989166]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005635f746634a5bc0ded4f6651fe63f40c718b380644a5bc064cbf27519e63f40c8d9cfbd624a5bc037e3344415e63f408d96a883614a5bc0876d8b321be63f405635f746634a5bc0ded4f6651fe63f40",-109.16229302,31.89883928)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.roof_gable(-W2+OX,W2+OX,-D2,D2,EAVE,TOTAL,axis='u',over=0.38)
    s.win(F,0.2,1.0,1.05,2.75)
    s.win(F,0.8,1.0,1.05,2.75)
    s.win(F,0.38,1.15,0.22,2.45,'door')
    s.win(Lf,0.25,0.95,1.05,2.75); s.win(Rt,0.25,0.95,1.05,2.75)
    s.win(Lf,0.5,0.95,1.05,2.75); s.win(Rt,0.5,0.95,1.05,2.75)
    s.win(Lf,0.75,0.95,1.05,2.75); s.win(Rt,0.75,0.95,1.05,2.75)
    s.win(Bk,0.32,0.95,1.05,2.75); s.win(Bk,0.68,0.95,1.05,2.75)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    s.band(-W2,W2,-D2,D2,0,1.15,mat='accent',off=0.09)  # riverbed-rock veneer wainscot
    s.band(-W2,W2,-D2,D2,1.15,1.32,mat='trim',off=0.1)
    s.band(-W2,W2,-D2,D2,0,0.32,mat='trim',off=0.13)  # concrete foundation
    s.box(-3.6,3.6,D2,D2+2.0,0,0.35,mat='trim')
    for u in (-3.3,3.3):  # half-rock / half-timber porch pillars
        s.box(u-0.38,u+0.38,D2+1.45,D2+2.05,0.35,1.55,mat='accent')
        s.box(u-0.46,u+0.46,D2+1.4,D2+2.1,1.55,1.72,mat='trim')
        s.column(u,D2+1.75,1.72,2.95,0.13,mat='accent')
    s.roof_gable(-3.9,3.9,D2-0.3,D2+2.3,3.15,4.15,axis='v',over=0.2)
    s.win(F,0.62,1.05,0.25,2.35,'door')
    s.brackets(((-W2+0.5,D2),(W2-0.5,D2)),3.35,n=8)
    s.brackets(((-W2+0.5,-D2),(W2-0.5,-D2)),3.35,n=8)
    # decorative half-timbers on both gable-end walls (not a floating front panel)
    for u in (-W2,W2):
        s.box(u-0.09,u+0.09,-0.14,0.14,EAVE,TOTAL-0.25,mat='accent')
        s.box(u-0.09,u+0.09,-3.4,3.4,EAVE+0.55,EAVE+0.82,mat='accent')
        for v in (-2.6,2.6): s.box(u-0.09,u+0.09,v-0.13,v+0.13,EAVE,EAVE+1.05,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
