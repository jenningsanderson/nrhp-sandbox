#!/usr/bin/env python3
"""First Congregational Church (90000386), Church St, W of Main St., Alton.
Evidence: NPS nomination Text Section 7 read + Photos PDF (see README for photo-view note). 1853-54 Greek Revival church, NW gable front to Church St: main block u[-7.8,5.9] v[-2.1,16.8] in footprint frame, pedimented box cornice, paneled corner pilasters, tall 12/12 windows 2 front side bays + 3 each lateral, round stained-glass + 6/6 attic window rear gable; 3-stage tower projecting at front centre, double doors with peaked head, panel above, windowless 2nd stage, open belfry with railing, tall pyramidal flush-boarded spire with weathervane globe; 1.5-storey gabled vestry NE side extending SE (2/2 windows, 4 NE/2 SW, centre entry with hood, brick chimney); 1-storey shed rear addition. Text read; photo sheet render incomplete, form from Section 7.
MATCH: confident: top score 90 point-in-footprint 643.6m2, L-outline exactly main block + vestry (+SW strip); complex modelled as documented components. GERS aa93f671-75c7-4e40-a5cb-93781369a4ee v4 score 90.0 dist 0.0m area 643.6m2 sources ['Microsoft ML Buildings']. Anchor=footprint ring vertex-mean, never NRHP point [-71.22178588199995, 43.45483596100007].
Frame u at 30deg. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="90000386"; NAME="First Congregational Church"; GERS="aa93f671-75c7-4e40-a5cb-93781369a4ee"
ANG=30; EAVE=5.5; TOTAL=19.0
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.27, 0.27, 0.29, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-71.22177206250001,43.45471435)
FOOTPRINTS=[{'gersId': 'aa93f671-75c7-4e40-a5cb-93781369a4ee', 'version': 4, 'outline': [[-71.2215247, 43.4546465], [-71.2216367, 43.4547891], [-71.2217205, 43.4547544], [-71.2218124, 43.4548713], [-71.2219593, 43.4548105], [-71.2218432, 43.4546627], [-71.2218837, 43.454646], [-71.221796, 43.4545343], [-71.2215247, 43.4546465]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006670ef752dce51c0d55e44db31ba4540fa85b24b2fce51c0e4897b8736ba454094162eab30ce51c026db656435ba45403af6a22c32ce51c0cbb1063939ba4540c1a2c79434ce51c04fb0ff3a37ba4540c235d2ad32ce51c0049b296332ba4540fec0b05733ce51c0eca012d731ba45408d98d9e731ce51c083b4102e2eba45406670ef752dce51c0d55e44db31ba4540",-71.22177206250001,43.45471435)
T,_th=uv_transform(ANG)
F=((-7.8,16.8),(5.9,16.8)); Lf=((-7.8,-2.1),(-7.8,16.8)); Rt=((5.9,16.8),(5.9,-2.1)); Bk=((5.9,-2.1),(-7.8,-2.1)); VF=((5.8,-16.5),(13.6,-16.5)); VE=((13.6,-16.5),(13.6,1.8)); VW=((5.8,1.8),(5.8,-16.5))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.8,5.9,-2.1,16.8,0,EAVE); s.roof_gable(-7.8,5.9,-2.1,16.8,EAVE,9.2,axis='v',over=.35)
    s.walls(5.8,13.6,-16.5,1.8,0,4.2); s.roof_gable(5.8,13.6,-16.5,1.8,4.2,6.8,axis='v',over=.3)
    s.walls(-7.8,5.8,-6.2,-2.1,0,3.2); s.roof_shed_v(-7.8,5.8,-6.2,-2.1,2.9,3.6,over=.2)
    s.walls(-3.2,.6,14.6,17.3,0,6.4); s.walls(-2.9,.3,14.9,17.0,6.4,10.6); s.walls(-2.6,0,15.2,16.7,10.6,13.2)
    s.pyramid(-1.3,15.95,1.7,1.05,13.2,18.6,mat='wall'); s.cone(-1.3,15.95,.28,18.6,TOTAL,mat='accent',seg=8)
    s.win(F,.14,1.4,1.1,4.8); s.win(F,.86,1.4,1.1,4.8)
    for t in (.22,.5,.78): s.win(Lf,t,1.4,1.1,4.8); s.win(Rt,t,1.4,1.1,4.8)
    s.win(Bk,.5,1.1,3.9,5.0,'disc'); s.win(Bk,.5,.9,6.2,7.6)
    TF=((-3.2,17.3),(.6,17.3)); s.win(TF,.5,1.9,0,3.4,'door'); s.win(TF,.5,1.8,4.0,5.8)
    for seg in [((-2.6,16.7),(0,16.7)),((0,15.2),(-2.6,15.2)),((-2.6,15.2),(-2.6,16.7)),((0,16.7),(0,15.2))]: s.win(seg,.5,1.3,11.0,12.8)
    s.win(VF,.5,1.1,0,2.6,'door'); s.win(VF,.18,1.0,1.2,3.2); s.win(VF,.82,1.0,1.2,3.2)
    for t in (.18,.4,.62,.84): s.win(VE,t,1.0,1.2,3.2)
    for t in (.3,.7): s.win(VW,t,1.0,1.2,3.2)
    s.band(-7.8,5.9,-2.1,16.8,5.0,EAVE,mat='trim',off=.12); s.band(5.8,13.6,-16.5,1.8,3.8,4.2,mat='trim',off=.1)
    s.band(-7.8,5.9,-2.1,16.8,0,.7,mat='accent',off=.05)
    for u,v in [(-7.6,16.6),(5.7,16.6),(-7.6,-1.9)]: s.box(u-.3,u+.3,v-.3,v+.3,0,5.0,mat='trim')
    s.chimney(2.8,12.5,7.0,9.4,.75,mat='accent'); s.chimney(11.5,-4,5.2,7.4,.7,mat='accent')
    s.box(-3.6,1.0,17.3,18.3,0,.5,mat='trim'); s.steps(((-3.2,18.3),(.6,18.3)),.5,w=3.4,top=.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 19.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
