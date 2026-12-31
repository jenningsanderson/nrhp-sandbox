#!/usr/bin/env python3
"""House at 317 East Eighth Street (02000753), 317 E. Eighth St., Casa Grande.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-az4-0). 317 East Eighth Street: Moderne stucco house, less than 2000sqft, rounded corners, smooth unornamented walls, tall vertical windows reading as horizontal bands wrapping curved walls, circular windows and round attic vents, complex hipped asphalt roof, four receding front planes, porch pad with low stucco wall and later pier/trellis cover, entry facing east. Photo: white rounded-corner house, columned porch curve, hipped roof.
MATCH: score 90.0 point-in-footprint, area 238.6m2 (house plus garage/patio connection likely); margin 71.3. Rectangle on footprint axes with rounded front corners modelled as cylinders. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -89.3deg from footprint longest edge; modelled walls are the
decomposed footprint rectangles/polygon in build(), openings only on those walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000753"; NAME="House at 317 East Eighth Street"; GERS="298a1aeb-acb9-472f-87c2-e1c9e467a27c"
ANG=-89.3; EAVE=3.6; TOTAL=5.9
WALL=[0.93, 0.9, 0.85]; ROOF=[0.45, 0.4, 0.36]; ACCENT=[0.15, 0.17, 0.2]; TEXTURE="stucco"
ANCHOR=(-111.7499124,32.88033475)
FOOTPRINTS=[{'gersId': '298a1aeb-acb9-472f-87c2-e1c9e467a27c', 'version': 1, 'outline': [[-111.7498457, 32.8804204], [-111.7499816, 32.880419], [-111.7499791, 32.8802491], [-111.7498432, 32.8802505], [-111.7498457, 32.8804204]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f5a2d178fdef5bc0995d9c9db17040408326d3b2ffef5bc076e3dd91b1704040bfcb56a8ffef5bc0ae6aa400ac7040403148556efdef5bc0d2e4620cac704040f5a2d178fdef5bc0995d9c9db1704040",-111.7499124,32.88033475)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def _box(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    s.box=_box  # uv-aligned boxes (lib box yaw misaligns on angled frames)
    def rect(u0,u1,v0,v1,h,cap='accent'):
        s.walls(u0,u1,v0,v1,0,h); s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h-0.02,h,mat='wall',cap=cap)

    # Shrunk inside merged house+garage/patio footprint to documented <2000 sq ft
    # (~175 m2): four receding front planes, garage/patio connection excluded.
    for u0,u1,vf in ((-9.4,-4.7,6.4),(-4.7,0.0,5.7),(0.0,4.7,5.0),(4.7,8.2,4.3)):
        rect(u0,u1,-4.6,vf,3.6)
    s.roof_hip(-9.4,8.2,-4.6,6.4,3.6,5.9,4.0,over=0.4)  # complex hip over stepped planes
    s.roof_hip(-4.7,8.2,-4.6,5.0,3.65,5.45,3.2,over=0.25)  # secondary hip step, complex roof read
    for u,v,r in ((-8.6,5.6,1.15),(7.5,3.6,1.05),(-4.7,5.7,0.65),(0.0,5.0,0.65),(4.7,4.3,0.65)):
        s.cyl(u,v,r,0,3.6,mat='wall',seg=16)  # rounded corners / curved wall wraps
#STAGE2
    Planes=[((-9.4,6.4),(-4.7,6.4)),((-4.7,5.7),(0.0,5.7)),((0.0,5.0),(4.7,5.0)),((4.7,4.3),(8.2,4.3))]
    Bk=((8.2,-4.6),(-9.4,-4.6)); Lf=((-9.4,-4.6),(-9.4,6.4)); Rt=((8.2,4.3),(8.2,-4.6))
    for seg_ in Planes:  # tall narrow banks on every receding plane
        for t in (0.34,0.52,0.70): s.win(seg_,t,0.58,0.8,3.05)
    s.win(Planes[0],0.14,0.9,2.0,2.9,'disc'); s.win(Planes[2],0.88,0.9,2.0,2.9,'disc')  # circular windows
    s.win(Planes[1],0.86,0.65,2.25,2.9,'disc')  # round attic vent
    for t in (0.3,0.65): s.win(Bk,t,1.2,1.0,2.7)
    s.win(Lf,0.5,0.8,2.0,2.8,'disc')
    s.win(Rt,0.22,1.1,0.2,2.6,'door')  # documented entry facing east
    s.win(Rt,0.62,1.15,1.0,2.7)
#STAGE3
    s.box(4.7,8.2,4.3,6.15,0,0.28,mat='trim')  # porch pad at receded east entry plane
    s.box(4.7,8.2,5.9,6.15,0,0.85,mat='wall')  # low stucco porch wall
    s.column(7.9,5.95,0.28,2.9,0.16)  # later single stuccoed pier
    for u in (5.0,5.9,6.8,7.7): s.box(u-0.09,u+0.09,4.3,6.15,2.9,3.05,mat='trim')  # later trellis cover
    s.box(4.7,8.2,5.9,6.15,2.9,3.08,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.9m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
