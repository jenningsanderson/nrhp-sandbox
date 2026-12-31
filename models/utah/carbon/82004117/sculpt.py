#!/usr/bin/env python3
"""Topolovec Farmstead (Main St., Spring Glen).
Evidence: Topolovec Farmstead main house: 2.5-story hip-roof shingled frame house, symmetrical front with projecting center porch, center second floor projects breaking roofline with center hipped dormer, patterned shingle second story (diamond/circular/imbricate, flared base), stuccoed first story, porch partly removed/stuccoed 1939. Other farmstead buildings (second house, barn, outbuildings) NOT modelled. Photos pp.1-4 viewed.
MATCH: Top candidate score 39.9, 0.1 m, 93.8 m2 8.6x10.9 m main house; adjacent 88391116 (107 m2) likely second house. Identity held as farmstead complex-part.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="82004117"; NAME='Topolovec Farmstead'; GERS="bc6c5196-e80c-4ddd-9e65-c97bfd6910c2"
ANG=0; EAVE=6.6; TOTAL=9.4
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.4, 0.33, 0.27, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-110.85323835, 39.657366499999995)
FOOTPRINTS=[
 {'gersId': 'bc6c5196-e80c-4ddd-9e65-c97bfd6910c2', 'version': 1, 'outline': [[-110.8532883, 39.657317], [-110.8531884, 39.657317], [-110.8531883, 39.657416], [-110.8532884, 39.657416], [-110.8532883, 39.657317]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cea387469cb65bc06b0da5f622d44340e6d484a39ab65bc06b0da5f622d443401c7519a39ab65bc0feee1d3526d443409803f3469cb65bc0feee1d3526d44340cea387469cb65bc06b0da5f622d44340",-110.85323835,39.657366499999995)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.6,mat='trim')
    s.walls(U0,U1,V0,V1,0.6,6.6)
    s.roof_hip(U0,U1,V0,V1,6.6,9.4,3.2,over=0.55)
    s.box(CU-1.6,CU+1.6,V0-1.5,V0+0.4,0.6,3.4)  # projecting center porch (stuccoed remnant)
    s.roof_hip(CU-1.8,CU+1.8,V0-1.7,V0+0.5,3.4,4.3,1.0,over=0.3)
    W((U0,V0),(U1,V0),[0.18,0.82],1.0,1.2,3.2); W((U0,V0),(U1,V0),[0.18,0.5,0.82],1.0,4.1,6.0)
    W((CU-1.6,V0-1.5),(CU+1.6,V0-1.5),[0.5],1.1,0.7,3.1,'door')
    for t in (0.3,0.7):
     W((U0,V0),(U0,V1),[t],1.0,1.2,3.2); W((U0,V0),(U0,V1),[t],1.0,4.1,6.0)
     W((U1,V0),(U1,V1),[t],1.0,1.2,3.2); W((U1,V0),(U1,V1),[t],1.0,4.1,6.0)
    W((U0,V1),(U1,V1),[0.3,0.7],1.0,1.2,3.2); W((U0,V1),(U1,V1),[0.3,0.7],1.0,4.1,6.0)
    s.dormer(CU,V0+0.6,'S',6.2,w=1.7,h=1.7,depth=1.8)  # center hipped dormer (gable approx)
    s.band(U0,U1,V0,V1,3.55,3.95,mat='trim',off=0.12)  # flared shingle base / story break
    s.band(U0,U1,V0,V1,6.3,6.6,mat='trim',off=0.09)
    s.chimney(CU+2,CV+1,8.0,9.9,0.7,mat='wall')
    # stage-5 fix: center projection+dormer, porch, shingle upper/stucco lower
    s.box(CU-1.9,CU+1.9,V0-0.7,V0+0.5,3.6,6.9,mat='roof')
    W((CU-1.9,V0-0.7),(CU+1.9,V0-0.7),[0.5],1.3,4.1,6.2)
    s.roof_hip(CU-2.1,CU+2.1,V0-0.9,V0+0.7,6.9,7.9,0.9,over=0.25)
    s.dormer(CU,V0-0.4,'S',6.7,w=1.9,h=1.8,depth=1.6)
    s.walls(U0,U1,V0,V1,3.95,6.6,mat='roof')
    for h in (4.4,5.0,5.6,6.2): s.band(U0,U1,V0,V1,h,h+0.1,mat='trim',off=0.05)
    s.box(CU-2.0,CU+2.0,V0-2.0,V0+0.4,0.55,0.75,mat='trim')
    s.roof_hip(CU-2.2,CU+2.2,V0-2.2,V0+0.5,3.45,4.45,1.1,over=0.3)
    for u in (CU-1.85,CU+1.85): s.column(u,V0-1.85,0.75,3.45,0.16)
    s.rail(((CU-1.85,V0-1.85),(CU+1.85,V0-1.85)),0.75,1.7,n=10)
    s.steps(((CU-2,V0-2),(CU+2,V0-2)),0.5,w=1.8,top=0.75,n=4)
    for t in (0.16,0.84):
     W((U0,V0-0.05),(U1,V0-0.05),[t],1.15,1.1,3.3); W((U0,V0-0.05),(U1,V0-0.05),[t],1.15,4.0,6.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6/hip top 9.4 m 2.5 stories from photos; Overture height 3.11 m ML rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
