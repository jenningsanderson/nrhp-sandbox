#!/usr/bin/env python3
"""Hatch, Abram, House (81 E. Center St., Heber City).
Evidence: c.1892 Abram Hatch House: 50x64 ft 1.5-story light-red rusticated sandstone, red cedar shingle roof, symmetrical front with spindled entrance porch at center flanked by half-octagonal wings with large windows in each segment, roof tower with spiked roof between wings above porch, truncated hip main roof, segmentally hipped wing roofs with small front gables, dentilled cornice, dressed stone lintels/sills, ornate tower finial, corbelled brick chimneys. Photos p.1 viewed (front from south). Section 7 read.
MATCH: REASSIGNED: top 37b0bcbe (126.9 m2, 18x8 m, south across Center St) rejected, far too shallow for 50x64 ft house and wrong side of street for south-facing front; e5451823 south commercial row and 6e76f1b6 plain NW rectangle rejected; chosen 69f518bf (441.5 m2 irregular outline NE, 39.1 m, score 0.9) winged-outline/size convergence north of Center St, footprint likely includes bank-era additions. Identity held.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="75001832"; NAME='Hatch, Abram, House'; GERS="69f518bf-7599-4f4c-b722-fd482a25b739"
ANG=0; EAVE=5.2; TOTAL=12.7
WALL=[0.68, 0.45, 0.36, 1]; ROOF=[0.5, 0.28, 0.22, 1]; ACCENT=[0.9, 0.86, 0.78, 1]; TEXTURE="ashlar"
ANCHOR=(-111.41212214166666, 40.50799535833334)
FOOTPRINTS=[
 {'gersId': '69f518bf-7599-4f4c-b722-fd482a25b739', 'version': 2, 'outline': [[-111.4121753, 40.5080335], [-111.4123012, 40.5080305], [-111.4122967, 40.5079185], [-111.4121734, 40.5079213], [-111.4121717, 40.5078778], [-111.4119868, 40.5078821], [-111.411992, 40.5080112], [-111.4120069, 40.5080109], [-111.4120088, 40.5080577], [-111.4120877, 40.5080559], [-111.4120884, 40.5080735], [-111.4121768, 40.5080714], [-111.4121753, 40.5080335]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000046e821461da5bc0dfe2e13d074144408086922463da5bc06d6fb72407414440ebafb21163da5bc04644317903414440fe518a0c61da5bc08d38ae90034144408df5680561da5bc0a6aec623024144408e18e2fd5dda5bc0a6dcd84702414440ac8db1135eda5bc03800d182064144407c4e30525eda5bc07ac14c8006414440826a285a5eda5bc091fde208084144405ea516a55fda5bc01a85c9f907414440e74306a85fda5bc06d3b6d8d08414440e00acd1a61da5bc03784cf7b08414440046e821461da5bc0dfe2e13d07414440",-111.41212214166666,40.50799535833334)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # stage-5: documented-scale house inside trace, additions excluded
    s.box(CU-6.5,CU+6.5,V0+4.6,V0+16.6,0,0.6,mat='trim')
    s.walls(CU-6.5,CU+6.5,V0+4.6,V0+16.6,0.6,5.2)
    s.roof_hip(CU-6.5,CU+6.5,V0+4.6,V0+16.6,5.2,8.4,3.2,over=0.55)
    s.cyl(CU-6.5,V0+6.2,2.8,0.6,5.2,seg=8); s.cyl(CU+6.5,V0+6.2,2.8,0.6,5.2,seg=8)
    W((CU-6.5,V0+4.6),(CU+6.5,V0+4.6),[0.5],1.3,0.6,3.1,'door')
    W((CU-6.5,V0+4.6),(CU+6.5,V0+4.6),[0.3,0.7],1.0,3.8,5.0)
    for cx in (CU-6.5,CU+6.5):
        for h0,h1 in ((1.05,3.35),(3.75,4.95)):
            W((cx-2.55,V0+3.55),(cx+2.55,V0+3.55),[0.18,0.5,0.82],1.05,h0,h1,'arch')
    W((CU-6.5,V0+16.6),(CU+6.5,V0+16.6),[0.22,0.5,0.78],1.0,1.2,3.2)
    W((CU-6.5,V0+16.6),(CU+6.5,V0+16.6),[0.3,0.7],0.9,3.8,5.0)
    W((CU-6.5,V0+9),(CU-6.5,V0+16.6),[0.35,0.72],0.95,1.2,3.2)
    W((CU+6.5,V0+9),(CU+6.5,V0+16.6),[0.35,0.72],0.95,1.2,3.2)
    for cx in (CU-6.5,CU+6.5):
        s.cone(cx,V0+6.2,3.25,5.2,6.35,seg=8); s.cone(cx,V0+6.2,2.45,6.3,8.15,seg=8)
        s.cyl(cx,V0+6.2,2.92,3.45,3.68,mat='trim',seg=8)
    s.box(CU-1.7,CU+1.7,V0+4.9,V0+8.3,5.2,9.1,mat='wall')
    W((CU-1.7,V0+4.9),(CU+1.7,V0+4.9),[0.5],0.95,6.1,8.55,'arch')
    s.pyramid(CU,V0+6.6,2.05,2.05,9.1,12.15)
    s.cone(CU,V0+6.6,0.16,12.1,12.7,mat='trim',seg=8)
    s.roof_hip(CU-3.6,CU+3.6,V0+2.2,V0+4.6,3.35,4.2,0.95,over=0.25)
    for t in (0.06,0.28,0.5,0.72,0.94): s.column(CU-3.6+7.2*t,V0+2.45,0.6,3.4,0.11)
    s.box(CU-3.6,CU+3.6,V0+2.2,V0+4.6,0.3,0.62,mat='trim')
    s.rail(((CU-3.4,V0+2.45),(CU+3.4,V0+2.45)),0.62,1.5,n=12)
    s.band(CU-6.5,CU+6.5,V0+4.6,V0+16.6,4.9,5.25,mat='trim',off=0.12)
    s.chimney(CU-4,V0+14.5,6.8,8.9,0.8,mat='wall'); s.chimney(CU+4,V0+14.5,6.8,8.9,0.8,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2 m, tower/spike total 10.5 m from photo proportion 1.5 story + tower.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
