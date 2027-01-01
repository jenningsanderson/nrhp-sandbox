#!/usr/bin/env python3
"""Richmond Interurban Depot (196 West Main, Richmond).
Evidence: One-story rectangular yellow-brick depot 46x30 ft, hipped roof, 4-ft bay window projection on west front facade, original sash windows, centre + south chimneys, freight door east (bricked). Photos p.1 viewed (west facade, bay right of centre). Trace is merged/oversize to south; depot modelled in north portion only, south trace not filled.
MATCH: Nearest candidate 10.6 m, score 29.4 (<34), margin 7.7; <=25 m rule, size/orientation convergence for depot in north part of merged trace; identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="02000508"; NAME='Richmond Interurban Depot'; GERS="659f0e06-be9c-4fe8-bcf3-8d9255991d6f"
ANG=0; EAVE=4.4; TOTAL=6.6
WALL=[0.72, 0.58, 0.38, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.81412792500001, 41.9141317625)
FOOTPRINTS=[
 {'gersId': '659f0e06-be9c-4fe8-bcf3-8d9255991d6f', 'version': 2, 'outline': [[-111.8140293, 41.9141512], [-111.8140283, 41.914262], [-111.8142174, 41.9142629], [-111.8142185, 41.9141374], [-111.8141892, 41.9141372], [-111.8141906, 41.9139763], [-111.8140758, 41.9139757], [-111.8140743, 41.9141514], [-111.8140293, 41.9141512]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000175f590e19f45bc0b1cc11e802f544402fa1270a19f45bc0dffc868906f5444063354c231cf45bc01ab9139106f544401553e9271cf45bc076864e7402f5444069b004ad1bf45bc04c07a17202f544407bede3b21bf45bc0d8e8e62cfdf44440c35d62d119f45bc05b6bde27fdf44440e7c017cb19f45bc0db4bbfe902f54440175f590e19f45bc0b1cc11e802f54440',-111.81412792500001,41.9141317625)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.057*Wd,U0+0.943*Wd,V0+0.693*Dp,V0+0.980*Dp,0.0,4.4,mat='wall')
    s.roof_hip(U0+0.057*Wd,U0+0.943*Wd,V0+0.693*Dp,V0+0.980*Dp,4.4,6.6,inset=3.0,over=0.35)
    s.box(U0+0.000*Wd,U0+0.100*Wd,V0+0.788*Dp,V0+0.882*Dp,0.0,3.6,mat='wall')
    s.walls(U0+0.000*Wd,U0+0.100*Wd,V0+0.788*Dp,V0+0.882*Dp,0.0,3.6,mat='wall')
    s.roof_hip(U0+0.000*Wd,U0+0.100*Wd,V0+0.788*Dp,V0+0.882*Dp,3.6,4.6,inset=1.2,over=0.35)
    s.win(((U0+0.057*Wd,V0+0.693*Dp),(U0+0.057*Wd,V0+0.980*Dp)),0.18,1.1,1.2,3.4,'rect')
    s.win(((U0+0.057*Wd,V0+0.693*Dp),(U0+0.057*Wd,V0+0.980*Dp)),0.38,1.1,1.2,3.4,'rect')
    s.win(((U0+0.057*Wd,V0+0.693*Dp),(U0+0.057*Wd,V0+0.980*Dp)),0.58,1.2,0.3,3.2,'door')
    s.win(((U0+0.057*Wd,V0+0.693*Dp),(U0+0.057*Wd,V0+0.980*Dp)),0.82,1.1,1.2,3.4,'rect')
    s.win(((U0+0.000*Wd,V0+0.788*Dp),(U0+0.000*Wd,V0+0.882*Dp)),0.5,1.6,1.0,3.3,'rect')
    s.win(((U0+0.057*Wd,V0+0.693*Dp),(U0+0.943*Wd,V0+0.693*Dp)),0.25,1.1,1.2,3.4,'rect')
    s.win(((U0+0.057*Wd,V0+0.693*Dp),(U0+0.943*Wd,V0+0.693*Dp)),0.55,1.1,1.2,3.4,'rect')
    s.win(((U0+0.057*Wd,V0+0.693*Dp),(U0+0.943*Wd,V0+0.693*Dp)),0.85,1.1,1.2,3.4,'rect')
    s.win(((U0+0.057*Wd,V0+0.980*Dp),(U0+0.943*Wd,V0+0.980*Dp)),0.3,1.1,1.2,3.4,'rect')
    s.win(((U0+0.057*Wd,V0+0.980*Dp),(U0+0.943*Wd,V0+0.980*Dp)),0.7,1.1,1.2,3.4,'rect')
    s.win(((U0+0.943*Wd,V0+0.693*Dp),(U0+0.943*Wd,V0+0.980*Dp)),0.5,2.9,0.25,3.6,'door')
    s.win(((U0+0.943*Wd,V0+0.693*Dp),(U0+0.943*Wd,V0+0.980*Dp)),0.15,1.0,1.6,3.4,'rect')
    s.win(((U0+0.943*Wd,V0+0.693*Dp),(U0+0.943*Wd,V0+0.980*Dp)),0.85,1.0,1.6,3.4,'rect')
    s.band(U0+0.057*Wd,U0+0.943*Wd,V0+0.693*Dp,V0+0.980*Dp,4.05,4.4,mat='trim',off=0.08)
    s.chimney(U0+0.500*Wd,V0+0.835*Dp,5.4,7.2,w=0.8)
    s.chimney(U0+0.800*Wd,V0+0.730*Dp,4.6,6.4,w=0.8)
    s.steps(((U0+0.057*Wd,V0+0.693*Dp),(U0+0.057*Wd,V0+0.980*Dp)),0.58,w=2.0,top=0.35,n=4)
    # stage5: projecting west bay cap/brackets, freight platform east, water table
    s.roof_hip(U0-0.15,U0+0.100*Wd,V0+0.788*Dp-0.2,V0+0.882*Dp+0.2,3.6,4.8,inset=0.9,over=0.25)
    s.brackets(((U0,V0+0.788*Dp),(U0,V0+0.882*Dp)),3.55,n=5)
    s.box(U0+0.943*Wd,U0+0.943*Wd+1.6,V0+0.760*Dp,V0+0.920*Dp,0.0,0.45,mat='trim')
    s.band(U0+0.057*Wd,U0+0.943*Wd,V0+0.693*Dp,V0+0.980*Dp,0.55,0.85,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1-story, 12ft ceilings; eave 4.4/ridge 6.6 from photo; Overture h 4.52.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
