#!/usr/bin/env python3
"""Muir House (145 S. Main St., Mendon).
Evidence: 1869 one-story quartzitic stone hall-parlor house south, symmetrical central entrance inset deep thick wall flanked two windows, random rubble ashlar quoins alternating colours stone lintels/sills, c.1885 frame cross-wing north drop-novelty siding dark brown olive woodwork 2/2 windows, c.1935 rear frame addition shed roof, cedar shingle roofs, chimney removed. Photos PDF undigitized; text only.
MATCH: Reassigned to candidate 2 (score 11.6, dist 28.4 m from NRHP point): address geocode inside its bbox, L-shaped 98 m2 trace matches stone house+crosswing; top candidate 308 m2 merged trace west rejected, candidate 1 south rejected. Identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="08000060"; NAME='Muir House'; GERS="0fc75852-4ca7-47e4-acbf-123039ce3da2"
ANG=0; EAVE=3.6; TOTAL=5.8
WALL=[0.56, 0.53, 0.47, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='stone'
ANCHOR=(-111.9770451, 41.70512143333333)
FOOTPRINTS=[
 {'gersId': '0fc75852-4ca7-47e4-acbf-123039ce3da2', 'version': 1, 'outline': [[-111.9769716, 41.7050732], [-111.9769696, 41.7051572], [-111.977042, 41.7051581], [-111.9770426, 41.7051319], [-111.9771217, 41.7051329], [-111.9771231, 41.7050753], [-111.9769716, 41.7050732]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000bbc7e3b386fe5bc09ea4afd63fda4440eb4b80ab86fe5bc0fc44549742da444061342bdb87fe5bc03701e19e42da44402073afdd87fe5bc0e4ee18c341da4440906d742989fe5bc0b56a7ccb41da4440a2aa532f89fe5bc0d35b4de83fda4440bbc7e3b386fe5bc09ea4afd63fda4440',-111.9770451,41.70512143333333)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.040*Wd,U0+0.960*Wd,V0+0.040*Dp,V0+0.580*Dp,0.0,3.6,mat='wall')
    s.roof_gable(U0+0.040*Wd,U0+0.960*Wd,V0+0.040*Dp,V0+0.580*Dp,3.6,5.8,axis='u',over=0.35)
    s.walls(U0+0.450*Wd,U0+0.960*Wd,V0+0.520*Dp,V0+0.970*Dp,0.0,3.6,mat='roof')
    s.roof_gable(U0+0.450*Wd,U0+0.960*Wd,V0+0.520*Dp,V0+0.970*Dp,3.6,5.8,axis='v',over=0.35)
    s.walls(U0+0.700*Wd,U0+0.990*Wd,V0+0.040*Dp,V0+0.500*Dp,0.0,2.8,mat='roof')
    s.roof_shed_u(U0+0.700*Wd,U0+0.990*Wd,V0+0.040*Dp,V0+0.500*Dp,2.8,3.3,over=0.35)
    s.win(((U0+0.040*Wd,V0+0.040*Dp),(U0+0.040*Wd,V0+0.580*Dp)),0.5,1.15,0.35,2.8,'door')
    s.win(((U0+0.040*Wd,V0+0.040*Dp),(U0+0.040*Wd,V0+0.580*Dp)),0.18,1.0,1.15,2.95,'rect')
    s.win(((U0+0.040*Wd,V0+0.040*Dp),(U0+0.040*Wd,V0+0.580*Dp)),0.82,1.0,1.15,2.95,'rect')
    s.win(((U0+0.040*Wd,V0+0.040*Dp),(U0+0.960*Wd,V0+0.040*Dp)),0.4,0.95,1.15,2.9,'rect')
    s.win(((U0+0.450*Wd,V0+0.520*Dp),(U0+0.450*Wd,V0+0.970*Dp)),0.35,0.95,1.15,2.9,'rect')
    s.win(((U0+0.450*Wd,V0+0.520*Dp),(U0+0.450*Wd,V0+0.970*Dp)),0.7,0.95,1.15,2.9,'rect')
    s.win(((U0+0.450*Wd,V0+0.970*Dp),(U0+0.960*Wd,V0+0.970*Dp)),0.35,0.95,1.15,2.9,'rect')
    s.win(((U0+0.450*Wd,V0+0.970*Dp),(U0+0.960*Wd,V0+0.970*Dp)),0.7,0.95,1.15,2.9,'rect')
    s.win(((U0+0.960*Wd,V0+0.520*Dp),(U0+0.960*Wd,V0+0.970*Dp)),0.5,0.95,1.15,2.9,'rect')
    s.band(U0+0.040*Wd,U0+0.960*Wd,V0+0.040*Dp,V0+0.580*Dp,3.35,3.6,mat='trim',off=0.08)
    s.steps(((U0+0.040*Wd,V0+0.040*Dp),(U0+0.040*Wd,V0+0.580*Dp)),0.5,w=1.9,top=0.35,n=4)
    # stage5: deep inset central entrance, ashlar quoins, cross-wing 2/2 windows
    s.box(U0+0.040*Wd-0.55,U0+0.040*Wd+0.05,V0+0.310*Dp-0.95,V0+0.310*Dp+0.95,0.0,3.25,mat='accent')
    s.win(((U0+0.040*Wd-0.55,V0+0.040*Dp),(U0+0.040*Wd-0.55,V0+0.580*Dp)),0.5,1.35,0.25,3.0,'arch',mat='trim')
    for _t in (0.18,0.82):
        s.win(((U0+0.040*Wd,V0+0.040*Dp),(U0+0.040*Wd,V0+0.580*Dp)),_t,1.2,1.05,3.05,'rect')
    for _u,_v in ((0.040,0.040),(0.040,0.580),(0.960,0.040)):
        for _i in range(4):
            s.box(U0+_u*Wd-0.23,U0+_u*Wd+0.23,V0+_v*Dp-0.23,V0+_v*Dp+0.23,_i*0.9,_i*0.9+0.48,mat='trim')
    for _t in (0.25,0.5,0.75):
        s.win(((U0+0.450*Wd,V0+0.970*Dp),(U0+0.960*Wd,V0+0.970*Dp)),_t,1.05,1.05,3.0,'rect')
    s.band(U0+0.040*Wd,U0+0.960*Wd,V0+0.040*Dp,V0+0.580*Dp,0.75,1.0,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1-story stone; eave 3.6/ridge 5.8 inferred; Overture h 3.93 (candidate 0). Photos undigitized.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
