#!/usr/bin/env python3
"""Hyrum First Ward Meetinghouse (290 S. Center St., Hyrum).
Evidence: Late Gothic Revival red-brick chapel painted off-white, four-foot stone foundation, square tower southeast corner jutting three feet entries south+east arched double doors, three high arched windows south centre larger, three west two east, three smaller arched tower windows south+east circular brick design above, louvered wooden steeple atop brick tower, decorative columns between windows stone+brick, high pitched roof lower smaller pitch south end, west entrance arched. Photos p.1 viewed (south+west, tower centre).
MATCH: Point-in-footprint, score 90.0, margin 64.5; accepted. Adjacent candidate 1 rejected (separate building east).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="80003891"; NAME='Hyrum First Ward Meetinghouse'; GERS="f9f9b318-3df5-4c94-8a48-ac9be1da4209"
ANG=0; EAVE=8.6; TOTAL=19.5
WALL=[0.86, 0.83, 0.76, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.8561685, 41.628122175)
FOOTPRINTS=[
 {'gersId': 'f9f9b318-3df5-4c94-8a48-ac9be1da4209', 'version': 2, 'outline': [[-111.8560964, 41.6280094], [-111.8560876, 41.6282316], [-111.8562406, 41.628235], [-111.8562494, 41.6280127], [-111.8560964, 41.6280094]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000004b0e8e48caf65bc0514aad9c62d04440b620a523caf65bc02928a0e469d044407aa05fa5ccf65bc0ed9925016ad044400e8e48caccf65bc080fc5bb862d044404b0e8e48caf65bc0514aad9c62d04440',-111.8561685,41.628122175)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.050*Wd,U0+0.950*Wd,V0+0.140*Dp,V0+0.980*Dp,0.0,8.6,mat='wall')
    s.roof_gable(U0+0.050*Wd,U0+0.950*Wd,V0+0.140*Dp,V0+0.980*Dp,8.6,13.6,axis='v',over=0.35)
    s.walls(U0+0.620*Wd,U0+0.990*Wd,V0+0.000*Dp,V0+0.300*Dp,0.0,14.5,mat='wall')
    s.box(U0+0.620*Wd,U0+0.682*Wd,V0+0.000*Dp,V0+0.300*Dp,14.2,14.5,mat='roof')
    s.box(U0+0.682*Wd,U0+0.743*Wd,V0+0.000*Dp,V0+0.300*Dp,14.2,14.5,mat='roof')
    s.box(U0+0.743*Wd,U0+0.805*Wd,V0+0.000*Dp,V0+0.300*Dp,14.2,14.5,mat='roof')
    s.box(U0+0.805*Wd,U0+0.867*Wd,V0+0.000*Dp,V0+0.300*Dp,14.2,14.5,mat='roof')
    s.box(U0+0.867*Wd,U0+0.928*Wd,V0+0.000*Dp,V0+0.300*Dp,14.2,14.5,mat='roof')
    s.box(U0+0.928*Wd,U0+0.990*Wd,V0+0.000*Dp,V0+0.300*Dp,14.2,14.5,mat='roof')
    s.band(U0+0.620*Wd,U0+0.990*Wd,V0+0.000*Dp,V0+0.300*Dp,14.5,15.1,mat='wall',off=0.03)
    s.cyl(U0+0.800*Wd,V0+0.150*Dp,2.3,14.5,17.2,mat='trim',seg=8)
    s.cone(U0+0.800*Wd,V0+0.150*Dp,2.71,17.2,19.5,seg=8)
    s.box(U0+0.050*Wd-0.5,U0+0.050*Wd+0.05,V0+0.308*Dp-0.275,V0+0.308*Dp+0.275,0.0,8.2,mat='wall')
    s.box(U0+0.050*Wd-0.5,U0+0.050*Wd+0.05,V0+0.560*Dp-0.275,V0+0.560*Dp+0.275,0.0,8.2,mat='wall')
    s.box(U0+0.050*Wd-0.5,U0+0.050*Wd+0.05,V0+0.812*Dp-0.275,V0+0.812*Dp+0.275,0.0,8.2,mat='wall')
    s.box(U0+0.950*Wd-0.05,U0+0.950*Wd+0.5,V0+0.518*Dp-0.275,V0+0.518*Dp+0.275,0.0,8.2,mat='wall')
    s.box(U0+0.950*Wd-0.05,U0+0.950*Wd+0.5,V0+0.812*Dp-0.275,V0+0.812*Dp+0.275,0.0,8.2,mat='wall')
    s.win(((U0+0.050*Wd,V0+0.140*Dp),(U0+0.950*Wd,V0+0.140*Dp)),0.2,1.6,2.6,7.8,'arch')
    s.win(((U0+0.050*Wd,V0+0.140*Dp),(U0+0.950*Wd,V0+0.140*Dp)),0.42,1.6,2.6,7.8,'arch')
    s.win(((U0+0.620*Wd,V0+0.000*Dp),(U0+0.990*Wd,V0+0.000*Dp)),0.5,1.9,0.7,4.4,'arch')
    s.win(((U0+0.990*Wd,V0+0.000*Dp),(U0+0.990*Wd,V0+0.300*Dp)),0.5,1.9,0.7,4.4,'arch')
    s.win(((U0+0.620*Wd,V0+0.000*Dp),(U0+0.990*Wd,V0+0.000*Dp)),0.28,0.8,10.2,13.2,'arch')
    s.win(((U0+0.620*Wd,V0+0.000*Dp),(U0+0.990*Wd,V0+0.000*Dp)),0.5,0.8,10.2,13.2,'arch')
    s.win(((U0+0.620*Wd,V0+0.000*Dp),(U0+0.990*Wd,V0+0.000*Dp)),0.72,0.8,10.2,13.2,'arch')
    s.win(((U0+0.990*Wd,V0+0.000*Dp),(U0+0.990*Wd,V0+0.300*Dp)),0.28,0.8,10.2,13.2,'arch')
    s.win(((U0+0.990*Wd,V0+0.000*Dp),(U0+0.990*Wd,V0+0.300*Dp)),0.5,0.8,10.2,13.2,'arch')
    s.win(((U0+0.990*Wd,V0+0.000*Dp),(U0+0.990*Wd,V0+0.300*Dp)),0.72,0.8,10.2,13.2,'arch')
    s.win(((U0+0.620*Wd,V0+0.000*Dp),(U0+0.990*Wd,V0+0.000*Dp)),0.5,1.1,13.5,14.4,'disc')
    s.win(((U0+0.050*Wd,V0+0.140*Dp),(U0+0.050*Wd,V0+0.980*Dp)),0.35,1.6,2.6,7.8,'arch')
    s.win(((U0+0.050*Wd,V0+0.140*Dp),(U0+0.050*Wd,V0+0.980*Dp)),0.62,1.6,2.6,7.8,'arch')
    s.win(((U0+0.050*Wd,V0+0.140*Dp),(U0+0.050*Wd,V0+0.980*Dp)),0.88,1.6,2.6,7.8,'arch')
    s.win(((U0+0.050*Wd,V0+0.140*Dp),(U0+0.050*Wd,V0+0.980*Dp)),0.12,1.7,0.7,4.2,'arch')
    s.win(((U0+0.950*Wd,V0+0.140*Dp),(U0+0.950*Wd,V0+0.980*Dp)),0.62,1.6,2.6,7.8,'arch')
    s.win(((U0+0.950*Wd,V0+0.140*Dp),(U0+0.950*Wd,V0+0.980*Dp)),0.9,1.6,2.6,7.8,'arch')
    s.win(((U0+0.050*Wd,V0+0.980*Dp),(U0+0.950*Wd,V0+0.980*Dp)),0.5,1.7,2.6,7.8,'arch')
    s.band(U0+0.050*Wd,U0+0.950*Wd,V0+0.140*Dp,V0+0.980*Dp,8.05,8.6,mat='trim',off=0.08)
    s.band(U0+0.620*Wd,U0+0.990*Wd,V0+0.000*Dp,V0+0.300*Dp,13.9,14.5,mat='trim',off=0.08)
    s.steps(((U0+0.620*Wd,V0+0.000*Dp),(U0+0.990*Wd,V0+0.000*Dp)),0.5,w=2.6,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Tower+steeple 19.5, eave 8.6/ridge 13.6 from photo; Overture h 3.98 ML low.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,wall_color_from_stage=1))
if __name__=="__main__":
    main()
