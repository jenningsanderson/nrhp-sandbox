#!/usr/bin/env python3
"""Watonwan County Courthouse (86003591), Seventh St., S. and Second Ave., S., St. James.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1895-96 Romanesque Revival, 60x120 ft, light-brown mottled pressed brick/Kasota stone trim, rockfaced limestone foundation, two stories, hipped roof, square 3-story NW tower (shortened c.1930, hipped roof, rounded-arch 3rd-story windows, stone plaque), round 2-story NE tower with conical roof, north entrance right of centre with 3 limestone arches on granite columns + large semicircular window above, west 2-story rounded bay, south projecting square corner/central bays, rectangular+rounded-arch windows, limestone bands. 1971/81 SE additions are separate footprint, not modelled. Photos viewed looking SE/SW.
MATCH: Chosen GERS score 38.1, dist 1.9m, area 776.6m2, margin 19.0 over 897.9m2 SE addition footprint (rejected as historic courthouse: nomination additions). Footprint 23.4x33.0m vs documented 18.3x36.6m: towers/bays inflate width; frame rooted in footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 28deg, bounds u[-11.8,11.8] v[-16.5,16.5] (23.6x33.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86003591"; NAME='Watonwan County Courthouse'; GERS="1027da71-bb36-4f5c-a4ea-4abf2fa2403e"
ANG=28; EAVE=9.0; TOTAL=13.2; W=23.6; D=33.0
U0,U1,V0,V1=-11.78,11.78,-16.52,16.52
POLY=[]
WALL=[0.62, 0.42, 0.3, 1]; ROOF=[0.28, 0.27, 0.3, 1]; ACCENT=[0.85, 0.78, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-94.62569278,43.98129087)
FOOTPRINTS=[{'gersId': '1027da71-bb36-4f5c-a4ea-4abf2fa2403e', 'version': 1, 'outline': [[-94.6256619, 43.981472], [-94.6259194, 43.9813727], [-94.6257237, 43.9811098], [-94.6254661, 43.981209], [-94.6256619, 43.981472]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009bb635d80aa857c048f8dedfa0fd4540a53b3e100fa857c0f7d7e19e9dfd454041f56adb0ba857c07e64840195fd45406d10f7a207a857c03bc5aa4198fd45409bb635d80aa857c048f8dedfa0fd4540",-94.62569278,43.98129087)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # STAGE1 massing: hipped main block, square NW tower, round NE tower
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,7.0,over=0.4)
    s.walls(U0,U0+6.2,V1-6.2,V1,0,13.6); s.roof_hip(U0,U0+6.2,V1-6.2,V1,13.6,16.4,2.4,over=0.3)
    s.cyl(U1-2.6,V1-2.6,2.9,0,10.6); s.cone(U1-2.6,V1-2.6,3.4,10.6,14.2,seg=14)
    s.walls(U0-1.4,U0+0.4,-4.5,4.5,0,8.2)
    # STAGE2 openings: north front entrance arches + semicircular window, tower arches, side bays
    NF=((U0,V1),(U1,V1)); WF=((U0,V1),(U0,V0)); EF=((U1,V0),(U1,V1)); SF=((U1,V0),(U0,V0))
    for t in (0.52,0.63,0.74): s.win(NF,t,1.9,0.7,4.0,'arch')
    s.win(NF,0.63,3.6,4.9,7.6,'arch')
    for t in (0.30,0.40): s.win(NF,t,1.3,1.4,3.8,'arch'); s.win(NF,t,1.3,5.2,7.8,'arch')
    for t in (0.08,0.16,0.24): s.win(NF,t,1.1,10.2,12.8,'arch')
    for seg in (WF,EF):
        for i in range(5):
            t=0.12+0.19*i; s.win(seg,t,1.3,1.5,3.9,'arch'); s.win(seg,t,1.3,5.3,7.9,'arch')
    for i in range(4):
        t=0.16+0.22*i; s.win(SF,t,1.3,1.5,3.9); s.win(SF,t,1.3,5.3,7.9,'arch')
    # STAGE3 refinement: stone bands, plaque, entrance steps/columns, chimney
    s.band(U0,U1,V0,V1,4.45,4.75,mat='trim',off=0.08)
    s.band(U0,U1,V0,V1,8.55,9.0,mat='trim',off=0.10)
    s.box(U0+0.8,U0+5.4,V1,V1+0.18,8.9,9.7,mat='trim')
    for du in (-2.6,0,2.6): s.column((U0+U1)/2+3.0+du,V1+0.55,0.5,4.1,0.24,mat='trim')
    s.steps(NF,0.63,w=5.0,top=0.7,n=3)
    s.chimney(2.0,-6.0,11.5,14.6,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 13.2m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
