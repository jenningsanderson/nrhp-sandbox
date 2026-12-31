#!/usr/bin/env python3
"""Ogden/Weber Municipal Building (2541 Washington Blvd., Ogden).
Evidence: 1939 Art Deco municipal building, 12 stories, warm brick + glazed terra cotta trim; symmetrical rectangular base, side wings step down from taller central mass; metal casements separated by brick pilasters; flat roofs with terra cotta coping; main entrance centered on east facade in projecting flat-roofed pavilion, stairs, four doors with geometric transoms. Photo p.1: stepped tower over 3-story base wings.
MATCH: Named candidate 'Ogden/Weber Municipal Building', point-in-footprint, score 115, 1112 m2, 12 floors/56 m; accepted, margin >100.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="83003202"; NAME='Ogden/Weber Municipal Building'; GERS="eb211366-1aad-400a-adfa-a8f5c8fd4260"
ANG=0; EAVE=50; TOTAL=56
WALL=[0.76, 0.64, 0.48, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.97118345,41.21958889)
FOOTPRINTS=[
 {'gersId': 'eb211366-1aad-400a-adfa-a8f5c8fd4260', 'version': 4, 'outline': [[-111.9712728, 41.2198032], [-111.9713183, 41.2198036], [-111.9713203, 41.2196513], [-111.9713474, 41.2196515], [-111.971349, 41.219529], [-111.971322, 41.2195288], [-111.971324, 41.219375], [-111.9712796, 41.2193747], [-111.9712798, 41.2193643], [-111.9710996, 41.219363], [-111.9710995, 41.2193739], [-111.971065, 41.2193737], [-111.9710631, 41.2195275], [-111.971045, 41.2195274], [-111.9710442, 41.2195916], [-111.9710434, 41.2196496], [-111.9710614, 41.2196497], [-111.9710595, 41.219802], [-111.971093, 41.2198022], [-111.9710929, 41.2198117], [-111.9712727, 41.219813], [-111.9712728, 41.2198032]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000016000000a3df635529fe5bc030c7e182229c444067203b142afe5bc083c53c86229c4440389c9e1c2afe5bc00f03a7881d9c44407f03498e2afe5bc03882548a1d9c44402600ff942afe5bc005c3b986199c4440a9f8bf232afe5bc0db430c85199c44407974232c2afe5bc0ae47e17a149c44406851e97129fe5bc0f0085d78149c4440fd10c07229fe5bc079341f21149c444028caef7e26fe5bc0ea793716149c44405d6a847e26fe5bc0490ca771149c44409352d0ed25fe5bc01f8df96f149c44408d36d8e525fe5bc04c89247a199c4440707ced9925fe5bc0b7c94d79199c44401c7e929625fe5bc0f83cda931b9c4440c97f379325fe5bc02c4a647a1d9c44401cdab6de25fe5bc0c1093b7b1d9c444016bebed625fe5bc036ccd078229c4440f817416326fe5bc05f4b7e7a229c44402eb8d56226fe5bc09b632fca229c4440d97ff85429fe5bc02a1e17d5229c4440a3df635529fe5bc030c7e182229c4440",-111.97118345,41.21958889)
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
     block(s,U0+1,U1-1,V0+1,V1-1,11.5)  # 3-story base wings
     block(s,CU-8.5,CU+8.5,CV-13,CV+13,50)  # central 12-story mass
     block(s,CU-6,CU+6,CV-9,CV+9,54)  # stepped crown
     block(s,U1-3.2,U1-0.4,CV-4.5,CV+4.5,6.5)  # east entrance pavilion

def openings(s):
     for b in (1.6,4.8,8.0):
      rows(s,((U1-1,V0+2),(U1-1,V1-2)),12,1.1,b,b+1.9)
      rows(s,((U0+1,V1-2),(U0+1,V0+2)),12,1.1,b,b+1.9)
     for i in range(9):
      b=13.5+i*4.0
      rows(s,((CU+8.5,CV-12),(CU+8.5,CV+12)),7,1.2,b,b+2.2)
      rows(s,((CU-8.5,CV+12),(CU-8.5,CV-12)),7,1.2,b,b+2.2)
      rows(s,((CU-7.5,CV+13),(CU+7.5,CV+13)),5,1.2,b,b+2.2)
      rows(s,((CU+7.5,CV-13),(CU-7.5,CV-13)),5,1.2,b,b+2.2)
     rows(s,((U1-0.4,CV-4),(U1-0.4,CV+4)),4,1.3,0.4,3.8,'door')
     rows(s,((U1-0.4,CV-4),(U1-0.4,CV+4)),4,1.3,4.0,5.6)

def refine(s):
     for h in (49.6,): s.band(CU-8.6,CU+8.6,CV-13.1,CV+13.1,h,h+0.45,mat='trim',off=0.12)
     s.band(CU-6.1,CU+6.1,CV-9.1,CV+9.1,53.6,54.05,mat='trim',off=0.12)
     s.band(U0+0.9,U1-0.9,V0+0.9,V1-0.9,11.1,11.55,mat='trim',off=0.12)
     for v in [CV-12+i*4 for i in range(7)]: s.box(CU+8.5,CU+8.85,v-0.35,v+0.35,11.5,50,mat='wall')  # east pilasters
     s.steps(((U1-0.2,CV-4.5),(U1-0.2,CV+4.5)),0.5,w=5,top=0.5,n=3)
     s.cyl(CU,CV,0.12,54,56,mat='trim',seg=8)  # flagpole base/antenna, seated on crown

def stage5(s):
    # Municipal: stepped shoulder massing between base wings and tower
    block(s,CU-10.6,CU+10.6,CV-16.8,CV+16.8,26)   # first shoulder step
    block(s,CU-9.6,CU+9.6,CV-14.6,CV+14.6,38)     # second shoulder step
    for b in (14.5,18.5,22.5):
        rows(s,((CU+10.6,CV-15),(CU+10.6,CV+15)),8,1.25,b,b+2.2)
        rows(s,((CU-10.6,CV+15),(CU-10.6,CV-15)),8,1.25,b,b+2.2)
        rows(s,((CU-9,CV+16.8),(CU+9,CV+16.8)),6,1.25,b,b+2.2)
        rows(s,((CU+9,CV-16.8),(CU-9,CV-16.8)),6,1.25,b,b+2.2)
    for b in (29.5,33.5):
        rows(s,((CU+9.6,CV-13),(CU+9.6,CV+13)),7,1.25,b,b+2.2)
        rows(s,((CU-9.6,CV+13),(CU-9.6,CV-13)),7,1.25,b,b+2.2)
        rows(s,((CU-8,CV+14.6),(CU+8,CV+14.6)),5,1.25,b,b+2.2)
        rows(s,((CU+8,CV-14.6),(CU-8,CV-14.6)),5,1.25,b,b+2.2)
    s.band(CU-10.75,CU+10.75,CV-16.95,CV+16.95,25.55,26.05,mat='trim',off=0.14)  # terra-cotta coping
    s.band(CU-9.75,CU+9.75,CV-14.75,CV+14.75,37.55,38.05,mat='trim',off=0.14)
    for v in [CV-15+i*4.3 for i in range(8)]:
        s.box(CU+10.55,CU+10.95,v-0.36,v+0.36,11.5,26,mat='trim'); s.box(CU-10.95,CU-10.55,v-0.36,v+0.36,11.5,26,mat='trim')
    block(s,U1-3.8,U1+0.35,CV-6.2,CV+6.2,7.6)  # enlarged east entrance pavilion
    s.box(U1-4.0,U1+0.65,CV-6.6,CV+6.6,7.6,8.05,mat='trim')
    rows(s,((U1+0.35,CV-5.2),(U1+0.35,CV+5.2)),4,1.55,0.35,4.1,'door')
    rows(s,((U1+0.35,CV-5.2),(U1+0.35,CV+5.2)),4,1.55,4.35,6.1)  # geometric transoms
    s.steps(((U1+0.7,CV-5.5),(U1+0.7,CV+5.5)),0.5,w=8.5,top=0.65,n=4)

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture h=56 m/12 floors; base 11.5, tower eave 50, crown 54, pole to 56.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
