#!/usr/bin/env python3
"""Christensen, Carl F. and Sophia, House (208 North 200 East, Richmond).
Evidence: One-story frame house built 1880s-1910, single-cell SW portion with central door flanked by paired 2/2 windows, projecting wing north, ridge parallel 200 East, porch hipped roof lathe-turned posts SE corner, diamond window upper south gable, lean-tos + concrete root cellar rear east, drop siding. Photos p.1 viewed (west facade, porch right/south).
MATCH: Nearest candidate 22.0 m, score 18.0, margin 9.8; <=25 m rule with address geocode adjacent west and 1-story size convergence; accepted, identity held (score below bar).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="04001121"; NAME='Christensen, Carl F. and Sophia, House'; GERS="d2f98697-4007-41db-ad79-4c2672ac64b3"
ANG=0; EAVE=3.4; TOTAL=6.3
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='clapboard'
ANCHOR=(-111.80258655, 41.92696415)
FOOTPRINTS=[
 {'gersId': 'd2f98697-4007-41db-ad79-4c2672ac64b3', 'version': 2, 'outline': [[-111.8025245, 41.9270136], [-111.802636, 41.9270209], [-111.8026486, 41.9269147], [-111.8025371, 41.9269074], [-111.8025245, 41.9270136]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000486fb88f5cf35bc03f79b361a8f64440e8a562635ef35bc0b01af09ea8f6444088cb3b985ef35bc040571124a5f64440e89491c45cf35bc0cfb5d4e6a4f64440486fb88f5cf35bc03f79b361a8f64440',-111.80258655,41.92696415)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.050*Wd,U0+0.950*Wd,V0+0.040*Dp,V0+0.960*Dp,0.0,3.4,mat='wall')
    s.roof_gable(U0+0.050*Wd,U0+0.950*Wd,V0+0.040*Dp,V0+0.960*Dp,3.4,6.3,axis='v',over=0.35)
    s.walls(U0+0.620*Wd,U0+0.980*Wd,V0+0.200*Dp,V0+0.800*Dp,0.0,2.7,mat='wall')
    s.roof_shed_u(U0+0.620*Wd,U0+0.980*Wd,V0+0.200*Dp,V0+0.800*Dp,2.7,3.3,over=0.35)
    s.box(U0+0.020*Wd,U0+0.300*Wd,V0+0.020*Dp,V0+0.340*Dp,0.0,0.45,mat='trim')
    s.column(U0+0.032*Wd,V0+0.073*Dp,0.45,2.9,r=0.13)
    s.column(U0+0.032*Wd,V0+0.180*Dp,0.45,2.9,r=0.13)
    s.column(U0+0.032*Wd,V0+0.287*Dp,0.45,2.9,r=0.13)
    s.roof_hip(U0+0.020*Wd,U0+0.300*Wd,V0+0.020*Dp,V0+0.340*Dp,2.9,3.7,inset=1.4,over=0.3)
    s.win(((U0+0.050*Wd,V0+0.040*Dp),(U0+0.050*Wd,V0+0.960*Dp)),0.32,1.1,0.45,2.75,'door')
    s.win(((U0+0.050*Wd,V0+0.040*Dp),(U0+0.050*Wd,V0+0.960*Dp)),0.14,1.0,1.1,2.9,'rect')
    s.win(((U0+0.050*Wd,V0+0.040*Dp),(U0+0.050*Wd,V0+0.960*Dp)),0.5,1.0,1.1,2.9,'rect')
    s.win(((U0+0.050*Wd,V0+0.040*Dp),(U0+0.050*Wd,V0+0.960*Dp)),0.72,1.0,1.1,2.9,'rect')
    s.win(((U0+0.050*Wd,V0+0.040*Dp),(U0+0.050*Wd,V0+0.960*Dp)),0.88,1.0,1.1,2.9,'rect')
    s.win(((U0+0.050*Wd,V0+0.040*Dp),(U0+0.950*Wd,V0+0.040*Dp)),0.35,1.0,1.1,2.9,'rect')
    s.win(((U0+0.050*Wd,V0+0.040*Dp),(U0+0.950*Wd,V0+0.040*Dp)),0.6,1.0,1.1,2.9,'rect')
    s.win(((U0+0.050*Wd,V0+0.040*Dp),(U0+0.950*Wd,V0+0.040*Dp)),0.5,0.85,4.0,4.95,'disc')
    s.win(((U0+0.050*Wd,V0+0.960*Dp),(U0+0.950*Wd,V0+0.960*Dp)),0.35,1.0,1.1,2.9,'rect')
    s.win(((U0+0.050*Wd,V0+0.960*Dp),(U0+0.950*Wd,V0+0.960*Dp)),0.65,1.0,1.1,2.9,'rect')
    s.win(((U0+0.980*Wd,V0+0.200*Dp),(U0+0.980*Wd,V0+0.800*Dp)),0.3,0.95,1.0,2.5,'rect')
    s.win(((U0+0.980*Wd,V0+0.200*Dp),(U0+0.980*Wd,V0+0.800*Dp)),0.7,0.95,1.0,2.5,'rect')
    s.band(U0+0.050*Wd,U0+0.950*Wd,V0+0.040*Dp,V0+0.960*Dp,3.15,3.4,mat='trim',off=0.08)
    s.steps(((U0+0.050*Wd,V0+0.040*Dp),(U0+0.050*Wd,V0+0.960*Dp)),0.32,w=1.8,top=0.45,n=4)
    s.chimney(U0+0.500*Wd,V0+0.550*Dp,4.8,6.2,w=0.6)
    # stage5: gable ridge emphasis/bargeboards, diamond gable window, turned porch posts
    s.band(U0+0.050*Wd,U0+0.950*Wd,V0+0.040*Dp,V0+0.960*Dp,3.2,3.5,mat='trim',off=0.16)
    s.win(((U0+0.050*Wd,V0+0.040*Dp),(U0+0.950*Wd,V0+0.040*Dp)),0.5,0.95,3.95,5.0,'disc',mat='trim')
    for _v in (0.073,0.180,0.287):
        s.column(U0+0.032*Wd,V0+_v*Dp,0.45,2.9,r=0.17)
        s.box(U0+0.032*Wd-0.2,U0+0.032*Wd+0.2,V0+_v*Dp-0.2,V0+_v*Dp+0.2,2.62,2.9,mat='trim')
    for _t in (0.20,0.44):
        s.win(((U0+0.050*Wd,V0+0.040*Dp),(U0+0.050*Wd,V0+0.960*Dp)),_t,0.95,1.05,2.95,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1-story; eave 3.4/ridge 5.6 from photo; Overture h 3.40.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
