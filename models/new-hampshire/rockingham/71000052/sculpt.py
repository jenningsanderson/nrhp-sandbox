#!/usr/bin/env python3
"""First Church (71000052), 21 Front St., Exeter.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1798-1801 Congregational meetinghouse/church, long axis parallel to Front St, entrance on long side in projecting two-story bay (three doors below, three windows above, window each level on sides), tower over bay with clock, octagonal belfry, lantern and dome, hip roof, cornice between window tiers and at eaves, pilasters at porch/corners, Palladian pulpit window at rear, two-story rear addition 1930, white paint. Photo Dec 1970 facing northerly: arched doors/windows, square clock tower, open octagonal belfry, domed lantern with weathervane.
MATCH: assumptive reassignment identity_held: REJECTED top candidate 2cd1216a score25.0 dist167.2m (wrong building west); rejected b475d204 (Dudley House across Front St, 71000051) and e3f0c7f3 169.2m2 (too small for 400-seat meetinghouse+1930 rear addition). Chosen 4eaea3da score11.5 dist28.5m area607.3m2: size, projecting-bay outline (v10.3..12.8) and centroid (-70.94746,42.98070) converge with 21 Front St church location; 25-50m band with address/size/form convergence.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -170deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="71000052"; NAME="First Church"; GERS="4eaea3da-a643-4db3-8d05-a9477e3d796e"
ANG=-170; EAVE=9.0; TOTAL=29.5
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-70.947436100,42.980685529)
FOOTPRINTS=[
 {'gersId': '4eaea3da-a643-4db3-8d05-a9477e3d796e', 'version': 2, 'outline': [[-70.9476132, 42.9808035], [-70.9476258, 42.9808024], [-70.9475912, 42.9805814], [-70.9475121, 42.9805881], [-70.9475085, 42.980565], [-70.9474741, 42.9805679], [-70.947439, 42.9805708], [-70.947436, 42.9805711], [-70.947398, 42.9805743], [-70.9473622, 42.9805773], [-70.9473663, 42.9806034], [-70.9472894, 42.9806099], [-70.9472956, 42.9806495], [-70.94731, 42.9807416], [-70.9473148, 42.9807722], [-70.947363, 42.9807682], [-70.9473681, 42.9808011], [-70.9473961, 42.9807987], [-70.9474005, 42.9808265], [-70.9475475, 42.9808142], [-70.9475467, 42.980809], [-70.9476132, 42.9808035]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001600000082d0d5b1a5bc51c0b32616f88a7d454022f6aee6a5bc51c04eebdbee8a7d45408e7e8f55a5bc51c06f08fab0837d45401d84ca09a4bc51c0632c2ee9837d4540a60bb1faa3bc51c0164d6727837d4540a653686aa3bc51c0f200bb3f837d45401efd2fd7a2bc51c0cfb40e58837d454065c39acaa2bc51c08df3925a837d4540ef92382ba2bc51c028e66a75837d4540dd9d1095a1bc51c09959958e837d454048f542a6a1bc51c057ac8669847d45403d36b863a0bc51c021510da0847d45404369b97da0bc51c05cab3dec857d45401f4b1fbaa0bc51c0d2e9d4f0887d4540134141cea0bc51c0b9e985f1897d4540309c6b98a1bc51c078faf7cf897d454084b1cfada1bc51c0bf30f4e38a7d4540e9764023a2bc51c0cb3ad2cf8a7d4540b3edb435a2bc51c06b4606b98b7d454005fa449ea4bc51c0e839d8518b7d4540b2fbe99aa4bc51c0ad4f39268b7d454082d0d5b1a5bc51c0b32616f88a7d4540",-70.947436100,42.980685529)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-11.2,11.0,-8.0,10.3,0,9.0)  # main meetinghouse block
    s.roof_hip(-11.2,11.0,-8.0,10.3,9.0,12.0,5.0,over=0.4)
    s.walls(-5.6,6.5,-15.6,-8.0,0,7.6)  # 1930 two-story rear addition
    s.roof_hip(-5.6,6.5,-15.6,-8.0,7.6,9.6,3.4,over=0.35)
    s.walls(-4.0,5.3,10.3,12.8,0,9.0)  # projecting entrance bay
    s.walls(-2.6,3.6,8.6,12.6,9.0,18.6)  # square clock tower stage
    # stage-5: OPEN octagonal belfry + lantern (dark bell core, white piers, rings), domed cap + weathervane
    s.cyl(0.5,10.6,2.95,18.6,19.0,mat='trim',seg=8); s.cyl(0.5,10.6,2.95,23.2,23.6,mat='trim',seg=8)
    s.cyl(0.5,10.6,1.85,19.0,23.2,mat='accent',seg=8)  # shadowed bell chamber seen through openings
    for k in range(8):
        a=math.radians(22.5+45*k); s.column(0.5+2.55*math.cos(a),10.6+2.55*math.sin(a),19.0,23.2,0.24,mat='wall')
    s.cyl(0.5,10.6,1.8,23.6,23.95,mat='trim',seg=8); s.cyl(0.5,10.6,1.8,26.45,26.8,mat='trim',seg=8)
    s.cyl(0.5,10.6,0.95,23.95,26.45,mat='accent',seg=8)
    for k in range(8):
        a=math.radians(22.5+45*k); s.column(0.5+1.42*math.cos(a),10.6+1.42*math.sin(a),23.95,26.45,0.16,mat='wall')
    s.cone(0.5,10.6,1.95,26.8,29.0,mat='roof',seg=8)  # dome
    s.column(0.5,10.6,29.0,29.5,0.05,mat='accent')  # weathervane rod
    F=((-4.0,12.8),(5.3,12.8))
    for t in (0.22,0.5,0.78): s.win(F,t,1.25,0.6,3.6,'arch'); s.win(F,t,1.05,5.2,8.2,'arch')
    for u in (-8.6,-6.2,7.4,9.6):
            t=(u+11.2)/22.2; s.win(((-11.2,10.3),(11.0,10.3)),t,0.95,1.2,3.4); s.win(((-11.2,10.3),(11.0,10.3)),t,1.05,5.0,8.3,'arch')
    for t in (0.25,0.5,0.75):  # both tiers on both end walls (lower tier added stage-5)
        s.win(((-11.2,-8.0),(-11.2,10.3)),t,0.95,1.2,3.4); s.win(((-11.2,-8.0),(-11.2,10.3)),t,1.05,5.0,8.3,'arch')
        s.win(((11.0,10.3),(11.0,-8.0)),t,0.95,1.2,3.4); s.win(((11.0,10.3),(11.0,-8.0)),t,1.05,5.0,8.3,'arch')
    # three-part Palladian pulpit window, rear (stage-5)
    s.win(((6.5,-15.6),(-5.6,-15.6)),0.5,1.4,4.6,7.2,'arch')
    s.win(((6.5,-15.6),(-5.6,-15.6)),0.37,0.8,4.6,6.5,'arch'); s.win(((6.5,-15.6),(-5.6,-15.6)),0.63,0.8,4.6,6.5,'arch')
    s.win(((-2.6,12.6),(3.6,12.6)),0.5,1.0,12.2,15.4,'arch')
    for seg in (((-2.6,12.6),(3.6,12.6)),((3.6,12.6),(3.6,8.6)),((3.6,8.6),(-2.6,8.6)),((-2.6,8.6),(-2.6,12.6))):
        s.win(seg,0.5,1.15,15.9,17.4,'disc')  # clock faces on all four tower sides (stage-5)
    s.band(-11.2,11.0,-8.0,10.3,4.45,4.75,mat='trim',off=0.09)  # cornice between tiers
    s.band(-11.2,11.0,-8.0,10.3,8.65,9.0,mat='trim',off=0.11)
    s.band(-4.0,5.3,10.3,12.8,4.45,4.75,mat='trim',off=0.09)
    s.box(-3.0,4.0,8.3,12.9,18.35,18.75,mat='trim')  # tower cornice
    s.cyl(0.5,10.6,3.05,23.35,23.7,mat='trim',seg=8)
    for u in (-11.0,-4.1,5.2,10.8): s.box(u-0.22,u+0.22,10.15,10.45,0,9.0,mat='trim')  # pilasters
    s.steps(F,0.5,w=5.5,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m, hip ridge 12.0m, tower/dome total 29.5m from photo proportion vs two-tier facade; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
