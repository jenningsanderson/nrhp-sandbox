#!/usr/bin/env python3
"""Haven--White House (85001195), 229 Pleasant St., Portsmouth.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (text+photos). c.1799/1800 3-story clapboard 5x2-bay Federal, full 3-story ell, low-pitched hipped roof, 2 chimneys behind ridge, south front Pleasant St, west ell wall Richmond St, light buff clapboards white/grey trim black muntins, central 6-panel door pedimented enframement 9 granite steps, 6/6 sash 1st/2nd, 6/3 low 3rd, dentil cornice, Palladian stair window north, false windows east, Federal shed/stable outbuildings rear (not modelled). Photo south front viewed.
MATCH: REJECTED top 9e2b6ae7 77.5m2 SW - too small for 3-story 5x2+ell, likely outbuilding. Reassigned ae97f47a 617m2 merged footprint (8.4m,score31.6) shared with Porter 85003359 point-in; north lobe u0..17.5/v1..15 is Haven main+ell, south lobe Porter. Assumptive identity_held merged/shared GERS.
Frame: u width 17m at 64.6deg, v depth 14m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001195"; NAME="Haven--White House"; GERS="ae97f47a-3830-4488-8eb8-75f43574bc44"
ANG=64.6; EAVE=9.5; TOTAL=11.5; W=17; D=14
WALL=[0.82, 0.74, 0.58, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-70.7539943, 43.073535029)
FOOTPRINTS=[{'gersId': 'ae97f47a-3830-4488-8eb8-75f43574bc44', 'version': 2, 'outline': [[-70.7540644, 43.073735], [-70.7541535, 43.0735971], [-70.754004, 43.0735455], [-70.7540306, 43.0735044], [-70.7541845, 43.0735575], [-70.7542537, 43.0734505], [-70.7541575, 43.0734172], [-70.754154, 43.0734226], [-70.7540909, 43.0734009], [-70.7540558, 43.0734553], [-70.7539092, 43.0734047], [-70.7539018, 43.0734161], [-70.7538302, 43.0733914], [-70.7537994, 43.073439], [-70.7538876, 43.0734695], [-70.7538504, 43.0735269], [-70.7540198, 43.0735854], [-70.7539915, 43.0736292], [-70.7539376, 43.0736106], [-70.7539197, 43.0736382], [-70.7539022, 43.0736322], [-70.7538896, 43.0736518], [-70.7539437, 43.0736705], [-70.7539316, 43.0736892], [-70.7540644, 43.073735]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000fc44549742b051c008c90226708945407eaa0a0d44b051c04cca38a16b8945406743fe9941b051c04da25ef069894540bacb8f0942b051c0590e9997688945409ba9108f44b051c0117008556a894540c5984fb145b051c0fbaf73d3668945401fa2d11d44b051c0617b1cbc658945407289230f44b051c0c6e468e965894540846d7a0643b051c09d7f603365894540fc16427342b051c0e39bb7fb66894540d3895f0c40b051c0b4ef40536589454050d955ed3fb051c0fc3fe2b2658945402def05c13eb051c06167afe364894540a5afd63f3eb051c01fa0fb726689454009b7c6b13fb051c072e0d57267894540e684bf153fb051c02970575469894540556243dc41b051c0463b133f6b894540917d906541b051c0ec037fae6c89454062ce7d8340b051c0c9d177126c894540d9d3693840b051c03f5efef96c8945407a5803ef3fb051c05d77a9c76c894540d9322aba3fb051c05125146c6d8945409da1139d40b051c00917f2086e894540f15a536a40b051c0c108d0a56e894540fc44549742b051c008c9022670894540",-70.7539943,43.073535029)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5: 5x2-bay main (front = u=0 end, v5..15) + full 3-story ell
    # behind it (u10..17.5, narrower), all inside the north lobe only;
    # south merged lobe (Porter) no longer modelled, invented dormer gone.
    s.walls(0,10,5,15,0,EAVE); s.roof_hip(0,10,5,15,EAVE,TOTAL,2.6,over=0.35)
    s.walls(10,17.5,7,13.5,0,9.0); s.roof_hip(10,17.5,7,13.5,9.0,10.8,2.2,over=0.3)
    for v in (6.4,8.2,10.0,11.8,13.6):  # 5-bay south front, low 3rd story
     s.win(((0,15),(0,5)),(15-v)/10,0.95,1.2,3.6,'rect'); s.win(((0,15),(0,5)),(15-v)/10,0.95,4.4,6.8,'rect'); s.win(((0,15),(0,5)),(15-v)/10,0.9,7.6,9.1,'rect')
    s.win(((0,15),(0,5)),0.5,1.25,0.9,3.7,'door')
    for u in (2.5,7.5):  # 2-bay main sides
     s.win(((0,15),(10,15)),u/10,0.95,1.2,3.6,'rect'); s.win(((0,15),(10,15)),u/10,0.95,4.4,6.8,'rect'); s.win(((0,15),(10,15)),u/10,0.9,7.6,9.1,'rect')
     s.win(((10,5),(0,5)),(10-u)/10,0.95,1.2,3.6,'rect'); s.win(((10,5),(0,5)),(10-u)/10,0.95,4.4,6.8,'rect')
    for u in (12.2,15.3):  # ell sides, 3 stories
     s.win(((10,13.5),(17.5,13.5)),(u-10)/7.5,0.9,1.1,3.3,'rect'); s.win(((10,13.5),(17.5,13.5)),(u-10)/7.5,0.9,4.1,6.3,'rect'); s.win(((10,13.5),(17.5,13.5)),(u-10)/7.5,0.85,7.1,8.6,'rect')
     s.win(((17.5,7),(10,7)),(17.5-u)/7.5,0.9,1.1,3.3,'rect'); s.win(((17.5,7),(10,7)),(17.5-u)/7.5,0.9,4.1,6.3,'rect')
    s.win(((17.5,7),(17.5,13.5)),0.5,1.5,4.2,7.0,'arch')  # Palladian stair window, ell end
    s.band(0,10,5,15,9.15,9.5,mat='trim',off=0.1); s.brackets(((-0.3,15),( -0.3,5)),9.15,n=8)
    s.box(-0.7,0.05,8.6,11.4,3.75,4.05,mat='trim'); s.steps(((0,15),(0,5)),0.5,w=2.0,top=0.9,n=9)  # nine granite steps
    s.chimney(3.5,10,10.6,12.3,0.85); s.chimney(7.5,10,10.6,12.3,0.85)  # behind main ridge
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 11.5m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
