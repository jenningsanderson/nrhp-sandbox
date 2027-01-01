#!/usr/bin/env python3
"""Eccles, David, House (250 W. Center St., Logan).
Evidence: 1907 three-story 24-room brick mansion white stone trim cut coursed stone foundation, front facade two round towers/turrets at front corners shingled upper bell-shaped cupolas, massive hip roof several dormers classical facades, Neo-Classical Revival porch wraps two sides front Ionic columns entablature pediment foliated D.E. inscription, sprawling rectangular plan two wings two bay windows, quoins brackets dentils cornice, leaded cut-glass windows. Photos p.1 viewed (front/west from NW; front taken as north).
MATCH: Named candidate 'David Eccles House', score 49.7, dist 7.0 m, margin 36.7; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="76001811"; NAME='Eccles, David, House'; GERS="d7877af2-20e5-4185-8879-125af639f847"
ANG=0; EAVE=10.5; TOTAL=18.4
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.84150495, 41.731143525)
FOOTPRINTS=[
 {'gersId': 'd7877af2-20e5-4185-8879-125af639f847', 'version': 2, 'outline': [[-111.8414267, 41.7312527], [-111.8415787, 41.7312541], [-111.8415832, 41.7310344], [-111.8414312, 41.7310329], [-111.8414267, 41.7312527]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000cc9e5fefd9f55bc04cce3fb099dd4440a760e86cdcf55bc07048febb99dd44403c37c87fdcf55bc02020048992dd444061753f02daf55bc068e66e7c92dd4440cc9e5fefd9f55bc04cce3fb099dd4440',-111.84150495,41.731143525)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.060*Wd,U0+0.940*Wd,V0+0.080*Dp,V0+0.920*Dp,0.0,10.5,mat='wall')
    s.roof_hip(U0+0.060*Wd,U0+0.940*Wd,V0+0.080*Dp,V0+0.920*Dp,10.5,15.0,inset=5.2,over=0.35)
    s.cyl(U0+0.100*Wd,V0+0.900*Dp,2.5,0.0,12.5,mat='wall',seg=12)
    s.cyl(U0+0.900*Wd,V0+0.900*Dp,2.5,0.0,12.5,mat='wall',seg=12)
    s.box(U0+0.060*Wd,U0+0.940*Wd,V0+0.900*Dp,V0+0.990*Dp,0.0,0.9,mat='trim')
    s.column(U0+0.133*Wd,V0+0.978*Dp,0.9,5.6,r=0.13)
    s.column(U0+0.280*Wd,V0+0.978*Dp,0.9,5.6,r=0.13)
    s.column(U0+0.427*Wd,V0+0.978*Dp,0.9,5.6,r=0.13)
    s.column(U0+0.573*Wd,V0+0.978*Dp,0.9,5.6,r=0.13)
    s.column(U0+0.720*Wd,V0+0.978*Dp,0.9,5.6,r=0.13)
    s.column(U0+0.867*Wd,V0+0.978*Dp,0.9,5.6,r=0.13)
    s.roof_hip(U0+0.060*Wd,U0+0.940*Wd,V0+0.900*Dp,V0+0.990*Dp,5.6,6.6,inset=1.4,over=0.3)
    s.box(U0+0.000*Wd,U0+0.070*Wd,V0+0.300*Dp,V0+0.920*Dp,0.0,0.9,mat='trim')
    s.column(U0+0.012*Wd,V0+0.362*Dp,0.9,5.6,r=0.13)
    s.column(U0+0.012*Wd,V0+0.486*Dp,0.9,5.6,r=0.13)
    s.column(U0+0.012*Wd,V0+0.610*Dp,0.9,5.6,r=0.13)
    s.column(U0+0.012*Wd,V0+0.734*Dp,0.9,5.6,r=0.13)
    s.column(U0+0.012*Wd,V0+0.858*Dp,0.9,5.6,r=0.13)
    s.roof_hip(U0+0.000*Wd,U0+0.070*Wd,V0+0.300*Dp,V0+0.920*Dp,5.6,6.6,inset=1.4,over=0.3)
    s.win(((U0+0.060*Wd,V0+0.920*Dp),(U0+0.940*Wd,V0+0.920*Dp)),0.5,1.7,0.9,4.6,'door')
    s.win(((U0+0.060*Wd,V0+0.920*Dp),(U0+0.940*Wd,V0+0.920*Dp)),0.24,1.5,1.8,5.0,'rect')
    s.win(((U0+0.060*Wd,V0+0.920*Dp),(U0+0.940*Wd,V0+0.920*Dp)),0.76,1.5,1.8,5.0,'rect')
    s.win(((U0+0.060*Wd,V0+0.920*Dp),(U0+0.940*Wd,V0+0.920*Dp)),0.24,1.4,6.2,9.6,'rect')
    s.win(((U0+0.060*Wd,V0+0.920*Dp),(U0+0.940*Wd,V0+0.920*Dp)),0.5,1.4,6.2,9.6,'rect')
    s.win(((U0+0.060*Wd,V0+0.920*Dp),(U0+0.940*Wd,V0+0.920*Dp)),0.76,1.4,6.2,9.6,'rect')
    s.win(((U0+0.060*Wd,V0+0.080*Dp),(U0+0.060*Wd,V0+0.920*Dp)),0.25,1.4,1.8,5.0,'rect')
    s.win(((U0+0.060*Wd,V0+0.080*Dp),(U0+0.060*Wd,V0+0.920*Dp)),0.55,1.4,1.8,5.0,'rect')
    s.win(((U0+0.060*Wd,V0+0.080*Dp),(U0+0.060*Wd,V0+0.920*Dp)),0.82,1.4,1.8,5.0,'rect')
    s.win(((U0+0.060*Wd,V0+0.080*Dp),(U0+0.060*Wd,V0+0.920*Dp)),0.25,1.35,6.2,9.6,'rect')
    s.win(((U0+0.060*Wd,V0+0.080*Dp),(U0+0.060*Wd,V0+0.920*Dp)),0.55,1.35,6.2,9.6,'rect')
    s.win(((U0+0.060*Wd,V0+0.080*Dp),(U0+0.060*Wd,V0+0.920*Dp)),0.82,1.35,6.2,9.6,'rect')
    s.win(((U0+0.940*Wd,V0+0.080*Dp),(U0+0.940*Wd,V0+0.920*Dp)),0.25,1.4,1.8,5.0,'rect')
    s.win(((U0+0.940*Wd,V0+0.080*Dp),(U0+0.940*Wd,V0+0.920*Dp)),0.55,1.4,1.8,5.0,'rect')
    s.win(((U0+0.940*Wd,V0+0.080*Dp),(U0+0.940*Wd,V0+0.920*Dp)),0.85,1.4,1.8,5.0,'rect')
    s.win(((U0+0.940*Wd,V0+0.080*Dp),(U0+0.940*Wd,V0+0.920*Dp)),0.25,1.35,6.2,9.6,'rect')
    s.win(((U0+0.940*Wd,V0+0.080*Dp),(U0+0.940*Wd,V0+0.920*Dp)),0.55,1.35,6.2,9.6,'rect')
    s.win(((U0+0.940*Wd,V0+0.080*Dp),(U0+0.940*Wd,V0+0.920*Dp)),0.85,1.35,6.2,9.6,'rect')
    s.win(((U0+0.060*Wd,V0+0.080*Dp),(U0+0.940*Wd,V0+0.080*Dp)),0.3,1.4,1.8,5.0,'rect')
    s.win(((U0+0.060*Wd,V0+0.080*Dp),(U0+0.940*Wd,V0+0.080*Dp)),0.7,1.4,1.8,5.0,'rect')
    s.win(((U0+0.060*Wd,V0+0.080*Dp),(U0+0.940*Wd,V0+0.080*Dp)),0.3,1.35,6.2,9.6,'rect')
    s.win(((U0+0.060*Wd,V0+0.080*Dp),(U0+0.940*Wd,V0+0.080*Dp)),0.7,1.35,6.2,9.6,'rect')
    s.dormer(U0+0.342*Wd,V0+0.920*Dp,'N',10.9,w=1.85,h=2.2)
    s.dormer(U0+0.658*Wd,V0+0.920*Dp,'N',10.9,w=1.85,h=2.2)
    s.dormer(U0+0.060*Wd,V0+0.500*Dp,'W',10.9,w=1.85,h=2.2)
    s.dormer(U0+0.940*Wd,V0+0.500*Dp,'E',10.9,w=1.85,h=2.2)
    s.band(U0+0.060*Wd,U0+0.940*Wd,V0+0.080*Dp,V0+0.920*Dp,5.35,5.7,mat='trim',off=0.08)
    s.band(U0+0.060*Wd,U0+0.940*Wd,V0+0.080*Dp,V0+0.920*Dp,10.0,10.5,mat='trim',off=0.08)
    s.steps(((U0+0.060*Wd,V0+0.920*Dp),(U0+0.940*Wd,V0+0.920*Dp)),0.5,w=3.0,top=0.9,n=4)
    s.chimney(U0+0.500*Wd,V0+0.350*Dp,13.8,16.2,w=0.9)
    s.chimney(U0+0.720*Wd,V0+0.680*Dp,13.4,15.8,w=0.85)
    # stage5: shingled bell-shaped turret cupolas, full-scale Ionic wrap porch
    for _u in (0.100,0.900):
        s.cyl(U0+_u*Wd,V0+0.900*Dp,2.95,12.5,13.6,mat='roof',seg=12)
        s.cyl(U0+_u*Wd,V0+0.900*Dp,2.35,13.6,15.0,mat='roof',seg=12)
        s.cyl(U0+_u*Wd,V0+0.900*Dp,1.55,15.0,16.1,mat='roof',seg=12)
        s.cone(U0+_u*Wd,V0+0.900*Dp,1.65,16.1,17.6,seg=12)
        s.cyl(U0+_u*Wd,V0+0.900*Dp,0.14,17.6,18.4,mat='trim',seg=8)
        s.cyl(U0+_u*Wd,V0+0.900*Dp,2.62,11.9,12.5,mat='trim',seg=12)
    # north porch extended + Ionic columns/entablature/pediment
    s.box(U0+0.060*Wd,U0+0.940*Wd,V0+0.900*Dp,V0+1.015*Dp,0.0,0.9,mat='trim')
    for _u in (0.133,0.280,0.427,0.573,0.720,0.867):
        s.column(U0+_u*Wd,V0+0.995*Dp,0.9,5.6,r=0.21)
        s.box(U0+_u*Wd-0.27,U0+_u*Wd+0.27,V0+0.995*Dp-0.27,V0+0.995*Dp+0.27,5.25,5.6,mat='trim')
    s.box(U0+0.060*Wd,U0+0.940*Wd,V0+0.975*Dp,V0+1.020*Dp,5.6,6.05,mat='trim')
    s.roof_gable(U0+0.380*Wd,U0+0.620*Wd,V0+0.900*Dp,V0+1.030*Dp,6.05,7.6,axis='v',over=0.2)
    s.win(((U0+0.380*Wd,V0+1.030*Dp),(U0+0.620*Wd,V0+1.030*Dp)),0.5,0.9,6.25,7.15,'disc',mat='trim')
    # west porch extended to full depth + Ionic columns
    s.box(U0-1.9,U0+0.070*Wd,V0+0.300*Dp,V0+0.920*Dp,0.0,0.9,mat='trim')
    for _v in (0.362,0.486,0.610,0.734,0.858):
        s.column(U0-1.6,V0+_v*Dp,0.9,5.6,r=0.21)
        s.box(U0-1.87,U0-1.33,V0+_v*Dp-0.27,V0+_v*Dp+0.27,5.25,5.6,mat='trim')
    s.box(U0-1.9,U0-1.35,V0+0.300*Dp,V0+0.920*Dp,5.6,6.05,mat='trim')
    s.roof_hip(U0-1.9,U0+0.070*Wd,V0+0.300*Dp,V0+0.920*Dp,6.05,7.0,inset=1.2,over=0.25)
    # bay windows + quoins/dentils
    s.walls(U0+0.940*Wd,U0+1.000*Wd+0.7,V0+0.380*Dp,V0+0.620*Dp,0.9,7.6,mat='wall')
    s.roof_hip(U0+0.940*Wd,U0+1.000*Wd+0.7,V0+0.380*Dp,V0+0.620*Dp,7.6,8.7,inset=0.8,over=0.2)
    s.win(((U0+1.000*Wd+0.7,V0+0.380*Dp),(U0+1.000*Wd+0.7,V0+0.620*Dp)),0.5,2.2,1.6,6.9,'rect')
    for _u,_v in ((0.060,0.080),(0.940,0.080)):
        for _i in range(7):
            s.box(U0+_u*Wd-0.3,U0+_u*Wd+0.3,V0+_v*Dp-0.3,V0+_v*Dp+0.3,_i*1.5,_i*1.5+0.8,mat='trim')
    s.brackets(((U0+0.060*Wd,V0+0.920*Dp),(U0+0.940*Wd,V0+0.920*Dp)),10.0,n=14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3-story mansion; eave 10.5/ridge 15.0 turret bells 16.5 from photo; Overture h 6.14 ML low.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
