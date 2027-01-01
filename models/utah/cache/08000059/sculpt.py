#!/usr/bin/env python3
"""Mendon Station (95 N. Main St., Mendon).
Evidence: Rectangular one-story orange tap-brick station approx 46x30 ft wide end facing Main east, all roof sections hipped wood shingles wide eaves, facade slightly off-centre projecting box-bay hipped roof signboard MENDON, narrow 4/6 windows concrete sills khaki fascia, 2005 annex west 21x32 ft similar masonry + 24 ft covered patio south on two brick piers, breezeway. Photos PDF undigitized; text only, lettering not modelled.
MATCH: Named candidate 'Mendon Station', score 51.0, dist 14.0 m, margin 19.3; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="08000059"; NAME='Mendon Station'; GERS="653c78c2-5760-4ad7-bfa2-9a957cc8a85e"
ANG=0; EAVE=4.3; TOTAL=6.5
WALL=[0.72, 0.45, 0.3, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.97676441000002, 41.70958047)
FOOTPRINTS=[
 {'gersId': '653c78c2-5760-4ad7-bfa2-9a957cc8a85e', 'version': 2, 'outline': [[-111.9766299, 41.7096686], [-111.9767683, 41.7096695], [-111.976769, 41.7096101], [-111.9767845, 41.7096102], [-111.9767958, 41.7096373], [-111.9768922, 41.7096379], [-111.9768942, 41.709465], [-111.9767396, 41.709464], [-111.9767389, 41.7095214], [-111.9766317, 41.7095207], [-111.9766299, 41.7096686]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b000000ee32b21a81fe5bc0c2ffb16bd6da44404011305f83fe5bc0fdbb3e73d6da4440c9af1f6283fe5bc0a534f680d4da444057af22a383fe5bc03af4cc81d4da4440b1f787d283fe5bc0c8c22165d5da4440ebaddc6685fe5bc045402a6ad5da4440bc29406f85fe5bc00d54c6bfcfda444052adcfe682fe5bc03cd862b7cfda4440c90ee0e382fe5bc0f467e498d1da444029ef3e2281fe5bc0e22a0593d1da4440ee32b21a81fe5bc0c2ffb16bd6da4440',-111.97676441000002,41.70958047)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.420*Wd,U0+0.970*Wd,V0+0.340*Dp,V0+0.940*Dp,0.0,4.3,mat='wall')
    s.roof_hip(U0+0.420*Wd,U0+0.970*Wd,V0+0.340*Dp,V0+0.940*Dp,4.3,6.5,inset=4.0,over=0.35)
    s.walls(U0+0.040*Wd,U0+0.380*Wd,V0+0.400*Dp,V0+0.900*Dp,0.0,4.0,mat='wall')
    s.roof_hip(U0+0.040*Wd,U0+0.380*Wd,V0+0.400*Dp,V0+0.900*Dp,4.0,6.0,inset=3.4,over=0.35)
    s.box(U0+0.930*Wd,U0+1.000*Wd,V0+0.520*Dp,V0+0.760*Dp,0.0,3.7,mat='wall')
    s.walls(U0+0.930*Wd,U0+1.000*Wd,V0+0.520*Dp,V0+0.760*Dp,0.0,3.7,mat='wall')
    s.roof_hip(U0+0.930*Wd,U0+1.000*Wd,V0+0.520*Dp,V0+0.760*Dp,3.7,4.7,inset=1.0,over=0.35)
    s.box(U0+0.040*Wd,U0+0.380*Wd,V0+0.080*Dp,V0+0.400*Dp,0.0,0.3,mat='trim')
    s.column(U0+0.125*Wd,V0+0.092*Dp,0.3,3.6,r=0.13)
    s.column(U0+0.295*Wd,V0+0.092*Dp,0.3,3.6,r=0.13)
    s.roof_hip(U0+0.040*Wd,U0+0.380*Wd,V0+0.080*Dp,V0+0.400*Dp,3.6,4.5,inset=1.4,over=0.3)
    s.win(((U0+1.000*Wd,V0+0.520*Dp),(U0+1.000*Wd,V0+0.760*Dp)),0.5,1.7,1.1,3.4,'rect')
    s.win(((U0+0.970*Wd,V0+0.340*Dp),(U0+0.970*Wd,V0+0.940*Dp)),0.18,0.95,1.2,3.5,'rect')
    s.win(((U0+0.970*Wd,V0+0.340*Dp),(U0+0.970*Wd,V0+0.940*Dp)),0.88,0.95,1.2,3.5,'rect')
    s.win(((U0+0.970*Wd,V0+0.340*Dp),(U0+0.970*Wd,V0+0.940*Dp)),0.36,1.1,0.3,3.0,'door')
    s.win(((U0+0.420*Wd,V0+0.940*Dp),(U0+0.970*Wd,V0+0.940*Dp)),0.25,0.95,1.2,3.5,'rect')
    s.win(((U0+0.420*Wd,V0+0.940*Dp),(U0+0.970*Wd,V0+0.940*Dp)),0.55,0.95,1.2,3.5,'rect')
    s.win(((U0+0.420*Wd,V0+0.940*Dp),(U0+0.970*Wd,V0+0.940*Dp)),0.85,0.95,1.2,3.5,'rect')
    s.win(((U0+0.420*Wd,V0+0.340*Dp),(U0+0.970*Wd,V0+0.340*Dp)),0.3,1.15,0.3,3.2,'door')
    s.win(((U0+0.420*Wd,V0+0.340*Dp),(U0+0.970*Wd,V0+0.340*Dp)),0.7,1.15,0.3,3.2,'door')
    s.win(((U0+0.040*Wd,V0+0.400*Dp),(U0+0.380*Wd,V0+0.400*Dp)),0.3,1.1,0.3,2.9,'door')
    s.win(((U0+0.040*Wd,V0+0.400*Dp),(U0+0.380*Wd,V0+0.400*Dp)),0.68,1.6,1.2,3.2,'rect')
    s.win(((U0+0.040*Wd,V0+0.400*Dp),(U0+0.040*Wd,V0+0.900*Dp)),0.3,0.95,1.4,3.2,'rect')
    s.win(((U0+0.040*Wd,V0+0.400*Dp),(U0+0.040*Wd,V0+0.900*Dp)),0.7,0.95,1.4,3.2,'rect')
    s.win(((U0+0.040*Wd,V0+0.900*Dp),(U0+0.380*Wd,V0+0.900*Dp)),0.5,0.95,1.4,3.2,'rect')
    s.band(U0+0.420*Wd,U0+0.970*Wd,V0+0.340*Dp,V0+0.940*Dp,3.95,4.3,mat='trim',off=0.08)
    s.win(((U0+1.000*Wd,V0+0.520*Dp),(U0+1.000*Wd,V0+0.760*Dp)),0.5,2.4,3.75,4.15,'rect',mat='trim')
    s.steps(((U0+0.970*Wd,V0+0.340*Dp),(U0+0.970*Wd,V0+0.940*Dp)),0.36,w=1.9,top=0.3,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1-story station; eave 4.3/ridge 6.5 inferred; Overture h 4.50. Photos undigitized.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,wall_color_from_stage=1))
if __name__=="__main__":
    main()
