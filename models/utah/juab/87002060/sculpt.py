#!/usr/bin/env python3
"""Juab County Jail (45 W. Center, Nephi).
Evidence: 1892 two-story rectangular brick Juab County Jail, sandstone foundation, metal hip roof, segmental brick arches over windows/doors, corbeled brick bands below eaves, 1915 concrete basement heating plant north with large brick chimney (Prairie geometric cast-concrete top), small barred windows. Photos pp.1-4 viewed (NW corner with chimney, south facade 4 bays).
MATCH: Top/nearest candidate score 32.6, 7.4 m, 79.3 m2 11.1x7.3 m jail block; next is Daughters of Utah Pioneers Museum/courthouse block, rejected. Accept nearest <=25 m.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="87002060"; NAME='Juab County Jail'; GERS="78c1c446-0311-4714-94a4-1689afbe55f5"
ANG=0; EAVE=7.0; TOTAL=9.2
WALL=[0.6, 0.38, 0.3, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-111.83706495, 39.70834)
FOOTPRINTS=[
 {'gersId': '78c1c446-0311-4714-94a4-1689afbe55f5', 'version': 2, 'outline': [[-111.8371291, 39.7083728], [-111.8371295, 39.7083077], [-111.8370008, 39.7083072], [-111.8370004, 39.7083723], [-111.8371291, 39.7083728]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000eac1ee8593f55bc01fb0bcf5abda434014419c8793f55bc0a380a3d3a9da434074aecd6b91f55bc0bbc271cfa9da43404a2f206a91f55bc037f28af1abda4340eac1ee8593f55bc01fb0bcf5abda4340",-111.83706495,39.70834)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.7,mat='trim')  # sandstone foundation
    s.walls(U0,U1,V0,V1,0.7,7.0)
    s.roof_hip(U0,U1,V0,V1,7.0,9.2,3.0,over=0.45)  # metal hip
    s.box(U0+1,U1-1,V1,V1+2.2,0,1.1,mat='trim')  # 1915 heating-plant basement north, flat concrete roof ~3ft above grade
    s.box(CU-0.55,CU+0.55,V1+0.7,V1+1.8,0,11.8,mat='wall')  # chimney core (round shaft stage-5)
    for t in (0.16,0.38,0.62,0.84):
     W((U0,V0),(U1,V0),[t],0.85,1.3,3.1,'arch'); W((U0,V0),(U1,V0),[t],0.85,4.2,6.2,'arch')
     W((U0,V1),(U1,V1),[t],0.85,4.2,6.2,'arch')
    for t in (0.3,0.7):
     W((U0,V0),(U0,V1),[t],0.85,1.3,3.1,'arch'); W((U0,V0),(U0,V1),[t],0.85,4.2,6.2,'arch')
     W((U1,V0),(U1,V1),[t],0.85,1.3,3.1,'arch'); W((U1,V0),(U1,V1),[t],0.85,4.2,6.2,'arch')
    W((U0,V0),(U1,V0),[0.5],1.15,0.7,3.0,'door')
    s.band(U0,U1,V0,V1,6.55,7.0,mat='wall',off=0.1)  # corbeled brick below eaves
    s.band(U0,U1,V0,V1,3.55,3.8,mat='wall',off=0.07)
    s.box(CU-1.05,CU+1.05,V1+0.3,V1+2.1,11.7,12.5,mat='trim')  # Prairie cast-concrete chimney cap
    # stage-5 fix: round tapered chimney, small barred windows, corbel bands
    s.cyl(CU,V1+1.25,0.95,0,6.0,mat='wall',seg=14)
    s.cyl(CU,V1+1.25,0.82,6.0,10.5,mat='wall',seg=14)
    s.cyl(CU,V1+1.25,0.72,10.5,12.1,mat='wall',seg=14)
    s.box(CU-0.95,CU+0.95,V1+0.35,V1+2.15,12.1,12.75,mat='trim')
    s.box(CU-0.7,CU+0.7,V1+0.6,V1+1.9,12.75,13.05,mat='trim')
    for t in (0.16,0.38,0.62,0.84):
     for hh in (1.55,4.45):
      W((U0,V0-0.06),(U1,V0-0.06),[t],0.62,hh,hh+1.55,'arch')
      u=U0+Wd*t
      for du in (-0.18,0,0.18): s.box(u+du-0.035,u+du+0.035,V0-0.16,V0-0.08,hh,hh+1.5,mat='roof')
    s.band(U0,U1,V0,V1,6.45,6.75,mat='wall',off=0.13)
    s.band(U0,U1,V0,V1,6.15,6.4,mat='wall',off=0.09)
    s.band(U0,U1,V0,V1,0.65,0.95,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0/hip top 9.2, chimney 12.5 m from photos; Overture height 3.97 m ML low.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
