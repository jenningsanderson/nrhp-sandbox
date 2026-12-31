#!/usr/bin/env python3
"""US Post Office--Nephi Main (10 N. Main, Nephi).
Evidence: One-story cream-brick Nephi Post Office on raised basement, Italian Renaissance, west front 3 sections/3 bays (center projecting, arched entry, coupled round-arch windows in wings), rich sandstone basement/water table/belt/bracketed cornice/coping/quoins, flat tar roof. Photos pp.1-4 viewed.
MATCH: Named top candidate 'Nephi Post Office', point-in, score 104.3, 292.7 m2. Confident.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="89001996"; NAME='US Post Office--Nephi Main'; GERS="1dfc8eeb-80c1-40ce-9b44-deb64cdabf74"
ANG=0; EAVE=6.2; TOTAL=6.6
WALL=[0.85, 0.74, 0.56, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-111.83578041666668, 39.708815933333334)
FOOTPRINTS=[
 {'gersId': '1dfc8eeb-80c1-40ce-9b44-deb64cdabf74', 'version': 2, 'outline': [[-111.8358113, 39.7089061], [-111.8359101, 39.708906], [-111.8359099, 39.7087238], [-111.8358078, 39.7087239], [-111.8358079, 39.7087582], [-111.8357308, 39.7087583], [-111.8357309, 39.708775], [-111.8356894, 39.708775], [-111.8356895, 39.708856], [-111.8357331, 39.708856], [-111.8357331, 39.7088765], [-111.8358112, 39.7088764], [-111.8358113, 39.7089061]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000025c8adee7df55bc0abb7616fbdda43405a79138d7ff55bc016f88a6ebdda4340c5b93c8c7ff55bc0cc722376b7da434078afffdf7df55bc06132fa76b7da4340430f6be07df55bc0cbe2b496b8da4340a290099d7cf55bc060a28b97b8da43406df0749d7cf55bc0789ca223b9da43404aa764ef7bf55bc0789ca223b9da43401407d0ef7bf55bc064c91ccbbbda4340d22bafa67cf55bc064c91ccbbbda4340d22bafa67cf55bc094331477bcda43405a6842ee7df55bc0ff733d76bcda434025c8adee7df55bc0abb7616fbdda4340",-111.83578041666668,39.708815933333334)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,1.2,mat='trim')  # sandstone basement
    s.walls(U0,U1,V0,V1,1.2,6.2)
    s.box(U0-0.5,U0+0.6,CV-3.2,CV+3.2,1.2,6.2)  # projecting central section west
    s.box(U0,U1,V0,V1,6.2,6.45,mat='roof')
    W((U0-0.5,CV-3.2),(U0-0.5,CV+3.2),[0.5],1.8,1.3,4.8,'arch')  # arched entry
    W((U0,V0),(U0,V1),[0.18,0.82],1.9,2.1,5.1,'arch')  # coupled round-arch wing windows
    for t in (0.2,0.45,0.7,0.9):
     W((U0,V0),(U1,V0),[t],1.15,2.2,5.0); W((U0,V1),(U1,V1),[t],1.15,2.2,5.0)
    for t in (0.3,0.7): W((U1,V0),(U1,V1),[t],1.15,2.2,5.0)
    W((U1,V0),(U1,V1),[0.5],1.5,1.3,4.2,'door')
    s.steps(((U0-0.5,CV-3.2),(U0-0.5,CV+3.2)),0.5,w=2.8,top=1.2,n=5)
    s.band(U0,U1,V0,V1,5.7,6.2,mat='trim',off=0.15)  # bracketed sandstone cornice
    s.band(U0,U1,V0,V1,1.2,1.6,mat='trim',off=0.1)
    s.brackets(((U0,V0),(U0,V1)),5.7,n=12)
    for v in (V0+0.4,CV-3.2,CV+3.2,V1-0.4): s.box(U0-0.18,U0+0.15,v-0.4,v+0.4,1.2,6.2,mat='trim')  # quoins/pilasters
    # stage-5 fix: projecting center, coupled arches, sandstone trim/quoins
    s.box(U0-0.85,U0+0.6,CV-3.5,CV+3.5,1.2,6.35,mat='wall')
    s.box(U0-0.95,U0+0.7,CV-3.7,CV+3.7,6.35,6.65,mat='trim')
    W((U0-0.9,CV-3.5),(U0-0.9,CV+3.5),[0.5],2.2,1.25,5.05,'arch')
    W((U0-0.94,CV-3.5),(U0-0.94,CV+3.5),[0.5],1.8,1.2,4.4,'door')
    for t in (0.16,0.84):
     W((U0-0.06,V0),(U0-0.06,V1),[t],2.3,2.0,5.3,'arch')
    s.band(U0,U1,V0,V1,5.65,6.25,mat='trim',off=0.18)
    s.brackets(((U0,V0),(U0,V1)),5.6,n=16)
    s.band(U0,U1,V0,V1,3.7,4.0,mat='trim',off=0.11)
    s.band(U0,U1,V0,V1,1.1,1.7,mat='trim',off=0.13)
    for v in (V0+0.4,CV-3.5,CV+3.5,V1-0.4):
     for hh in (1.4,2.6,3.8,5.0): s.box(U0-0.32,U0+0.12,v-0.45,v+0.45,hh,hh+0.75,mat='trim')
    s.steps(((U0-0.85,CV-3.5),(U0-0.85,CV+3.5)),0.5,w=3.2,top=1.2,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 6.2/total 6.6 m from photos; Overture height 6.0 m corroborates.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
