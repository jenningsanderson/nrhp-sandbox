#!/usr/bin/env python3
"""Forsyth, Thomas, House (Off UT 15, Toquerville).
Evidence: c.1868 1.5-story uncoursed rubble stone house, cut-stone quoins, three-opening symmetrical facade (central door, flanking windows), steep central wall gable with second-story door (formerly to full-length porch), rear lean-to kitchen, entablature under eaves, end fireplaces/chimneys; photo p.1 viewed east facade: chimneys both ends, small stone cottage.
MATCH: Candidate 05b7df3d nearest small trace 21.1 m, score 18.9, 55 m2; larger neighbours rejected by size; identity_held.
Frame: u at 12 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="82004184"; NAME='Forsyth, Thomas, House'; GERS="05b7df3d-3bcd-4ee3-8dac-a2be13f83d06"
ANG=12; EAVE=3.8; TOTAL=6.0
WALL=[0.52, 0.44, 0.38, 1]; ROOF=[0.4, 0.34, 0.29, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-113.285053025, 37.251130975)
FOOTPRINTS=[
 {'gersId': '05b7df3d-3bcd-4ee3-8dac-a2be13f83d06', 'version': 2, 'outline': [[-113.2850276, 37.2511752], [-113.2850983, 37.2511636], [-113.2850784, 37.2510868], [-113.2850078, 37.2510983], [-113.2850276, 37.2511752]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000461d67e43d525cc07bc84a8226a042404ba9f00c3f525cc00af9fb2026a04240f23279b93e525cc0893abd9c23a04240b7065b913d525cc0654a35fd23a04240461d67e43d525cc07bc84a8226a04240",-113.285053025,37.251130975)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_wa1_panelized',False):
        install_panelization(Builder,[True,2.2]); Builder._wa1_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0+0.2,U1-0.2,V0+0.2,V1-0.2,0,0.4,mat='trim')
    s.walls(U0+0.3,U1-0.3,V0+0.3,CV+1.4,0.4,3.8)
    s.roof_gable(U0+0.3,U1-0.3,V0+0.3,CV+1.4,3.8,6.0,axis='u',over=0.35)
    # rear lean-to
    s.walls(U0+0.7,U1-0.7,CV+1.4,V1-0.3,0.4,2.9)
    s.roof_shed_v(U0+0.7,U1-0.7,CV+1.4,V1-0.3,3.65,2.95,over=0.25)
    # front (v-): central door + flanking windows; central wall gable with upper door
    W((U0+0.6,V0+0.3),(U1-0.6,V0+0.3),[0.5],1.15,0.4,2.9,'door')
    W((U0+0.6,V0+0.3),(U1-0.6,V0+0.3),[0.16,0.84],0.85,1.55,2.75)
    s.walls(CU-0.95,CU+0.95,V0+0.3,V0+2.2,3.8,5.3)
    s.roof_gable(CU-0.95,CU+0.95,V0+0.3,V0+2.2,5.3,6.2,axis='v',over=0.25)
    W((CU-0.95,V0+0.3),(CU+0.95,V0+0.3),[0.5],0.85,3.9,5.15,'door')
    W((U0+0.3,V0+0.7),(U0+0.3,CV+1.0),[0.35,0.75],0.8,1.55,2.7)
    W((U1-0.3,V0+0.7),(U1-0.3,CV+1.0),[0.35,0.75],0.8,1.55,2.7)
    W((U0+1.0,V1-0.3),(U1-1.0,V1-0.3),[0.3,0.7],0.8,1.4,2.55)
    # cut-stone quoins, segmented and to scale (not oversize cream slabs)
    for uu,vv in ((U0+0.3,V0+0.3),(U1-0.3,V0+0.3),(U0+0.3,CV+1.4),(U1-0.3,CV+1.4)):
        for k in range(5):
            ww=0.30 if k%2==0 else 0.24
            s.box(uu-ww,uu+ww,vv-ww,vv+ww,0.4+k*0.68,0.4+(k+1)*0.68,mat='trim')
    # end chimneys on ridge ends, seated, dark stone to scale
    s.chimney(U0+0.45,CV-0.55,4.2,6.55,w=0.58,mat='accent')
    s.chimney(U1-0.45,CV-0.55,4.2,6.55,w=0.58,mat='accent')
    s.band(U0+0.3,U1-0.3,V0+0.3,CV+1.4,3.5,3.8,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8/ridge 6.0 m 1.5 stories from photo vs ~8.7 m facade.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
