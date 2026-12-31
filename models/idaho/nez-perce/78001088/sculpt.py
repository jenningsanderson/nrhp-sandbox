#!/usr/bin/env python3
"""Twenty-One Ranchhouse (78001088), S of Lewiston at 7570 Waha Rd., Lewiston, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-5).
Two-and-a-half-story Queen Anne ranch house, fancy cut shingles upper, shed porch hand-hewn columns/brackets/denticulated cornice length of east facade wrapping north, pediment over porch steps, stick balustrade, double-hung sash, Queen Anne door window/beveled transom, SE two-story bay terminating gable, NE second-story turreted balcony turned column/gingerbread finial roof, broad gabled roof, north/south outset two-story bays with gables. Photo front from southeast.
MATCH: Chosen 98a5c817 v4 (score 90, point-in-footprint, 14.0x11.8 m); rejected small outbuilding NW. Barn north not modeled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, model 14.0x11.8 m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001088"; NAME='Twenty-One Ranchhouse'; GERS="98a5c817-2d51-47ff-9f96-734f4cf11c4c"
ANG=0; EAVE=6.4; TOTAL=9.8; W=14.0; D=11.8
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.6, 0.5, 0.4, 1]; TEXTURE="wood"
ANCHOR=(-116.85912175,46.223973325)
FOOTPRINTS=[
 {'gersId': '98a5c817-2d51-47ff-9f96-734f4cf11c4c', 'version': 4, 'outline': [[-116.8592125, 46.2239212], [-116.8590328, 46.2239197], [-116.859031, 46.2240255], [-116.8592107, 46.2240269], [-116.8592125, 46.2239212]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001ff46c56fd365dc0c7702b73a91c47403e8cb564fa365dc00f379666a91c474003d0285dfa365dc02bfc19deac1c4740e437e04efd365dc04e76d8e9ac1c47401ff46c56fd365dc0c7702b73a91c4740",-116.85912175,46.223973325)
T,_th=uv_transform(ANG)
# model centre = footprint uv bbox centre + hand shift (inset for merged footprints)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
OX=(max(p[0] for p in _uv)+min(p[0] for p in _uv))/2+(0)
OY=(max(p[1] for p in _uv)+min(p[1] for p in _uv))/2+(0)
U0,U1,V0,V1=OX-W/2,OX+W/2,OY-D/2,OY+D/2
CX,CY=OX,OY
S=((U0,V0),(U1,V0)); N=((U1,V1),(U0,V1)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    def WIN(seg,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(U0,U1-2.6,V0,V1,0,EAVE)
    s.roof_gable(U0,U1-2.6,V0,V1,EAVE,TOTAL,axis='v',over=0.55)
    s.walls(U1-2.6,U1,V0,V0+4.6,0,6.0); s.roof_gable(U1-2.6,U1,V0,V0+4.6,6.0,8.4,axis='u',over=0.4)
    s.walls(CX-2.4,CX+2.4,V1-0.2,V1+1.6,0,5.8); s.roof_gable(CX-2.4,CX+2.4,V1-0.2,V1+1.6,5.8,8.0,axis='v',over=0.35)
    WIN(E,[0.22,0.5],1.15,1.2,3.2); s.win(E,0.78,1.2,0.3,3.0,'door')
    WIN(E,[0.22,0.5,0.78],1.1,4.1,6.0)
    WIN(N,[0.25,0.55,0.85],1.1,4.1,6.0); WIN(S,[0.3,0.65],1.1,1.2,3.2); WIN(S,[0.3,0.65],1.1,4.1,6.0)
    WIN(Wd,[0.35,0.65],1.1,4.1,6.0)
    s.roof_shed_u(U1-0.2,U1+2.1,V0,V1,3.7,3.15,over=0.25)
    for v in (V0+0.6,CY-2,CY+1.5,V1-0.6): s.column(U1+1.75,v,0,3.25,0.15)
    s.cyl(U1-1.3,V1-1.5,1.55,3.4,6.3,mat='wall',seg=10); s.cone(U1-1.3,V1-1.5,1.85,6.3,8.6,mat='roof',seg=10)
    s.band(U0,U1-2.6,V0,V1,6.15,6.4); s.chimney(U0+2.5,CY,8.4,10.8,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
