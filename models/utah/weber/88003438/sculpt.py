#!/usr/bin/env python3
"""Weber Stake Relief Society Building (2104 Lincoln Ave., Ogden).
Evidence: 1902 Weber Stake Relief Society, Victorian Gothic brick: steeply pitched gable roof spanning main block, three pointed-arched windows principal facade (center largest) with segmental brick arches + diamond tracery transoms, rusticated stone coping raking eaves, slate tile gable infill, stepped-gable shadow line, side/rear rows segmental windows main+basement, pedimented rear gable, 1-story gabled entrance wing front of south side + rear extension, rusticated coping. Photo p.1: west gable front through trees, tall Gothic window.
MATCH: Named candidate 'Daughters of the Utah Pioneers Museum' point-in score 90, 350 m2/27x17 m; Miles Goodyear Cabin trace south rejected (duplicate GERS of UT-12 71000866); accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="88003438"; NAME='Weber Stake Relief Society Building'; GERS="777f2422-339e-471a-83ce-5d80a54d8ed0"
ANG=0; EAVE=6.8; TOTAL=10.6
WALL=[0.62, 0.36, 0.28, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.97551983,41.22884809)
FOOTPRINTS=[
 {'gersId': '777f2422-339e-471a-83ce-5d80a54d8ed0', 'version': 3, 'outline': [[-111.9753885, 41.2288377], [-111.9753595, 41.2288373], [-111.9753571, 41.2289483], [-111.9756607, 41.2289521], [-111.9756631, 41.2288431], [-111.9756401, 41.2288428], [-111.9756408, 41.2288103], [-111.9755919, 41.2288096], [-111.9755912, 41.2288404], [-111.9754776, 41.228839], [-111.9754783, 41.2288088], [-111.9753892, 41.2288077], [-111.9753885, 41.2288377]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000003f19e3c36cfe5bc0c2cbc28d4a9d4440f295404a6cfe5bc06fcd678a4a9d4440f89a2f406cfe5bc0c67c8a2d4e9d4440859f933971fe5bc0deec6a4d4e9d44407f9aa44371fe5bc027350fbb4a9d4440a38a2ce370fe5bc069f68ab84a9d44402b291ce670fe5bc075bee9a7499d4440852f021970fe5bc063810aa2499d4440fc90121670fe5bc0750069a44a9d4440c27e99396efe5bc05186aa984a9d44404b1d893c6efe5bc0bd84549b499d4440c8b7d2c66cfe5bc057491a92499d44403f19e3c36cfe5bc0c2cbc28d4a9d4440",-111.97551983,41.22884809)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def rows(s,seg,n,w,h0,h1,kind="rect"):
    for i in range(n): s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def block(s,u0,u1,v0,v1,h,mat="wall"):
    s.walls(u0,u1,v0,v1,0,h,mat=mat)
    s.box(u0,u1,v0,v1,h-0.28,h,mat="roof")  # flat roof, flat
def massing(s):
     s.walls(U0+2,U1-2,CV-6.5,CV+6.5,0,6.8)
     s.roof_gable(U0+2,U1-2,CV-6.5,CV+6.5,6.8,10.6,axis='u',over=0.55)
     s.walls(U0+3,U0+9,V0+0.8,CV-6.5,0,3.9)  # south entrance wing
     s.roof_gable(U0+3,U0+9,V0+0.8,CV-6.5,3.9,5.7,axis='v',over=0.4)
     s.walls(U1-8,U1-2,CV+6.5,V1-0.8,0,3.9)  # rear extension
     s.roof_gable(U1-8,U1-2,CV+6.5,V1-0.8,3.9,5.7,axis='v',over=0.4)

def openings(s):
     s.win(((U0+2,CV-1.3),(U0+2,CV+1.3)),0.5,1.9,1.2,6.2,'gothic')  # center pointed window, full scale
     for v in (CV-4.2,CV+4.2): s.win(((U0+2,v-0.9),(U0+2,v+0.9)),0.5,1.35,1.4,5.4,'gothic')
     for b in (0.9,3.6):
      rows(s,((U0+4,CV-6.5),(U1-4,CV-6.5)),6,1.25,b,b+1.9,'arch')
      rows(s,((U1-4,CV+6.5),(U0+4,CV+6.5)),6,1.25,b,b+1.9,'arch')
     s.win(((U0+3,V0+3.5),(U0+3,V0+5.5)),0.5,1.5,0.2,3.0,'door')
     rows(s,((U1-2,CV-4),(U1-2,CV+4)),3,1.25,1.4,4.6,'arch')

def refine(s):
     s.band(U0+1.9,U1-1.9,CV-6.6,CV+6.6,6.4,6.85,mat='trim',off=0.12)  # stone coping/eaves
     s.chimney(CU+5,CV,8.8,11.2,w=0.75)  # seated on ridge

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8, steep gable ridge 10.6; Overture h 6.64 near eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
