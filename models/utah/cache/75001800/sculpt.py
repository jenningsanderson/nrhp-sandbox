#!/usr/bin/env python3
"""Logan Tabernacle (Bounded by Center, 1st North, Main, and 1st East Sts., Logan).
Evidence: Dark stone tabernacle rectangular 65x150 ft, simply gabled box engaged central tower front (west) facade height to top of tower 135 ft, buttresses alternating-colour stone, white stone quoins corners + window/door bays, molded cornice full return, vestry extends from tower small stone pinnacles, soaring windows central mullions segmented arches, round Star-of-David window tower, wooden lantern/steeple ornately milled golden dome finials. Photos p.1 viewed (south side, tower left/west).
MATCH: Named candidate 'Logan Tabernacle', point-in-footprint, score 115.0, margin 115.0; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="75001800"; NAME='Logan Tabernacle'; GERS="b96f8474-c8b8-48fd-aa1a-43b553d1b26e"
ANG=0; EAVE=11.5; TOTAL=42.6
WALL=[0.43, 0.4, 0.37, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.65, 0.5, 0.18, 1]; TEXTURE='stone'
ANCHOR=(-111.83394885, 41.732309625)
FOOTPRINTS=[
 {'gersId': 'b96f8474-c8b8-48fd-aa1a-43b553d1b26e', 'version': 3, 'outline': [[-111.8338445, 41.7324049], [-111.8343251, 41.732411], [-111.8343295, 41.7322163], [-111.8338486, 41.7322102], [-111.8338482, 41.7322269], [-111.8337769, 41.732226], [-111.8337732, 41.7323904], [-111.8338448, 41.7323913], [-111.8338445, 41.7324049]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000c45c52b55df55bc00f779a71bfdd4440d8ae1a9565f55bc0861dc6a4bfdd4440a2258fa765f55bc08f0c8343b9dd44402fb484c65df55bc018665710b9dd44400635d7c45df55bc030606e9cb9dd4440426ac9995cf55bc0f4a3e194b9dd44400092448a5cf55bc0c2f3f7f7bedd4440237c94b65df55bc0feaf84ffbedd4440c45c52b55df55bc00f779a71bfdd4440',-111.83394885,41.732309625)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.200*Wd,U0+0.980*Wd,V0+0.040*Dp,V0+0.960*Dp,0.0,11.5,mat='wall')
    s.roof_gable(U0+0.200*Wd,U0+0.980*Wd,V0+0.040*Dp,V0+0.960*Dp,11.5,16.5,axis='u',over=0.35)
    s.walls(U0+0.020*Wd,U0+0.220*Wd,V0+0.280*Dp,V0+0.720*Dp,0.0,24.0,mat='wall')
    s.box(U0+0.020*Wd,U0+0.053*Wd,V0+0.280*Dp,V0+0.720*Dp,23.7,24.0,mat='roof')
    s.box(U0+0.053*Wd,U0+0.087*Wd,V0+0.280*Dp,V0+0.720*Dp,23.7,24.0,mat='roof')
    s.box(U0+0.087*Wd,U0+0.120*Wd,V0+0.280*Dp,V0+0.720*Dp,23.7,24.0,mat='roof')
    s.box(U0+0.120*Wd,U0+0.153*Wd,V0+0.280*Dp,V0+0.720*Dp,23.7,24.0,mat='roof')
    s.box(U0+0.153*Wd,U0+0.187*Wd,V0+0.280*Dp,V0+0.720*Dp,23.7,24.0,mat='roof')
    s.box(U0+0.187*Wd,U0+0.220*Wd,V0+0.280*Dp,V0+0.720*Dp,23.7,24.0,mat='roof')
    s.band(U0+0.020*Wd,U0+0.220*Wd,V0+0.280*Dp,V0+0.720*Dp,24.0,24.6,mat='wall',off=0.03)
    s.cyl(U0+0.120*Wd,V0+0.500*Dp,3.4,24.0,31.0,mat='trim',seg=8)
    s.cyl(U0+0.120*Wd,V0+0.500*Dp,2.5,31.0,37.5,mat='trim',seg=8)
    s.cone(U0+0.120*Wd,V0+0.500*Dp,2.95,37.5,41.0,seg=8)
    s.box(U0+0.294*Wd-0.4,U0+0.294*Wd+0.4,V0+0.040*Dp-0.7,V0+0.040*Dp+0.05,0.0,10.8,mat='wall')
    s.box(U0+0.434*Wd-0.4,U0+0.434*Wd+0.4,V0+0.040*Dp-0.7,V0+0.040*Dp+0.05,0.0,10.8,mat='wall')
    s.box(U0+0.574*Wd-0.4,U0+0.574*Wd+0.4,V0+0.040*Dp-0.7,V0+0.040*Dp+0.05,0.0,10.8,mat='wall')
    s.box(U0+0.715*Wd-0.4,U0+0.715*Wd+0.4,V0+0.040*Dp-0.7,V0+0.040*Dp+0.05,0.0,10.8,mat='wall')
    s.box(U0+0.855*Wd-0.4,U0+0.855*Wd+0.4,V0+0.040*Dp-0.7,V0+0.040*Dp+0.05,0.0,10.8,mat='wall')
    s.box(U0+0.294*Wd-0.4,U0+0.294*Wd+0.4,V0+0.960*Dp-0.05,V0+0.960*Dp+0.7,0.0,10.8,mat='wall')
    s.box(U0+0.434*Wd-0.4,U0+0.434*Wd+0.4,V0+0.960*Dp-0.05,V0+0.960*Dp+0.7,0.0,10.8,mat='wall')
    s.box(U0+0.574*Wd-0.4,U0+0.574*Wd+0.4,V0+0.960*Dp-0.05,V0+0.960*Dp+0.7,0.0,10.8,mat='wall')
    s.box(U0+0.715*Wd-0.4,U0+0.715*Wd+0.4,V0+0.960*Dp-0.05,V0+0.960*Dp+0.7,0.0,10.8,mat='wall')
    s.box(U0+0.855*Wd-0.4,U0+0.855*Wd+0.4,V0+0.960*Dp-0.05,V0+0.960*Dp+0.7,0.0,10.8,mat='wall')
    s.win(((U0+0.200*Wd,V0+0.040*Dp),(U0+0.980*Wd,V0+0.040*Dp)),0.21,1.7,2.4,9.8,'arch')
    s.win(((U0+0.200*Wd,V0+0.040*Dp),(U0+0.980*Wd,V0+0.040*Dp)),0.39,1.7,2.4,9.8,'arch')
    s.win(((U0+0.200*Wd,V0+0.040*Dp),(U0+0.980*Wd,V0+0.040*Dp)),0.57,1.7,2.4,9.8,'arch')
    s.win(((U0+0.200*Wd,V0+0.040*Dp),(U0+0.980*Wd,V0+0.040*Dp)),0.75,1.7,2.4,9.8,'arch')
    s.win(((U0+0.200*Wd,V0+0.040*Dp),(U0+0.980*Wd,V0+0.040*Dp)),0.93,1.7,2.4,9.8,'arch')
    s.win(((U0+0.200*Wd,V0+0.960*Dp),(U0+0.980*Wd,V0+0.960*Dp)),0.21,1.7,2.4,9.8,'arch')
    s.win(((U0+0.200*Wd,V0+0.960*Dp),(U0+0.980*Wd,V0+0.960*Dp)),0.39,1.7,2.4,9.8,'arch')
    s.win(((U0+0.200*Wd,V0+0.960*Dp),(U0+0.980*Wd,V0+0.960*Dp)),0.57,1.7,2.4,9.8,'arch')
    s.win(((U0+0.200*Wd,V0+0.960*Dp),(U0+0.980*Wd,V0+0.960*Dp)),0.75,1.7,2.4,9.8,'arch')
    s.win(((U0+0.200*Wd,V0+0.960*Dp),(U0+0.980*Wd,V0+0.960*Dp)),0.93,1.7,2.4,9.8,'arch')
    s.win(((U0+0.980*Wd,V0+0.040*Dp),(U0+0.980*Wd,V0+0.960*Dp)),0.5,1.9,2.4,9.8,'arch')
    s.win(((U0+0.020*Wd,V0+0.280*Dp),(U0+0.020*Wd,V0+0.720*Dp)),0.5,2.2,0.5,5.4,'arch')
    s.win(((U0+0.020*Wd,V0+0.280*Dp),(U0+0.020*Wd,V0+0.720*Dp)),0.5,1.9,12.0,19.0,'arch')
    s.win(((U0+0.020*Wd,V0+0.280*Dp),(U0+0.020*Wd,V0+0.720*Dp)),0.5,1.7,19.8,22.6,'disc')
    s.win(((U0+0.020*Wd,V0+0.280*Dp),(U0+0.220*Wd,V0+0.280*Dp)),0.5,1.6,12.0,19.0,'arch')
    s.win(((U0+0.020*Wd,V0+0.720*Dp),(U0+0.220*Wd,V0+0.720*Dp)),0.5,1.6,12.0,19.0,'arch')
    s.band(U0+0.200*Wd,U0+0.980*Wd,V0+0.040*Dp,V0+0.960*Dp,10.9,11.5,mat='trim',off=0.08)
    s.band(U0+0.020*Wd,U0+0.220*Wd,V0+0.280*Dp,V0+0.720*Dp,23.2,24.0,mat='trim',off=0.08)
    s.steps(((U0+0.020*Wd,V0+0.280*Dp),(U0+0.020*Wd,V0+0.720*Dp)),0.5,w=3.2,top=0.5,n=4)
    s.pyramid(U0+0.040*Wd,V0+0.300*Dp,0.55,0.55,13.5,17.5,mat='roof')
    s.pyramid(U0+0.040*Wd,V0+0.700*Dp,0.55,0.55,13.5,17.5,mat='roof')
    # stage5: white quoins/bay dressings, paired sash, cornice, golden lantern dome
    for _u,_v in ((0.020,0.280),(0.020,0.720),(0.220,0.280),(0.220,0.720)):
        for _i in range(10):
            s.box(U0+_u*Wd-0.42,U0+_u*Wd+0.42,V0+_v*Dp-0.42,V0+_v*Dp+0.42,_i*2.4,_i*2.4+1.25,mat='trim')
    for _u in (0.294,0.434,0.574,0.715,0.855):
        for _v,_d in ((0.040,-1),(0.960,1)):
            s.box(U0+_u*Wd-0.55,U0+_u*Wd+0.55,V0+_v*Dp+_d*0.72-0.18,V0+_v*Dp+_d*0.72+0.18,0.0,10.8,mat='trim')
            s.win(((U0+(_u-0.055)*Wd,V0+_v*Dp+_d*0.75),(U0+(_u+0.055)*Wd,V0+_v*Dp+_d*0.75)),0.38,1.05,2.2,9.6,'arch')
            s.win(((U0+(_u-0.055)*Wd,V0+_v*Dp+_d*0.75),(U0+(_u+0.055)*Wd,V0+_v*Dp+_d*0.75)),0.62,1.05,2.2,9.6,'arch')
    s.band(U0+0.200*Wd,U0+0.980*Wd,V0+0.040*Dp,V0+0.960*Dp,10.55,11.65,mat='trim',off=0.2)
    s.brackets(((U0+0.200*Wd,V0+0.040*Dp),(U0+0.980*Wd,V0+0.040*Dp)),10.55,n=22)
    s.win(((U0+0.020*Wd,V0+0.280*Dp),(U0+0.020*Wd,V0+0.720*Dp)),0.5,2.6,17.5,22.5,'disc',mat='trim')
    s.win(((U0+0.020*Wd,V0+0.280*Dp),(U0+0.020*Wd,V0+0.720*Dp)),0.5,1.7,18.2,21.8,'disc')
    for _i in range(8):
        import math as _m
        _a=_m.radians(_i*45)
        s.column(U0+0.120*Wd+2.75*_m.cos(_a),V0+0.500*Dp+2.75*_m.sin(_a),31.0,37.5,r=0.22)
    s.cone(U0+0.120*Wd,V0+0.500*Dp,3.05,37.5,41.3,mat='accent',seg=8)
    s.cyl(U0+0.120*Wd,V0+0.500*Dp,0.16,41.3,42.6,mat='accent',seg=8)
    s.pyramid(U0+0.040*Wd,V0+0.300*Dp,0.62,0.62,13.5,17.8,mat='trim')
    s.pyramid(U0+0.040*Wd,V0+0.700*Dp,0.62,0.62,13.5,17.8,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Tower 135 ft = 41.1 m per nomination; eave 11.5/ridge 16.5 from photo; Overture h 11.62.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
