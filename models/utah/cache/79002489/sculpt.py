#!/usr/bin/env python3
"""Logan LDS Sixth Ward Church (395 S. Main St., Logan).
Evidence: 1907/1910 Gothic cream-brick/concrete chapel rectangular 45x114 ft lateral wing west side, corner lot two facades street, front gable engaged tower four corner spires + four shorter spires above centre each facade (Salt Lake Temple-like), large Gothic windows between stepped buttresses, pinnacles front corner buttresses 45-degree. Photos p.1 viewed (south facade, tower right/east).
MATCH: Point-in-footprint, score 90.0, margin 89.9; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="79002489"; NAME='Logan LDS Sixth Ward Church'; GERS="81cd8e20-cb97-4a8e-8b14-bf1045488660"
ANG=0; EAVE=10.5; TOTAL=23.6
WALL=[0.78, 0.68, 0.5, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.83584065000001, 41.724315616666665)
FOOTPRINTS=[
 {'gersId': '81cd8e20-cb97-4a8e-8b14-bf1045488660', 'version': 1, 'outline': [[-111.8360868, 41.7244107], [-111.8360887, 41.7241958], [-111.8355227, 41.724193], [-111.8355213, 41.7243412], [-111.8359125, 41.7243432], [-111.8359119, 41.7244098], [-111.8360868, 41.7244107]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000700000082a7357282f55bc0adaf647db9dc444088c32d7a82f55bc04573ae72b2dc444033e4333479f55bc0fe7e315bb2dc444021a7542e79f55bc09c926236b7dc4440547424977ff55bc03d8a2947b7dc44409535a0947ff55bc071f3d775b9dc444082a7357282f55bc0adaf647db9dc4440',-111.83584065000001,41.724315616666665)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.040*Wd,U0+0.800*Wd,V0+0.216*Dp,V0+0.784*Dp,0.0,10.5,mat='wall')
    s.roof_gable(U0+0.040*Wd,U0+0.800*Wd,V0+0.216*Dp,V0+0.784*Dp,10.5,15.5,axis='u',over=0.35)
    s.walls(U0+0.040*Wd,U0+0.300*Wd,V0+0.780*Dp,V0+0.990*Dp,0.0,7.5,mat='wall')
    s.roof_gable(U0+0.040*Wd,U0+0.300*Wd,V0+0.780*Dp,V0+0.990*Dp,7.5,11.0,axis='u',over=0.35)
    s.walls(U0+0.800*Wd,U0+0.970*Wd,V0+0.260*Dp,V0+0.740*Dp,0.0,17.5,mat='wall')
    s.box(U0+0.800*Wd,U0+0.828*Wd,V0+0.260*Dp,V0+0.740*Dp,17.2,17.5,mat='roof')
    s.box(U0+0.828*Wd,U0+0.857*Wd,V0+0.260*Dp,V0+0.740*Dp,17.2,17.5,mat='roof')
    s.box(U0+0.857*Wd,U0+0.885*Wd,V0+0.260*Dp,V0+0.740*Dp,17.2,17.5,mat='roof')
    s.box(U0+0.885*Wd,U0+0.913*Wd,V0+0.260*Dp,V0+0.740*Dp,17.2,17.5,mat='roof')
    s.box(U0+0.913*Wd,U0+0.942*Wd,V0+0.260*Dp,V0+0.740*Dp,17.2,17.5,mat='roof')
    s.box(U0+0.942*Wd,U0+0.970*Wd,V0+0.260*Dp,V0+0.740*Dp,17.2,17.5,mat='roof')
    s.band(U0+0.800*Wd,U0+0.970*Wd,V0+0.260*Dp,V0+0.740*Dp,17.5,18.1,mat='wall',off=0.03)
    s.cyl(U0+0.815*Wd,V0+0.290*Dp,1.1,17.5,20.9,mat='trim',seg=6)
    s.cone(U0+0.815*Wd,V0+0.290*Dp,1.3,20.9,23.6,seg=6)
    s.cyl(U0+0.815*Wd,V0+0.710*Dp,1.1,17.5,20.9,mat='trim',seg=6)
    s.cone(U0+0.815*Wd,V0+0.710*Dp,1.3,20.9,23.6,seg=6)
    s.cyl(U0+0.955*Wd,V0+0.290*Dp,1.1,17.5,20.9,mat='trim',seg=6)
    s.cone(U0+0.955*Wd,V0+0.290*Dp,1.3,20.9,23.6,seg=6)
    s.cyl(U0+0.955*Wd,V0+0.710*Dp,1.1,17.5,20.9,mat='trim',seg=6)
    s.cone(U0+0.955*Wd,V0+0.710*Dp,1.3,20.9,23.6,seg=6)
    s.cyl(U0+0.885*Wd,V0+0.270*Dp,0.6,17.5,19.6,mat='trim',seg=6)
    s.cone(U0+0.885*Wd,V0+0.270*Dp,0.71,19.6,21.2,seg=6)
    s.cyl(U0+0.885*Wd,V0+0.730*Dp,0.6,17.5,19.6,mat='trim',seg=6)
    s.cone(U0+0.885*Wd,V0+0.730*Dp,0.71,19.6,21.2,seg=6)
    s.box(U0+0.146*Wd-0.275,U0+0.146*Wd+0.275,V0+0.216*Dp-0.5,V0+0.216*Dp+0.05,0.0,10.0,mat='wall')
    s.box(U0+0.283*Wd-0.275,U0+0.283*Wd+0.275,V0+0.216*Dp-0.5,V0+0.216*Dp+0.05,0.0,10.0,mat='wall')
    s.box(U0+0.420*Wd-0.275,U0+0.420*Wd+0.275,V0+0.216*Dp-0.5,V0+0.216*Dp+0.05,0.0,10.0,mat='wall')
    s.box(U0+0.557*Wd-0.275,U0+0.557*Wd+0.275,V0+0.216*Dp-0.5,V0+0.216*Dp+0.05,0.0,10.0,mat='wall')
    s.box(U0+0.694*Wd-0.275,U0+0.694*Wd+0.275,V0+0.216*Dp-0.5,V0+0.216*Dp+0.05,0.0,10.0,mat='wall')
    s.box(U0+0.146*Wd-0.275,U0+0.146*Wd+0.275,V0+0.784*Dp-0.05,V0+0.784*Dp+0.5,0.0,10.0,mat='wall')
    s.box(U0+0.283*Wd-0.275,U0+0.283*Wd+0.275,V0+0.784*Dp-0.05,V0+0.784*Dp+0.5,0.0,10.0,mat='wall')
    s.box(U0+0.420*Wd-0.275,U0+0.420*Wd+0.275,V0+0.784*Dp-0.05,V0+0.784*Dp+0.5,0.0,10.0,mat='wall')
    s.box(U0+0.557*Wd-0.275,U0+0.557*Wd+0.275,V0+0.784*Dp-0.05,V0+0.784*Dp+0.5,0.0,10.0,mat='wall')
    s.box(U0+0.694*Wd-0.275,U0+0.694*Wd+0.275,V0+0.784*Dp-0.05,V0+0.784*Dp+0.5,0.0,10.0,mat='wall')
    s.win(((U0+0.040*Wd,V0+0.216*Dp),(U0+0.800*Wd,V0+0.216*Dp)),0.23,1.8,2.6,9.2,'gothic')
    s.win(((U0+0.040*Wd,V0+0.216*Dp),(U0+0.800*Wd,V0+0.216*Dp)),0.41,1.8,2.6,9.2,'gothic')
    s.win(((U0+0.040*Wd,V0+0.216*Dp),(U0+0.800*Wd,V0+0.216*Dp)),0.59,1.8,2.6,9.2,'gothic')
    s.win(((U0+0.040*Wd,V0+0.216*Dp),(U0+0.800*Wd,V0+0.216*Dp)),0.77,1.8,2.6,9.2,'gothic')
    s.win(((U0+0.040*Wd,V0+0.784*Dp),(U0+0.800*Wd,V0+0.784*Dp)),0.23,1.8,2.6,9.2,'gothic')
    s.win(((U0+0.040*Wd,V0+0.784*Dp),(U0+0.800*Wd,V0+0.784*Dp)),0.41,1.8,2.6,9.2,'gothic')
    s.win(((U0+0.040*Wd,V0+0.784*Dp),(U0+0.800*Wd,V0+0.784*Dp)),0.59,1.8,2.6,9.2,'gothic')
    s.win(((U0+0.040*Wd,V0+0.784*Dp),(U0+0.800*Wd,V0+0.784*Dp)),0.77,1.8,2.6,9.2,'gothic')
    s.win(((U0+0.970*Wd,V0+0.260*Dp),(U0+0.970*Wd,V0+0.740*Dp)),0.5,2.2,0.6,5.6,'gothic')
    s.win(((U0+0.970*Wd,V0+0.260*Dp),(U0+0.970*Wd,V0+0.740*Dp)),0.5,1.9,8.0,15.5,'gothic')
    s.win(((U0+0.800*Wd,V0+0.260*Dp),(U0+0.970*Wd,V0+0.260*Dp)),0.5,1.6,8.0,15.5,'gothic')
    s.win(((U0+0.800*Wd,V0+0.740*Dp),(U0+0.970*Wd,V0+0.740*Dp)),0.5,1.6,8.0,15.5,'gothic')
    s.win(((U0+0.040*Wd,V0+0.216*Dp),(U0+0.040*Wd,V0+0.784*Dp)),0.5,1.8,2.6,9.2,'gothic')
    s.band(U0+0.040*Wd,U0+0.800*Wd,V0+0.216*Dp,V0+0.784*Dp,9.9,10.5,mat='trim',off=0.08)
    s.band(U0+0.800*Wd,U0+0.970*Wd,V0+0.260*Dp,V0+0.740*Dp,16.7,17.5,mat='trim',off=0.08)
    s.steps(((U0+0.970*Wd,V0+0.260*Dp),(U0+0.970*Wd,V0+0.740*Dp)),0.5,w=3.0,top=0.6,n=4)
    # stage5: facade spires, stepped buttresses, large Gothic windows
    for _v in (0.380,0.620):
        s.cyl(U0+0.965*Wd,V0+_v*Dp,0.8,17.5,20.2,mat='trim',seg=6)
        s.cone(U0+0.965*Wd,V0+_v*Dp,0.95,20.2,22.4,seg=6)
    for _u in (0.215,0.352,0.488,0.625):
        for _v,_d in ((0.216,-1),(0.784,1)):
            s.box(U0+_u*Wd-0.42,U0+_u*Wd+0.42,V0+_v*Dp+_d*0.55-0.3,V0+_v*Dp+_d*0.55+0.3,5.5,10.0,mat='wall')
            s.win(((U0+(_u-0.065)*Wd,V0+_v*Dp+_d*0.58),(U0+(_u+0.065)*Wd,V0+_v*Dp+_d*0.58)),0.5,2.4,2.0,9.4,'gothic')
    s.win(((U0+0.970*Wd,V0+0.260*Dp),(U0+0.970*Wd,V0+0.740*Dp)),0.5,3.0,3.0,15.5,'gothic')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Chapel eave 10.5/ridge 15.5 tower spires 22.0 from photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
