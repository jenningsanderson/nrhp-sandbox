#!/usr/bin/env python3
"""Bonneville Hotel (84001032), 400 Blk W. C St., Idaho Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-9). 1927 five-story brick-veneer hotel, red tiled mansard sections, inset above first floor south, denticulated cornice above three floors 6/1 sash, second story round-arched 1/1 sash, stone band, storefronts, balconettes 2nd/4th, south 11 bays east 10, walls above mansard east/SE/SW tower-like corners, 1951 five-story rear addition. Photo from south.
MATCH: Exact-name point-in-footprint score115, 36.1x30.0m rectangle incl rear addition; modelled as one hotel block, mansard inset. Rejected county annex/elections.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 61deg, model block 36.2x30.0m; merged/addition extents inset/demoted as noted.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features, no X/star/diamond muntins."""
import math, sys
from pathlib import Path
REF="84001032"; NAME='Bonneville Hotel'; GERS="d960b052-2fb5-4ce1-b9aa-21855a16a135"
ANG=61; EAVE=16.2; TOTAL=19.65
MU0=-18.1; MU1=18.1; MV0=-15; MV1=15; W=MU1-MU0; D=MV1-MV0
WALL=[0.62,0.42,0.32,1]; ROOF=[0.42,0.14,0.09,1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-112.0395024,43.4947413)
FOOTPRINTS=[{'gersId': 'd960b052-2fb5-4ce1-b9aa-21855a16a135', 'version': 2, 'outline': [[-112.0392316, 43.4948184], [-112.0395568, 43.4949486], [-112.0397732, 43.4946641], [-112.039448, 43.4945339], [-112.0392316, 43.4948184]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000010be41c582025cc0c2ba963556bf454067953e1988025cc0ba19c9795abf45407750e4a48b025cc0ad003a2751bf45402079e75086025cc0b5a107e34cbf454010be41c582025cc0c2ba963556bf4540",-112.0395024,43.4947413)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def winS(u,w,h0,h1,kind='rect',v=None):
        v=MV0 if v is None else v; s.win(((MU0,v),(MU1,v)),(u-MU0)/W,w,h0,h1,kind,mat='accent')
    def winN(u,w,h0,h1,kind='rect',v=None):
        v=MV1 if v is None else v; s.win(((MU1,v),(MU0,v)),(MU1-u)/W,w,h0,h1,kind,mat='accent')
    def winE(v,w,h0,h1,kind='rect',u=None):
        u=MU1 if u is None else u; s.win(((u,MV0),(u,MV1)),(v-MV0)/D,w,h0,h1,kind,mat='accent')
    def winW(v,w,h0,h1,kind='rect',u=None):
        u=MU0 if u is None else u; s.win(((u,MV1),(u,MV0)),(MV1-v)/D,w,h0,h1,kind,mat='accent')
    s.walls(MU0,MU1,MV0,MV1,0,EAVE)
    # steep red-tile mansard band: outer cornice edge up/in to inset upper walls
    u0,u1,v0,v1=MU0+0.15,MU1-0.15,MV0+0.15,MV1-0.15; i=1.75
    s.B.roof_quad('roof',(s.T(u0,v0),EAVE),(s.T(u1,v0),EAVE),(s.T(u1-i,v0+i),18.05),(s.T(u0+i,v0+i),18.05))
    s.B.roof_quad('roof',(s.T(u1,v1),EAVE),(s.T(u0,v1),EAVE),(s.T(u0+i,v1-i),18.05),(s.T(u1-i,v1-i),18.05))
    s.B.roof_quad('roof',(s.T(u1,v0),EAVE),(s.T(u1,v1),EAVE),(s.T(u1-i,v1-i),18.05),(s.T(u1-i,v0+i),18.05))
    s.B.roof_quad('roof',(s.T(u0,v1),EAVE),(s.T(u0,v0),EAVE),(s.T(u0+i,v0+i),18.05),(s.T(u0+i,v1-i),18.05))
    # inset upper walls above/behind mansard, with real windows; tile-toned flat cap
    s.walls(MU0+1.9,MU1-1.9,MV0+1.9,MV1-1.9,16.0,19.0,mat='wall')
    s.box(MU0+3.4,MU1-3.4,MV0+3.4,MV1-3.4,18.55,18.8,mat='roof')
    s.box(MU0+1.9,MU1-1.9,MV0+1.72,MV0+1.9,18.8,19.0,mat='trim')
    s.box(MU1-1.9,MU1-1.72,MV0+1.9,MV1-1.9,18.8,19.0,mat='trim')
    for u in range(-12,13,3): winS(u,1.0,17.95,18.6,v=MV0+1.9)
    for v in range(-9,10,3): winE(v,1.0,17.95,18.6,u=MU1-1.9)
    # dormers piercing the mansard slope, south + east
    for u in range(-13,14,3):
        s.box(u-0.55,u+0.55,MV0+0.35,MV0+1.55,16.35,17.75,mat='wall')
        s.box(u-0.68,u+0.68,MV0+0.22,MV0+1.6,17.75,17.95,mat='roof')
        winS(u,0.75,16.6,17.55,v=MV0+0.35)
    for v in range(-10,11,3):
        s.box(MU1-1.55,MU1-0.35,v-0.55,v+0.55,16.35,17.75,mat='wall')
        s.box(MU1-1.6,MU1-0.22,v-0.68,v+0.68,17.75,17.95,mat='roof')
        winE(v,0.75,16.6,17.55,u=MU1-0.35)
    # full-height tower-like corners SW/SE/NE-east, wider, rising above mansard
    for (a,b,c,d) in [(MU0-0.45,MU0+4.2,MV0-0.45,MV0+4.2),(MU1-4.2,MU1+0.45,MV0-0.45,MV0+4.2),(MU1-4.2,MU1+0.45,MV1-4.2,MV1+0.45)]:
        s.walls(a,b,c,d,0,19.35)
        s.band(a,b,c,d,18.55,19.1,mat='trim',off=0.16)
        s.box(a-0.22,b+0.22,c-0.22,d+0.22,19.35,TOTAL,mat='roof')
    for u in range(-16,17,3):
        winS(u,2.4,0.4,3.4); winS(u,1.2,4.4,6.8,'arch')
        for h in (7.8,10.6,13.4): winS(u,1.1,h,h+2.0)
    for v in range(-13,14,3):
        winE(v,1.6,0.4,3.4); winE(v,1.1,4.4,6.8,'arch')
        for h in (7.8,10.6,13.4): winE(v,1.1,h,h+2.0)
    for v in range(-12,13,4):
        winW(v,1.1,4.4,6.8,'arch')
        for h in (7.8,10.6,13.4): winW(v,1.1,h,h+2.0)
    for u in range(-15,16,4):
        for h in (7.8,10.6,13.4): winN(u,1.1,h,h+2.0)
    for u in (-16.2,16.2):
        winS(u,1.2,0.4,3.4,v=MV0-0.45); winS(u,1.1,4.4,6.8,'arch',v=MV0-0.45)
        for h in (7.8,10.6,13.4,16.6):
            winS(u,1.1,h,h+1.9,v=MV0-0.45)
    for v in (-13.1,13.1):
        winE(v,1.2,0.4,3.4,u=MU1+0.45); winE(v,1.1,4.4,6.8,'arch',u=MU1+0.45)
        for h in (7.8,10.6,13.4,16.6):
            winE(v,1.1,h,h+1.9,u=MU1+0.45)
    for h0,h1,off in ((3.6,4.1,0.14),(7.15,7.55,0.1),(15.5,16.2,0.2)):
        s.box(MU0,MU1,MV0-off,MV0,h0,h1,mat='trim')
        s.box(MU1,MU1+off,MV0,MV1,h0,h1,mat='trim')
    s.brackets(((MU0,MV0-0.2),(MU1,MV0-0.2)),15.5,n=18)
    s.brackets(((MU1+0.2,MV0),(MU1+0.2,MV1)),15.5,n=15)
    # balconettes on 2nd/4th stories: slab, front rail, brackets
    for u in (-13,-7,-1,5,11):
        for h in (6.9,12.5):
            s.box(u-1.05,u+1.05,MV0-0.62,MV0,h,h+0.22,mat='trim')
            s.box(u-1.05,u+1.05,MV0-0.68,MV0-0.54,h+0.22,h+0.95,mat='trim')
            s.box(u-0.85,u-0.62,MV0-0.5,MV0,h-0.42,h,mat='trim')
            s.box(u+0.62,u+0.85,MV0-0.5,MV0,h-0.42,h,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Cornice 16.2m/mansard top 18.05m/inset walls 18.75m/tower corners total 19.65m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
