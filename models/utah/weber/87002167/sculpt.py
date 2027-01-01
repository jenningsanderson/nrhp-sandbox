#!/usr/bin/env python3
"""Fontenelle Apartments (2465--2475 Monroe Ave., Ogden).
Evidence: 1924-27 Fontenelle: 3-story brick raised basement flat roof, narrow end to Monroe, 16 units, Spanish Colonial Revival overtones, cast stone trim, terra cotta entry, Spanish/ceramic tiles, undulating parapet, cast-stone Prairie motifs atop pilasters, large segmentally arched windows above entry, paired/quadruplet casements. Photo p.1: west facade, arched entry windows, tile parapet.
MATCH: Nearest 4.6 m score 35.4 margin 13.7, 298 m2 3 floors converging narrow-end plan; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="87002167"; NAME='Fontenelle Apartments'; GERS="b338078a-f8de-4129-80f0-d9940c897f0f"
ANG=0; EAVE=11.4; TOTAL=12.9
WALL=[0.62, 0.36, 0.28, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.95963024,41.22110184)
FOOTPRINTS=[
 {'gersId': 'b338078a-f8de-4129-80f0-d9940c897f0f', 'version': 3, 'outline': [[-111.9595127, 41.2210575], [-111.9595125, 41.2212014], [-111.9597368, 41.2212038], [-111.9597388, 41.2210712], [-111.959739, 41.2210616], [-111.9595862, 41.2210587], [-111.9595857, 41.2210587], [-111.9595127, 41.2210575]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000800000030a6f4a768fd5bc08c84b69c4b9c44409be61da768fd5bc02a6ad553509c44402231e6536cfd5bc01e60f767509c4440f2ac495c6cfd5bc0320ba30f4c9c4440876c205d6cfd5bc062331bbf4b9c444059ac3cdc69fd5bc0867fc7a64b9c444065cd23da69fd5bc0867fc7a64b9c444030a6f4a768fd5bc08c84b69c4b9c4440",-111.95963024,41.22110184)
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
     block(s,U0+0.7,U1-0.7,V0+0.7,V1-0.7,11.4)
def openings(s):
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),4,1.7,1.7,3.5999999999999996)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),5,1.15,1.7,3.5)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,1.7,3.5)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,1.7,3.5)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),4,1.15,1.7,3.5)
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),4,1.7,5.0,6.9)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),5,1.15,5.0,6.8)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,5.0,6.8)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,5.0,6.8)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),4,1.15,5.0,6.8)
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),4,1.7,8.3,10.200000000000001)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),5,1.15,8.3,10.100000000000001)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,8.3,10.100000000000001)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,8.3,10.100000000000001)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),4,1.15,8.3,10.100000000000001)
     s.win(((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),0.5,1.7,0.25,3.1,'door')
     rows(s,((U0+0.7,CV-2.6),(U0+0.7,CV+2.6)),2,1.6,4.6,7.6,'arch')
def refine(s):
     s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,11.4,11.950000000000001,mat='roof')  # deep overhanging cornice, flat roof flat
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,10.85,11.4,mat='trim',off=0.13)
     for i in range(3):
      v=V0+Dp*(i+0.5)/3; s.box(U0+0.7-0.28,U0+0.7+0.28,v-0.32,v+0.32,0,11.4,mat='wall')
     s.chimney(CU+Wd*0.28,CV+Dp*0.2,11.0,12.9,w=0.75)  # seated on flat roof
     for i in range(5): s.pyramid(U0+0.7,V0+Dp*(i+0.5)/5,0.55,1.1,11.95,12.55,mat='trim')  # undulating parapet crests
def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 stories + raised basement eave 11.4, cornice 11.950000000000001, chimney 12.9; flat roof flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
