#!/usr/bin/env python3
"""Smithfield Tabernacle--Youth Center (25 N. Main St., Smithfield).
Evidence: 1883-1902 Victorian Gothic buff-brick tabernacle rubble stone foundation, east primary facade large square central tower 3.5 stories flat roof (original steeple removed 1955) angled stepped buttresses, rosette window stone arch Ionic columns, carved banner, flanking bays Gothic-arched doorways + windows bricked with stone arches remaining, small square corner towers finials removed, stepped buttresses all elevations pitched stone infill, dentil cornice, steep gable roof, 1.5-story rear addition west gabled. Photos PDF undigitized; text only.
MATCH: Score 36.2, dist 3.8 m, margin 21.4; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="100000509"; NAME='Smithfield Tabernacle--Youth Center'; GERS="b4e56932-4111-49e1-b9ba-6206604c1241"
ANG=0; EAVE=9.0; TOTAL=15.5
WALL=[0.78, 0.68, 0.5, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.8342124375, 41.8373718125)
FOOTPRINTS=[
 {'gersId': 'b4e56932-4111-49e1-b9ba-6206604c1241', 'version': 3, 'outline': [[-111.8339513, 41.8373017], [-111.833947, 41.8374319], [-111.8342533, 41.8374375], [-111.8342671, 41.8374465], [-111.8343679, 41.8374486], [-111.8343734, 41.8373015], [-111.8342766, 41.8372995], [-111.8342629, 41.8373073], [-111.8339513, 41.8373017]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000003afd45755ff55bc04e31bdb32ceb44403ae63c635ff55bc04690eff730eb44402005f46764f55bc0d578e92631eb44403ea8d5a164f55bc028d3687231eb444043d59e4866f55bc05e8a068431eb4440c069b05f66f55bc025b20fb22ceb44405b34aec964f55bc084ba48a12ceb444008f1379064f55bc0dd19b7e22ceb44403afd45755ff55bc04e31bdb32ceb4440',-111.8342124375,41.8373718125)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.060*Wd,U0+0.760*Wd,V0+0.060*Dp,V0+0.940*Dp,0.0,9.0,mat='wall')
    s.roof_gable(U0+0.060*Wd,U0+0.760*Wd,V0+0.060*Dp,V0+0.940*Dp,9.0,13.0,axis='u',over=0.35)
    s.walls(U0+0.000*Wd,U0+0.100*Wd,V0+0.200*Dp,V0+0.800*Dp,0.0,5.2,mat='wall')
    s.roof_gable(U0+0.000*Wd,U0+0.100*Wd,V0+0.200*Dp,V0+0.800*Dp,5.2,8.0,axis='u',over=0.35)
    s.walls(U0+0.760*Wd,U0+0.970*Wd,V0+0.300*Dp,V0+0.700*Dp,0.0,15.5,mat='wall')
    s.box(U0+0.760*Wd,U0+0.795*Wd,V0+0.300*Dp,V0+0.700*Dp,15.2,15.5,mat='roof')
    s.box(U0+0.795*Wd,U0+0.830*Wd,V0+0.300*Dp,V0+0.700*Dp,15.2,15.5,mat='roof')
    s.box(U0+0.830*Wd,U0+0.865*Wd,V0+0.300*Dp,V0+0.700*Dp,15.2,15.5,mat='roof')
    s.box(U0+0.865*Wd,U0+0.900*Wd,V0+0.300*Dp,V0+0.700*Dp,15.2,15.5,mat='roof')
    s.box(U0+0.900*Wd,U0+0.935*Wd,V0+0.300*Dp,V0+0.700*Dp,15.2,15.5,mat='roof')
    s.box(U0+0.935*Wd,U0+0.970*Wd,V0+0.300*Dp,V0+0.700*Dp,15.2,15.5,mat='roof')
    s.band(U0+0.760*Wd,U0+0.970*Wd,V0+0.300*Dp,V0+0.700*Dp,15.5,16.0,mat='wall',off=0.03)
    s.walls(U0+0.760*Wd,U0+0.940*Wd,V0+0.020*Dp,V0+0.200*Dp,0.0,11.5,mat='wall')
    s.box(U0+0.760*Wd,U0+0.790*Wd,V0+0.020*Dp,V0+0.200*Dp,11.2,11.5,mat='roof')
    s.box(U0+0.790*Wd,U0+0.820*Wd,V0+0.020*Dp,V0+0.200*Dp,11.2,11.5,mat='roof')
    s.box(U0+0.820*Wd,U0+0.850*Wd,V0+0.020*Dp,V0+0.200*Dp,11.2,11.5,mat='roof')
    s.box(U0+0.850*Wd,U0+0.880*Wd,V0+0.020*Dp,V0+0.200*Dp,11.2,11.5,mat='roof')
    s.box(U0+0.880*Wd,U0+0.910*Wd,V0+0.020*Dp,V0+0.200*Dp,11.2,11.5,mat='roof')
    s.box(U0+0.910*Wd,U0+0.940*Wd,V0+0.020*Dp,V0+0.200*Dp,11.2,11.5,mat='roof')
    s.band(U0+0.760*Wd,U0+0.940*Wd,V0+0.020*Dp,V0+0.200*Dp,11.5,12.0,mat='wall',off=0.03)
    s.walls(U0+0.760*Wd,U0+0.940*Wd,V0+0.800*Dp,V0+0.980*Dp,0.0,11.5,mat='wall')
    s.box(U0+0.760*Wd,U0+0.790*Wd,V0+0.800*Dp,V0+0.980*Dp,11.2,11.5,mat='roof')
    s.box(U0+0.790*Wd,U0+0.820*Wd,V0+0.800*Dp,V0+0.980*Dp,11.2,11.5,mat='roof')
    s.box(U0+0.820*Wd,U0+0.850*Wd,V0+0.800*Dp,V0+0.980*Dp,11.2,11.5,mat='roof')
    s.box(U0+0.850*Wd,U0+0.880*Wd,V0+0.800*Dp,V0+0.980*Dp,11.2,11.5,mat='roof')
    s.box(U0+0.880*Wd,U0+0.910*Wd,V0+0.800*Dp,V0+0.980*Dp,11.2,11.5,mat='roof')
    s.box(U0+0.910*Wd,U0+0.940*Wd,V0+0.800*Dp,V0+0.980*Dp,11.2,11.5,mat='roof')
    s.band(U0+0.760*Wd,U0+0.940*Wd,V0+0.800*Dp,V0+0.980*Dp,11.5,12.0,mat='wall',off=0.03)
    s.box(U0+0.165*Wd-0.275,U0+0.165*Wd+0.275,V0+0.060*Dp-0.5,V0+0.060*Dp+0.05,0.0,8.6,mat='wall')
    s.box(U0+0.326*Wd-0.275,U0+0.326*Wd+0.275,V0+0.060*Dp-0.5,V0+0.060*Dp+0.05,0.0,8.6,mat='wall')
    s.box(U0+0.494*Wd-0.275,U0+0.494*Wd+0.275,V0+0.060*Dp-0.5,V0+0.060*Dp+0.05,0.0,8.6,mat='wall')
    s.box(U0+0.662*Wd-0.275,U0+0.662*Wd+0.275,V0+0.060*Dp-0.5,V0+0.060*Dp+0.05,0.0,8.6,mat='wall')
    s.box(U0+0.165*Wd-0.275,U0+0.165*Wd+0.275,V0+0.940*Dp-0.05,V0+0.940*Dp+0.5,0.0,8.6,mat='wall')
    s.box(U0+0.326*Wd-0.275,U0+0.326*Wd+0.275,V0+0.940*Dp-0.05,V0+0.940*Dp+0.5,0.0,8.6,mat='wall')
    s.box(U0+0.494*Wd-0.275,U0+0.494*Wd+0.275,V0+0.940*Dp-0.05,V0+0.940*Dp+0.5,0.0,8.6,mat='wall')
    s.box(U0+0.662*Wd-0.275,U0+0.662*Wd+0.275,V0+0.940*Dp-0.05,V0+0.940*Dp+0.5,0.0,8.6,mat='wall')
    s.win(((U0+0.970*Wd,V0+0.300*Dp),(U0+0.970*Wd,V0+0.700*Dp)),0.5,2.0,5.5,10.5,'gothic')
    s.win(((U0+0.970*Wd,V0+0.300*Dp),(U0+0.970*Wd,V0+0.700*Dp)),0.5,1.5,11.3,13.3,'disc')
    s.win(((U0+0.970*Wd,V0+0.300*Dp),(U0+0.970*Wd,V0+0.700*Dp)),0.5,1.0,13.9,15.0,'disc')
    s.win(((U0+0.760*Wd,V0+0.060*Dp),(U0+0.760*Wd,V0+0.940*Dp)),0.14,1.7,0.6,4.6,'gothic')
    s.win(((U0+0.760*Wd,V0+0.060*Dp),(U0+0.760*Wd,V0+0.940*Dp)),0.86,1.7,0.6,4.6,'gothic')
    s.win(((U0+0.760*Wd,V0+0.060*Dp),(U0+0.760*Wd,V0+0.940*Dp)),0.14,1.5,5.4,8.6,'gothic')
    s.win(((U0+0.760*Wd,V0+0.060*Dp),(U0+0.760*Wd,V0+0.940*Dp)),0.86,1.5,5.4,8.6,'gothic')
    s.win(((U0+0.060*Wd,V0+0.060*Dp),(U0+0.760*Wd,V0+0.060*Dp)),0.26,1.6,2.2,7.8,'gothic')
    s.win(((U0+0.060*Wd,V0+0.060*Dp),(U0+0.760*Wd,V0+0.060*Dp)),0.5,1.6,2.2,7.8,'gothic')
    s.win(((U0+0.060*Wd,V0+0.060*Dp),(U0+0.760*Wd,V0+0.060*Dp)),0.74,1.6,2.2,7.8,'gothic')
    s.win(((U0+0.060*Wd,V0+0.940*Dp),(U0+0.760*Wd,V0+0.940*Dp)),0.26,1.6,2.2,7.8,'gothic')
    s.win(((U0+0.060*Wd,V0+0.940*Dp),(U0+0.760*Wd,V0+0.940*Dp)),0.5,1.6,2.2,7.8,'gothic')
    s.win(((U0+0.060*Wd,V0+0.940*Dp),(U0+0.760*Wd,V0+0.940*Dp)),0.74,1.6,2.2,7.8,'gothic')
    s.win(((U0+0.000*Wd,V0+0.200*Dp),(U0+0.000*Wd,V0+0.800*Dp)),0.3,1.1,1.4,3.8,'rect')
    s.win(((U0+0.000*Wd,V0+0.200*Dp),(U0+0.000*Wd,V0+0.800*Dp)),0.7,1.1,1.4,3.8,'rect')
    s.band(U0+0.760*Wd,U0+0.970*Wd,V0+0.300*Dp,V0+0.700*Dp,10.9,11.3,mat='trim',off=0.08)
    s.band(U0+0.760*Wd,U0+0.970*Wd,V0+0.300*Dp,V0+0.700*Dp,15.0,15.5,mat='trim',off=0.08)
    s.band(U0+0.060*Wd,U0+0.760*Wd,V0+0.060*Dp,V0+0.940*Dp,8.55,9.0,mat='trim',off=0.08)
    s.steps(((U0+0.760*Wd,V0+0.060*Dp),(U0+0.760*Wd,V0+0.940*Dp)),0.14,w=2.4,top=0.6,n=4)
    s.steps(((U0+0.760*Wd,V0+0.060*Dp),(U0+0.760*Wd,V0+0.940*Dp)),0.86,w=2.4,top=0.6,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Tower 3.5 stories flat top 15.5, eave 9.0/ridge 13.0 inferred; Overture h 6.14 ML low. Photos undigitized.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,wall_color_from_stage=1))
if __name__=="__main__":
    main()
