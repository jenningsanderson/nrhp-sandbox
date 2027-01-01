#!/usr/bin/env python3
"""Hendricks Confectionery Building (19 W. Main St., Richmond).
Evidence: c.1909 two-part commercial block brick, approx 18x72 ft, two stories with single-story rear extension, built-up flat roof, storefront plate glass + transoms, recessed entrances, upper windows, Neo-Classical/Victorian ornament, party walls adjoining blocks. Photos p.1 viewed (south facade). Trace merges adjoining commercial blocks; 18-ft-wide building modelled as strip within trace, remainder not filled.
MATCH: Point-in-footprint, score 90.0, margin 57.6; accepted with merged-trace flag.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="04001122"; NAME='Hendricks Confectionery Building'; GERS="33137aee-77a7-4a48-b923-3ef2cac0c9b1"
ANG=0; EAVE=8.4; TOTAL=9.2
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.80953448, 41.92235082)
FOOTPRINTS=[
 {'gersId': '33137aee-77a7-4a48-b923-3ef2cac0c9b1', 'version': 1, 'outline': [[-111.8094305, 41.9224937], [-111.8096847, 41.9224959], [-111.8096884, 41.922248], [-111.8094344, 41.9222458], [-111.8094344, 41.9222707], [-111.8094305, 41.9224937]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000a37895b5cdf35bc00d22084614f6444095a4c6dfd1f35bc0d8987c5814f64440d67c4befd1f35bc09566f3380cf644407910f1c5cdf35bc0caef7e260cf644407910f1c5cdf35bc08e475ff70cf64440a37895b5cdf35bc00d22084614f64440',-111.80953448,41.92235082)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.560*Wd,U0+0.830*Wd,V0+0.040*Dp,V0+0.700*Dp,0.0,8.4,mat='wall')
    s.box(U0+0.560*Wd,U0+0.605*Wd,V0+0.040*Dp,V0+0.700*Dp,8.1,8.4,mat='roof')
    s.box(U0+0.605*Wd,U0+0.650*Wd,V0+0.040*Dp,V0+0.700*Dp,8.1,8.4,mat='roof')
    s.box(U0+0.650*Wd,U0+0.695*Wd,V0+0.040*Dp,V0+0.700*Dp,8.1,8.4,mat='roof')
    s.box(U0+0.695*Wd,U0+0.740*Wd,V0+0.040*Dp,V0+0.700*Dp,8.1,8.4,mat='roof')
    s.box(U0+0.740*Wd,U0+0.785*Wd,V0+0.040*Dp,V0+0.700*Dp,8.1,8.4,mat='roof')
    s.box(U0+0.785*Wd,U0+0.830*Wd,V0+0.040*Dp,V0+0.700*Dp,8.1,8.4,mat='roof')
    s.band(U0+0.560*Wd,U0+0.830*Wd,V0+0.040*Dp,V0+0.700*Dp,8.4,9.2,mat='wall',off=0.03)
    s.walls(U0+0.560*Wd,U0+0.830*Wd,V0+0.700*Dp,V0+0.833*Dp,0.0,4.2,mat='wall')
    s.box(U0+0.560*Wd,U0+0.605*Wd,V0+0.700*Dp,V0+0.833*Dp,3.9000000000000004,4.2,mat='roof')
    s.box(U0+0.605*Wd,U0+0.650*Wd,V0+0.700*Dp,V0+0.833*Dp,3.9000000000000004,4.2,mat='roof')
    s.box(U0+0.650*Wd,U0+0.695*Wd,V0+0.700*Dp,V0+0.833*Dp,3.9000000000000004,4.2,mat='roof')
    s.box(U0+0.695*Wd,U0+0.740*Wd,V0+0.700*Dp,V0+0.833*Dp,3.9000000000000004,4.2,mat='roof')
    s.box(U0+0.740*Wd,U0+0.785*Wd,V0+0.700*Dp,V0+0.833*Dp,3.9000000000000004,4.2,mat='roof')
    s.box(U0+0.785*Wd,U0+0.830*Wd,V0+0.700*Dp,V0+0.833*Dp,3.9000000000000004,4.2,mat='roof')
    s.band(U0+0.560*Wd,U0+0.830*Wd,V0+0.700*Dp,V0+0.833*Dp,4.2,4.8,mat='wall',off=0.03)
    s.win(((U0+0.560*Wd,V0+0.040*Dp),(U0+0.830*Wd,V0+0.040*Dp)),0.2,1.25,0.7,3.9,'rect')
    s.win(((U0+0.560*Wd,V0+0.040*Dp),(U0+0.830*Wd,V0+0.040*Dp)),0.8,1.25,0.7,3.9,'rect')
    s.win(((U0+0.560*Wd,V0+0.040*Dp),(U0+0.830*Wd,V0+0.040*Dp)),0.5,1.05,0.2,3.4,'door')
    s.win(((U0+0.560*Wd,V0+0.040*Dp),(U0+0.830*Wd,V0+0.040*Dp)),0.2,1.15,5.0,7.6,'rect')
    s.win(((U0+0.560*Wd,V0+0.040*Dp),(U0+0.830*Wd,V0+0.040*Dp)),0.5,1.15,5.0,7.6,'rect')
    s.win(((U0+0.560*Wd,V0+0.040*Dp),(U0+0.830*Wd,V0+0.040*Dp)),0.8,1.15,5.0,7.6,'rect')
    s.win(((U0+0.560*Wd,V0+0.700*Dp),(U0+0.830*Wd,V0+0.700*Dp)),0.3,1.05,5.0,7.4,'rect')
    s.win(((U0+0.560*Wd,V0+0.700*Dp),(U0+0.830*Wd,V0+0.700*Dp)),0.7,1.05,5.0,7.4,'rect')
    s.win(((U0+0.560*Wd,V0+0.833*Dp),(U0+0.830*Wd,V0+0.833*Dp)),0.5,1.4,0.2,3.0,'door')
    s.band(U0+0.560*Wd,U0+0.830*Wd,V0+0.040*Dp,V0+0.700*Dp,4.3,4.75,mat='trim',off=0.08)
    s.band(U0+0.560*Wd,U0+0.830*Wd,V0+0.040*Dp,V0+0.700*Dp,8.0,8.55,mat='trim',off=0.08)
    s.win(((U0+0.560*Wd,V0+0.040*Dp),(U0+0.830*Wd,V0+0.040*Dp)),0.5,3.4,4.0,4.3,'rect',mat='trim')
    s.steps(((U0+0.560*Wd,V0+0.040*Dp),(U0+0.830*Wd,V0+0.040*Dp)),0.5,w=2.2,top=0.2,n=4)
    # stage5: plate-glass storefront+transoms, recessed entry, piers, step-down parapet
    for _t in (0.24,0.76):
        s.win(((U0+0.560*Wd,V0+0.040*Dp),(U0+0.830*Wd,V0+0.040*Dp)),_t,1.7,0.65,3.85,'rect')
        s.win(((U0+0.560*Wd,V0+0.040*Dp),(U0+0.830*Wd,V0+0.040*Dp)),_t,1.7,3.9,4.3,'rect',mat='trim')
    s.win(((U0+0.560*Wd,V0+0.040*Dp),(U0+0.830*Wd,V0+0.040*Dp)),0.5,1.25,0.15,3.6,'arch')
    for _u in (0.560,0.650,0.740,0.830):
        s.box(U0+_u*Wd-0.22,U0+_u*Wd+0.22,V0+0.040*Dp-0.42,V0+0.040*Dp+0.05,0.0,8.4,mat='wall')
        s.box(U0+_u*Wd-0.26,U0+_u*Wd+0.26,V0+0.040*Dp-0.46,V0+0.040*Dp+0.05,8.4,9.0,mat='trim')
    s.box(U0+0.620*Wd,U0+0.770*Wd,V0+0.040*Dp-0.3,V0+0.040*Dp+0.05,9.2,9.85,mat='wall')
    s.band(U0+0.560*Wd,U0+0.830*Wd,V0+0.040*Dp,V0+0.700*Dp,7.55,8.0,mat='accent',off=0.1)
    for _t in (0.2,0.5,0.8):
        s.win(((U0+0.560*Wd,V0+0.040*Dp),(U0+0.830*Wd,V0+0.040*Dp)),_t,1.3,4.95,7.7,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2-story commercial block; parapet 9.2 from photo (tallest storefront in Richmond); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
