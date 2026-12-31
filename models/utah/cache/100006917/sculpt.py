#!/usr/bin/env python3
"""Watterson, William, Jr., and Caroline, House (449 West 100 North, Logan).
Evidence: 1886/1889 1.5-story Victorian Eclectic/Eastlake double cross-wing H-plan red brick (now painted blue-grey) rubblestone foundation, parallel semi-octagonal gable-end wings south connected by hyphen, recessed shed-roof central front porch Tuscan columns, high-pitched roof gable ends front+rear both wings, pent roofs over bay windows, fish-scale shingle gable ends bargeboard ornament, three chimneys, rear shed addition. NPS Text/Photos undigitized (PNG placeholders, nomination coords erroneous); Utah SHPO nomination PDF text+photos used, inference labelled.
MATCH: No candidates: NRHP point (41.440152,-111.504724) is erroneous, ~45 km SE. Reassigned by address: geocode 449 W 100 N (41.7338,-111.84648) inside Overture footprint e612b3df (206 m2, 16.5x14.3 m, parcel width 52.16 ft convergence). Identity held (no candidate score).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="100006917"; NAME='Watterson, William, Jr., and Caroline, House'; GERS="e612b3df-9a8e-4da7-8c31-f37860087ad4"
ANG=0; EAVE=4.4; TOTAL=8.0
WALL=[0.62, 0.7, 0.72, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.846503475, 41.733822175)
FOOTPRINTS=[
 {'gersId': 'e612b3df-9a8e-4da7-8c31-f37860087ad4', 'version': 1, 'outline': [[-111.8464073, 41.7338808], [-111.8466015, 41.733879], [-111.8465996, 41.7337636], [-111.8464055, 41.7337653], [-111.8464073, 41.7338808]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000001f2686892bf65bc0c79459ceefdd4440a7cf0eb82ef65bc0501c40bfefdd4440a1b316b02ef65bc0647f34f7ebdd4440e469f9812bf65bc046387705ecdd44401f2686892bf65bc0c79459ceefdd4440',-111.846503475,41.733822175)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.040*Wd,U0+0.360*Wd,V0+0.060*Dp,V0+0.940*Dp,0.0,4.4,mat='wall')
    s.roof_gable(U0+0.040*Wd,U0+0.360*Wd,V0+0.060*Dp,V0+0.940*Dp,4.4,8.0,axis='v',over=0.35)
    s.walls(U0+0.640*Wd,U0+0.960*Wd,V0+0.120*Dp,V0+0.940*Dp,0.0,4.4,mat='wall')
    s.roof_gable(U0+0.640*Wd,U0+0.960*Wd,V0+0.120*Dp,V0+0.940*Dp,4.4,8.0,axis='v',over=0.35)
    s.walls(U0+0.360*Wd,U0+0.640*Wd,V0+0.300*Dp,V0+0.820*Dp,0.0,4.0,mat='wall')
    s.roof_gable(U0+0.360*Wd,U0+0.640*Wd,V0+0.300*Dp,V0+0.820*Dp,4.0,6.6,axis='u',over=0.35)
    s.cyl(U0+0.200*Wd,V0+0.050*Dp,2.5,0.6,4.3,mat='wall',seg=8)
    s.cyl(U0+0.800*Wd,V0+0.110*Dp,2.5,0.6,4.3,mat='wall',seg=8)
    s.box(U0+0.360*Wd,U0+0.640*Wd,V0+0.100*Dp,V0+0.320*Dp,0.0,0.65,mat='trim')
    s.column(U0+0.407*Wd,V0+0.112*Dp,0.65,3.4,r=0.13)
    s.column(U0+0.500*Wd,V0+0.112*Dp,0.65,3.4,r=0.13)
    s.column(U0+0.593*Wd,V0+0.112*Dp,0.65,3.4,r=0.13)
    s.roof_shed_v(U0+0.360*Wd,U0+0.640*Wd,V0+0.100*Dp,V0+0.320*Dp,3.4,4.0,over=0.3)
    s.win(((U0+0.040*Wd,V0+0.060*Dp),(U0+0.360*Wd,V0+0.060*Dp)),0.5,1.15,1.3,3.6,'rect')
    s.win(((U0+0.640*Wd,V0+0.120*Dp),(U0+0.960*Wd,V0+0.120*Dp)),0.5,1.15,1.3,3.6,'rect')
    s.win(((U0+0.040*Wd,V0+0.060*Dp),(U0+0.360*Wd,V0+0.060*Dp)),0.5,0.75,5.2,7.0,'rect')
    s.win(((U0+0.640*Wd,V0+0.120*Dp),(U0+0.960*Wd,V0+0.120*Dp)),0.5,0.75,5.2,7.0,'rect')
    s.win(((U0+0.360*Wd,V0+0.300*Dp),(U0+0.640*Wd,V0+0.300*Dp)),0.28,1.15,0.65,3.0,'door')
    s.win(((U0+0.360*Wd,V0+0.300*Dp),(U0+0.640*Wd,V0+0.300*Dp)),0.58,0.95,1.3,3.5,'rect')
    s.win(((U0+0.360*Wd,V0+0.300*Dp),(U0+0.640*Wd,V0+0.300*Dp)),0.85,0.95,1.3,3.5,'rect')
    s.win(((U0+0.040*Wd,V0+0.060*Dp),(U0+0.040*Wd,V0+0.940*Dp)),0.3,0.95,1.3,3.5,'rect')
    s.win(((U0+0.040*Wd,V0+0.060*Dp),(U0+0.040*Wd,V0+0.940*Dp)),0.75,0.95,1.3,3.5,'rect')
    s.win(((U0+0.960*Wd,V0+0.120*Dp),(U0+0.960*Wd,V0+0.940*Dp)),0.3,0.95,1.3,3.5,'rect')
    s.win(((U0+0.960*Wd,V0+0.120*Dp),(U0+0.960*Wd,V0+0.940*Dp)),0.75,0.95,1.3,3.5,'rect')
    s.win(((U0+0.040*Wd,V0+0.940*Dp),(U0+0.360*Wd,V0+0.940*Dp)),0.35,0.95,1.3,3.5,'rect')
    s.win(((U0+0.040*Wd,V0+0.940*Dp),(U0+0.360*Wd,V0+0.940*Dp)),0.7,0.95,1.3,3.5,'rect')
    s.win(((U0+0.640*Wd,V0+0.940*Dp),(U0+0.960*Wd,V0+0.940*Dp)),0.35,0.95,1.3,3.5,'rect')
    s.win(((U0+0.640*Wd,V0+0.940*Dp),(U0+0.960*Wd,V0+0.940*Dp)),0.7,0.95,1.3,3.5,'rect')
    s.band(U0+0.040*Wd,U0+0.360*Wd,V0+0.060*Dp,V0+0.940*Dp,4.1,4.4,mat='trim',off=0.08)
    s.band(U0+0.640*Wd,U0+0.960*Wd,V0+0.120*Dp,V0+0.940*Dp,4.1,4.4,mat='trim',off=0.08)
    s.steps(((U0+0.360*Wd,V0+0.300*Dp),(U0+0.640*Wd,V0+0.300*Dp)),0.28,w=1.9,top=0.65,n=4)
    s.chimney(U0+0.200*Wd,V0+0.620*Dp,6.0,8.6,w=0.65)
    s.chimney(U0+0.800*Wd,V0+0.620*Dp,6.0,8.6,w=0.65)
    s.chimney(U0+0.500*Wd,V0+0.850*Dp,4.2,7.4,w=0.6)
    # stage5: pent roofs over bays, fish-scale gable/bargeboard, Tuscan hyphen porch
    for _u,_v in ((0.200,0.050),(0.800,0.110)):
        s.cone(U0+_u*Wd,V0+_v*Dp,2.85,4.3,5.35,seg=8)
        s.cyl(U0+_u*Wd,V0+_v*Dp,2.58,3.95,4.3,mat='trim',seg=8)
    for _u in (0.200,0.800):
        s.win(((U0+(_u-0.16)*Wd,V0+0.060*Dp),(U0+(_u+0.16)*Wd,V0+0.060*Dp)),0.5,1.05,5.2,7.2,'disc',mat='trim')
        s.brackets(((U0+(_u-0.16)*Wd,V0+0.060*Dp),(U0+(_u+0.16)*Wd,V0+0.060*Dp)),4.35,n=7)
    for _u in (0.407,0.500,0.593):
        s.column(U0+_u*Wd,V0+0.112*Dp,0.65,3.4,r=0.19)
        s.box(U0+_u*Wd-0.24,U0+_u*Wd+0.24,V0+0.112*Dp-0.24,V0+0.112*Dp+0.24,3.1,3.4,mat='trim')
    s.box(U0+0.360*Wd,U0+0.640*Wd,V0+0.095*Dp,V0+0.135*Dp,3.4,3.72,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"1.5-story, 10'10 ceilings; eave 4.4/ridge 8.0 from SHPO photos; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
