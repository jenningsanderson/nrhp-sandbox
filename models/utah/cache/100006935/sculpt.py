#!/usr/bin/env python3
"""Borden Company Plant (290 South 400 West, Logan).
Evidence: 1904-45 two-story yellow-pink brick factory/warehouse five phases, concrete foundation membrane/flat roof behind corbelled parapet stepped parapet west addition, arched rowlock hoods + flat lintels, daylight factory metal-sash windows dense bays, monitor of factory windows on roof north end, tall one-story southeast wing eight bays colossal piers horizontal windows loading doors east, chimney. NPS Text/Photos undigitized; Utah SHPO nomination PDF text+photos used.
MATCH: Named candidate 'Borden Lofts', point-in-footprint, score 104.1, margin 101.2; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="100006935"; NAME='Borden Company Plant'; GERS="74f6daa6-5034-4545-acdb-48b1e77b6ce0"
ANG=0; EAVE=8.6; TOTAL=11.6
WALL=[0.78, 0.6, 0.44, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.84489470000001, 41.72658839)
FOOTPRINTS=[
 {'gersId': '74f6daa6-5034-4545-acdb-48b1e77b6ce0', 'version': 2, 'outline': [[-111.8448653, 41.7267958], [-111.8453714, 41.7267996], [-111.8453781, 41.7262951], [-111.8446071, 41.7262893], [-111.8446041, 41.726517], [-111.8448676, 41.726519], [-111.8448666, 41.7265999], [-111.8447612, 41.7265992], [-111.8447595, 41.7267341], [-111.8448661, 41.7267349], [-111.8448653, 41.7267958]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b0000009d41e84512f65bc061ef0fa507dd444052fea4901af65bc0795ff0c407dd44404c10bfac1af65bc05edfe23cf7dc44400b1ef00a0ef65bc0a5773b0cf7dc444052e45afe0df65bc0787e5182fedc4440cddc8d4f12f65bc019761893fedc4440e51e5c4b12f65bc070e3bb3901dd444080bb479110f65bc05fa6dc3301dd44400f5f268a10f65bc0aa317c9f05dd4440f13f434912f65bc0502e32a605dd44409d41e84512f65bc061ef0fa507dd4440',-111.84489470000001,41.72658839)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.020*Wd,U0+0.980*Wd,V0+0.020*Dp,V0+0.620*Dp,0.0,8.6,mat='wall')
    s.box(U0+0.020*Wd,U0+0.180*Wd,V0+0.020*Dp,V0+0.620*Dp,8.299999999999999,8.6,mat='roof')
    s.box(U0+0.180*Wd,U0+0.340*Wd,V0+0.020*Dp,V0+0.620*Dp,8.299999999999999,8.6,mat='roof')
    s.box(U0+0.340*Wd,U0+0.500*Wd,V0+0.020*Dp,V0+0.620*Dp,8.299999999999999,8.6,mat='roof')
    s.box(U0+0.500*Wd,U0+0.660*Wd,V0+0.020*Dp,V0+0.620*Dp,8.299999999999999,8.6,mat='roof')
    s.box(U0+0.660*Wd,U0+0.820*Wd,V0+0.020*Dp,V0+0.620*Dp,8.299999999999999,8.6,mat='roof')
    s.box(U0+0.820*Wd,U0+0.980*Wd,V0+0.020*Dp,V0+0.620*Dp,8.299999999999999,8.6,mat='roof')
    s.band(U0+0.020*Wd,U0+0.980*Wd,V0+0.020*Dp,V0+0.620*Dp,8.6,9.4,mat='wall',off=0.03)
    s.walls(U0+0.020*Wd,U0+0.660*Wd,V0+0.620*Dp,V0+0.980*Dp,0.0,8.6,mat='wall')
    s.box(U0+0.020*Wd,U0+0.127*Wd,V0+0.620*Dp,V0+0.980*Dp,8.299999999999999,8.6,mat='roof')
    s.box(U0+0.127*Wd,U0+0.233*Wd,V0+0.620*Dp,V0+0.980*Dp,8.299999999999999,8.6,mat='roof')
    s.box(U0+0.233*Wd,U0+0.340*Wd,V0+0.620*Dp,V0+0.980*Dp,8.299999999999999,8.6,mat='roof')
    s.box(U0+0.340*Wd,U0+0.447*Wd,V0+0.620*Dp,V0+0.980*Dp,8.299999999999999,8.6,mat='roof')
    s.box(U0+0.447*Wd,U0+0.553*Wd,V0+0.620*Dp,V0+0.980*Dp,8.299999999999999,8.6,mat='roof')
    s.box(U0+0.553*Wd,U0+0.660*Wd,V0+0.620*Dp,V0+0.980*Dp,8.299999999999999,8.6,mat='roof')
    s.band(U0+0.020*Wd,U0+0.660*Wd,V0+0.620*Dp,V0+0.980*Dp,8.6,9.4,mat='wall',off=0.03)
    s.walls(U0+0.660*Wd,U0+0.980*Wd,V0+0.020*Dp,V0+0.300*Dp,0.0,10.8,mat='wall')  # stage5 tall SE wing
    s.box(U0+0.660*Wd,U0+0.713*Wd,V0+0.020*Dp,V0+0.300*Dp,10.5,10.8,mat='roof')
    s.box(U0+0.713*Wd,U0+0.767*Wd,V0+0.020*Dp,V0+0.300*Dp,10.5,10.8,mat='roof')
    s.box(U0+0.767*Wd,U0+0.820*Wd,V0+0.020*Dp,V0+0.300*Dp,10.5,10.8,mat='roof')
    s.box(U0+0.820*Wd,U0+0.873*Wd,V0+0.020*Dp,V0+0.300*Dp,10.5,10.8,mat='roof')
    s.box(U0+0.873*Wd,U0+0.927*Wd,V0+0.020*Dp,V0+0.300*Dp,10.5,10.8,mat='roof')
    s.box(U0+0.927*Wd,U0+0.980*Wd,V0+0.020*Dp,V0+0.300*Dp,10.5,10.8,mat='roof')
    s.band(U0+0.660*Wd,U0+0.980*Wd,V0+0.020*Dp,V0+0.300*Dp,10.8,11.6,mat='wall',off=0.03)
    s.box(U0+0.300*Wd,U0+0.520*Wd,V0+0.680*Dp,V0+0.900*Dp,9.2,11.2,mat='accent')
    s.walls(U0+0.300*Wd,U0+0.520*Wd,V0+0.680*Dp,V0+0.900*Dp,9.2,11.2,mat='wall')
    s.box(U0+0.300*Wd,U0+0.337*Wd,V0+0.680*Dp,V0+0.900*Dp,10.899999999999999,11.2,mat='roof')
    s.box(U0+0.337*Wd,U0+0.373*Wd,V0+0.680*Dp,V0+0.900*Dp,10.899999999999999,11.2,mat='roof')
    s.box(U0+0.373*Wd,U0+0.410*Wd,V0+0.680*Dp,V0+0.900*Dp,10.899999999999999,11.2,mat='roof')
    s.box(U0+0.410*Wd,U0+0.447*Wd,V0+0.680*Dp,V0+0.900*Dp,10.899999999999999,11.2,mat='roof')
    s.box(U0+0.447*Wd,U0+0.483*Wd,V0+0.680*Dp,V0+0.900*Dp,10.899999999999999,11.2,mat='roof')
    s.box(U0+0.483*Wd,U0+0.520*Wd,V0+0.680*Dp,V0+0.900*Dp,10.899999999999999,11.2,mat='roof')
    s.band(U0+0.300*Wd,U0+0.520*Wd,V0+0.680*Dp,V0+0.900*Dp,11.2,11.5,mat='wall',off=0.03)
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.08,1.7,1.2,3.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.18,1.7,1.2,3.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.28,1.7,1.2,3.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.38,1.7,1.2,3.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.48,1.7,1.2,3.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.58,1.7,1.2,3.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.68,1.7,1.2,3.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.78,1.7,1.2,3.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.88,1.7,1.2,3.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.96,1.7,1.2,3.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.08,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.18,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.28,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.38,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.48,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.58,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.68,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.78,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.88,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.96,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.020*Wd,V0+0.620*Dp)),0.15,1.7,1.2,3.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.020*Wd,V0+0.620*Dp)),0.35,1.7,1.2,3.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.020*Wd,V0+0.620*Dp)),0.55,1.7,1.2,3.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.020*Wd,V0+0.620*Dp)),0.75,1.7,1.2,3.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.020*Wd,V0+0.620*Dp)),0.92,1.7,1.2,3.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.020*Wd,V0+0.620*Dp)),0.15,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.020*Wd,V0+0.620*Dp)),0.35,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.020*Wd,V0+0.620*Dp)),0.55,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.020*Wd,V0+0.620*Dp)),0.75,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.020*Wd,V0+0.620*Dp)),0.92,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.980*Dp),(U0+0.660*Wd,V0+0.980*Dp)),0.12,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.980*Dp),(U0+0.660*Wd,V0+0.980*Dp)),0.3,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.980*Dp),(U0+0.660*Wd,V0+0.980*Dp)),0.48,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.980*Dp),(U0+0.660*Wd,V0+0.980*Dp)),0.66,1.7,5.2,7.9,'rect')
    s.win(((U0+0.020*Wd,V0+0.980*Dp),(U0+0.660*Wd,V0+0.980*Dp)),0.84,1.7,5.2,7.9,'rect')
    s.win(((U0+0.660*Wd,V0+0.620*Dp),(U0+0.660*Wd,V0+0.980*Dp)),0.3,1.6,5.2,7.9,'rect')
    s.win(((U0+0.660*Wd,V0+0.620*Dp),(U0+0.660*Wd,V0+0.980*Dp)),0.65,1.6,5.2,7.9,'rect')
    s.win(((U0+0.980*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.300*Dp)),0.3,2.6,0.2,4.2,'door')
    s.win(((U0+0.980*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.300*Dp)),0.7,2.6,0.2,4.2,'door')
    s.win(((U0+0.660*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.25,2.2,2.4,4.4,'rect')
    s.win(((U0+0.660*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),0.75,2.2,2.4,4.4,'rect')
    s.band(U0+0.020*Wd,U0+0.980*Wd,V0+0.020*Dp,V0+0.620*Dp,8.15,8.65,mat='trim',off=0.08)
    s.band(U0+0.020*Wd,U0+0.660*Wd,V0+0.620*Dp,V0+0.980*Dp,8.15,8.65,mat='trim',off=0.08)
    s.band(U0+0.020*Wd,U0+0.980*Wd,V0+0.020*Dp,V0+0.620*Dp,4.45,4.75,mat='trim',off=0.08)
    s.chimney(U0+0.600*Wd,V0+0.800*Dp,9.0,15.0,w=1.35)
    # stage5: monitor factory windows, SE colossal piers/loading doors, stepped parapet
    for _t in (0.15,0.32,0.5,0.68,0.85):
        s.win(((U0+0.300*Wd,V0+0.680*Dp),(U0+0.520*Wd,V0+0.680*Dp)),_t,1.7,9.55,11.0,'rect')
        s.win(((U0+0.300*Wd,V0+0.900*Dp),(U0+0.520*Wd,V0+0.900*Dp)),_t,1.7,9.55,11.0,'rect')
    s.roof_gable(U0+0.300*Wd,U0+0.520*Wd,V0+0.680*Dp,V0+0.900*Dp,11.2,12.3,axis='u',over=0.25)
    for _u in (0.680,0.760,0.840,0.920,0.975):
        s.box(U0+_u*Wd-0.45,U0+_u*Wd+0.45,V0+0.020*Dp-0.75,V0+0.020*Dp+0.05,0.0,10.8,mat='wall')
    for _t in (0.25,0.55,0.85):
        s.win(((U0+0.660*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),_t,3.0,0.15,4.4,'door')
        s.win(((U0+0.660*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),_t,3.4,5.6,9.6,'rect')
    s.band(U0+0.660*Wd,U0+0.980*Wd,V0+0.020*Dp,V0+0.300*Dp,9.9,10.5,mat='trim',off=0.1)
    s.box(U0+0.440*Wd,U0+0.560*Wd,V0+0.020*Dp-0.3,V0+0.020*Dp+0.05,9.4,10.6,mat='wall')
    s.brackets(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.980*Wd,V0+0.020*Dp)),8.15,n=26)
    for _t in (0.12,0.24,0.36,0.48,0.60):
        s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.660*Wd,V0+0.020*Dp)),_t,2.0,5.3,8.0,'rect')
        s.win(((U0+0.020*Wd,V0+0.020*Dp),(U0+0.660*Wd,V0+0.020*Dp)),_t,2.0,1.2,4.2,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2-story factory; parapet 9.4, monitor 11.4 from SHPO photos; Overture h 6.69 ML low.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
