#!/usr/bin/env python3
"""Elite Hall (98 W. Main St., Hyrum).
Evidence: 1917 two-story two-part commercial-block brick dance hall 70x122 ft, painted light grey, south primary facade bilaterally symmetrical tripartite with centre stepped back, large hipped-roof canopy on two square stuccoed columns over entry, coupled windows with heavy concrete sills, projecting brick frameworks, wide corbelled frieze/parapet with patterned I/[ designs, flat roof behind parapet. Photos p.1 viewed (south facade).
MATCH: Point-in-footprint, score 90.0, margin 89.7; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="03000736"; NAME='Elite Hall'; GERS="fde2f26a-ccd3-44d8-9e1d-d87586fea693"
ANG=0; EAVE=8.8; TOTAL=10.2
WALL=[0.62, 0.62, 0.6, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.8576948, 41.634408575)
FOOTPRINTS=[
 {'gersId': 'fde2f26a-ccd3-44d8-9e1d-d87586fea693', 'version': 2, 'outline': [[-111.8575734, 41.6342403], [-111.8575583, 41.6345703], [-111.8578163, 41.6345769], [-111.8578312, 41.6342468], [-111.8575734, 41.6342403]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000daba8a7be2f65bc0122741c92ed14440743a353ce2f65bc0a7c17e9939d14440729e5676e6f65bc00626dcd039d14440435fd5b4e6f65bc0dccbc7ff2ed14440daba8a7be2f65bc0122741c92ed14440',-111.8576948,41.634408575)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.030*Wd,U0+0.970*Wd,V0+0.020*Dp,V0+0.980*Dp,0.0,8.8,mat='wall')
    s.box(U0+0.030*Wd,U0+0.187*Wd,V0+0.020*Dp,V0+0.980*Dp,8.5,8.8,mat='roof')
    s.box(U0+0.187*Wd,U0+0.343*Wd,V0+0.020*Dp,V0+0.980*Dp,8.5,8.8,mat='roof')
    s.box(U0+0.343*Wd,U0+0.500*Wd,V0+0.020*Dp,V0+0.980*Dp,8.5,8.8,mat='roof')
    s.box(U0+0.500*Wd,U0+0.657*Wd,V0+0.020*Dp,V0+0.980*Dp,8.5,8.8,mat='roof')
    s.box(U0+0.657*Wd,U0+0.813*Wd,V0+0.020*Dp,V0+0.980*Dp,8.5,8.8,mat='roof')
    s.box(U0+0.813*Wd,U0+0.970*Wd,V0+0.020*Dp,V0+0.980*Dp,8.5,8.8,mat='roof')
    s.band(U0+0.030*Wd,U0+0.970*Wd,V0+0.020*Dp,V0+0.980*Dp,8.8,9.6,mat='wall',off=0.03)
    s.box(U0+0.360*Wd,U0+0.640*Wd,V0+0.000*Dp,V0+0.055*Dp,0.0,0.25,mat='trim')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),0.42,1.9,0.25,3.6,'door')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),0.58,1.9,0.25,3.6,'door')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),0.13,1.25,1.1,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),0.24,1.25,1.1,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),0.42,1.25,1.1,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),0.58,1.25,1.1,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),0.76,1.25,1.1,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),0.87,1.25,1.1,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),0.13,1.25,5.2,8.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),0.24,1.25,5.2,8.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),0.42,1.25,5.2,8.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),0.58,1.25,5.2,8.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),0.76,1.25,5.2,8.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),0.87,1.25,5.2,8.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.030*Wd,V0+0.980*Dp)),0.12,1.25,1.1,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.030*Wd,V0+0.980*Dp)),0.26,1.25,1.1,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.030*Wd,V0+0.980*Dp)),0.42,1.25,1.1,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.030*Wd,V0+0.980*Dp)),0.58,1.25,1.1,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.030*Wd,V0+0.980*Dp)),0.74,1.25,1.1,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.030*Wd,V0+0.980*Dp)),0.88,1.25,1.1,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.030*Wd,V0+0.980*Dp)),0.12,1.25,5.2,8.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.030*Wd,V0+0.980*Dp)),0.26,1.25,5.2,8.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.030*Wd,V0+0.980*Dp)),0.42,1.25,5.2,8.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.030*Wd,V0+0.980*Dp)),0.58,1.25,5.2,8.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.030*Wd,V0+0.980*Dp)),0.74,1.25,5.2,8.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.030*Wd,V0+0.980*Dp)),0.88,1.25,5.2,8.0,'rect')
    s.win(((U0+0.970*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.980*Dp)),0.15,1.25,5.2,8.0,'rect')
    s.win(((U0+0.970*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.980*Dp)),0.35,1.25,5.2,8.0,'rect')
    s.win(((U0+0.970*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.980*Dp)),0.55,1.25,5.2,8.0,'rect')
    s.win(((U0+0.970*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.980*Dp)),0.75,1.25,5.2,8.0,'rect')
    s.win(((U0+0.970*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.980*Dp)),0.9,1.25,5.2,8.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.980*Dp),(U0+0.970*Wd,V0+0.980*Dp)),0.2,1.25,1.1,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.980*Dp),(U0+0.970*Wd,V0+0.980*Dp)),0.4,1.25,1.1,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.980*Dp),(U0+0.970*Wd,V0+0.980*Dp)),0.6,1.25,1.1,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.980*Dp),(U0+0.970*Wd,V0+0.980*Dp)),0.8,1.25,1.1,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.980*Dp),(U0+0.970*Wd,V0+0.980*Dp)),0.2,1.25,5.2,8.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.980*Dp),(U0+0.970*Wd,V0+0.980*Dp)),0.4,1.25,5.2,8.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.980*Dp),(U0+0.970*Wd,V0+0.980*Dp)),0.6,1.25,5.2,8.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.980*Dp),(U0+0.970*Wd,V0+0.980*Dp)),0.8,1.25,5.2,8.0,'rect')
    s.band(U0+0.030*Wd,U0+0.970*Wd,V0+0.020*Dp,V0+0.980*Dp,4.35,4.75,mat='trim',off=0.08)
    s.band(U0+0.030*Wd,U0+0.970*Wd,V0+0.020*Dp,V0+0.980*Dp,8.35,9.0,mat='trim',off=0.08)
    s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),0.5,3.2,4.75,5.15,'rect',mat='trim')
    s.steps(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),0.5,w=4.0,top=0.25,n=4)
    # stage5: full hipped entry canopy on two square stuccoed columns (south)
    s.box(U0+0.330*Wd,U0+0.670*Wd,V0-2.4,V0+0.055*Dp,0.0,0.3,mat='trim')
    for _u in (0.395,0.605):
        s.box(U0+_u*Wd-0.34,U0+_u*Wd+0.34,V0-2.05,V0-1.37,0.3,4.9,mat='wall')
        s.box(U0+_u*Wd-0.46,U0+_u*Wd+0.46,V0-2.17,V0-1.25,4.55,4.9,mat='trim')
    s.box(U0+0.330*Wd,U0+0.670*Wd,V0-2.4,V0+0.055*Dp,4.9,5.35,mat='trim')
    s.roof_hip(U0+0.330*Wd,U0+0.670*Wd,V0-2.4,V0+0.055*Dp,5.35,6.7,inset=2.0,over=0.3)
    # tripartite south facade pilasters + coupled windows with heavy sills
    for _u in (0.175,0.345,0.655,0.825):
        s.box(U0+_u*Wd-0.28,U0+_u*Wd+0.28,V0+0.020*Dp-0.38,V0+0.020*Dp+0.05,0.0,8.8,mat='trim')
    for _t in (0.13,0.20,0.80,0.87):
        s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),_t,1.15,5.1,7.9,'rect')
        s.win(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),_t,1.15,1.2,3.9,'rect')
    # corbelled frieze + patterned parapet band (accent/trim two-tone)
    s.band(U0+0.030*Wd,U0+0.970*Wd,V0+0.020*Dp,V0+0.980*Dp,7.55,8.3,mat='accent',off=0.1)
    s.brackets(((U0+0.030*Wd,V0+0.020*Dp),(U0+0.970*Wd,V0+0.020*Dp)),7.55,n=18)
    for _i in range(12):
        _u=0.06+_i*0.08
        s.box(U0+_u*Wd-0.35,U0+_u*Wd+0.35,V0+0.020*Dp-0.22,V0+0.020*Dp+0.05,8.85,9.45,mat='trim')
    s.box(U0+0.430*Wd,U0+0.570*Wd,V0+0.020*Dp-0.25,V0+0.020*Dp+0.05,9.6,10.15,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2-story dance hall; parapet 9.6 from photo proportions; Overture h 5.09 ML low.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
