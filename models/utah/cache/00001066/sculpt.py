#!/usr/bin/env python3
"""Whittier School (280 North 400 East, Logan).
Evidence: 1908 two-story brick/stone foursquare school facing west, pyramidal hipped roof with gablet on three elevations, large round-arched recessed entry + Palladian window centre west, two levels paired windows each side, belt course, stone sills, paneled chimneys flanking pediment/gablets, wide eaves/fascia. Photos p.1 viewed (SW view). East portion of trace modelled as lower wing (inference).
MATCH: Named candidate 'Whittier Community Center', point-in-footprint, score 103.8, margin 103.8; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="00001066"; NAME='Whittier School'; GERS="af12ae97-d370-4771-a9be-4c745868efde"
ANG=0; EAVE=8.6; TOTAL=14.4
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.82390174, 41.73658102)
FOOTPRINTS=[
 {'gersId': 'af12ae97-d370-4771-a9be-4c745868efde', 'version': 2, 'outline': [[-111.8242562, 41.7366807], [-111.8242582, 41.7364591], [-111.8238475, 41.736457], [-111.823847, 41.7365046], [-111.8237922, 41.7365044], [-111.8237918, 41.7365464], [-111.8236393, 41.7365456], [-111.8236377, 41.7367157], [-111.8239736, 41.7367174], [-111.8239739, 41.7366793], [-111.8242562, 41.7366807]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b0000009da1139dc0f45bc0150c9d8d4bde44406e1d77a5c0f45bc0b9abb24a44de44400c59ddeab9f45bc084f4143944de4440187ac4e8b9f45bc0422d61c845de4440cb6ceb02b9f45bc018aeb3c645de4440a1ed3d01b9f45bc047fe052747de4440d24c9c81b6f45bc0a001502047de44402c50e67ab6f45bc091f936b34cde44401d31c4fbbbf45bc074b279c14cde44407c5006fdbbf45bc0f191de814bde44409da1139dc0f45bc0150c9d8d4bde4440',-111.82390174,41.73658102)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.020*Wd,U0+0.660*Wd,V0+0.030*Dp,V0+0.820*Dp,0.0,8.6,mat='wall')
    s.pyramid(U0+0.340*Wd,V0+0.425*Dp,0.325*Wd,0.405*Dp,8.6,14.4)  # stage5 pyramidal foursquare roof
    s.walls(U0+0.680*Wd,U0+0.980*Wd,V0+0.250*Dp,V0+0.860*Dp,0.0,6.0,mat='wall')
    s.roof_hip(U0+0.680*Wd,U0+0.980*Wd,V0+0.250*Dp,V0+0.860*Dp,6.0,8.8,inset=5.0,over=0.35)
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.020*Wd,V0+0.820*Dp)),0.5,3.6,0.4,4.7,'arch')
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.020*Wd,V0+0.820*Dp)),0.5,3.2,4.95,8.3,'arch')
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.020*Wd,V0+0.820*Dp)),0.14,1.1,1.6,4.4,'arch')
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.020*Wd,V0+0.820*Dp)),0.26,1.1,1.6,4.4,'arch')
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.020*Wd,V0+0.820*Dp)),0.74,1.1,1.6,4.4,'arch')
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.020*Wd,V0+0.820*Dp)),0.86,1.1,1.6,4.4,'arch')
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.020*Wd,V0+0.820*Dp)),0.14,1.1,5.2,8.0,'arch')
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.020*Wd,V0+0.820*Dp)),0.26,1.1,5.2,8.0,'arch')
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.020*Wd,V0+0.820*Dp)),0.74,1.1,5.2,8.0,'arch')
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.020*Wd,V0+0.820*Dp)),0.86,1.1,5.2,8.0,'arch')
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.660*Wd,V0+0.030*Dp)),0.16,1.1,1.6,4.4,'rect')
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.660*Wd,V0+0.030*Dp)),0.3,1.1,1.6,4.4,'rect')
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.660*Wd,V0+0.030*Dp)),0.7,1.1,1.6,4.4,'rect')
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.660*Wd,V0+0.030*Dp)),0.84,1.1,1.6,4.4,'rect')
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.660*Wd,V0+0.030*Dp)),0.16,1.1,5.2,8.0,'arch')
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.660*Wd,V0+0.030*Dp)),0.3,1.1,5.2,8.0,'arch')
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.660*Wd,V0+0.030*Dp)),0.5,1.1,5.2,8.0,'arch')
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.660*Wd,V0+0.030*Dp)),0.7,1.1,5.2,8.0,'arch')
    s.win(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.660*Wd,V0+0.030*Dp)),0.84,1.1,5.2,8.0,'arch')
    s.win(((U0+0.020*Wd,V0+0.820*Dp),(U0+0.660*Wd,V0+0.820*Dp)),0.16,1.1,1.6,4.4,'rect')
    s.win(((U0+0.020*Wd,V0+0.820*Dp),(U0+0.660*Wd,V0+0.820*Dp)),0.3,1.1,1.6,4.4,'rect')
    s.win(((U0+0.020*Wd,V0+0.820*Dp),(U0+0.660*Wd,V0+0.820*Dp)),0.7,1.1,1.6,4.4,'rect')
    s.win(((U0+0.020*Wd,V0+0.820*Dp),(U0+0.660*Wd,V0+0.820*Dp)),0.84,1.1,1.6,4.4,'rect')
    s.win(((U0+0.020*Wd,V0+0.820*Dp),(U0+0.660*Wd,V0+0.820*Dp)),0.16,1.1,5.2,8.0,'arch')
    s.win(((U0+0.020*Wd,V0+0.820*Dp),(U0+0.660*Wd,V0+0.820*Dp)),0.3,1.1,5.2,8.0,'arch')
    s.win(((U0+0.020*Wd,V0+0.820*Dp),(U0+0.660*Wd,V0+0.820*Dp)),0.5,1.1,5.2,8.0,'arch')
    s.win(((U0+0.020*Wd,V0+0.820*Dp),(U0+0.660*Wd,V0+0.820*Dp)),0.7,1.1,5.2,8.0,'arch')
    s.win(((U0+0.020*Wd,V0+0.820*Dp),(U0+0.660*Wd,V0+0.820*Dp)),0.84,1.1,5.2,8.0,'arch')
    s.win(((U0+0.980*Wd,V0+0.250*Dp),(U0+0.980*Wd,V0+0.860*Dp)),0.2,1.2,1.6,4.2,'arch')
    s.win(((U0+0.980*Wd,V0+0.250*Dp),(U0+0.980*Wd,V0+0.860*Dp)),0.4,1.2,1.6,4.2,'arch')
    s.win(((U0+0.980*Wd,V0+0.250*Dp),(U0+0.980*Wd,V0+0.860*Dp)),0.6,1.2,1.6,4.2,'arch')
    s.win(((U0+0.980*Wd,V0+0.250*Dp),(U0+0.980*Wd,V0+0.860*Dp)),0.8,1.2,1.6,4.2,'arch')
    s.win(((U0+0.980*Wd,V0+0.250*Dp),(U0+0.980*Wd,V0+0.860*Dp)),0.2,1.2,4.4,5.8,'arch')
    s.win(((U0+0.980*Wd,V0+0.250*Dp),(U0+0.980*Wd,V0+0.860*Dp)),0.4,1.2,4.4,5.8,'arch')
    s.win(((U0+0.980*Wd,V0+0.250*Dp),(U0+0.980*Wd,V0+0.860*Dp)),0.6,1.2,4.4,5.8,'arch')
    s.win(((U0+0.980*Wd,V0+0.250*Dp),(U0+0.980*Wd,V0+0.860*Dp)),0.8,1.2,4.4,5.8,'arch')
    s.win(((U0+0.680*Wd,V0+0.250*Dp),(U0+0.980*Wd,V0+0.250*Dp)),0.25,1.2,1.6,4.2,'rect')
    s.win(((U0+0.680*Wd,V0+0.250*Dp),(U0+0.980*Wd,V0+0.250*Dp)),0.5,1.2,1.6,4.2,'rect')
    s.win(((U0+0.680*Wd,V0+0.250*Dp),(U0+0.980*Wd,V0+0.250*Dp)),0.75,1.2,1.6,4.2,'rect')
    s.win(((U0+0.680*Wd,V0+0.860*Dp),(U0+0.980*Wd,V0+0.860*Dp)),0.25,1.2,1.6,4.2,'rect')
    s.win(((U0+0.680*Wd,V0+0.860*Dp),(U0+0.980*Wd,V0+0.860*Dp)),0.5,1.2,1.6,4.2,'rect')
    s.win(((U0+0.680*Wd,V0+0.860*Dp),(U0+0.980*Wd,V0+0.860*Dp)),0.75,1.2,1.6,4.2,'rect')
    s.dormer(U0+0.020*Wd,V0+0.425*Dp,'W',8.4,w=3.4,h=2.3)
    s.dormer(U0+0.340*Wd,V0+0.030*Dp,'S',8.4,w=3.4,h=2.3)
    s.dormer(U0+0.340*Wd,V0+0.820*Dp,'N',8.4,w=3.4,h=2.3)
    s.band(U0+0.020*Wd,U0+0.660*Wd,V0+0.030*Dp,V0+0.820*Dp,4.55,4.85,mat='trim',off=0.08)
    s.band(U0+0.020*Wd,U0+0.660*Wd,V0+0.030*Dp,V0+0.820*Dp,8.15,8.6,mat='trim',off=0.08)
    s.band(U0+0.680*Wd,U0+0.980*Wd,V0+0.250*Dp,V0+0.860*Dp,5.65,6.0,mat='trim',off=0.08)
    s.steps(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.020*Wd,V0+0.820*Dp)),0.5,w=3.0,top=0.6,n=4)
    s.chimney(U0+0.060*Wd,V0+0.200*Dp,8.8,13.6,w=0.9)
    s.chimney(U0+0.060*Wd,V0+0.680*Dp,8.8,13.6,w=0.9)
    s.chimney(U0+0.340*Wd,V0+0.060*Dp,8.8,13.4,w=0.9)
    s.chimney(U0+0.340*Wd,V0+0.800*Dp,8.8,13.4,w=0.9)
    # stage5: recessed arched entry surround + Palladian mullions, wide eaves fascia
    s.box(U0+0.020*Wd-0.55,U0+0.020*Wd+0.05,V0+0.425*Dp-2.3,V0+0.425*Dp+2.3,0.0,4.9,mat='trim')
    s.win(((U0+0.020*Wd-0.55,V0+0.030*Dp),(U0+0.020*Wd-0.55,V0+0.820*Dp)),0.5,3.6,0.4,4.7,'arch')
    s.box(U0+0.020*Wd-0.18,U0+0.020*Wd+0.02,V0+0.425*Dp-0.09,V0+0.425*Dp+0.09,4.95,8.3,mat='trim')
    s.band(U0+0.020*Wd,U0+0.660*Wd,V0+0.030*Dp,V0+0.820*Dp,8.35,8.75,mat='trim',off=0.22)
    s.brackets(((U0+0.020*Wd,V0+0.030*Dp),(U0+0.020*Wd,V0+0.820*Dp)),8.35,n=14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2-story school; eave 8.6/ridge 13.2 scaled from photo vs footprint; Overture h 6.97 ML low.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
