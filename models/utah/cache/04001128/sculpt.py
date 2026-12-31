#!/usr/bin/env python3
"""Morrison, Hattie Merrill, Farmstead (1367 S. State St., Richmond).
Evidence: c.1898 1.5-story brick Victorian Eclectic central-block-with-projecting-bays farmhouse, stone foundation, segmental window hoods woven brickwork, brick painted red details light grey, entry faces south with porch square posts wood deck, enclosed porch c.1915 almost full width rear east clapboard, north elevation blank, fish-scale gable trim. Photos p.1 viewed (south/west, wrap porch). Outbuildings not modelled.
MATCH: Nearest candidate 14.4 m, score 25.6 (<34), margin 8.9; <=25 m rule, address geocode at footprint centre + size convergence; identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="04001128"; NAME='Morrison, Hattie Merrill, Farmstead'; GERS="e5a97fd4-3721-4996-a70a-58cf1d8afebf"
ANG=0; EAVE=4.8; TOTAL=8.0
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.81035765, 41.89658495)
FOOTPRINTS=[
 {'gersId': 'e5a97fd4-3721-4996-a70a-58cf1d8afebf', 'version': 2, 'outline': [[-111.8102678, 41.8966437], [-111.8104423, 41.8966479], [-111.8104475, 41.8965262], [-111.810273, 41.896522], [-111.8102678, 41.8966437]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000001f80796ddbf35bc00cd58338c5f24440e2726149def35bc07743bf5bc5f24440ffe7305fdef35bc0ea80da5ec1f244403cf54883dbf35bc07f129f3bc1f244401f80796ddbf35bc00cd58338c5f24440',-111.81035765,41.89658495)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.060*Wd,U0+0.780*Wd,V0+0.050*Dp,V0+0.950*Dp,0.0,4.8,mat='wall')
    s.roof_gable(U0+0.060*Wd,U0+0.780*Wd,V0+0.050*Dp,V0+0.950*Dp,4.8,8.0,axis='v',over=0.35)
    s.walls(U0+0.780*Wd,U0+0.970*Wd,V0+0.120*Dp,V0+0.880*Dp,0.0,3.3,mat='wall')
    s.roof_shed_u(U0+0.780*Wd,U0+0.970*Wd,V0+0.120*Dp,V0+0.880*Dp,3.3,3.9,over=0.35)
    s.box(U0+0.060*Wd,U0+0.780*Wd,V0+0.000*Dp,V0+0.160*Dp,0.0,0.85,mat='trim')
    s.column(U0+0.150*Wd,V0+0.012*Dp,0.85,3.6,r=0.13)
    s.column(U0+0.330*Wd,V0+0.012*Dp,0.85,3.6,r=0.13)
    s.column(U0+0.510*Wd,V0+0.012*Dp,0.85,3.6,r=0.13)
    s.column(U0+0.690*Wd,V0+0.012*Dp,0.85,3.6,r=0.13)
    s.roof_hip(U0+0.060*Wd,U0+0.780*Wd,V0+0.000*Dp,V0+0.160*Dp,3.6,4.6,inset=1.4,over=0.3)
    s.win(((U0+0.060*Wd,V0+0.050*Dp),(U0+0.780*Wd,V0+0.050*Dp)),0.55,1.15,0.85,3.2,'door')
    s.win(((U0+0.060*Wd,V0+0.050*Dp),(U0+0.780*Wd,V0+0.050*Dp)),0.2,1.15,1.45,3.8,'rect')
    s.win(((U0+0.060*Wd,V0+0.050*Dp),(U0+0.780*Wd,V0+0.050*Dp)),0.85,1.15,1.45,3.8,'rect')
    s.win(((U0+0.060*Wd,V0+0.050*Dp),(U0+0.780*Wd,V0+0.050*Dp)),0.2,0.8,5.4,7.0,'rect')
    s.win(((U0+0.060*Wd,V0+0.050*Dp),(U0+0.060*Wd,V0+0.950*Dp)),0.25,1.05,1.45,3.8,'rect')
    s.win(((U0+0.060*Wd,V0+0.050*Dp),(U0+0.060*Wd,V0+0.950*Dp)),0.55,1.05,1.45,3.8,'rect')
    s.win(((U0+0.060*Wd,V0+0.050*Dp),(U0+0.060*Wd,V0+0.950*Dp)),0.85,1.05,1.45,3.8,'rect')
    s.win(((U0+0.060*Wd,V0+0.950*Dp),(U0+0.780*Wd,V0+0.950*Dp)),0.5,0.9,0.6,1.6,'rect')
    s.win(((U0+0.970*Wd,V0+0.120*Dp),(U0+0.970*Wd,V0+0.880*Dp)),0.2,1.15,1.2,2.9,'rect')
    s.win(((U0+0.970*Wd,V0+0.120*Dp),(U0+0.970*Wd,V0+0.880*Dp)),0.5,1.15,1.2,2.9,'rect')
    s.win(((U0+0.970*Wd,V0+0.120*Dp),(U0+0.970*Wd,V0+0.880*Dp)),0.8,1.15,1.2,2.9,'rect')
    s.band(U0+0.060*Wd,U0+0.780*Wd,V0+0.050*Dp,V0+0.950*Dp,4.45,4.8,mat='trim',off=0.08)
    s.rail(((U0+0.060*Wd,V0+0.000*Dp),(U0+0.780*Wd,V0+0.000*Dp)),0.85,1.75,n=9)
    s.steps(((U0+0.060*Wd,V0+0.000*Dp),(U0+0.780*Wd,V0+0.000*Dp)),0.55,w=2.0,top=0.85,n=4)
    s.chimney(U0+0.420*Wd,V0+0.550*Dp,7.0,8.6,w=0.65)
    # stage5: projecting south bays, gabled central block, square porch posts
    for _a,_b in ((0.120,0.340),(0.660,0.880)):
        s.walls(U0+_a*Wd,U0+_b*Wd,V0-0.85,V0+0.050*Dp,0.0,4.8,mat='wall')
        s.roof_hip(U0+_a*Wd,U0+_b*Wd,V0-0.85,V0+0.050*Dp,4.8,6.1,inset=1.1,over=0.25)
        s.win(((U0+_a*Wd,V0-0.85),(U0+_b*Wd,V0-0.85)),0.5,1.35,1.35,3.9,'rect')
        s.win(((U0+_a*Wd,V0-0.85),(U0+_b*Wd,V0-0.85)),0.5,0.85,5.0,5.8,'rect')
    s.walls(U0+0.360*Wd,U0+0.640*Wd,V0-0.35,V0+0.450*Dp,0.0,4.8,mat='wall')
    s.roof_gable(U0+0.360*Wd,U0+0.640*Wd,V0-0.35,V0+0.450*Dp,4.8,7.7,axis='v',over=0.3)
    s.win(((U0+0.360*Wd,V0-0.35),(U0+0.640*Wd,V0-0.35)),0.5,0.95,5.3,7.1,'rect',mat='trim')
    for _u in (0.150,0.330,0.510,0.690):
        s.box(U0+_u*Wd-0.18,U0+_u*Wd+0.18,V0+0.012*Dp-0.18,V0+0.012*Dp+0.18,0.85,3.6,mat='trim')
    # rear enclosed clapboard porch (trim overlay) + fish-scale gable disc
    s.band(U0+0.780*Wd,U0+0.970*Wd,V0+0.120*Dp,V0+0.880*Dp,0.0,3.3,mat='trim',off=0.09)
    s.win(((U0+0.060*Wd,V0+0.050*Dp),(U0+0.780*Wd,V0+0.050*Dp)),0.2,0.95,5.25,7.15,'disc',mat='trim')
    s.band(U0+0.060*Wd,U0+0.780*Wd,V0+0.050*Dp,V0+0.950*Dp,0.0,0.8,mat='accent',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5-story; eave 4.8/ridge 8.0 from photo; Overture h 5.52.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
