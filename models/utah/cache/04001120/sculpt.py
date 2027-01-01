#!/usr/bin/env python3
"""Burnham, James and Amy, Farmstead (533 S. State St., Richmond).
Evidence: c.1895 1.5-story Victorian Eclectic brick cross-wing farmhouse, facade west dominated by oriel window on corbelled brackets with leaded transom + hipped roof, narrow window in gable apex, sandstone quoins, porch on south wing hipped roof square columns, two dormers north one south, brick chimney centre roof, rear frame addition east. Photos p.1 viewed (west/south). Farmstead outbuildings not modelled (matched house only).
MATCH: Score 36.9, dist 3.1 m, margin 9.1; L-shaped trace east of State St with west facade; accepted. East rectangular candidate rejected as outbuilding.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="04001120"; NAME='Burnham, James and Amy, Farmstead'; GERS="e3c815de-d3a7-4750-b7c0-5a7e477739f8"
ANG=0; EAVE=4.8; TOTAL=8.2
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.80823821666667, 41.912828516666664)
FOOTPRINTS=[
 {'gersId': 'e3c815de-d3a7-4750-b7c0-5a7e477739f8', 'version': 5, 'outline': [[-111.8082248, 41.9128372], [-111.8082249, 41.9128591], [-111.8083479, 41.9128592], [-111.8083479, 41.9127892], [-111.8081419, 41.9127892], [-111.8081419, 41.9128372], [-111.8082248, 41.9128372]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000003cf482f4b9f35bc03e4970d9d7f444400654eef4b9f35bc0912d2691d8f444409492d4f8bbf35bc026edfc91d8f444409492d4f8bbf35bc02d12c946d6f44440bfc1cd98b8f35bc02d12c946d6f44440bfc1cd98b8f35bc03e4970d9d7f444403cf482f4b9f35bc03e4970d9d7f44440',-111.80823821666667,41.912828516666664)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.030*Wd,U0+0.580*Wd,V0+0.040*Dp,V0+0.960*Dp,0.0,4.8,mat='wall')
    s.roof_gable(U0+0.030*Wd,U0+0.580*Wd,V0+0.040*Dp,V0+0.960*Dp,4.8,8.2,axis='u',over=0.35)
    s.walls(U0+0.580*Wd,U0+0.970*Wd,V0+0.100*Dp,V0+0.900*Dp,0.0,4.2,mat='wall')
    s.roof_gable(U0+0.580*Wd,U0+0.970*Wd,V0+0.100*Dp,V0+0.900*Dp,4.2,7.2,axis='v',over=0.35)
    s.box(U0+0.030*Wd,U0+0.340*Wd,V0+0.000*Dp,V0+0.300*Dp,0.0,0.7,mat='trim')
    s.column(U0+0.082*Wd,V0+0.012*Dp,0.7,3.4,r=0.13)
    s.column(U0+0.185*Wd,V0+0.012*Dp,0.7,3.4,r=0.13)
    s.column(U0+0.288*Wd,V0+0.012*Dp,0.7,3.4,r=0.13)
    s.roof_hip(U0+0.030*Wd,U0+0.340*Wd,V0+0.000*Dp,V0+0.300*Dp,3.4,4.4,inset=1.4,over=0.3)
    s.box(U0+0.000*Wd,U0+0.045*Wd,V0+0.380*Dp,V0+0.620*Dp,2.2,4.5,mat='wall')
    s.pyramid(U0+0.020*Wd,V0+0.500*Dp,0.55,1.05,4.5,5.5,mat='roof')
    s.win(((U0+0.000*Wd,V0+0.380*Dp),(U0+0.000*Wd,V0+0.620*Dp)),0.5,1.5,2.5,4.3,'rect')
    s.win(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.030*Wd,V0+0.960*Dp)),0.5,0.7,5.6,7.4,'rect')
    s.win(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.030*Wd,V0+0.960*Dp)),0.16,1.0,1.4,3.6,'rect')
    s.win(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.030*Wd,V0+0.960*Dp)),0.84,1.0,1.4,3.6,'rect')
    s.win(((U0+0.580*Wd,V0+0.100*Dp),(U0+0.970*Wd,V0+0.100*Dp)),0.5,1.15,0.7,3.0,'door')
    s.win(((U0+0.580*Wd,V0+0.100*Dp),(U0+0.970*Wd,V0+0.100*Dp)),0.18,1.0,1.3,3.4,'rect')
    s.win(((U0+0.580*Wd,V0+0.100*Dp),(U0+0.970*Wd,V0+0.100*Dp)),0.82,1.0,1.3,3.4,'rect')
    s.win(((U0+0.580*Wd,V0+0.900*Dp),(U0+0.970*Wd,V0+0.900*Dp)),0.5,1.0,1.3,3.4,'rect')
    s.win(((U0+0.970*Wd,V0+0.100*Dp),(U0+0.970*Wd,V0+0.900*Dp)),0.3,1.0,1.3,3.4,'rect')
    s.win(((U0+0.970*Wd,V0+0.100*Dp),(U0+0.970*Wd,V0+0.900*Dp)),0.7,1.0,1.3,3.4,'rect')
    s.dormer(U0+0.697*Wd,V0+0.900*Dp,'N',4.5,w=1.2,h=1.55)
    s.dormer(U0+0.853*Wd,V0+0.900*Dp,'N',4.5,w=1.2,h=1.55)
    s.dormer(U0+0.872*Wd,V0+0.100*Dp,'S',4.5,w=1.2,h=1.55)
    s.band(U0+0.030*Wd,U0+0.580*Wd,V0+0.040*Dp,V0+0.960*Dp,4.45,4.8,mat='trim',off=0.08)
    s.rail(((U0+0.030*Wd,V0+0.000*Dp),(U0+0.340*Wd,V0+0.000*Dp)),0.7,1.6,n=9)
    s.steps(((U0+0.580*Wd,V0+0.100*Dp),(U0+0.970*Wd,V0+0.100*Dp)),0.5,w=2.0,top=0.7,n=4)
    s.chimney(U0+0.550*Wd,V0+0.500*Dp,7.0,8.8,w=0.7)
    # stage5: full-scale west oriel on corbelled brackets, leaded transom, hip cap
    s.box(U0-0.75,U0+0.045*Wd,V0+0.330*Dp,V0+0.670*Dp,2.0,4.75,mat='wall')
    s.walls(U0-0.75,U0+0.045*Wd,V0+0.330*Dp,V0+0.670*Dp,2.0,4.75,mat='wall')
    for _v in (0.38,0.5,0.62):
        s.box(U0-0.55,U0+0.02,V0+_v*Dp-0.16,V0+_v*Dp+0.16,1.25,2.05,mat='trim')
    s.roof_hip(U0-0.85,U0+0.055*Wd,V0+0.310*Dp,V0+0.690*Dp,4.75,5.95,inset=0.8,over=0.15)
    s.win(((U0-0.75,V0+0.330*Dp),(U0-0.75,V0+0.670*Dp)),0.5,2.0,2.35,4.15,'rect')
    s.win(((U0-0.75,V0+0.330*Dp),(U0-0.75,V0+0.670*Dp)),0.5,2.0,4.2,4.65,'rect',mat='trim')
    # sandstone quoins (trim) at main corners + square south-porch columns
    for _u,_v in ((0.030,0.040),(0.030,0.960),(0.580,0.040),(0.580,0.960)):
        for _i in range(5):
            s.box(U0+_u*Wd-0.24,U0+_u*Wd+0.24,V0+_v*Dp-0.24,V0+_v*Dp+0.24,_i*0.96,_i*0.96+0.5,mat='trim')
    for _u in (0.082,0.185,0.288):
        s.box(U0+_u*Wd-0.17,U0+_u*Wd+0.17,V0+0.012*Dp-0.17,V0+0.012*Dp+0.17,0.7,3.4,mat='trim')
    s.band(U0+0.030*Wd,U0+0.580*Wd,V0+0.040*Dp,V0+0.960*Dp,0.0,0.85,mat='accent',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5-story crosswing; eave 4.8/ridge 8.2 from photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
