#!/usr/bin/env python3
"""Philbrook Farm Inn (84002804), North Rd., Shelburne, Coos County NH.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-coos-1). Philbrook Farm Inn: large white-clapboard 5 segments E-W facing south, ca1834 2.5-story 5-bay farmhouse core, 1861/1906 east wing jutting ~10ft south, 1934 west dining wing gabled south, wide enclosed porch between projections before 1834 segment, 6/6 sash with shutters, dentils under eaves, dormers 7 west/4 central/10 east, chimneys 1 west+1 central+3 east, 1906 east open porch mansard roof+railing, bay window 2nd-story center east wing. Southern facade photo viewed.
MATCH: Top b398b035 score35.4 dist4.6m area537.7, 56.6m E-W irregular outline = rambling inn segments; margin over 27.7m2 shed. Confident-ish (score>=34, point at building). Anchor = footprint ring vertex-mean, never NRHP point [-71.05175277199999, 44.404398583000045].
Frame: u width 56.6m at -25deg, v depth 14.1m. Heights eave 8.2m/total 11.2m from nomination form/photo proportion (Overture height 5.027371883392334 not used as total).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002804"; NAME="Philbrook Farm Inn"; GERS="b398b035-fae5-4dab-b1ad-913ba39c36e0"
ANG=-25; EAVE=8.2; TOTAL=11.2; W=56.6; D=14.1
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.22, 0.22, 0.24, 1]; ACCENT=[0.18, 0.28, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-71.052010900,44.404413275)
FOOTPRINTS=[
 {'gersId': 'b398b035-fae5-4dab-b1ad-913ba39c36e0', 'version': 4, 'outline': [[-71.052199, 44.4045153], [-71.0523585, 44.4045685], [-71.0524062, 44.4044954], [-71.0520067, 44.4043621], [-71.0520216, 44.4043392], [-71.0518036, 44.4042665], [-71.0517769, 44.4043074], [-71.0517492, 44.4042982], [-71.0517204, 44.4043422], [-71.0519098, 44.4044054], [-71.0519314, 44.4043724], [-71.0519833, 44.4043897], [-71.0519535, 44.4044353], [-71.05209, 44.4044808], [-71.0520782, 44.404499], [-71.0521861, 44.404535], [-71.052199, 44.4045153]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000009278793a57c351c0a61d4828c7334640ba4a77d759c351c0f33e8ee6c8334640e3c6889f5ac351c0f4305981c633464011ebe81354c351c0f69e2523c2334640e1ab675254c351c0d33e0c63c13346402af40bc050c351c0272f3201bf3346400c0c0f5050c351c0f1434a58c03346400766e0db4fc351c0746a1d0bc03346404ea214634fc351c044b2367cc1334640e2557b7d52c351c0b4a95f8ec3334640ac2814d852c351c0d8b38c79c23346400b5cc3b153c351c06d2bac0ac33346406adac53453c351c08a6c3189c4334640b79c4b7155c351c012eedf06c63346406975cd3f55c351c0e2218c9fc633464092335e0457c351c02f8b89cdc73346409278793a57c351c0a61d4828c7334640",-71.052010900,44.404413275)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: all 21 documented dormers (7W/4C/10E), shuttered
    # 6/6 sash on the south facade, dentil brackets under eaves.
    s.walls(-32.3,-18.3,-5.1,6.3,0,8.2)  # 1934 west wing, gabled south
    s.roof_gable(-32.3,-18.3,-5.1,6.3,8.2,11.2,axis='v',over=0.35)
    s.walls(-18.3,3.1,-5.0,6.3,0,7.4)  # ca1834 core + links
    s.roof_gable(-18.3,3.1,-5.0,6.3,7.4,10.2,axis='u',over=0.35)
    s.walls(3.1,24.3,-7.8,2.6,0,8.2)  # 1861/1906 east wing jutting south
    s.roof_gable(3.1,24.3,-7.8,2.6,8.2,11.0,axis='u',over=0.35)
    s.walls(-16.0,1.0,-7.6,-5.0,0,3.1)  # enclosed center porch
    s.roof_shed_v(-16.0,1.0,-7.6,-5.0,3.1,4.0,over=0.25)
    s.walls(8.0,23.0,-10.2,-7.8,0,3.2)  # east open porch (slightly beyond ML outline, documented)
    s.roof_hip(8.0,23.0,-10.2,-7.8,3.2,4.5,2.0,over=0.25)
    def shuttered(u,v,h,w=1.15,hh=1.65):
        s.win(((u-1,v),(u+1,v)),0.5,w,h,h+hh,'rect')
        for du in (-(w/2+0.24),w/2+0.24):  # paired shutters
            s.box(u+du-0.19,u+du+0.19,v-0.09,v+0.02,h,h+hh,mat='accent')
    for u in (-29,-25.3,-21.6):  # west wing south, 3 floors, shuttered
        for h in (1.2,4.0,6.6): shuttered(u,-5.1,h,hh=1.7)
    for u in (-15,-11,-7,-3,0.5):  # core south upper, shuttered
        for h in (4.2,6.2): shuttered(u,-5.0,h,w=1.05,hh=1.55)
    for u in (-14,-10,-6,-2): s.win(((u-1,-7.6),(u+1,-7.6)),0.5,1.6,0.9,2.8,'rect')  # enclosed porch sash
    for u in (5.5,9,12.5,16,19.5,22.5):  # east wing south, shuttered
        for h in (1.3,4.3,6.7): shuttered(u,-7.8,h)
    s.win(((12.5,-8.15),(15.5,-8.15)),0.5,2.2,4.3,6.2,'rect')  # east bay window approx
    # 21 dormers: west wing gable faces south, so its 7 dormers sit on
    # the east/west roof slopes (4E + 3W); 4 central south; 10 east south
    for v in (-3.2,-0.4,2.4,5.0): s.dormer(-19.6,v,'E',8.0,w=1.05,h=1.3,depth=1.4)
    for v in (-2.0,0.8,3.6): s.dormer(-31.0,v,'W',8.0,w=1.05,h=1.3,depth=1.4)
    for u in (-14,-9,-4,0): s.dormer(u,-3.6,'S',7.2,w=1.05,h=1.25,depth=1.4)
    for i in range(10):
        s.dormer(4.6+i*2.05,-6.3,'S',8.0,w=0.95,h=1.25,depth=1.35)
    for u in (-25.3,-7,7,14,20): s.chimney(u,0.5,9.6,11.8,w=0.75,mat='accent')  # 5 chimneys
    s.band(-32.3,-18.3,-5.1,6.3,7.85,8.2,mat='trim',off=0.05)  # dentil eave bands per segment
    s.band(-18.3,3.1,-5.0,6.3,7.05,7.4,mat='trim',off=0.05)
    s.band(3.1,24.3,-7.8,2.6,7.85,8.2,mat='trim',off=0.05)
    # dentils: bracket rows under south eaves of each segment
    s.brackets(((-32.3,-5.25),(-18.3,-5.25)),7.85,n=28)
    s.brackets(((-18.3,-5.15),(3.1,-5.15)),7.05,n=42)
    s.brackets(((3.1,-7.95),(24.3,-7.95)),7.85,n=42)
    for u in (9.5,13,16.5,20,22.8): s.column(u,-10.0,0,3.2,0.11)  # east porch posts
    s.rail(((8.0,-10.15),(23.0,-10.15)),3.35,4.15,n=14)  # porch roof railing approx
    s.steps(((13.5,-10.2),(17.5,-10.2)),0.5,w=2.6,top=0.45,n=3)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 11.2m from nomination + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
