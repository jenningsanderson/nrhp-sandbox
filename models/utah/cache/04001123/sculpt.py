#!/usr/bin/env python3
"""Hendricks, Layfayette and Elizabeth W., HOuse (109 S. State St., Richmond).
Evidence: 1.5-story frame drop-sided cross-wing house, steeply pitched intersecting gable roofs wood shingles, original north facade symmetrical door flanked windows with full-width enclosed porch, current west facade small entrance porch centre at wing intersection steep gable above square posts, tripartite windows, enclosed south porch, one central brick chimney, wide raking cornice. Photos p.1 viewed (west facade).
MATCH: Score 39.3, dist 0.7 m, margin 15.4; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="04001123"; NAME='Hendricks, Layfayette and Elizabeth W., HOuse'; GERS="ebfafec1-b7bd-4520-8f25-b360213d5260"
ANG=0; EAVE=4.4; TOTAL=8.4
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='clapboard'
ANCHOR=(-111.80834348333333, 41.92023038333333)
FOOTPRINTS=[
 {'gersId': 'ebfafec1-b7bd-4520-8f25-b360213d5260', 'version': 2, 'outline': [[-111.8082785, 41.9203252], [-111.8084112, 41.9203249], [-111.8084107, 41.9201963], [-111.8083413, 41.9201964], [-111.8083412, 41.9201697], [-111.808278, 41.9201698], [-111.8082785, 41.9203252]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000d6e3bed5baf35bc0a3d75537cdf54440166e5402bdf35bc0e498d134cdf54440228f3b00bdf35bc03a330bfec8f5444064e025ddbbf35bc0cff2e1fec8f544409a80badcbbf35bc09422e81ec8f54440e204a6d3baf35bc028e2be1fc8f54440d6e3bed5baf35bc0a3d75537cdf54440',-111.80834348333333,41.92023038333333)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.060*Wd,U0+0.940*Wd,V0+0.450*Dp,V0+0.950*Dp,0.0,4.4,mat='wall')
    s.roof_gable(U0+0.060*Wd,U0+0.940*Wd,V0+0.450*Dp,V0+0.950*Dp,4.4,8.4,axis='u',over=0.35)
    s.walls(U0+0.060*Wd,U0+0.620*Wd,V0+0.050*Dp,V0+0.550*Dp,0.0,4.4,mat='wall')
    s.roof_gable(U0+0.060*Wd,U0+0.620*Wd,V0+0.050*Dp,V0+0.550*Dp,4.4,8.0,axis='v',over=0.35)
    s.box(U0+0.000*Wd,U0+0.080*Wd,V0+0.400*Dp,V0+0.620*Dp,0.0,0.55,mat='trim')
    s.column(U0+0.012*Wd,V0+0.455*Dp,0.55,3.0,r=0.13)
    s.column(U0+0.012*Wd,V0+0.565*Dp,0.55,3.0,r=0.13)
    s.roof_gable(U0+0.000*Wd,U0+0.080*Wd,V0+0.400*Dp,V0+0.620*Dp,3.0,4.6,axis='u',over=0.3)
    s.win(((U0+0.060*Wd,V0+0.950*Dp),(U0+0.940*Wd,V0+0.950*Dp)),0.5,1.15,0.55,2.9,'door')
    s.win(((U0+0.060*Wd,V0+0.950*Dp),(U0+0.940*Wd,V0+0.950*Dp)),0.18,1.7,1.2,3.3,'rect')
    s.win(((U0+0.060*Wd,V0+0.950*Dp),(U0+0.940*Wd,V0+0.950*Dp)),0.82,1.7,1.2,3.3,'rect')
    s.win(((U0+0.060*Wd,V0+0.050*Dp),(U0+0.060*Wd,V0+0.550*Dp)),0.5,1.15,0.55,2.9,'door')
    s.win(((U0+0.060*Wd,V0+0.050*Dp),(U0+0.060*Wd,V0+0.550*Dp)),0.18,1.6,1.2,3.3,'rect')
    s.win(((U0+0.060*Wd,V0+0.050*Dp),(U0+0.060*Wd,V0+0.550*Dp)),0.82,1.6,1.2,3.3,'rect')
    s.win(((U0+0.060*Wd,V0+0.450*Dp),(U0+0.060*Wd,V0+0.950*Dp)),0.5,1.0,5.0,7.0,'rect')
    s.win(((U0+0.060*Wd,V0+0.050*Dp),(U0+0.620*Wd,V0+0.050*Dp)),0.4,1.0,1.2,3.2,'rect')
    s.win(((U0+0.940*Wd,V0+0.450*Dp),(U0+0.940*Wd,V0+0.950*Dp)),0.25,0.95,1.2,3.2,'rect')
    s.win(((U0+0.940*Wd,V0+0.450*Dp),(U0+0.940*Wd,V0+0.950*Dp)),0.55,0.95,1.2,3.2,'rect')
    s.win(((U0+0.940*Wd,V0+0.450*Dp),(U0+0.940*Wd,V0+0.950*Dp)),0.85,0.95,1.2,3.2,'rect')
    s.band(U0+0.060*Wd,U0+0.940*Wd,V0+0.450*Dp,V0+0.950*Dp,4.1,4.4,mat='trim',off=0.08)
    s.steps(((U0+0.060*Wd,V0+0.050*Dp),(U0+0.060*Wd,V0+0.550*Dp)),0.5,w=1.9,top=0.55,n=4)
    s.chimney(U0+0.620*Wd,V0+0.620*Dp,7.2,8.9,w=0.65)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5-story steep gables; eave 4.4/ridge 8.4 from photo; Overture h 4.90.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,wall_color_from_stage=1))
if __name__=="__main__":
    main()
