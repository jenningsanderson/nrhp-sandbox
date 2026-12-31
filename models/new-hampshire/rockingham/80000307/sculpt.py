#!/usr/bin/env python3
"""Town House (Deerfield Town Hall) (80000307), Old Centre Rd., Deerfield.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1856 Greek Revival 2.5-story clapboard town hall, granite foundation, gable-end facade three matching Doric-pilastered entrances with windows above, round louvered vent in pediment tympanum, corner pilasters + full entablature, four-bay sides 8/8 sash with blinds, two chimneys set back 4ft from facade through roof slopes. Photo 1 viewed (facade + side).
MATCH: confident. Chosen 87e64114 v3 score57.1 dist7.9m area391.6 name 'Old Deerfield Town Hall' - confident. Footprint 15.3x27.1m vs nominated ~44x71ft; modelled footprint-rooted, front platform strip as entrance terrace. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -26.2deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000307"; NAME="Town House (Deerfield Town Hall)"; GERS="87e64114-e0c3-48e5-a7f3-be2029e70dc1"
ANG=-26.2; EAVE=7.6; TOTAL=11.6
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.34, 0.33, 0.33, 1]; ACCENT=[0.2, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.243234175,43.1331408)
FOOTPRINTS=[
 {'gersId': '87e64114-e0c3-48e5-a7f3-be2029e70dc1', 'version': 3, 'outline': [[-71.2430489, 43.1332619], [-71.2432181, 43.1333223], [-71.2433472, 43.1331297], [-71.2433167, 43.1331188], [-71.2433345, 43.1330923], [-71.2432239, 43.1330528], [-71.2432061, 43.1330793], [-71.243178, 43.1330693], [-71.2430489, 43.1332619]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000000b35f91c8ecf51c0c326d7b90e914540e652a6e290cf51c0ec2983b410914540af64220093cf51c02ad0dd640a9145408544358092cf51c0cb3d6e090a91454044dfddca92cf51c0baec212b09914540c206fafa90cf51c01452c8df07914540036c51b090cf51c025a314be08914540d446753a90cf51c002cd316a089145400b35f91c8ecf51c0c326d7b90e914540",-71.243234175,43.1331408)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: reconciled to nominated ~44x71ft (13.4x21.6m) inside the
    # 15.3x27.1m footprint; oversized entrance terrace slab removed.
    s.walls(-6.7,6.7,-4.2,17.4,0,7.6)
    s.roof_gable(-6.7,6.7,-4.2,17.4,7.6,11.6,axis='v',over=0.4)
    s.band(-6.7,6.7,-4.2,17.4,0,0.6,mat='roof',off=0.08)  # granite foundation

    F=((-6.7,-4.2),(6.7,-4.2)); Bk=((6.7,17.4),(-6.7,17.4))
    Lf=((-6.7,17.4),(-6.7,-4.2)); Rt=((6.7,-4.2),(6.7,17.4))
    for u in (-4.0,0.0,4.0):
        s.win(F,(u+6.7)/13.4,1.5,0.45,3.3,'door'); s.win(F,(u+6.7)/13.4,1.25,4.35,6.95)
        s.steps(F,(u+6.7)/13.4,w=2.0,top=0.4,n=2)
    s.win(F,0.5,1.15,8.6,9.75,'disc')  # round louvered vent
    for v in (1.2,6.0,10.8,15.6):  # four bays of TALL 8/8 sash with blinds, both sides
        for seg,u in ((Lf,-6.7),(Rt,6.7)):
            t=(17.4-v)/21.6 if seg is Lf else (v+4.2)/21.6
            s.win(seg,t,1.3,0.95,3.95); s.win(seg,t,1.3,4.45,7.25)
            for dv in (-1.05,1.05):  # dark blinds flanking each tall window
                s.box(u-0.07,u+0.07,v+dv-0.28,v+dv+0.28,0.95,3.95,mat='accent')
                s.box(u-0.07,u+0.07,v+dv-0.28,v+dv+0.28,4.45,7.25,mat='accent')
    for u in (-4.0,0.0,4.0): s.win(Bk,(6.7-u)/13.4,1.15,1.0,3.9); s.win(Bk,(6.7-u)/13.4,1.15,4.45,7.2)

    s.band(-6.7,6.7,-4.2,17.4,7.05,7.6,mat='trim',off=0.12)  # entablature
    for u in (-6.7,6.7): s.box(u-0.3,u+0.3,-4.45,-3.95,0.5,7.1,mat='trim')  # corner pilasters
    for u in (-4.0,0.0,4.0): s.box(u-1.05,u+1.05,-4.52,-4.18,3.35,3.85,mat='trim')  # doorway entablatures
    s.chimney(-3.2,-3.0,8.6,12.3,w=0.95,mat='roof'); s.chimney(3.2,-3.0,8.6,12.3,w=0.95,mat='roof')  # set back 4ft from facade
    s.box(-1.7,1.7,-4.55,-4.2,5.95,6.55,mat='trim')  # sign board zone (lettering not modelled)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 11.6m 2.5 stories tall sash from photo; Overture height 6.64m below eave, not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
