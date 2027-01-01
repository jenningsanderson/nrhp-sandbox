#!/usr/bin/env python3
"""Barrett, William & Elizabeth, Farmstead (20 S. 100 West, Mendon).
Evidence: 1905 1.5-story Victorian Eclectic frame central-block-with-projecting-bays house, ship-lap siding white/aqua trim, two primary elevations north+west entrance angled NW corner, wrapping circular porch five Tuscan columns + two square posts concrete deck, north bay tripartite window, west octagonal bay, seven gables fish-scale shingles cornice returns scrolled brackets, three brick chimneys, one-story rear extension shed+gable. Photos PDF undigitized; text only, form inferred.
MATCH: Nearest candidate 17.5 m, score 22.5 (<34), margin 22.5; <=25 m rule, address geocode at footprint centre + size convergence; identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="08000057"; NAME='Barrett, William & Elizabeth, Farmstead'; GERS="64c31682-6289-4897-997a-88d7d9fa4a18"
ANG=0; EAVE=4.7; TOTAL=8.4
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.2, 0.45, 0.45, 1]; TEXTURE='clapboard'
ANCHOR=(-111.9789301, 41.7075729)
FOOTPRINTS=[
 {'gersId': '64c31682-6289-4897-997a-88d7d9fa4a18', 'version': 2, 'outline': [[-111.9788545, 41.7076321], [-111.979002, 41.7076346], [-111.9790057, 41.7075137], [-111.9788582, 41.7075112], [-111.9788545, 41.7076321]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000b742588da5fe5bc0c68c4bb093da4440fd2d01f8a7fe5bc04f4244c593da44403f068607a8fe5bc0697c15cf8fda4440f91add9ca5fe5bc0e0c61cba8fda4440b742588da5fe5bc0c68c4bb093da4440',-111.9789301,41.7075729)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.080*Wd,U0+0.920*Wd,V0+0.220*Dp,V0+0.960*Dp,0.0,4.7,mat='wall')
    s.roof_gable(U0+0.080*Wd,U0+0.920*Wd,V0+0.220*Dp,V0+0.960*Dp,4.7,8.4,axis='u',over=0.35)
    s.walls(U0+0.080*Wd,U0+0.500*Wd,V0+0.220*Dp,V0+0.960*Dp,0.0,4.7,mat='wall')
    s.roof_gable(U0+0.080*Wd,U0+0.500*Wd,V0+0.220*Dp,V0+0.960*Dp,4.7,8.0,axis='v',over=0.35)
    s.walls(U0+0.250*Wd,U0+0.750*Wd,V0+0.000*Dp,V0+0.240*Dp,0.0,3.2,mat='wall')
    s.roof_gable(U0+0.250*Wd,U0+0.750*Wd,V0+0.000*Dp,V0+0.240*Dp,3.2,5.2,axis='u',over=0.35)
    s.cyl(U0+0.100*Wd,V0+0.900*Dp,2.6,0.65,3.5,mat='trim',seg=12)
    s.cone(U0+0.100*Wd,V0+0.900*Dp,3.07,3.5,4.6,seg=12)
    s.box(U0+0.080*Wd,U0+0.550*Wd,V0+0.880*Dp,V0+0.990*Dp,0.0,0.65,mat='trim')
    s.column(U0+0.139*Wd,V0+0.978*Dp,0.65,3.5,r=0.13)
    s.column(U0+0.256*Wd,V0+0.978*Dp,0.65,3.5,r=0.13)
    s.column(U0+0.374*Wd,V0+0.978*Dp,0.65,3.5,r=0.13)
    s.column(U0+0.491*Wd,V0+0.978*Dp,0.65,3.5,r=0.13)
    s.roof_hip(U0+0.080*Wd,U0+0.550*Wd,V0+0.880*Dp,V0+0.990*Dp,3.5,4.4,inset=1.4,over=0.3)
    s.win(((U0+0.080*Wd,V0+0.960*Dp),(U0+0.920*Wd,V0+0.960*Dp)),0.18,1.5,0.65,3.0,'door')
    s.win(((U0+0.080*Wd,V0+0.960*Dp),(U0+0.920*Wd,V0+0.960*Dp)),0.55,1.6,1.4,3.7,'rect')
    s.win(((U0+0.080*Wd,V0+0.960*Dp),(U0+0.920*Wd,V0+0.960*Dp)),0.85,1.6,1.4,3.7,'rect')
    s.win(((U0+0.080*Wd,V0+0.220*Dp),(U0+0.080*Wd,V0+0.960*Dp)),0.35,1.35,1.4,3.7,'rect')
    s.win(((U0+0.080*Wd,V0+0.220*Dp),(U0+0.080*Wd,V0+0.960*Dp)),0.65,1.35,1.4,3.7,'rect')
    s.win(((U0+0.920*Wd,V0+0.220*Dp),(U0+0.920*Wd,V0+0.960*Dp)),0.3,1.05,1.4,3.6,'rect')
    s.win(((U0+0.920*Wd,V0+0.220*Dp),(U0+0.920*Wd,V0+0.960*Dp)),0.65,1.05,1.4,3.6,'rect')
    s.win(((U0+0.080*Wd,V0+0.220*Dp),(U0+0.920*Wd,V0+0.220*Dp)),0.25,1.05,1.4,3.6,'rect')
    s.win(((U0+0.080*Wd,V0+0.220*Dp),(U0+0.920*Wd,V0+0.220*Dp)),0.75,1.05,1.4,3.6,'rect')
    s.win(((U0+0.080*Wd,V0+0.960*Dp),(U0+0.920*Wd,V0+0.960*Dp)),0.55,0.85,5.4,7.2,'rect')
    s.win(((U0+0.080*Wd,V0+0.220*Dp),(U0+0.080*Wd,V0+0.960*Dp)),0.5,0.85,5.4,7.0,'rect')
    s.band(U0+0.080*Wd,U0+0.920*Wd,V0+0.220*Dp,V0+0.960*Dp,4.35,4.7,mat='trim',off=0.08)
    s.steps(((U0+0.080*Wd,V0+0.960*Dp),(U0+0.920*Wd,V0+0.960*Dp)),0.18,w=2.0,top=0.65,n=4)
    s.chimney(U0+0.450*Wd,V0+0.600*Dp,7.4,8.9,w=0.65)
    s.chimney(U0+0.720*Wd,V0+0.450*Dp,7.2,8.7,w=0.65)
    s.chimney(U0+0.500*Wd,V0+0.120*Dp,4.6,6.0,w=0.6)
    # stage5: circular wrap porch supports, octagonal bay, gablets, aqua trim
    import math as _m
    for _i in range(5):
        _a=_m.radians(200+_i*35)
        s.column(U0+0.100*Wd+2.45*_m.cos(_a),V0+0.900*Dp+2.45*_m.sin(_a),0.65,3.5,r=0.18)
    for _u in (0.139,0.491):
        s.box(U0+_u*Wd-0.18,U0+_u*Wd+0.18,V0+0.978*Dp-0.18,V0+0.978*Dp+0.18,0.65,3.5,mat='trim')
    s.cone(U0+0.100*Wd,V0+0.900*Dp,3.25,3.5,4.85,seg=12)
    s.cyl(U0+0.060*Wd,V0+0.500*Dp,1.9,0.65,4.4,mat='wall',seg=8)
    s.cone(U0+0.060*Wd,V0+0.500*Dp,2.25,4.4,5.6,seg=8)
    for _t in (0.42,0.55,0.68):
        s.win(((U0+0.080*Wd,V0+0.960*Dp),(U0+0.920*Wd,V0+0.960*Dp)),_t,1.25,1.35,3.8,'rect')
    for _u,_f in ((0.30,'S'),(0.62,'S'),(0.46,'N')):
        s.dormer(U0+_u*Wd,V0+(0.220 if _f=='S' else 0.960)*Dp,_f,5.0,w=1.25,h=1.6)
    s.band(U0+0.080*Wd,U0+0.920*Wd,V0+0.220*Dp,V0+0.960*Dp,3.95,4.3,mat='accent',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5-story; eave 4.7/ridge 8.4 inferred from type/text; Overture h 4.97. Photos PDF undigitized (PNG placeholder).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
