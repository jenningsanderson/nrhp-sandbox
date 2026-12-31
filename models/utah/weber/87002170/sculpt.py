#!/usr/bin/env python3
"""Hillcrest Apartments (2485 Monroe Ave., Ogden).
Evidence: 1923 Hillcrest: 3-story brick flat roof, horizontal emphasis, engaged pilasters, tile-capped parapets, two brick colors cast concrete trim, letter R in parapet over entries (not modelled as lettering), wide windows twice as wide as tall fixed/casement, wrought-iron porch/canopy over east entry, storefront sheathed. Photo p.1: long Monroe facade, wide windows, parapet.
MATCH: Point-in 127 m2 house trace rejected as partial ML split; reassigned to adjacent 345 m2/21x21 m class=apartments h7.84 trace 9 m east at Hillcrest latitude, 3-story form convergence; identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="87002170"; NAME='Hillcrest Apartments'; GERS="f99da076-4071-4a53-bfff-ba7da2a519a0"
ANG=0; EAVE=11.0; TOTAL=12.5
WALL=[0.5, 0.3, 0.24, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.95955529,41.22073022)
FOOTPRINTS=[
 {'gersId': 'f99da076-4071-4a53-bfff-ba7da2a519a0', 'version': 2, 'outline': [[-111.9595098, 41.2208192], [-111.9597079, 41.2208223], [-111.9597129, 41.220643], [-111.959514, 41.2206399], [-111.9595123, 41.2207017], [-111.9594877, 41.2207013], [-111.9594862, 41.220757], [-111.9595115, 41.2207574], [-111.9595098, 41.2208192]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000042ccca9b68fd5bc0192ab5cd439c44409f0dafda6bfd5bc01f5db6e7439c444028c3a7ef6bfd5bc0b18ba2073e9c4440778368ad68fd5bc0ab58a1ed3d9c4440062747a668fd5bc0f7d50bf43f9c4440831a193f68fd5bc0a4d7b0f03f9c4440a77dce3868fd5bc079aeefc3419c4440b328eca268fd5bc0ccac4ac7419c444042ccca9b68fd5bc0192ab5cd439c4440",-111.95955529,41.22073022)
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
     block(s,U0+0.7,U1-0.7,V0+0.7,V1-0.7,11.0)
def openings(s):
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),5,2.3,1.5,3.4)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),5,1.15,1.5,3.3)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,1.5,3.3)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,1.5,3.3)
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),5,2.3,4.8,6.699999999999999)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),5,1.15,4.8,6.6)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,4.8,6.6)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,4.8,6.6)
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),5,2.3,8.1,10.0)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),5,1.15,8.1,9.9)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,8.1,9.9)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,8.1,9.9)
     s.win(((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),0.5,1.7,0.25,3.1,'door')
     s.box(min(U0+0.7,U0+0.7+-1*1.7),max(U0+0.7,U0+0.7+-1*1.7),CV-1.8,CV+1.8,3.25,3.5,mat='roof')
def refine(s):
     s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,11.0,11.55,mat='roof')  # deep overhanging cornice, flat roof flat
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,10.45,11.0,mat='trim',off=0.13)
     for i in range(4):
      v=V0+Dp*(i+0.5)/4; s.box(U0+0.7-0.28,U0+0.7+0.28,v-0.32,v+0.32,0,11.0,mat='wall')
     s.chimney(CU+Wd*0.28,CV+Dp*0.2,10.6,12.5,w=0.75)  # seated on flat roof
def stage5(s):
    # Hillcrest: tile-capped parapet, pilasters, iron canopy, storefront band
    for i in range(6):
        v=V0+Dp*(i+0.5)/6
        s.box(U0+0.30,U0+0.92,v-0.46,v+0.46,0,11.0,mat='wall')  # engaged pilasters, deeper
        s.box(U0+0.24,U0+1.0,v-0.60,v+0.60,10.95,11.55,mat='roof')  # tile parapet caps
        s.pyramid(U0+0.62,v,0.55,0.85,11.55,12.05,mat='roof')
    s.box(U0+0.25,U1-0.25,V0+0.25,V1-0.25,11.0,11.42,mat='roof')  # tile-capped parapet line
    s.box(U0-1.55,U0+0.7,CV-2.5,CV+2.5,3.5,3.72,mat='roof')  # wrought-iron entry canopy
    for v in (CV-2.25,CV+2.25):
        s.column(U0-1.35,v,0,3.5,r=0.09,mat='accent'); s.box(U0-1.3,U0-0.85,v-0.14,v+0.14,2.8,3.55,mat='accent')
    s.win(((U0+0.7,CV-1.0),(U0+0.7,CV+1.0)),0.5,1.65,0.2,3.3,'door')
    s.seg((U0+0.62,V1-1.2),(U0+0.62,V0+1.2),3.62,4.18,mat='trim',off=0.10)  # storefront sign band
    for i in range(6):  # sheathed storefront piers/panels, ground floor west
        v=V0+1.5+i*(Dp-3.0)/5; s.box(U0+0.38,U0+0.82,v-0.34,v+0.34,0,3.62,mat='trim')

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 stories + raised basement eave 11.0, cornice 11.55, chimney 12.5; flat roof flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
