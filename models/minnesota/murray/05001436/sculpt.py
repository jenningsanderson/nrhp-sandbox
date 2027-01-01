#!/usr/bin/env python3
"""4-H Club Building, Murray County Fairgrounds (05001436), off Broadway Ave., Slayton.
Evidence: 1936 WPA 4-H Club Building ('Round Barn'): 1.5-story octagon 48 ft diameter with two levels under hipped roof attached north of 60x40 ft rectangular barn with monitor roof; pine drop siding painted light, asphalt-over-wood-shingle roof, large hinged wall panels, hand-painted sign and WPA plaque above north octagon entrance, 1975 corrugated steel addition east of barn. Nomination Section 7 read; Photos PDF viewed (looking NE).
MATCH: Candidate 0 named 'Round Barn' in Overture, score 37.5, dist 2.5 m, area 429.8 m2; outline shape (octagonal north segment + rectangular south barn, 15.1x33.4 m) converges with documented 48 ft octagon + 60x40 ft barn. Margin over western rectangular barn (34.8) is small, but name+shape reject that neighbour.
Frame: u width 15.1 m at 0 deg, v depth 33.4 m, front facade at +v; bounds U0..U1/V0..V1 are projected footprint extents about the anchor.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05001436"; NAME="4-H Club Building, Murray County Fairgrounds"; GERS="27a7b0bf-7fd9-4618-8c30-d15fad4345ea"
ANG=0; EAVE=6.2; TOTAL=9.2
U0=-7.5; U1=7.6; V0=-21.1; V1=12.3; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.35, 0.3, 0.25, 1]; TEXTURE="wood"
ANCHOR=(-95.75612957, 43.98259058)
FOOTPRINTS=[
 {'gersId': '27a7b0bf-7fd9-4618-8c30-d15fad4345ea', 'version': 6, 'outline': [[-95.7560884, 43.9827018], [-95.7561696, 43.9827008], [-95.7562225, 43.9826671], [-95.7562232, 43.982601], [-95.7562078, 43.9825903], [-95.7562083, 43.9823999], [-95.7560534, 43.9823996], [-95.7560529, 43.9825874], [-95.7560348, 43.9825995], [-95.7560348, 43.9826584], [-95.7560884, 43.9827018]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000a3b899c063f057c0345c2e2cc9fd4540af8e2d1565f057c064e0ca23c9fd4540f67f0ef365f057c076ad1809c8fd45407e1efef565f057c02a029cdec5fd4540ba7e66b565f057c0f4eed984c5fd4540ae5d7fb765f057c0fd0ba947bffd4540e5c1cc2d63f057c03fcd2445bffd4540f1e2b32b63f057c0183b866cc5fd4540d328c9df62f057c071c806d2c5fd4540d328c9df62f057c0e1911dc0c7fd4540a3b899c063f057c0345c2e2cc9fd4540",-95.75612957,43.98259058)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # octagon (north) + rectangular barn (south), per Section 7 plan
    oct_pts=[(7.3*math.cos(math.radians(22.5+45*i)),5.5+7.3*math.sin(math.radians(22.5+45*i))) for i in range(8)]
    s.prism(oct_pts,0,EAVE)
    s.cone(0,5.5,7.7,EAVE,TOTAL,mat='roof',seg=8)
    s.walls(U0+1.3,U1-1.5,V0,0.8,0,4.6)
    s.roof_shed_u(U0+1.3,CU-2.2,V0,0.8,5.9,4.6)
    s.roof_shed_u(CU+2.2,U1-1.5,V0,0.8,4.6,5.9)
    s.walls(CU-2.2,CU+2.2,V0,0.8,5.9,6.7)
    s.roof_gable(CU-2.2,CU+2.2,V0,0.8,6.7,7.5,axis='v',over=0.25)
    s.box(U1-1.5,U1+0.4,-14,-9,0,3.2,mat='accent')  # 1975 steel addition, east of barn
 
    # Stage 2: openings/features
    s.win(F,0.5,1.6,0.2,2.8,'door')
    for t in (0.18,0.82):
        s.win(F,t,1.8,1.2,3.4); s.win(F,t,1.8,3.9,5.6)
    for seg in (Lf,Rt):
        for t in (0.22,0.45,0.68,0.88):
            s.win(seg,t,1.7,1.1,3.2)
    s.win(Bk,0.5,2.6,0.2,3.4,'door')
    for t in (0.2,0.8):
        s.win(Bk,t,1.7,1.2,3.3)
 
    # Stage 3: materials/refinement
    s.box(-3.2,3.2,V1-0.15,V1+0.12,4.7,5.5,mat='accent')  # hand-painted sign board (lettering not modelled)
    s.box(-0.7,0.7,V1-0.1,V1+0.1,3.4,4.1,mat='trim')  # WPA plaque
    s.band(U0+1.3,U1-1.5,V0,0.8,4.35,4.6,mat='trim',off=0.06)
    s.steps(F,0.5,w=2.2,top=0.3,n=2)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2 m octagon / total 9.2 m from two-level octagon form and photo proportion; barn eave lower with monitor roof.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
