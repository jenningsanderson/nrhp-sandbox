#!/usr/bin/env python3
"""Bigelow--Ben Lomond Hotel (2510 Washington Blvd., Ogden).
Evidence: 1927 Bigelow/Ben Lomond Hotel: three-part commercial block, 4-story rectangular base, 9-story upper ell, 2-story tower at ell nexus; reinforced concrete frame pressed brick, Italian Renaissance Revival, ornamental terra cotta base/upper ell/tower, flat roofs balustrade parapets, storefronts street level, double-hung sash in tall flat-arched bays upper 11 stories, north/west elevations ornamented, south/east plain. Photo p.1: Washington/25th corner, base + ell tower.
MATCH: Named 'The Bigelow Apratments' point-in score 90, 1575 m2/51x34 m, 12 floors/54 m; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="90000637"; NAME='Bigelow--Ben Lomond Hotel'; GERS="a3eac252-4517-4067-a5ce-784028713f39"
ANG=0; EAVE=47; TOTAL=54
WALL=[0.72, 0.52, 0.4, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.96997065,41.2203351)
FOOTPRINTS=[
 {'gersId': 'a3eac252-4517-4067-a5ce-784028713f39', 'version': 4, 'outline': [[-111.9696551, 41.2204129], [-111.9696537, 41.2205119], [-111.9699123, 41.2205138], [-111.9702144, 41.2205161], [-111.9702304, 41.2205144], [-111.9702433, 41.2205066], [-111.9702509, 41.2204982], [-111.9702535, 41.2204876], [-111.9702554, 41.2203458], [-111.9702569, 41.2202312], [-111.9701134, 41.2202301], [-111.9701137, 41.2202094], [-111.9700439, 41.2202088], [-111.9700436, 41.220229], [-111.9699647, 41.2202284], [-111.9699127, 41.220228], [-111.969771, 41.2202269], [-111.9697155, 41.2202264], [-111.9697154, 41.2202383], [-111.9696891, 41.2202381], [-111.9696885, 41.2202852], [-111.9696568, 41.220285], [-111.9696551, 41.2204129]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001700000093b943d40efe5bc0ea8e6a7d369c4440817c64ce0efe5bc07d70e3bb399c44403e1f0a0b13fe5bc089a8d3cb399c4440ee8623fe17fe5bc0e8de1edf399c444071653f4118fe5bc00626dcd0399c444071aa5a7718fe5bc0adc66d8f399c4440881a3b9718fe5bc0d7e9f648399c444017d522a218fe5bc036960bf0389c44401df11aaa18fe5bc0cd678a4a349c4440f98d65b018fe5bc088c73489309c4440549a835616fe5bc0238cfa7f309c4440b3b9c55716fe5bc0caa255d22f9c4440cb8b023315fe5bc04d254dcd2f9c44406c6cc03115fe5bc0be50c076309c44409131d2e613fe5bc041d3b771309c4440679eb70c13fe5bc0edd45c6e309c4440fd6662ba10fe5bc088992265309c444028bb99d10ffe5bc0a0dbf060309c44405d5b2ed10ffe5bc0cfe9c3c4309c444069f2de620ffe5bc0a66a16c3309c4440abb35a600ffe5bc07be5304e329c4440041665db0efe5bc05166834c329c444093b943d40efe5bc0ea8e6a7d369c4440",-111.96997065,41.2203351)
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
     block(s,U0+0.8,U1-0.8,V0+0.8,V1-0.8,15)  # 4-story base
     block(s,U0+1.2,U0+17,V0+1,V1-1,47)  # west ell leg
     block(s,U0+1.2,U1-6,V1-15,V1-1,47)  # north ell leg
     block(s,U0+5,U0+14,V1-13,V1-4,54)  # 2-story tower at nexus (to total)

def openings(s):
     for b in (1.2,5.2,9.2,12.4):
      rows(s,((U0+2,V1-0.8),(U1-2,V1-0.8)),13,1.9,b,b+2.4,'arch' if b<2 else 'rect')
      rows(s,((U0+0.8,V1-2),(U0+0.8,V0+2)),9,1.9,b,b+2.4,'arch' if b<2 else 'rect')
     for i in range(8):
      b=16.5+i*3.8
      rows(s,((U0+1.2,V1-2),(U0+1.2,V0+2)),8,1.25,b,b+2.2)
      rows(s,((U0+2,V1-1),(U1-7,V1-1)),11,1.25,b,b+2.2)
      rows(s,((U0+17,V0+2),(U0+17,V1-16)),5,1.25,b,b+2.2)
      rows(s,((U1-6,V1-14),(U0+18,V1-15)),8,1.25,b,b+2.2)
     rows(s,((U0+6,V1-4),(U0+13,V1-4)),3,1.3,48.5,51,'arch')
     rows(s,((U0+5,V1-5),(U0+5,V1-12)),3,1.3,48.5,51,'arch')

def refine(s):
     s.band(U0+0.7,U1-0.7,V0+0.7,V1-0.7,14.4,15.05,mat='trim',off=0.16)  # terra cotta base cornice
     s.band(U0+1.1,U0+17.1,V0+0.9,V1-0.9,46.3,47.05,mat='trim',off=0.16)
     s.band(U0+1.1,U1-5.9,V1-15.1,V1-0.9,46.3,47.05,mat='trim',off=0.16)
     s.band(U0+4.9,U0+14.1,V1-13.1,V1-3.9,53.3,54.0,mat='trim',off=0.16)  # balustrade parapet band

def stage5(s):
    # Bigelow: balustrade parapets, terra-cotta trim, storefront rhythm
    s.rail(((U0+1.0,V1-0.95),(U1-1.0,V1-0.95)),15.05,15.95,n=30)  # base balustrade, north
    s.rail(((U0+0.95,V1-1.0),(U0+0.95,V0+1.0)),15.05,15.95,n=22)  # base balustrade, west
    s.rail(((U0+1.45,V1-1.25),(U1-6.3,V1-1.25)),47.05,47.95,n=26)  # ell balustrade, north
    s.rail(((U0+1.45,V1-1.3),(U0+1.45,V0+1.3)),47.05,47.95,n=20)  # ell balustrade, west
    s.rail(((U0+5.3,V1-4.3),(U0+13.7,V1-4.3)),53.15,54.0,n=12)  # tower balustrade
    s.rail(((U0+5.3,V1-4.3),(U0+5.3,V1-12.7)),53.15,54.0,n=12)
    for h in (4.05,14.35): s.band(U0+0.65,U1-0.65,V0+0.65,V1-0.65,h,h+0.55,mat='trim',off=0.17)  # terra-cotta base bands
    for i in range(14):  # storefront piers, north
        u=U0+1.6+i*(Wd-3.2)/13; s.box(u-0.30,u+0.30,V1-1.05,V1-0.45,0,4.05,mat='trim')
    for i in range(10):  # storefront piers, west
        v=V0+1.6+i*(Dp-3.2)/9; s.box(U0+0.45,U0+1.05,v-0.30,v+0.30,0,4.05,mat='trim')
    s.box(U0+0.45,U1-0.45,V1-1.15,V1-0.35,4.05,4.45,mat='roof')  # storefront canopy/sign band
    s.box(U0+0.35,U0+1.15,V0+0.45,V1-0.45,4.05,4.45,mat='roof')
    s.brackets(((U0+2,V1-1.15),(U1-7,V1-1.15)),46.9,n=22); s.brackets(((U0+1.15,V0+2),(U0+1.15,V1-2)),46.9,n=16)
    for b in (5.2,9.2,12.4):  # plain south/east treatment, sparse small windows
        rows(s,((U0+3,V0+0.8),(U1-3,V0+0.8)),7,1.1,b,b+2.0)
        rows(s,((U1-0.8,V0+3),(U1-0.8,V1-3)),5,1.1,b,b+2.0)
    for i in range(6):
        b=16.5+i*5.2; rows(s,((U0+3,V0+1),(U0+16,V0+1)),4,1.05,b,b+2.0)

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Base 15, ell eave 47, tower/total 54 (Overture h54/12 floors); flat roofs flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
