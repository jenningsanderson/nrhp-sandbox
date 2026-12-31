#!/usr/bin/env python3
"""Knapp, Morgan A. and Clarissa R., House (106 South 100 East, Richmond).
Evidence: 1913-14 one-story yellow-brick Arts & Crafts bungalow, rectangular footprint front porch under east end of hipped roof, full-width porch tapered groups of four square posts on half-height brick piers, hip-roof dormer centre facade + north, exposed rafters broad eaves, heavy concrete lintels, leaded-glass windows, 1,142 sq ft main floor. Photos p.1 viewed (east facade).
MATCH: Nearest candidate 10.4 m, score 29.6 (<34), margin 24.5; <=25 m rule, west side of 100 East with east facade + porch size convergence; identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="04001126"; NAME='Knapp, Morgan A. and Clarissa R., House'; GERS="ffda9d71-9ee6-4ea7-8f06-ea6b125ab415"
ANG=0; EAVE=3.9; TOTAL=6.4
WALL=[0.72, 0.58, 0.38, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.80628905, 41.920246625000004)
FOOTPRINTS=[
 {'gersId': 'ffda9d71-9ee6-4ea7-8f06-ea6b125ab415', 'version': 2, 'outline': [[-111.8061797, 41.9202858], [-111.8063941, 41.9202918], [-111.8063984, 41.9202075], [-111.806184, 41.9202014], [-111.8061797, 41.9202858]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000be8cbd7298f35bc092fcd2eccbf54440fecbfff59bf35bc074e3271fccf54440fee208089cf35bc05704ff5bc9f54440bea3c68498f35bc0e15dd328c9f54440be8cbd7298f35bc092fcd2eccbf54440',-111.80628905,41.920246625000004)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.040*Wd,U0+0.820*Wd,V0+0.050*Dp,V0+0.950*Dp,0.0,3.9,mat='wall')
    s.roof_hip(U0+0.040*Wd,U0+0.990*Wd,V0+0.050*Dp,V0+0.950*Dp,3.9,6.4,inset=4.6,over=0.45)  # stage5 porch under main hip
    s.box(U0+0.820*Wd,U0+0.990*Wd,V0+0.050*Dp,V0+0.950*Dp,0.0,0.7,mat='trim')
    s.column(U0+0.978*Wd,V0+0.162*Dp,0.7,3.35,r=0.13)
    s.column(U0+0.978*Wd,V0+0.387*Dp,0.7,3.35,r=0.13)
    s.column(U0+0.978*Wd,V0+0.613*Dp,0.7,3.35,r=0.13)
    s.column(U0+0.978*Wd,V0+0.837*Dp,0.7,3.35,r=0.13)
    s.win(((U0+0.820*Wd,V0+0.050*Dp),(U0+0.820*Wd,V0+0.950*Dp)),0.42,1.15,0.7,3.0,'door')
    s.win(((U0+0.820*Wd,V0+0.050*Dp),(U0+0.820*Wd,V0+0.950*Dp)),0.16,1.35,1.25,3.3,'rect')
    s.win(((U0+0.820*Wd,V0+0.050*Dp),(U0+0.820*Wd,V0+0.950*Dp)),0.68,1.35,1.25,3.3,'rect')
    s.win(((U0+0.820*Wd,V0+0.050*Dp),(U0+0.820*Wd,V0+0.950*Dp)),0.88,1.35,1.25,3.3,'rect')
    s.win(((U0+0.040*Wd,V0+0.950*Dp),(U0+0.820*Wd,V0+0.950*Dp)),0.22,1.3,1.25,3.3,'rect')
    s.win(((U0+0.040*Wd,V0+0.950*Dp),(U0+0.820*Wd,V0+0.950*Dp)),0.5,1.3,1.25,3.3,'rect')
    s.win(((U0+0.040*Wd,V0+0.950*Dp),(U0+0.820*Wd,V0+0.950*Dp)),0.78,1.3,1.25,3.3,'rect')
    s.win(((U0+0.040*Wd,V0+0.050*Dp),(U0+0.820*Wd,V0+0.050*Dp)),0.2,1.05,1.25,3.3,'rect')
    s.win(((U0+0.040*Wd,V0+0.050*Dp),(U0+0.820*Wd,V0+0.050*Dp)),0.5,1.05,1.25,3.3,'rect')
    s.win(((U0+0.040*Wd,V0+0.050*Dp),(U0+0.820*Wd,V0+0.050*Dp)),0.8,1.05,1.25,3.3,'rect')
    s.win(((U0+0.040*Wd,V0+0.050*Dp),(U0+0.040*Wd,V0+0.950*Dp)),0.5,1.1,0.5,2.8,'door')
    s.win(((U0+0.040*Wd,V0+0.050*Dp),(U0+0.040*Wd,V0+0.950*Dp)),0.18,1.0,1.25,3.2,'rect')
    s.win(((U0+0.040*Wd,V0+0.050*Dp),(U0+0.040*Wd,V0+0.950*Dp)),0.82,1.0,1.25,3.2,'rect')
    s.dormer(U0+0.820*Wd,V0+0.500*Dp,'E',4.15,w=1.9,h=1.35)
    s.dormer(U0+0.430*Wd,V0+0.950*Dp,'N',4.15,w=1.9,h=1.35)
    s.band(U0+0.040*Wd,U0+0.820*Wd,V0+0.050*Dp,V0+0.950*Dp,3.6,3.9,mat='trim',off=0.08)
    s.rail(((U0+0.990*Wd,V0+0.050*Dp),(U0+0.990*Wd,V0+0.950*Dp)),0.7,1.6,n=9)
    s.steps(((U0+0.990*Wd,V0+0.050*Dp),(U0+0.990*Wd,V0+0.950*Dp)),0.42,w=2.0,top=0.7,n=4)
    s.chimney(U0+0.350*Wd,V0+0.500*Dp,5.6,7.1,w=0.65)
    # stage5: grouped tapered posts on half-height brick piers, hip dormers, rafter tails
    for _v in (0.162,0.387,0.613,0.837):
        s.box(U0+0.978*Wd-0.34,U0+0.978*Wd+0.34,V0+_v*Dp-0.34,V0+_v*Dp+0.34,0.7,2.0,mat='wall')
        for _du,_dv in ((-0.16,-0.16),(0.16,-0.16),(-0.16,0.16),(0.16,0.16)):
            s.column(U0+0.978*Wd+_du,V0+_v*Dp+_dv,2.0,3.85,r=0.09)
        s.box(U0+0.978*Wd-0.36,U0+0.978*Wd+0.36,V0+_v*Dp-0.36,V0+_v*Dp+0.36,3.62,3.9,mat='trim')
    s.brackets(((U0+0.990*Wd,V0+0.050*Dp),(U0+0.990*Wd,V0+0.950*Dp)),3.85,n=12)
    s.brackets(((U0+0.040*Wd,V0+0.050*Dp),(U0+0.990*Wd,V0+0.050*Dp)),3.85,n=14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1-story bungalow; eave 3.9/ridge 6.4 from photo; Overture h 5.19.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
