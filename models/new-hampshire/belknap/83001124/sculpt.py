#!/usr/bin/env python3
"""Alton Bay Railroad Station (83001124), NH 11, Alton.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-belknap-1).
1.5-story Shingle Style wooden station, rectangular, gable roof flaring eaves; west street/track porch under main gable, attached shed-roof porch north+east lakeside; shingle walls/asphalt roof, pent across gables; west wall central 3-sided office projection, 3-bay sections each side with paneled doors, 1/1 sash, diamond-paned horizontal window; west roof gabled dormer 2 windows + semaphore; south/north triple windows + 2 diamond gable windows; east triple + pair diamond windows; tall brick chimney east roof slope. Photo 1 south gable viewed.
MATCH: CONFIDENT top candidate 1e0da692 score39.3 dist0.7m area180.4m2; bandstand candidate rejected by name.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 124deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001124"; NAME="Alton Bay Railroad Station"; GERS="1e0da692-ef46-4b1f-9c14-d639513ae7be"
ANG=124; EAVE=3.6; TOTAL=7.5
WALL=[0.82, 0.8, 0.75, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.16, 0.2, 0.22, 1]; TEXTURE="shingle"
ANCHOR=(-71.2375802, 43.4734352)
FOOTPRINTS=[{'gersId': '1e0da692-ef46-4b1f-9c14-d639513ae7be', 'version': 2, 'outline': [[-71.2375799, 43.4735238], [-71.2376945, 43.4734663], [-71.2375805, 43.4733466], [-71.2374659, 43.4734041], [-71.2375799, 43.4735238]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f72b538234cf51c05770896d9cbc45401afcfd6236cf51c00a21318b9abc4540b66ad78434cf51c01e56139f96bc4540939a2ca432cf51c06ba56b8198bc4540f72b538234cf51c05770896d9cbc4540",-71.2375802,43.4734352)
T,_th=uv_transform(ANG)

def diamond(s,seg,t,w,hc,hh):
    a,b=s.T(*seg[0]),s.T(*seg[1])
    s.B.poly(a,b,t,w+0.22,[(0,hc+hh+0.11),(.5,hc),(0,hc-hh-0.11),(-.5,hc)],'trim',0.055)
    s.B.poly(a,b,t,w,[(0,hc+hh),(.5,hc),(0,hc-hh),(-.5,hc)],'accent',0.09)
    s.B.poly(a,b,t,0.06,[(-.5,hc-hh),(.5,hc-hh),(.5,hc+hh),(-.5,hc+hh)],'trim',0.1)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8,8,-3.6,3.6,0,3.6)
    # stage5: symmetric main gable (was asymmetric extended gable) + flaring eaves
    s.roof_gable(-8,8,-3.6,3.6,4.05,7.5,axis='u',over=0.45)
    s.roof_shed_v(-8.3,8.3,3.35,4.55,4.15,3.55,over=0.05)   # flared eave +v
    s.roof_shed_v(-8.3,8.3,-4.55,-3.35,3.55,4.15,over=0.05) # flared eave -v
    # attached shed porches: west/street (+v, under flare) and lakeside north+east (-v)
    s.roof_shed_v(-8,8,3.6,5.65,3.55,2.95,over=0.18)
    s.roof_shed_v(-8,8,-5.65,-3.6,2.95,3.55,over=0.18)
    s.box(-8,8,3.6,5.65,0,0.18,mat='trim'); s.box(-8,8,-5.65,-3.6,0,0.18,mat='trim')
    for u in range(-7,8,2):
        s.column(u,5.4,0.18,2.95,r=0.11); s.column(u,-5.4,0.18,2.95,r=0.11)
    # pent roofs across both gable ends, on brackets
    s.roof_shed_u(7.7,8.45,-3.7,3.7,4.75,4.35,over=0.08)
    s.roof_shed_u(-8.45,-7.7,-3.7,3.7,4.35,4.75,over=0.08)
    for v in (-3,-1.5,0,1.5,3):
        s.box(7.95,8.3,v-0.08,v+0.08,3.95,4.4,mat='trim')
        s.box(-8.3,-7.95,v-0.08,v+0.08,3.95,4.4,mat='trim')
    # west front +v: doors/windows, central projection
    s.prism([(-1.7,3.6),(1.7,3.6),(1.15,4.65),(-1.15,4.65)],0,3.3,cap='roof')  # 3-sided office projection
    for t in (0.16,0.34,0.66,0.84): s.win(((-8,3.6),(8,3.6)),t,1.0,1.1,2.9)
    for t in (0.25,0.75): s.win(((-8,3.6),(8,3.6)),t,1.1,0.3,2.8,'door')
    s.win(((-1.15,4.65),(1.15,4.65)),0.5,1.0,1.1,2.9)
    s.win(((1.7,3.6),(1.15,4.65)),0.5,0.7,1.1,2.9); s.win(((-1.15,4.65),(-1.7,3.6)),0.5,0.7,1.1,2.9)
    diamond(s,((-8,3.6),(8,3.6)),0.5,2.2,3.25,0.32)  # diamond-paned horizontal window, west
    for t in (0.35,0.5,0.65):
        s.win(((-8,-3.6),(8,-3.6)),t,1.0,1.1,2.9)
    for t in (0.14,0.86): diamond(s,((-8,-3.6),(8,-3.6)),t,1.15,2.15,0.55)  # east diamond pair
    for seg in [((-8,-3.6),(-8,3.6)),((8,-3.6),(8,3.6))]:
        for t in (0.3,0.5,0.7): s.win(seg,t,1.0,1.1,2.9)
        for t in (0.42,0.58): diamond(s,seg,t,0.95,5.35,0.72)  # 2 diamond gable windows each end
    s.dormer(0,3.55,'N',4.15,w=2.0,h=1.6,depth=1.7)  # west dormer on symmetric slope
    s.chimney(4.5,-1.8,5.2,8.1,w=0.85,mat='wall')
    s.band(-8,8,-3.6,3.6,3.35,3.65,mat='trim',off=0.08)
    s.column(-3.2,5.0,0,5.6,r=0.07,mat='trim')  # semaphore post
    s.box(-3.9,-2.5,4.95,5.05,5.0,5.25,mat='accent')
    for u in range(-7,8,2): s.column(u,-5.45,0,0.95,r=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6/total 7.5m from 1.5-story form + Photo 1 gable proportion; chimney to 8.1.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
