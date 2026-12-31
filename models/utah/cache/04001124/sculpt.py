#!/usr/bin/env python3
"""Hendricks, William S. and Margaret R., House (112 W. Main St., Richmond).
Evidence: 1.5-story frame house 1884-1911, footprint approx 47x40 ft, faces south on Main ridge parallel street, 2/3-width porch cut out of southwest corner on slender Tuscan columns, central entrance under porch, large tripartite/picture windows south+east, dormer south elevation, red metal roof, two brick chimneys rear + off-centre ridge, drop siding. Photos p.1 viewed (south facade).
MATCH: Point-in-footprint, score 90.0, margin 70.7; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="04001124"; NAME='Hendricks, William S. and Margaret R., House'; GERS="ef039a85-6796-48e6-9911-5911727191d2"
ANG=0; EAVE=4.2; TOTAL=7.0
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.55, 0.26, 0.2, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='clapboard'
ANCHOR=(-111.81200275, 41.922998449999994)
FOOTPRINTS=[
 {'gersId': 'ef039a85-6796-48e6-9911-5911727191d2', 'version': 2, 'outline': [[-111.8119089, 41.9229388], [-111.8119041, 41.9230537], [-111.8120966, 41.9230581], [-111.8121014, 41.9229432], [-111.8119089, 41.9229388]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000003535bf50f6f35bc0d01acddb22f64440413f9d3cf6f35bc0d4f9a69f26f64440578c0464f9f35bc069e78fc426f644404b822678f9f35bc06508b60023f644403535bf50f6f35bc0d01acddb22f64440',-111.81200275,41.922998449999994)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.040*Wd,U0+0.960*Wd,V0+0.300*Dp,V0+0.940*Dp,0.0,4.2,mat='wall')
    s.roof_gable(U0+0.040*Wd,U0+0.960*Wd,V0+0.300*Dp,V0+0.940*Dp,4.2,7.0,axis='u',over=0.35)
    s.walls(U0+0.580*Wd,U0+0.960*Wd,V0+0.060*Dp,V0+0.340*Dp,0.0,4.2,mat='wall')
    s.roof_gable(U0+0.580*Wd,U0+0.960*Wd,V0+0.060*Dp,V0+0.340*Dp,4.2,7.0,axis='u',over=0.35)
    s.box(U0+0.040*Wd,U0+0.580*Wd,V0+0.040*Dp,V0+0.300*Dp,0.0,0.65,mat='trim')
    s.column(U0+0.107*Wd,V0+0.052*Dp,0.65,3.3,r=0.13)
    s.column(U0+0.242*Wd,V0+0.052*Dp,0.65,3.3,r=0.13)
    s.column(U0+0.377*Wd,V0+0.052*Dp,0.65,3.3,r=0.13)
    s.column(U0+0.512*Wd,V0+0.052*Dp,0.65,3.3,r=0.13)
    s.roof_shed_v(U0+0.040*Wd,U0+0.580*Wd,V0+0.040*Dp,V0+0.300*Dp,3.3,4.0,over=0.3)
    s.win(((U0+0.040*Wd,V0+0.060*Dp),(U0+0.960*Wd,V0+0.060*Dp)),0.42,1.15,0.65,3.0,'door')
    s.win(((U0+0.040*Wd,V0+0.060*Dp),(U0+0.960*Wd,V0+0.060*Dp)),0.16,1.5,1.25,3.4,'rect')
    s.win(((U0+0.040*Wd,V0+0.060*Dp),(U0+0.960*Wd,V0+0.060*Dp)),0.68,1.5,1.25,3.4,'rect')
    s.win(((U0+0.040*Wd,V0+0.060*Dp),(U0+0.960*Wd,V0+0.060*Dp)),0.88,1.7,1.25,3.4,'rect')
    s.win(((U0+0.960*Wd,V0+0.060*Dp),(U0+0.960*Wd,V0+0.940*Dp)),0.3,1.25,1.25,3.4,'rect')
    s.win(((U0+0.960*Wd,V0+0.060*Dp),(U0+0.960*Wd,V0+0.940*Dp)),0.65,1.25,1.25,3.4,'rect')
    s.win(((U0+0.960*Wd,V0+0.060*Dp),(U0+0.960*Wd,V0+0.940*Dp)),0.5,0.9,4.9,6.3,'rect')
    s.win(((U0+0.040*Wd,V0+0.060*Dp),(U0+0.040*Wd,V0+0.940*Dp)),0.4,1.0,1.25,3.3,'rect')
    s.win(((U0+0.040*Wd,V0+0.060*Dp),(U0+0.040*Wd,V0+0.940*Dp)),0.7,1.0,1.25,3.3,'rect')
    s.win(((U0+0.040*Wd,V0+0.940*Dp),(U0+0.960*Wd,V0+0.940*Dp)),0.25,1.0,1.25,3.3,'rect')
    s.win(((U0+0.040*Wd,V0+0.940*Dp),(U0+0.960*Wd,V0+0.940*Dp)),0.55,1.0,1.25,3.3,'rect')
    s.win(((U0+0.040*Wd,V0+0.940*Dp),(U0+0.960*Wd,V0+0.940*Dp)),0.85,1.0,1.25,3.3,'rect')
    s.band(U0+0.040*Wd,U0+0.960*Wd,V0+0.300*Dp,V0+0.940*Dp,3.9,4.2,mat='trim',off=0.08)
    s.steps(((U0+0.040*Wd,V0+0.060*Dp),(U0+0.960*Wd,V0+0.060*Dp)),0.42,w=2.0,top=0.65,n=4)
    s.chimney(U0+0.450*Wd,V0+0.620*Dp,5.2,7.7,w=0.65)
    s.chimney(U0+0.750*Wd,V0+0.850*Dp,4.4,7.5,w=0.65)
    # stage5: low shed dormer band (replaces cross-gable bump), Tuscan porch columns
    s.walls(U0+0.500*Wd,U0+0.740*Wd,V0+0.240*Dp,V0+0.360*Dp,4.35,5.85,mat='wall')
    s.roof_shed_v(U0+0.500*Wd,U0+0.740*Wd,V0+0.220*Dp,V0+0.380*Dp,5.85,6.35,over=0.18)
    for _t in (0.2,0.5,0.8):
        s.win(((U0+0.500*Wd,V0+0.240*Dp),(U0+0.740*Wd,V0+0.240*Dp)),_t,1.15,4.6,5.65,'rect')
    for _u in (0.107,0.242,0.377,0.512):
        s.column(U0+_u*Wd,V0+0.052*Dp,0.65,3.3,r=0.19)
        s.box(U0+_u*Wd-0.24,U0+_u*Wd+0.24,V0+0.052*Dp-0.24,V0+0.052*Dp+0.24,3.02,3.3,mat='trim')
    s.box(U0+0.040*Wd,U0+0.580*Wd,V0+0.040*Dp,V0+0.075*Dp,3.3,3.62,mat='trim')
    for _t in (0.16,0.68,0.88):
        s.win(((U0+0.040*Wd,V0+0.060*Dp),(U0+0.960*Wd,V0+0.060*Dp)),_t,1.9,1.15,3.5,'rect')
    for _t in (0.3,0.65):
        s.win(((U0+0.960*Wd,V0+0.060*Dp),(U0+0.960*Wd,V0+0.940*Dp)),_t,1.6,1.15,3.5,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5-story; eave 4.2/ridge 7.0 from photo; Overture h 4.13.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
