#!/usr/bin/env python3
"""Webb, S. Milton and Alba C., House (143 S. State St., Richmond).
Evidence: 1936 1.5-story International Style residence, asymmetrical roughly rectangular footprint angled projection + porch cutout south elevation, original flat roof later pitched behind new parapet, raised basement, asbestos-cement shingle siding horizontal lines, west facade main entrance south, concrete entrance porch wraps SW corner metal railing, large corner windows NW + NE, horizontal colour bands, attached garage c.1950 north. Photos p.1 viewed (west facade, garage left/north).
MATCH: Reassigned to candidate 1 (score 32.5, dist 7.5 m) over top candidate 0 (33.3, plain 13x7.7 m rectangle east): address geocode at candidate 1 centre, L-shaped trace with south projection + north garage convergence. Identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="04001131"; NAME='Webb, S. Milton and Alba C., House'; GERS="30cda6ee-4b84-4642-85c0-70178a279544"
ANG=0; EAVE=5.6; TOTAL=6.3
WALL=[0.82, 0.8, 0.74, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='clapboard'
ANCHOR=(-111.8083874375, 41.919656350000004)
FOOTPRINTS=[
 {'gersId': '30cda6ee-4b84-4642-85c0-70178a279544', 'version': 2, 'outline': [[-111.8083117, 41.9197131], [-111.8084581, 41.9197149], [-111.8084592, 41.9196678], [-111.8084389, 41.9196675], [-111.8084406, 41.9195927], [-111.8083396, 41.9195915], [-111.8083383, 41.9196518], [-111.8083131, 41.9196515], [-111.8083117, 41.9197131]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000591eff60bbf35bc0f519ab28b9f54440eceb0ac7bdf35bc06c92c437b9f544409f09a8cbbdf35bc09617aaacb7f544401c148376bdf35bc0d8d825aab7f544408d70a47dbdf35bc0f711ae36b5f54440f38304d6bbf35bc0fd169d2cb5f54440aca690d0bbf35bc0905a7226b7f544406b5bde66bbf35bc0d21bee23b7f54440591eff60bbf35bc0f519ab28b9f54440',-111.8083874375,41.919656350000004)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.040*Wd,U0+0.960*Wd,V0+0.300*Dp,V0+0.960*Dp,0.0,5.6,mat='wall')
    s.box(U0+0.040*Wd,U0+0.193*Wd,V0+0.300*Dp,V0+0.960*Dp,5.3,5.6,mat='roof')
    s.box(U0+0.193*Wd,U0+0.347*Wd,V0+0.300*Dp,V0+0.960*Dp,5.3,5.6,mat='roof')
    s.box(U0+0.347*Wd,U0+0.500*Wd,V0+0.300*Dp,V0+0.960*Dp,5.3,5.6,mat='roof')
    s.box(U0+0.500*Wd,U0+0.653*Wd,V0+0.300*Dp,V0+0.960*Dp,5.3,5.6,mat='roof')
    s.box(U0+0.653*Wd,U0+0.807*Wd,V0+0.300*Dp,V0+0.960*Dp,5.3,5.6,mat='roof')
    s.box(U0+0.807*Wd,U0+0.960*Wd,V0+0.300*Dp,V0+0.960*Dp,5.3,5.6,mat='roof')
    s.band(U0+0.040*Wd,U0+0.960*Wd,V0+0.300*Dp,V0+0.960*Dp,5.6,6.3,mat='wall',off=0.03)
    s.walls(U0+0.140*Wd,U0+0.820*Wd,V0+0.040*Dp,V0+0.340*Dp,0.0,5.0,mat='wall')
    s.box(U0+0.140*Wd,U0+0.253*Wd,V0+0.040*Dp,V0+0.340*Dp,4.7,5.0,mat='roof')
    s.box(U0+0.253*Wd,U0+0.367*Wd,V0+0.040*Dp,V0+0.340*Dp,4.7,5.0,mat='roof')
    s.box(U0+0.367*Wd,U0+0.480*Wd,V0+0.040*Dp,V0+0.340*Dp,4.7,5.0,mat='roof')
    s.box(U0+0.480*Wd,U0+0.593*Wd,V0+0.040*Dp,V0+0.340*Dp,4.7,5.0,mat='roof')
    s.box(U0+0.593*Wd,U0+0.707*Wd,V0+0.040*Dp,V0+0.340*Dp,4.7,5.0,mat='roof')
    s.box(U0+0.707*Wd,U0+0.820*Wd,V0+0.040*Dp,V0+0.340*Dp,4.7,5.0,mat='roof')
    s.band(U0+0.140*Wd,U0+0.820*Wd,V0+0.040*Dp,V0+0.340*Dp,5.0,5.6,mat='wall',off=0.03)
    s.walls(U0+0.040*Wd,U0+0.960*Wd,V0+0.860*Dp,V0+0.990*Dp,0.0,3.2,mat='wall')
    s.box(U0+0.040*Wd,U0+0.193*Wd,V0+0.860*Dp,V0+0.990*Dp,2.9000000000000004,3.2,mat='roof')
    s.box(U0+0.193*Wd,U0+0.347*Wd,V0+0.860*Dp,V0+0.990*Dp,2.9000000000000004,3.2,mat='roof')
    s.box(U0+0.347*Wd,U0+0.500*Wd,V0+0.860*Dp,V0+0.990*Dp,2.9000000000000004,3.2,mat='roof')
    s.box(U0+0.500*Wd,U0+0.653*Wd,V0+0.860*Dp,V0+0.990*Dp,2.9000000000000004,3.2,mat='roof')
    s.box(U0+0.653*Wd,U0+0.807*Wd,V0+0.860*Dp,V0+0.990*Dp,2.9000000000000004,3.2,mat='roof')
    s.box(U0+0.807*Wd,U0+0.960*Wd,V0+0.860*Dp,V0+0.990*Dp,2.9000000000000004,3.2,mat='roof')
    s.band(U0+0.040*Wd,U0+0.960*Wd,V0+0.860*Dp,V0+0.990*Dp,3.2,3.7,mat='wall',off=0.03)
    s.box(U0+0.040*Wd,U0+0.300*Wd,V0+0.040*Dp,V0+0.300*Dp,0.0,1.0,mat='trim')
    s.column(U0+0.105*Wd,V0+0.052*Dp,1.0,4.4,r=0.13)
    s.column(U0+0.235*Wd,V0+0.052*Dp,1.0,4.4,r=0.13)
    s.roof_shed_v(U0+0.040*Wd,U0+0.300*Wd,V0+0.040*Dp,V0+0.300*Dp,4.4,4.9,over=0.3)
    s.win(((U0+0.040*Wd,V0+0.300*Dp),(U0+0.040*Wd,V0+0.960*Dp)),0.16,1.7,2.2,4.6,'rect')
    s.win(((U0+0.040*Wd,V0+0.300*Dp),(U0+0.040*Wd,V0+0.960*Dp)),0.42,1.7,2.2,4.6,'rect')
    s.win(((U0+0.040*Wd,V0+0.300*Dp),(U0+0.040*Wd,V0+0.960*Dp)),0.72,1.7,2.2,4.6,'rect')
    s.win(((U0+0.040*Wd,V0+0.300*Dp),(U0+0.040*Wd,V0+0.960*Dp)),0.3,0.95,0.7,1.9,'rect')
    s.win(((U0+0.040*Wd,V0+0.300*Dp),(U0+0.040*Wd,V0+0.960*Dp)),0.65,0.95,0.7,1.9,'rect')
    s.win(((U0+0.140*Wd,V0+0.040*Dp),(U0+0.820*Wd,V0+0.040*Dp)),0.5,1.2,1.0,3.4,'door')
    s.win(((U0+0.140*Wd,V0+0.040*Dp),(U0+0.820*Wd,V0+0.040*Dp)),0.18,1.6,2.0,4.4,'rect')
    s.win(((U0+0.140*Wd,V0+0.040*Dp),(U0+0.820*Wd,V0+0.040*Dp)),0.82,1.6,2.0,4.4,'rect')
    s.win(((U0+0.960*Wd,V0+0.300*Dp),(U0+0.960*Wd,V0+0.960*Dp)),0.2,1.3,2.2,4.5,'rect')
    s.win(((U0+0.960*Wd,V0+0.300*Dp),(U0+0.960*Wd,V0+0.960*Dp)),0.55,1.3,2.2,4.5,'rect')
    s.win(((U0+0.960*Wd,V0+0.300*Dp),(U0+0.960*Wd,V0+0.960*Dp)),0.85,1.3,2.2,4.5,'rect')
    s.win(((U0+0.040*Wd,V0+0.960*Dp),(U0+0.960*Wd,V0+0.960*Dp)),0.3,1.1,2.2,4.4,'rect')
    s.win(((U0+0.040*Wd,V0+0.960*Dp),(U0+0.960*Wd,V0+0.960*Dp)),0.7,1.1,2.2,4.4,'rect')
    s.win(((U0+0.040*Wd,V0+0.860*Dp),(U0+0.040*Wd,V0+0.990*Dp)),0.5,2.7,0.15,2.7,'door')
    s.band(U0+0.040*Wd,U0+0.960*Wd,V0+0.300*Dp,V0+0.960*Dp,4.85,5.15,mat='accent',off=0.08)
    s.band(U0+0.040*Wd,U0+0.960*Wd,V0+0.300*Dp,V0+0.960*Dp,5.95,6.3,mat='trim',off=0.08)
    s.rail(((U0+0.040*Wd,V0+0.040*Dp),(U0+0.300*Wd,V0+0.040*Dp)),1.0,1.95,n=9)
    s.steps(((U0+0.140*Wd,V0+0.040*Dp),(U0+0.820*Wd,V0+0.040*Dp)),0.5,w=2.0,top=1.0,n=4)
    s.chimney(U0+0.900*Wd,V0+0.600*Dp,5.4,6.9,w=0.55)
    # stage5: angled SW projection/porch, raised basement, corner windows, bands, garage
    s.prism([(U0+0.040*Wd,V0+0.300*Dp),(U0+0.300*Wd,V0+0.300*Dp),(U0+0.300*Wd,V0+0.040*Dp),(U0+0.160*Wd,V0+0.040*Dp),(U0+0.040*Wd,V0+0.170*Dp)],1.0,4.4,mat='wall',cap='roof')
    s.win(((U0+0.040*Wd,V0+0.170*Dp),(U0+0.160*Wd,V0+0.040*Dp)),0.5,1.5,1.6,3.8,'rect')
    s.rail(((U0+0.040*Wd,V0+0.040*Dp),(U0+0.300*Wd,V0+0.040*Dp)),1.0,2.0,n=10)
    s.band(U0+0.040*Wd,U0+0.960*Wd,V0+0.300*Dp,V0+0.960*Dp,0.0,1.05,mat='accent',off=0.1)
    for _t in (0.18,0.42,0.66,0.88):
        s.win(((U0+0.040*Wd,V0+0.960*Dp),(U0+0.960*Wd,V0+0.960*Dp)),_t,0.95,0.25,0.9,'rect')
    for _u in (0.070,0.930):
        s.win(((U0+_u*Wd-0.8,V0+0.960*Dp),(U0+_u*Wd+0.8,V0+0.960*Dp)),0.5,1.35,2.3,4.5,'rect')
    s.band(U0+0.040*Wd,U0+0.960*Wd,V0+0.300*Dp,V0+0.960*Dp,3.55,3.9,mat='trim',off=0.11)
    s.win(((U0+0.040*Wd,V0+0.990*Dp),(U0+0.960*Wd,V0+0.990*Dp)),0.5,3.2,0.15,2.75,'door')
    s.box(U0+0.040*Wd,U0+0.960*Wd,V0+0.990*Dp,V0+0.990*Dp+0.35,3.2,3.55,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5-story over raised basement; parapet 6.3 from photo; Overture h 3.92 ML low.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
