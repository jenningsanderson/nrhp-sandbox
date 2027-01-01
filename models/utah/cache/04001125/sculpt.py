#!/usr/bin/env python3
"""Hobson--Hill House (108 South 100 West, Richmond).
Evidence: Brick cross-wing Victorian Eclectic 1883-1905, older 1.5-story red-brick single-cell south with lean-to, c.1905 yellow-brick addition north projecting east+north, open porches east+north, east porch hipped roof three Tuscan columns with enclosed balcony above open balustrade under round arch + simple gable, yellow quoins, corbelled hoods, frame ell west. Photos p.1 viewed (east facade, balcony left).
MATCH: Score 38.7, dist 1.3 m, margin 18.7; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="04001125"; NAME='Hobson--Hill House'; GERS="715f4288-fed6-49eb-a799-1ecc3d3aedad"
ANG=0; EAVE=4.9; TOTAL=8.6
WALL=[0.72, 0.58, 0.38, 1]; ROOF=[0.45, 0.28, 0.22, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.8120466125, 41.9202562875)
FOOTPRINTS=[
 {'gersId': '715f4288-fed6-49eb-a799-1ecc3d3aedad', 'version': 2, 'outline': [[-111.8119016, 41.9203451], [-111.8120823, 41.9203449], [-111.8120822, 41.9202631], [-111.8121206, 41.920263], [-111.8121206, 41.9202188], [-111.8120821, 41.9202188], [-111.8120821, 41.9201982], [-111.8119014, 41.9201984], [-111.8119016, 41.9203451]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000007ce42032f6f35bc055c444decdf54440450a0a28f9f35bc02c4597dccdf544407baa9e27f9f35bc0981b672ecbf544401b5aaec8f9f35bc0035c902dcbf544401b5aaec8f9f35bc00a95c9bac9f54440b04a3327f9f35bc00a95c9bac9f54440b04a3327f9f35bc0466bfb0dc9f54440e7244a31f6f35bc06feaa80fc9f544407ce42032f6f35bc055c444decdf54440',-111.8120466125,41.9202562875)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.300*Wd,U0+0.970*Wd,V0+0.420*Dp,V0+0.960*Dp,0.0,4.9,mat='wall')
    s.roof_gable(U0+0.300*Wd,U0+0.970*Wd,V0+0.420*Dp,V0+0.960*Dp,4.9,8.6,axis='v',over=0.35)
    s.walls(U0+0.300*Wd,U0+0.970*Wd,V0+0.040*Dp,V0+0.500*Dp,0.0,4.9,mat='wall')
    s.roof_gable(U0+0.300*Wd,U0+0.970*Wd,V0+0.040*Dp,V0+0.500*Dp,4.9,8.2,axis='u',over=0.35)
    s.walls(U0+0.040*Wd,U0+0.340*Wd,V0+0.150*Dp,V0+0.850*Dp,0.0,3.4,mat='wall')
    s.roof_gable(U0+0.040*Wd,U0+0.340*Wd,V0+0.150*Dp,V0+0.850*Dp,3.4,5.6,axis='u',over=0.35)
    s.box(U0+0.900*Wd,U0+1.000*Wd,V0+0.080*Dp,V0+0.440*Dp,0.0,0.75,mat='trim')
    s.column(U0+0.988*Wd,V0+0.140*Dp,0.75,3.5,r=0.13)
    s.column(U0+0.988*Wd,V0+0.260*Dp,0.75,3.5,r=0.13)
    s.column(U0+0.988*Wd,V0+0.380*Dp,0.75,3.5,r=0.13)
    s.roof_hip(U0+0.900*Wd,U0+1.000*Wd,V0+0.080*Dp,V0+0.440*Dp,3.5,4.5,inset=1.4,over=0.3)
    s.box(U0+0.900*Wd,U0+1.000*Wd,V0+0.140*Dp,V0+0.380*Dp,3.5,5.6,mat='wall')
    s.walls(U0+0.900*Wd,U0+1.000*Wd,V0+0.140*Dp,V0+0.380*Dp,3.5,5.6,mat='wall')
    s.roof_gable(U0+0.900*Wd,U0+1.000*Wd,V0+0.140*Dp,V0+0.380*Dp,5.6,6.8,axis='u',over=0.35)
    s.win(((U0+1.000*Wd,V0+0.140*Dp),(U0+1.000*Wd,V0+0.380*Dp)),0.5,1.5,3.7,5.4,'arch')
    s.win(((U0+0.970*Wd,V0+0.040*Dp),(U0+0.970*Wd,V0+0.960*Dp)),0.22,1.15,1.4,3.7,'rect')
    s.win(((U0+0.970*Wd,V0+0.040*Dp),(U0+0.970*Wd,V0+0.960*Dp)),0.62,1.15,1.4,3.7,'rect')
    s.win(((U0+0.970*Wd,V0+0.040*Dp),(U0+0.970*Wd,V0+0.960*Dp)),0.85,1.15,1.4,3.7,'rect')
    s.win(((U0+0.970*Wd,V0+0.040*Dp),(U0+0.970*Wd,V0+0.960*Dp)),0.72,1.15,0.75,3.1,'door')
    s.win(((U0+0.300*Wd,V0+0.960*Dp),(U0+0.970*Wd,V0+0.960*Dp)),0.3,1.1,1.4,3.7,'rect')
    s.win(((U0+0.300*Wd,V0+0.960*Dp),(U0+0.970*Wd,V0+0.960*Dp)),0.7,1.1,1.4,3.7,'rect')
    s.win(((U0+0.300*Wd,V0+0.040*Dp),(U0+0.970*Wd,V0+0.040*Dp)),0.35,1.05,1.4,3.6,'rect')
    s.win(((U0+0.300*Wd,V0+0.040*Dp),(U0+0.970*Wd,V0+0.040*Dp)),0.7,1.05,1.4,3.6,'rect')
    s.win(((U0+0.300*Wd,V0+0.040*Dp),(U0+0.970*Wd,V0+0.040*Dp)),0.5,0.85,5.4,7.2,'rect')
    s.win(((U0+0.040*Wd,V0+0.150*Dp),(U0+0.040*Wd,V0+0.850*Dp)),0.35,0.95,1.2,3.0,'rect')
    s.win(((U0+0.040*Wd,V0+0.150*Dp),(U0+0.040*Wd,V0+0.850*Dp)),0.7,0.95,1.2,3.0,'rect')
    s.band(U0+0.300*Wd,U0+0.970*Wd,V0+0.420*Dp,V0+0.960*Dp,4.55,4.9,mat='trim',off=0.08)
    s.rail(((U0+1.000*Wd,V0+0.080*Dp),(U0+1.000*Wd,V0+0.440*Dp)),0.75,1.65,n=9)
    s.steps(((U0+0.970*Wd,V0+0.040*Dp),(U0+0.970*Wd,V0+0.960*Dp)),0.72,w=2.0,top=0.75,n=4)
    s.chimney(U0+0.880*Wd,V0+0.120*Dp,5.5,8.0,w=0.7)
    # stage5: east porch/balcony full scale, round arch, two-tone brick masses
    for _v in (0.140,0.260,0.380):
        s.column(U0+0.988*Wd+0.45,V0+_v*Dp,0.75,3.5,r=0.2)
        s.box(U0+0.988*Wd+0.22,U0+0.988*Wd+0.68,V0+_v*Dp-0.23,V0+_v*Dp+0.23,3.2,3.5,mat='trim')
    s.box(U0+0.900*Wd,U0+1.000*Wd+0.7,V0+0.080*Dp,V0+0.440*Dp,3.5,3.85,mat='trim')
    s.rail(((U0+1.000*Wd+0.65,V0+0.080*Dp),(U0+1.000*Wd+0.65,V0+0.440*Dp)),3.85,4.75,n=11)
    s.win(((U0+1.000*Wd+0.05,V0+0.140*Dp),(U0+1.000*Wd+0.05,V0+0.380*Dp)),0.5,2.9,3.85,6.3,'arch',mat='trim')
    s.win(((U0+1.000*Wd+0.12,V0+0.140*Dp),(U0+1.000*Wd+0.12,V0+0.380*Dp)),0.5,2.3,3.9,6.1,'arch')
    # older red-brick south cell (roof-mat band) vs yellow-brick north addition (wall)
    s.band(U0+0.300*Wd,U0+0.970*Wd,V0+0.040*Dp,V0+0.500*Dp,0.0,4.9,mat='roof',off=0.1)
    for _u,_v in ((0.970,0.500),(0.970,0.960),(0.300,0.960)):
        for _i in range(5):
            s.box(U0+_u*Wd-0.23,U0+_u*Wd+0.23,V0+_v*Dp-0.23,V0+_v*Dp+0.23,_i*0.98,_i*0.98+0.5,mat='trim')
    s.brackets(((U0+0.300*Wd,V0+0.040*Dp),(U0+0.970*Wd,V0+0.040*Dp)),3.85,n=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5-story crosswing; eave 4.9/ridge 8.6 from photo; Overture h 4.93.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
