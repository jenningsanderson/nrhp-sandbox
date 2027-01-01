#!/usr/bin/env python3
"""Crockett House (82 Crockett Ave., Logan).
Evidence: Gothic Revival/Eastlake yellow-brick house c.1887 1.5-story hall-parlor rectangular angled corners ridge parallel street, rock-faced red brick segmental arches + water table, symmetrical facade central entrance sidelights/transom, three gabled dormers centre facade semi-circular bargeboards pendants, scrolled brackets sunbursts angled corners, 1915 two-story brick rear addition east + frame sleeping porch, bungalow front porch battered columns. Photos PDF undigitized; text only.
MATCH: Named candidate 'Crockett House', score 63.0, dist 2.0 m, margin 45.2; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="09000017"; NAME='Crockett House'; GERS="75d137f0-0da3-4b48-9d86-bd671e931b79"
ANG=0; EAVE=5.2; TOTAL=8.8
WALL=[0.72, 0.58, 0.38, 1]; ROOF=[0.5, 0.27, 0.2, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.812479125, 41.73665825)
FOOTPRINTS=[
 {'gersId': '75d137f0-0da3-4b48-9d86-bd671e931b79', 'version': 2, 'outline': [[-111.8123713, 41.7367202], [-111.8125885, 41.7367187], [-111.8125869, 41.7365963], [-111.8123698, 41.7365978], [-111.8123713, 41.7367202]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000606d31e4fdf35bc0bba6f6d84cde4440c426327301f45bc0026d61cc4cde44401d2a7c6c01f45bc0646d9dc948de444084d0e6ddfdf35bc01ca732d648de4440606d31e4fdf35bc0bba6f6d84cde4440',-111.812479125,41.73665825)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.040*Wd,U0+0.520*Wd,V0+0.060*Dp,V0+0.940*Dp,0.0,5.2,mat='wall')
    s.roof_gable(U0+0.040*Wd,U0+0.520*Wd,V0+0.060*Dp,V0+0.940*Dp,5.2,8.8,axis='v',over=0.35)
    s.walls(U0+0.520*Wd,U0+0.960*Wd,V0+0.100*Dp,V0+0.900*Dp,0.0,6.4,mat='wall')
    s.roof_gable(U0+0.520*Wd,U0+0.960*Wd,V0+0.100*Dp,V0+0.900*Dp,6.4,9.2,axis='u',over=0.35)
    s.box(U0+0.000*Wd,U0+0.060*Wd,V0+0.300*Dp,V0+0.700*Dp,0.0,0.7,mat='trim')
    s.column(U0+0.012*Wd,V0+0.400*Dp,0.7,3.6,r=0.13)
    s.column(U0+0.012*Wd,V0+0.600*Dp,0.7,3.6,r=0.13)
    s.roof_gable(U0+0.000*Wd,U0+0.060*Wd,V0+0.300*Dp,V0+0.700*Dp,3.6,4.7,axis='u',over=0.3)
    s.win(((U0+0.040*Wd,V0+0.060*Dp),(U0+0.040*Wd,V0+0.940*Dp)),0.5,1.5,0.7,3.3,'door')
    s.win(((U0+0.040*Wd,V0+0.060*Dp),(U0+0.040*Wd,V0+0.940*Dp)),0.18,1.15,1.4,3.9,'rect')
    s.win(((U0+0.040*Wd,V0+0.060*Dp),(U0+0.040*Wd,V0+0.940*Dp)),0.82,1.15,1.4,3.9,'rect')
    s.win(((U0+0.040*Wd,V0+0.940*Dp),(U0+0.520*Wd,V0+0.940*Dp)),0.4,1.3,1.4,3.9,'arch')
    s.win(((U0+0.040*Wd,V0+0.060*Dp),(U0+0.520*Wd,V0+0.060*Dp)),0.4,1.3,1.4,3.9,'arch')
    s.win(((U0+0.960*Wd,V0+0.100*Dp),(U0+0.960*Wd,V0+0.900*Dp)),0.25,1.1,1.4,3.8,'rect')
    s.win(((U0+0.960*Wd,V0+0.100*Dp),(U0+0.960*Wd,V0+0.900*Dp)),0.55,1.1,1.4,3.8,'rect')
    s.win(((U0+0.960*Wd,V0+0.100*Dp),(U0+0.960*Wd,V0+0.900*Dp)),0.85,1.1,1.4,3.8,'rect')
    s.win(((U0+0.960*Wd,V0+0.100*Dp),(U0+0.960*Wd,V0+0.900*Dp)),0.25,1.1,4.4,6.1,'rect')
    s.win(((U0+0.960*Wd,V0+0.100*Dp),(U0+0.960*Wd,V0+0.900*Dp)),0.55,1.1,4.4,6.1,'rect')
    s.win(((U0+0.960*Wd,V0+0.100*Dp),(U0+0.960*Wd,V0+0.900*Dp)),0.85,1.1,4.4,6.1,'rect')
    s.win(((U0+0.520*Wd,V0+0.900*Dp),(U0+0.960*Wd,V0+0.900*Dp)),0.3,1.1,1.4,3.8,'rect')
    s.win(((U0+0.520*Wd,V0+0.900*Dp),(U0+0.960*Wd,V0+0.900*Dp)),0.7,1.1,1.4,3.8,'rect')
    s.win(((U0+0.520*Wd,V0+0.100*Dp),(U0+0.960*Wd,V0+0.100*Dp)),0.3,1.1,4.4,6.1,'rect')
    s.win(((U0+0.520*Wd,V0+0.100*Dp),(U0+0.960*Wd,V0+0.100*Dp)),0.7,1.1,4.4,6.1,'rect')
    s.dormer(U0+0.040*Wd,V0+0.306*Dp,'W',5.5,w=0.95,h=1.4)
    s.dormer(U0+0.040*Wd,V0+0.500*Dp,'W',5.5,w=0.95,h=1.4)
    s.dormer(U0+0.040*Wd,V0+0.694*Dp,'W',5.5,w=0.95,h=1.4)
    s.band(U0+0.040*Wd,U0+0.520*Wd,V0+0.060*Dp,V0+0.940*Dp,0.85,1.2,mat='roof',off=0.12)  # stage5 red water table
    s.band(U0+0.040*Wd,U0+0.520*Wd,V0+0.060*Dp,V0+0.940*Dp,4.85,5.2,mat='trim',off=0.08)
    s.steps(((U0+0.040*Wd,V0+0.060*Dp),(U0+0.040*Wd,V0+0.940*Dp)),0.5,w=2.2,top=0.7,n=4)
    s.chimney(U0+0.720*Wd,V0+0.500*Dp,8.2,9.7,w=0.7)
    # stage5: dormer bargeboards/pendants, corner brackets, red arches, battered columns
    for _v in (0.306,0.500,0.694):
        s.box(U0+0.040*Wd-1.35,U0+0.040*Wd-1.05,V0+_v*Dp-0.72,V0+_v*Dp+0.72,5.45,7.15,mat='trim')
        s.win(((U0+0.040*Wd-1.35,V0+_v*Dp-0.72),(U0+0.040*Wd-1.35,V0+_v*Dp+0.72)),0.5,0.85,5.7,6.9,'arch')
        s.cone(U0+0.040*Wd-1.2,V0+_v*Dp,0.22,5.05,5.5,mat='trim',seg=8)
    for _u,_v in ((0.040,0.060),(0.040,0.940),(0.520,0.060)):
        s.box(U0+_u*Wd-0.34,U0+_u*Wd+0.34,V0+_v*Dp-0.34,V0+_v*Dp+0.34,4.35,5.2,mat='trim')
        s.win(((U0+_u*Wd-0.36,V0+_v*Dp-0.7),(U0+_u*Wd-0.36,V0+_v*Dp+0.7)),0.5,0.7,4.45,5.1,'disc',mat='roof')
    for _t in (0.22,0.5,0.78):
        s.win(((U0+0.040*Wd,V0+0.060*Dp),(U0+0.040*Wd,V0+0.940*Dp)),_t,1.5,3.7,4.25,'arch',mat='roof')
    for _v in (0.400,0.600):
        s.box(U0-0.05,U0+0.42,V0+_v*Dp-0.26,V0+_v*Dp+0.26,0.7,1.9,mat='trim')
        s.box(U0+0.02,U0+0.36,V0+_v*Dp-0.19,V0+_v*Dp+0.19,1.9,3.6,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5-story front / 2-story rear; eave 5.2/ridge 8.8 inferred; Overture h 5.07. Photos undigitized.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
