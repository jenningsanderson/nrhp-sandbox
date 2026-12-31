#!/usr/bin/env python3
"""Logan Temple (Between 2nd and 3rd East and 1st and 2nd North, Logan).
Evidence: Stone temple main building 171 ft long 95 ft wide 86 ft at the square, octagonal tower each corner 100 ft high, large square tower each end west 165 ft east 170 ft, massive buttresses, crenellated battlement tops towers + side walls fortress-like modified Gothic, Roman-arched window bays Gothic mullions. Photos p.1 viewed (west end tower).
MATCH: Named candidate 'Logan Utah Temple', point-in-footprint, score 110.7, margin 88.1; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="75001801"; NAME='Logan Temple'; GERS="913f1872-7c77-4ee3-9206-751fed09b571"
ANG=0; EAVE=26.0; TOTAL=51.8
WALL=[0.56, 0.53, 0.47, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='ashlar'
ANCHOR=(-111.827966464, 41.734147)
FOOTPRINTS=[
 {'gersId': '913f1872-7c77-4ee3-9206-751fed09b571', 'version': 2, 'outline': [[-111.8278262, 41.734258], [-111.8280773, 41.7342619], [-111.8281576, 41.7342632], [-111.8281583, 41.7342385], [-111.8281914, 41.7342391], [-111.8282246, 41.7342124], [-111.8282243, 41.7341853], [-111.8282702, 41.7341851], [-111.8282693, 41.7340929], [-111.8282264, 41.7340932], [-111.828226, 41.7340512], [-111.828187, 41.7340283], [-111.8281393, 41.7340276], [-111.82814, 41.7340028], [-111.8277326, 41.7339967], [-111.8277316, 41.7340336], [-111.8276866, 41.7340614], [-111.8276868, 41.7340884], [-111.8276512, 41.7340885], [-111.8276519, 41.7341678], [-111.8276923, 41.7341676], [-111.8276926, 41.7342084], [-111.8277256, 41.7342322], [-111.8277966, 41.7342333], [-111.8277959, 41.7342576], [-111.8278262, 41.734258]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001a00000068f1bd1afbf45bc0c669882afcdd4440d783ee37fff45bc073993f4bfcdd4440c4fbbb8800f55bc002542756fcdd44404d9aab8b00f55bc0677bf486fbdd44400575801601f55bc0e5f8fc8bfbdd444088afc0a101f55bc0a92803acfadd444029907ea001f55bc01b5aaec8f9dd44401750036102f55bc0f1da00c7f9dd4440f9f13c5d02f55bc0e7dc92c1f6dd4440c46b4da901f55bc0a51b17c4f6dd44409aec9fa701f55bc077cbc463f5dd44403bfe0b0401f55bc0536baba3f4dd44401282fa3b00f55bc0412ecc9df4dd44409b20ea3e00f55bc01296c2cdf3dd444051b52792f9f45bc09bef969af3dd444069f7f58df9f45bc0231521d0f4dd4440999537d1f8f45bc0c42055b9f5dd44402d550ed2f8f45bc0bd2fd39bf6dd4440b11fbd3cf8f45bc052efa99cf6dd44403abeac3ff8f45bc05d63e135f9dd4440aae91fe9f8f45bc033e43334f9dd44400a0962eaf8f45bc06839758afadd4440f783cb74f9f45bc0c7551b52fbdd44405c2f979efaf45bc02c91555bfbdd4440d390a79bfaf45bc0736b2d27fcdd444068f1bd1afbf45bc0c669882afcdd4440',-111.827966464,41.734147)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.140*Wd,U0+0.860*Wd,V0+0.080*Dp,V0+0.920*Dp,0.0,26.0,mat='wall')
    s.box(U0+0.140*Wd,U0+0.260*Wd,V0+0.080*Dp,V0+0.920*Dp,25.7,26.0,mat='roof')
    s.box(U0+0.260*Wd,U0+0.380*Wd,V0+0.080*Dp,V0+0.920*Dp,25.7,26.0,mat='roof')
    s.box(U0+0.380*Wd,U0+0.500*Wd,V0+0.080*Dp,V0+0.920*Dp,25.7,26.0,mat='roof')
    s.box(U0+0.500*Wd,U0+0.620*Wd,V0+0.080*Dp,V0+0.920*Dp,25.7,26.0,mat='roof')
    s.box(U0+0.620*Wd,U0+0.740*Wd,V0+0.080*Dp,V0+0.920*Dp,25.7,26.0,mat='roof')
    s.box(U0+0.740*Wd,U0+0.860*Wd,V0+0.080*Dp,V0+0.920*Dp,25.7,26.0,mat='roof')
    s.band(U0+0.140*Wd,U0+0.860*Wd,V0+0.080*Dp,V0+0.920*Dp,26.0,26.8,mat='wall',off=0.03)
    s.walls(U0+0.010*Wd,U0+0.160*Wd,V0+0.240*Dp,V0+0.760*Dp,0.0,48.5,mat='wall')  # stage5 crenellated tower, no cupola
    s.box(U0+0.010*Wd,U0+0.035*Wd,V0+0.240*Dp,V0+0.760*Dp,48.2,48.5,mat='roof')
    s.box(U0+0.035*Wd,U0+0.060*Wd,V0+0.240*Dp,V0+0.760*Dp,48.2,48.5,mat='roof')
    s.box(U0+0.060*Wd,U0+0.085*Wd,V0+0.240*Dp,V0+0.760*Dp,48.2,48.5,mat='roof')
    s.box(U0+0.085*Wd,U0+0.110*Wd,V0+0.240*Dp,V0+0.760*Dp,48.2,48.5,mat='roof')
    s.box(U0+0.110*Wd,U0+0.135*Wd,V0+0.240*Dp,V0+0.760*Dp,48.2,48.5,mat='roof')
    s.box(U0+0.135*Wd,U0+0.160*Wd,V0+0.240*Dp,V0+0.760*Dp,48.2,48.5,mat='roof')
    s.band(U0+0.010*Wd,U0+0.160*Wd,V0+0.240*Dp,V0+0.760*Dp,48.5,49.6,mat='wall',off=0.05)
    s.walls(U0+0.840*Wd,U0+0.990*Wd,V0+0.240*Dp,V0+0.760*Dp,0.0,50.0,mat='wall')
    s.box(U0+0.840*Wd,U0+0.865*Wd,V0+0.240*Dp,V0+0.760*Dp,49.7,50.0,mat='roof')
    s.box(U0+0.865*Wd,U0+0.890*Wd,V0+0.240*Dp,V0+0.760*Dp,49.7,50.0,mat='roof')
    s.box(U0+0.890*Wd,U0+0.915*Wd,V0+0.240*Dp,V0+0.760*Dp,49.7,50.0,mat='roof')
    s.box(U0+0.915*Wd,U0+0.940*Wd,V0+0.240*Dp,V0+0.760*Dp,49.7,50.0,mat='roof')
    s.box(U0+0.940*Wd,U0+0.965*Wd,V0+0.240*Dp,V0+0.760*Dp,49.7,50.0,mat='roof')
    s.box(U0+0.965*Wd,U0+0.990*Wd,V0+0.240*Dp,V0+0.760*Dp,49.7,50.0,mat='roof')
    s.band(U0+0.840*Wd,U0+0.990*Wd,V0+0.240*Dp,V0+0.760*Dp,50.0,51.1,mat='wall',off=0.05)
    s.cyl(U0+0.150*Wd,V0+0.100*Dp,3.2,0.0,30.5,mat='wall',seg=8)
    s.cyl(U0+0.150*Wd,V0+0.900*Dp,3.2,0.0,30.5,mat='wall',seg=8)
    s.cyl(U0+0.850*Wd,V0+0.100*Dp,3.2,0.0,30.5,mat='wall',seg=8)
    s.cyl(U0+0.850*Wd,V0+0.900*Dp,3.2,0.0,30.5,mat='wall',seg=8)
    s.box(U0+0.241*Wd-0.55,U0+0.241*Wd+0.55,V0+0.080*Dp-0.9,V0+0.080*Dp+0.05,0.0,24.5,mat='wall')
    s.box(U0+0.356*Wd-0.55,U0+0.356*Wd+0.55,V0+0.080*Dp-0.9,V0+0.080*Dp+0.05,0.0,24.5,mat='wall')
    s.box(U0+0.471*Wd-0.55,U0+0.471*Wd+0.55,V0+0.080*Dp-0.9,V0+0.080*Dp+0.05,0.0,24.5,mat='wall')
    s.box(U0+0.586*Wd-0.55,U0+0.586*Wd+0.55,V0+0.080*Dp-0.9,V0+0.080*Dp+0.05,0.0,24.5,mat='wall')
    s.box(U0+0.702*Wd-0.55,U0+0.702*Wd+0.55,V0+0.080*Dp-0.9,V0+0.080*Dp+0.05,0.0,24.5,mat='wall')
    s.box(U0+0.802*Wd-0.55,U0+0.802*Wd+0.55,V0+0.080*Dp-0.9,V0+0.080*Dp+0.05,0.0,24.5,mat='wall')
    s.box(U0+0.241*Wd-0.55,U0+0.241*Wd+0.55,V0+0.920*Dp-0.05,V0+0.920*Dp+0.9,0.0,24.5,mat='wall')
    s.box(U0+0.356*Wd-0.55,U0+0.356*Wd+0.55,V0+0.920*Dp-0.05,V0+0.920*Dp+0.9,0.0,24.5,mat='wall')
    s.box(U0+0.471*Wd-0.55,U0+0.471*Wd+0.55,V0+0.920*Dp-0.05,V0+0.920*Dp+0.9,0.0,24.5,mat='wall')
    s.box(U0+0.586*Wd-0.55,U0+0.586*Wd+0.55,V0+0.920*Dp-0.05,V0+0.920*Dp+0.9,0.0,24.5,mat='wall')
    s.box(U0+0.702*Wd-0.55,U0+0.702*Wd+0.55,V0+0.920*Dp-0.05,V0+0.920*Dp+0.9,0.0,24.5,mat='wall')
    s.box(U0+0.802*Wd-0.55,U0+0.802*Wd+0.55,V0+0.920*Dp-0.05,V0+0.920*Dp+0.9,0.0,24.5,mat='wall')
    s.win(((U0+0.140*Wd,V0+0.080*Dp),(U0+0.860*Wd,V0+0.080*Dp)),0.22,2.0,4.0,13.0,'arch')
    s.win(((U0+0.140*Wd,V0+0.080*Dp),(U0+0.860*Wd,V0+0.080*Dp)),0.38,2.0,4.0,13.0,'arch')
    s.win(((U0+0.140*Wd,V0+0.080*Dp),(U0+0.860*Wd,V0+0.080*Dp)),0.54,2.0,4.0,13.0,'arch')
    s.win(((U0+0.140*Wd,V0+0.080*Dp),(U0+0.860*Wd,V0+0.080*Dp)),0.7,2.0,4.0,13.0,'arch')
    s.win(((U0+0.140*Wd,V0+0.080*Dp),(U0+0.860*Wd,V0+0.080*Dp)),0.85,2.0,4.0,13.0,'arch')
    s.win(((U0+0.140*Wd,V0+0.080*Dp),(U0+0.860*Wd,V0+0.080*Dp)),0.22,2.0,15.5,23.5,'arch')
    s.win(((U0+0.140*Wd,V0+0.080*Dp),(U0+0.860*Wd,V0+0.080*Dp)),0.38,2.0,15.5,23.5,'arch')
    s.win(((U0+0.140*Wd,V0+0.080*Dp),(U0+0.860*Wd,V0+0.080*Dp)),0.54,2.0,15.5,23.5,'arch')
    s.win(((U0+0.140*Wd,V0+0.080*Dp),(U0+0.860*Wd,V0+0.080*Dp)),0.7,2.0,15.5,23.5,'arch')
    s.win(((U0+0.140*Wd,V0+0.080*Dp),(U0+0.860*Wd,V0+0.080*Dp)),0.85,2.0,15.5,23.5,'arch')
    s.win(((U0+0.140*Wd,V0+0.920*Dp),(U0+0.860*Wd,V0+0.920*Dp)),0.22,2.0,4.0,13.0,'arch')
    s.win(((U0+0.140*Wd,V0+0.920*Dp),(U0+0.860*Wd,V0+0.920*Dp)),0.38,2.0,4.0,13.0,'arch')
    s.win(((U0+0.140*Wd,V0+0.920*Dp),(U0+0.860*Wd,V0+0.920*Dp)),0.54,2.0,4.0,13.0,'arch')
    s.win(((U0+0.140*Wd,V0+0.920*Dp),(U0+0.860*Wd,V0+0.920*Dp)),0.7,2.0,4.0,13.0,'arch')
    s.win(((U0+0.140*Wd,V0+0.920*Dp),(U0+0.860*Wd,V0+0.920*Dp)),0.85,2.0,4.0,13.0,'arch')
    s.win(((U0+0.140*Wd,V0+0.920*Dp),(U0+0.860*Wd,V0+0.920*Dp)),0.22,2.0,15.5,23.5,'arch')
    s.win(((U0+0.140*Wd,V0+0.920*Dp),(U0+0.860*Wd,V0+0.920*Dp)),0.38,2.0,15.5,23.5,'arch')
    s.win(((U0+0.140*Wd,V0+0.920*Dp),(U0+0.860*Wd,V0+0.920*Dp)),0.54,2.0,15.5,23.5,'arch')
    s.win(((U0+0.140*Wd,V0+0.920*Dp),(U0+0.860*Wd,V0+0.920*Dp)),0.7,2.0,15.5,23.5,'arch')
    s.win(((U0+0.140*Wd,V0+0.920*Dp),(U0+0.860*Wd,V0+0.920*Dp)),0.85,2.0,15.5,23.5,'arch')
    s.win(((U0+0.010*Wd,V0+0.240*Dp),(U0+0.010*Wd,V0+0.760*Dp)),0.5,2.4,3.0,14.0,'arch')
    s.win(((U0+0.010*Wd,V0+0.240*Dp),(U0+0.010*Wd,V0+0.760*Dp)),0.5,2.2,18.0,30.0,'arch')
    s.win(((U0+0.010*Wd,V0+0.240*Dp),(U0+0.010*Wd,V0+0.760*Dp)),0.5,1.8,33.0,40.0,'arch')
    s.win(((U0+0.990*Wd,V0+0.240*Dp),(U0+0.990*Wd,V0+0.760*Dp)),0.5,2.4,3.0,14.0,'arch')
    s.win(((U0+0.990*Wd,V0+0.240*Dp),(U0+0.990*Wd,V0+0.760*Dp)),0.5,2.2,18.0,30.0,'arch')
    s.win(((U0+0.990*Wd,V0+0.240*Dp),(U0+0.990*Wd,V0+0.760*Dp)),0.5,1.8,34.0,41.5,'arch')
    s.band(U0+0.140*Wd,U0+0.860*Wd,V0+0.080*Dp,V0+0.920*Dp,25.2,26.4,mat='trim',off=0.08)
    s.band(U0+0.010*Wd,U0+0.160*Wd,V0+0.240*Dp,V0+0.760*Dp,47.4,48.8,mat='trim',off=0.1)
    s.band(U0+0.840*Wd,U0+0.990*Wd,V0+0.240*Dp,V0+0.760*Dp,48.9,50.3,mat='trim',off=0.1)
    s.steps(((U0+0.010*Wd,V0+0.240*Dp),(U0+0.010*Wd,V0+0.760*Dp)),0.5,w=3.4,top=0.5,n=4)
    # stage5: crenellations on end/corner towers and side walls, massive buttresses
    def _merlons(u0,u1,v0,v1,h):
        _n=max(3,int((u1-u0)/1.7))
        for _i in range(_n):
            _u=u0+(u1-u0)*(_i+0.5)/_n
            s.box(_u-0.55,_u+0.55,v0-0.3,v0+0.35,h,h+1.15,mat='wall')
            s.box(_u-0.55,_u+0.55,v1-0.35,v1+0.3,h,h+1.15,mat='wall')
        _m=max(3,int((v1-v0)/1.7))
        for _i in range(_m):
            _v=v0+(v1-v0)*(_i+0.5)/_m
            s.box(u0-0.3,u0+0.35,_v-0.55,_v+0.55,h,h+1.15,mat='wall')
            s.box(u1-0.35,u1+0.3,_v-0.55,_v+0.55,h,h+1.15,mat='wall')
    _merlons(U0+0.010*Wd,U0+0.160*Wd,V0+0.240*Dp,V0+0.760*Dp,49.6)
    _merlons(U0+0.840*Wd,U0+0.990*Wd,V0+0.240*Dp,V0+0.760*Dp,51.1)
    _merlons(U0+0.140*Wd,U0+0.860*Wd,V0+0.080*Dp,V0+0.920*Dp,26.8)
    for _u,_v in ((0.150,0.100),(0.150,0.900),(0.850,0.100),(0.850,0.900)):
        s.cyl(U0+_u*Wd,V0+_v*Dp,3.35,30.5,31.6,mat='wall',seg=8)
        for _i in range(8):
            import math as _m
            _a=_m.radians(_i*45+22)
            s.box(U0+_u*Wd+3.1*_m.cos(_a)-0.5,U0+_u*Wd+3.1*_m.cos(_a)+0.5,
                  V0+_v*Dp+3.1*_m.sin(_a)-0.5,V0+_v*Dp+3.1*_m.sin(_a)+0.5,31.6,32.7,mat='wall')
    for _u in (0.241,0.356,0.471,0.586,0.702,0.802):
        for _v,_d in ((0.080,-1),(0.920,1)):
            s.box(U0+_u*Wd-0.85,U0+_u*Wd+0.85,V0+_v*Dp+_d*0.95-0.3,V0+_v*Dp+_d*0.95+0.3,0.0,25.5,mat='wall')
            s.win(((U0+(_u-0.045)*Wd,V0+_v*Dp+_d*1.0),(U0+(_u+0.045)*Wd,V0+_v*Dp+_d*1.0)),0.5,2.3,4.0,21.0,'gothic')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'East tower 170 ft=51.8 m, west 165 ft, corner towers 100 ft, walls 86 ft at square per nomination; Overture h 52.0.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
