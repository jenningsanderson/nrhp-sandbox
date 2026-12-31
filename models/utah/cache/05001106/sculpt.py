#!/usr/bin/env python3
"""McMurdie--White Farmstead (395 W. 9000 S., Paradise).
Evidence: Farmstead with 16 contributing buildings: creamery 1895 measures 34x90 ft simple gable ridgeline N-S stone foundation, concrete garage 34x40 ft attached south end, dairy (upper) barn + silo, frame house non-contributing remodelled. Photos p.1 viewed (dairy barn gable + silo right). Merged 959 m2 trace not filled; creamery + barn + silo masses modelled within trace, identity held (multi-resource).
MATCH: Score 55.4, dist 14.6 m, polygon-overlap 1.00, margin 25.4; accepted as farmstead cluster trace, identity held, merged-trace flag.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="05001106"; NAME='McMurdie--White Farmstead'; GERS="00687788-9c0d-4776-98be-c53b1174c785"
ANG=0; EAVE=7.5; TOTAL=15.2
WALL=[0.46, 0.35, 0.25, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='clapboard'
ANCHOR=(-111.84696153, 41.56993831)
FOOTPRINTS=[
 {'gersId': '00687788-9c0d-4776-98be-c53b1174c785', 'version': 5, 'outline': [[-111.8469079, 41.5697541], [-111.8466549, 41.5697861], [-111.8467298, 41.5701142], [-111.8470738, 41.5700701], [-111.8470558, 41.5699941], [-111.8471188, 41.5699861], [-111.8471058, 41.5699291], [-111.8470178, 41.5699411], [-111.8470078, 41.5699001], [-111.8469429, 41.5699081], [-111.8469079, 41.5697541]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b000000574e31bd33f65bc08621cdb3edc84440e29f08982ff65bc0929b3cc0eec844401de32fd230f65bc01bfe8980f9c844401a13077536f65bc0b7f6990ef8c84440c7b8872936f65bc0dc341191f5c84440ea74c53137f65bc05956f54df5c844401fd03efb36f65bc0f5c4ce6ff3c844405088258a35f65bc0b99278d4f3c844403e1d346035f65bc05abe897cf2c844401545fe4f34f65bc0dd9ca5bff2c84440574e31bd33f65bc08621cdb3edc84440',-111.84696153,41.56993831)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.080*Wd,U0+0.360*Wd,V0+0.160*Dp,V0+0.850*Dp,0.0,5.2,mat='wall')
    s.roof_gable(U0+0.080*Wd,U0+0.360*Wd,V0+0.160*Dp,V0+0.850*Dp,5.2,8.2,axis='v',over=0.35)
    s.walls(U0+0.080*Wd,U0+0.360*Wd,V0+0.000*Dp,V0+0.140*Dp,0.0,3.6,mat='wall')
    s.roof_gable(U0+0.080*Wd,U0+0.360*Wd,V0+0.000*Dp,V0+0.140*Dp,3.6,5.2,axis='v',over=0.35)
    s.walls(U0+0.480*Wd,U0+0.860*Wd,V0+0.180*Dp,V0+0.820*Dp,0.0,7.5,mat='wall')
    s.roof_gable(U0+0.480*Wd,U0+0.860*Wd,V0+0.180*Dp,V0+0.820*Dp,7.5,11.0,axis='u',over=0.35)
    s.cyl(U0+0.900*Wd,V0+0.620*Dp,2.3,0.0,13.6,mat='trim',seg=14)
    s.cone(U0+0.900*Wd,V0+0.620*Dp,2.7,13.6,15.2,seg=14)
    s.win(((U0+0.360*Wd,V0+0.160*Dp),(U0+0.360*Wd,V0+0.850*Dp)),0.15,1.05,1.6,3.8,'rect')
    s.win(((U0+0.360*Wd,V0+0.160*Dp),(U0+0.360*Wd,V0+0.850*Dp)),0.35,1.05,1.6,3.8,'rect')
    s.win(((U0+0.360*Wd,V0+0.160*Dp),(U0+0.360*Wd,V0+0.850*Dp)),0.55,1.05,1.6,3.8,'rect')
    s.win(((U0+0.360*Wd,V0+0.160*Dp),(U0+0.360*Wd,V0+0.850*Dp)),0.75,1.05,1.6,3.8,'rect')
    s.win(((U0+0.360*Wd,V0+0.160*Dp),(U0+0.360*Wd,V0+0.850*Dp)),0.9,1.05,1.6,3.8,'rect')
    s.win(((U0+0.080*Wd,V0+0.160*Dp),(U0+0.080*Wd,V0+0.850*Dp)),0.2,1.05,1.6,3.8,'rect')
    s.win(((U0+0.080*Wd,V0+0.160*Dp),(U0+0.080*Wd,V0+0.850*Dp)),0.5,1.05,1.6,3.8,'rect')
    s.win(((U0+0.080*Wd,V0+0.160*Dp),(U0+0.080*Wd,V0+0.850*Dp)),0.8,1.05,1.6,3.8,'rect')
    s.win(((U0+0.080*Wd,V0+0.160*Dp),(U0+0.360*Wd,V0+0.160*Dp)),0.5,2.2,0.2,3.4,'door')
    s.win(((U0+0.480*Wd,V0+0.180*Dp),(U0+0.480*Wd,V0+0.820*Dp)),0.5,3.2,0.2,4.6,'door')
    s.win(((U0+0.480*Wd,V0+0.180*Dp),(U0+0.480*Wd,V0+0.820*Dp)),0.2,1.0,2.0,4.2,'rect')
    s.win(((U0+0.480*Wd,V0+0.180*Dp),(U0+0.480*Wd,V0+0.820*Dp)),0.8,1.0,2.0,4.2,'rect')
    s.win(((U0+0.480*Wd,V0+0.180*Dp),(U0+0.480*Wd,V0+0.820*Dp)),0.35,0.85,6.2,8.4,'rect')
    s.win(((U0+0.480*Wd,V0+0.180*Dp),(U0+0.480*Wd,V0+0.820*Dp)),0.5,0.85,6.2,8.4,'rect')
    s.win(((U0+0.480*Wd,V0+0.180*Dp),(U0+0.480*Wd,V0+0.820*Dp)),0.65,0.85,6.2,8.4,'rect')
    s.win(((U0+0.480*Wd,V0+0.180*Dp),(U0+0.860*Wd,V0+0.180*Dp)),0.2,0.95,2.0,4.2,'rect')
    s.win(((U0+0.480*Wd,V0+0.180*Dp),(U0+0.860*Wd,V0+0.180*Dp)),0.45,0.95,2.0,4.2,'rect')
    s.win(((U0+0.480*Wd,V0+0.180*Dp),(U0+0.860*Wd,V0+0.180*Dp)),0.7,0.95,2.0,4.2,'rect')
    s.win(((U0+0.480*Wd,V0+0.180*Dp),(U0+0.860*Wd,V0+0.180*Dp)),0.9,0.95,2.0,4.2,'rect')
    s.win(((U0+0.480*Wd,V0+0.820*Dp),(U0+0.860*Wd,V0+0.820*Dp)),0.2,0.95,2.0,4.2,'rect')
    s.win(((U0+0.480*Wd,V0+0.820*Dp),(U0+0.860*Wd,V0+0.820*Dp)),0.45,0.95,2.0,4.2,'rect')
    s.win(((U0+0.480*Wd,V0+0.820*Dp),(U0+0.860*Wd,V0+0.820*Dp)),0.7,0.95,2.0,4.2,'rect')
    s.win(((U0+0.480*Wd,V0+0.820*Dp),(U0+0.860*Wd,V0+0.820*Dp)),0.9,0.95,2.0,4.2,'rect')
    s.win(((U0+0.860*Wd,V0+0.180*Dp),(U0+0.860*Wd,V0+0.820*Dp)),0.3,1.0,2.0,4.2,'rect')
    s.win(((U0+0.860*Wd,V0+0.180*Dp),(U0+0.860*Wd,V0+0.820*Dp)),0.7,1.0,2.0,4.2,'rect')
    s.band(U0+0.480*Wd,U0+0.860*Wd,V0+0.180*Dp,V0+0.820*Dp,7.1,7.5,mat='trim',off=0.08)
    s.chimney(U0+0.220*Wd,V0+0.500*Dp,7.4,9.0,w=0.7)
    # stage5: creamery 34x90ft, concrete garage, dairy barn openings, full-height silo bands
    s.band(U0+0.080*Wd,U0+0.360*Wd,V0+0.000*Dp,V0+0.140*Dp,0.0,3.6,mat='trim',off=0.09)
    s.win(((U0+0.080*Wd,V0+0.000*Dp),(U0+0.360*Wd,V0+0.000*Dp)),0.5,3.4,0.15,3.1,'door')
    s.win(((U0+0.480*Wd,V0+0.180*Dp),(U0+0.860*Wd,V0+0.180*Dp)),0.5,4.2,0.15,5.2,'door')
    s.box(U0+0.670*Wd-2.2,U0+0.670*Wd+2.2,V0+0.180*Dp-0.22,V0+0.180*Dp-0.05,5.2,5.55,mat='trim')
    for _t in (0.18,0.38,0.62,0.82):
        s.win(((U0+0.480*Wd,V0+0.180*Dp),(U0+0.860*Wd,V0+0.180*Dp)),_t,1.25,5.9,7.3,'rect')
        s.win(((U0+0.480*Wd,V0+0.820*Dp),(U0+0.860*Wd,V0+0.820*Dp)),_t,1.25,1.6,4.6,'rect')
    s.roof_gable(U0+0.560*Wd,U0+0.780*Wd,V0+0.180*Dp,V0+0.820*Dp,9.6,11.6,axis='u',over=0.3)
    for _h in (3.4,6.8,10.2):
        s.cyl(U0+0.900*Wd,V0+0.620*Dp,2.38,_h,_h+0.28,mat='accent',seg=14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Barn eave 7.5/ridge 11.0, silo 12.5 from photo; Overture h 3.88 ML low for merged trace.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
