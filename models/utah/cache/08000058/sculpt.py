#!/usr/bin/env python3
"""Forster Hotel (176 N. 100 West, Mendon).
Evidence: Originally 1.5-story stone central-passage house five bays central entrance ashlar quoins; 1913 shingle frame superstructure enlarged above/rear approx 25x36 ft Craftsman/bungalow, bungalow porch half-height stucco wall/piers three flattened elliptical arches, box balcony above central arch simple gable roof, intersecting hipped main roof exposed rafters, upper walls square-butt shingles white, rear chimney. Photos PDF undigitized; text only.
MATCH: Point-in-footprint, score 90.0, margin 64.2; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="08000058"; NAME='Forster Hotel'; GERS="d0c470f1-6602-40e1-aaae-2b8a863c47fb"
ANG=0; EAVE=6.8; TOTAL=9.4
WALL=[0.56, 0.53, 0.47, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='stone'
ANCHOR=(-111.978753925, 41.711144024999996)
FOOTPRINTS=[
 {'gersId': 'd0c470f1-6602-40e1-aaae-2b8a863c47fb', 'version': 2, 'outline': [[-111.9786594, 41.711084], [-111.9786563, 41.7112012], [-111.9788484, 41.7112041], [-111.9788516, 41.7110868], [-111.9786594, 41.711084]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000123b095ba2fe5bc0bc5aeecc04db44408fa1084ea2fe5bc01f7013a408db44407c6fc273a5fe5bc0fc2367bc08db4440c9682e81a5fe5bc0034f6be404db4440123b095ba2fe5bc0bc5aeecc04db4440',-111.978753925,41.711144024999996)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.140*Wd,U0+0.960*Wd,V0+0.050*Dp,V0+0.950*Dp,0.0,3.6,mat='wall')
    s.walls(U0+0.140*Wd,U0+0.960*Wd,V0+0.050*Dp,V0+0.950*Dp,3.6,6.8,mat='trim')
    s.roof_hip(U0+0.140*Wd,U0+0.960*Wd,V0+0.050*Dp,V0+0.950*Dp,6.8,9.4,inset=4.4,over=0.35)
    s.box(U0+0.000*Wd,U0+0.150*Wd,V0+0.080*Dp,V0+0.920*Dp,0.0,0.6,mat='trim')
    s.roof_hip(U0+0.000*Wd,U0+0.150*Wd,V0+0.080*Dp,V0+0.920*Dp,3.7,4.6,inset=1.4,over=0.3)
    s.box(U0+0.000*Wd,U0+0.150*Wd,V0+0.380*Dp,V0+0.620*Dp,3.7,5.9,mat='trim')
    s.walls(U0+0.000*Wd,U0+0.150*Wd,V0+0.380*Dp,V0+0.620*Dp,3.7,5.9,mat='trim')
    s.roof_gable(U0+0.000*Wd,U0+0.150*Wd,V0+0.380*Dp,V0+0.620*Dp,5.9,7.0,axis='u',over=0.35)
    s.win(((U0+0.000*Wd,V0+0.380*Dp),(U0+0.000*Wd,V0+0.620*Dp)),0.5,1.3,3.9,5.6,'arch')
    s.win(((U0+0.140*Wd,V0+0.050*Dp),(U0+0.140*Wd,V0+0.950*Dp)),0.5,1.2,0.6,3.1,'door')
    s.win(((U0+0.140*Wd,V0+0.050*Dp),(U0+0.140*Wd,V0+0.950*Dp)),0.16,1.0,1.3,3.3,'rect')
    s.win(((U0+0.140*Wd,V0+0.050*Dp),(U0+0.140*Wd,V0+0.950*Dp)),0.32,1.0,1.3,3.3,'rect')
    s.win(((U0+0.140*Wd,V0+0.050*Dp),(U0+0.140*Wd,V0+0.950*Dp)),0.68,1.0,1.3,3.3,'rect')
    s.win(((U0+0.140*Wd,V0+0.050*Dp),(U0+0.140*Wd,V0+0.950*Dp)),0.84,1.0,1.3,3.3,'rect')
    s.win(((U0+0.140*Wd,V0+0.050*Dp),(U0+0.140*Wd,V0+0.950*Dp)),0.18,1.05,4.3,6.4,'rect')
    s.win(((U0+0.140*Wd,V0+0.050*Dp),(U0+0.140*Wd,V0+0.950*Dp)),0.38,1.05,4.3,6.4,'rect')
    s.win(((U0+0.140*Wd,V0+0.050*Dp),(U0+0.140*Wd,V0+0.950*Dp)),0.62,1.05,4.3,6.4,'rect')
    s.win(((U0+0.140*Wd,V0+0.050*Dp),(U0+0.140*Wd,V0+0.950*Dp)),0.82,1.05,4.3,6.4,'rect')
    s.win(((U0+0.140*Wd,V0+0.050*Dp),(U0+0.960*Wd,V0+0.050*Dp)),0.35,1.0,1.3,3.3,'rect')
    s.win(((U0+0.140*Wd,V0+0.050*Dp),(U0+0.960*Wd,V0+0.050*Dp)),0.7,1.0,1.3,3.3,'rect')
    s.win(((U0+0.140*Wd,V0+0.050*Dp),(U0+0.960*Wd,V0+0.050*Dp)),0.35,1.0,4.3,6.4,'rect')
    s.win(((U0+0.140*Wd,V0+0.050*Dp),(U0+0.960*Wd,V0+0.050*Dp)),0.7,1.0,4.3,6.4,'rect')
    s.win(((U0+0.140*Wd,V0+0.950*Dp),(U0+0.960*Wd,V0+0.950*Dp)),0.4,1.0,4.3,6.4,'rect')
    s.win(((U0+0.140*Wd,V0+0.950*Dp),(U0+0.960*Wd,V0+0.950*Dp)),0.75,1.0,4.3,6.4,'rect')
    s.win(((U0+0.960*Wd,V0+0.050*Dp),(U0+0.960*Wd,V0+0.950*Dp)),0.3,1.0,1.3,3.3,'rect')
    s.win(((U0+0.960*Wd,V0+0.050*Dp),(U0+0.960*Wd,V0+0.950*Dp)),0.65,1.0,1.3,3.3,'rect')
    s.band(U0+0.140*Wd,U0+0.960*Wd,V0+0.050*Dp,V0+0.950*Dp,3.35,3.65,mat='trim',off=0.08)
    s.band(U0+0.140*Wd,U0+0.960*Wd,V0+0.050*Dp,V0+0.950*Dp,6.45,6.8,mat='trim',off=0.08)
    s.steps(((U0+0.140*Wd,V0+0.050*Dp),(U0+0.140*Wd,V0+0.950*Dp)),0.5,w=2.0,top=0.6,n=4)
    s.chimney(U0+0.780*Wd,V0+0.500*Dp,8.2,9.9,w=0.7)
    # stage5: stucco half-height porch wall/piers, three elliptical arches, box balcony
    for _v in (0.110,0.365,0.635,0.890):
        s.box(U0-0.25,U0+0.045*Wd,V0+_v*Dp-0.42,V0+_v*Dp+0.42,0.6,3.7,mat='trim')
    s.box(U0-0.2,U0+0.030*Wd,V0+0.080*Dp,V0+0.920*Dp,0.6,1.55,mat='trim')
    for _t in (0.205,0.5,0.795):
        s.win(((U0-0.28,V0+0.080*Dp),(U0-0.28,V0+0.920*Dp)),_t,2.75,1.45,3.65,'arch',mat='trim')
        s.win(((U0-0.36,V0+0.080*Dp),(U0-0.36,V0+0.920*Dp)),_t,2.3,1.5,3.5,'arch')
    s.box(U0-0.3,U0+0.150*Wd,V0+0.080*Dp,V0+0.920*Dp,3.55,3.9,mat='trim')
    s.rail(((U0-0.25,V0+0.380*Dp),(U0-0.25,V0+0.620*Dp)),3.9,4.8,n=9)
    s.brackets(((U0-0.25,V0+0.380*Dp),(U0-0.25,V0+0.620*Dp)),3.9,n=6)
    s.win(((U0-0.32,V0+0.380*Dp),(U0-0.32,V0+0.620*Dp)),0.5,1.7,3.95,5.75,'arch')
    for _u,_v in ((0.140,0.050),(0.140,0.950),(0.960,0.050),(0.960,0.950)):
        for _i in range(4):
            s.box(U0+_u*Wd-0.24,U0+_u*Wd+0.24,V0+_v*Dp-0.24,V0+_v*Dp+0.24,_i*0.9,_i*0.9+0.48,mat='trim')
    s.brackets(((U0+0.140*Wd,V0+0.050*Dp),(U0+0.140*Wd,V0+0.950*Dp)),6.75,n=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 levels stone+shingle; eave 6.8/ridge 9.4 inferred; Overture h 5.21. Photos undigitized.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
