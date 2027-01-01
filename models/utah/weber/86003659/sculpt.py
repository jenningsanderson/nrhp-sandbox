#!/usr/bin/env python3
"""Dalton, John L. and Elizabeth, House (2622 Madison Ave., Ogden).
Evidence: 1886 Dalton House, Second Empire: 2-story brick, projecting central pavilion, highly decorative wall dormers, bell-cast mansard roof (half-round cedar lower rake, flat-seamed tin upper), 1-story brick rear wing with parapet + minimally raked flat roof flanked by shallow covered porches, painted soft red brick, 2/2 sashes, decorative cornice. Photo p.1: west front, full-width porch, two mansard dormers, central pavilion.
MATCH: Nearest 16.3 m score 23.7 (<34, assumptive), 294 m2/14x27 m 2 floors h6.78 converging with 2-story mansard house + rear wing; next candidate 127 m2 too small; identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="86003659"; NAME='Dalton, John L. and Elizabeth, House'; GERS="7e60ad7b-e278-4ca1-8bc4-47f58152f396"
ANG=0; EAVE=6.4; TOTAL=9.6
WALL=[0.62, 0.36, 0.28, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.9618892,41.21817439)
FOOTPRINTS=[
 {'gersId': '7e60ad7b-e278-4ca1-8bc4-47f58152f396', 'version': 2, 'outline': [[-111.9619815, 41.2181888], [-111.9619637, 41.2181889], [-111.9619647, 41.2180617], [-111.9618422, 41.2180611], [-111.9618417, 41.2180537], [-111.9618153, 41.2180535], [-111.9618154, 41.2180706], [-111.9618225, 41.2180704], [-111.9618213, 41.2181279], [-111.9618297, 41.2181279], [-111.961829, 41.2182696], [-111.9618441, 41.2182694], [-111.9618435, 41.2182912], [-111.9619442, 41.2182918], [-111.9619444, 41.2182717], [-111.9619605, 41.2182719], [-111.9619608, 41.2182344], [-111.9619811, 41.2182345], [-111.9619815, 41.2181888]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000d976da1a91fd5bc03f2d509ced9b44401bdc31d090fd5bc0d4ec269ded9b4440039a63d490fd5bc04d011f72e99b44406a3a96d28efd5bc0d083166de99b4440755b7dd08efd5bc0ca22032fe99b4440b792c2618efd5bc0a1a3552de99b444082f22d628efd5bc00b9cc7bce99b4440a583f57f8efd5bc0e21c1abbe99b44402806ed7a8efd5bc02e6c729deb9b44409374289e8efd5bc02e6c729deb9b44400ad6389b8efd5bc002db1c42f09b44406f568eda8efd5bc0d85b6f40f09b4440b1170ad88efd5bc097804ef7f09b4440ece4677e90fd5bc014fe56fcf09b444080a43e7f90fd5bc03892ba53f09b4440cee2c5c290fd5bc061116855f09b44402d0208c490fd5bc05c6ed51aef9b4440b0f72c1991fd5bc0f12dac1bef9b4440d976da1a91fd5bc03f2d509ced9b4440",-111.9618892,41.21817439)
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
     s.walls(U0+3.2,U1-1,V0+4,V1-4,0,6.4)
     s.walls(U0+1.8,U0+3.6,CV-3.4,CV+3.4,0,6.4)  # projecting central pavilion, west
     s.B.mansard_rect(U0+3.2,U1-1,V0+4,V1-4,6.4,9.6,2.6,mat='roof',bell=True) if hasattr(s.B,'mansard_rect') else s.roof_hip(U0+3.2,U1-1,V0+4,V1-4,6.4,9.6,3.2,over=0.45)
     s.walls(U1-1,U1+2.5,CV-4,CV+4,0,3.8)  # rear wing (east, within trace bbox edge)
     s.box(U1-1.2,U1+2.7,CV-4.2,CV+4.2,3.8,4.05,mat='roof')

def openings(s):
     s.win(((U0+1.8,CV-1),(U0+1.8,CV+1)),0.5,1.4,0.3,3.0,'door')
     for b in (1.3,4.2):
      rows(s,((U0+3.2,V0+5),(U0+3.2,V1-5)),4,1.1,b,b+1.9)
      rows(s,((U0+4,V1-4),(U1-2,V1-4)),3,1.1,b,b+1.9)
      rows(s,((U1-2,V0+4),(U0+4,V0+4)),3,1.1,b,b+1.9)
     # open full-width front porch, west
     s.box(U0+0.6,U0+3.4,V0+3.6,V1-3.6,0.45,0.65,mat='trim')
     s.roof_shed_u(U0+0.6,U0+3.4,V0+3.6,V1-3.6,3.55,4.15,over=0.25)
     for v in (V0+4.1,CV-3.2,CV+3.2,V1-4.1): s.column(U0+0.95,v,0.65,3.55,r=0.12)
     for v in (CV-4.6,CV+4.6): s.dormer(U0+3.0,v,'W',6.55,w=1.25,h=1.7,depth=1.5)  # decorative wall dormers

def refine(s):
     s.band(U0+3.1,U1-0.9,V0+3.9,V1-3.9,6.05,6.45,mat='trim',off=0.12)
     s.chimney(CU+1,CV+3,8.2,10.4,w=0.75)  # seated in mansard
     s.chimney(CU+1,CV-4,8.0,10.1,w=0.7)

def stage5(s):
    # Dalton: central pavilion + full-width porch at full scale, west front
    s.walls(U0+0.85,U0+3.6,CV-3.9,CV+3.9,0,6.4)  # projecting central pavilion
    s.win(((U0+0.85,CV-1),(U0+0.85,CV+1)),0.5,1.5,0.25,3.1,'door')
    for b in (1.35,4.25):
        for v in (CV-2.55,CV+2.55): s.win(((U0+0.85,v-0.65),(U0+0.85,v+0.65)),0.5,1.05,b,b+1.85)  # 2/2 sashes
        for v in (V0+5.6,CV-5.6,CV+5.6,V1-5.6): s.win(((U0+3.2,v-0.65),(U0+3.2,v+0.65)),0.5,1.05,b,b+1.85)
    for v in (V0+4.0,CV-6.2,CV-3.9,CV+3.9,CV+6.2,V1-4.0): s.column(U0+0.85,v,0.65,3.55,r=0.17)  # porch columns
    s.rail(((U0+0.8,V0+4.0),(U0+0.8,CV-1.6)),0.68,1.6,n=10); s.rail(((U0+0.8,CV+1.6),(U0+0.8,V1-4.0)),0.68,1.6,n=10)
    s.steps(((U0+0.55,CV-1.5),(U0+0.55,CV+1.5)),0.5,w=2.6,top=0.65,n=4)
    s.brackets(((U0+2.9,V0+4.4),(U0+2.9,V1-4.4)),6.35,n=10)  # decorative cornice brackets
    for v in (CV-4.6,CV+4.6): s.box(U0+2.15,U0+3.15,v-0.85,v+0.85,8.35,8.65,mat='trim')  # dormer pediment caps

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4, mansard top 9.6, chimneys to 10.4; Overture h 6.78.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
