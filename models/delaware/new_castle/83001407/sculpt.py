#!/usr/bin/env python3
"""Wesley M.E. Church (DE 896, McClellandville).
Evidence: NPS Text (White Clay Creek Hundred MRA N-6758) + Photo p.1 viewed (facade/side from DE 896). 1854 frame one-story gable-roofed Greek Revival church, one-by-three-bay gable-front plan, rubble stone foundation/full basement, wood-shingle roof, molded box cornice with partial returns and dentil frieze, weatherboard + plain corner pilasters, decorative wood shingles in facade gable (alternating pointed/square rows), small gabled facade vestibule mirroring details with double doors + large rectangular transom, small shed wing each side of vestibule, small square rear apse with window on southeast wall + small wing on its northwest side, side 2/2 sash with plain board surrounds.
MATCH: top candidate, exact name 'Wesley M. E. Church', score 52.1, dist 12.9 m, 184.5 m2 rectangle 15.8x11.6 m = main block + vestibule/shed wings (NE front) + apse (SW rear) merged. Anchor unverified.
Frame u at 43.4 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001407"; NAME="Wesley M.E. Church"; GERS="310776cb-7634-46f8-929b-d95063e21bdf"
ANG=43.4; EAVE=4.8; TOTAL=8.4
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.45, 0.4, 0.34, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="weatherboard"
ANCHOR=(-75.7787826, 39.7116148)
FOOTPRINTS=[
 {'gersId': '310776cb-7634-46f8-929b-d95063e21bdf', 'version': 2, 'outline': [[-75.7788963, 39.7116034], [-75.7788028, 39.711528], [-75.7786689, 39.7116262], [-75.7787624, 39.7117016], [-75.7788963, 39.7116034]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000006ddedd6fd9f152c0785cf9d115db43402002b3e7d7f152c01a18795913db434063fa14b6d5f152c006fd3b9116db4340b0d63f3ed7f152c06441bc0919db43406ddedd6fd9f152c0785cf9d115db4340",-75.7787826,39.7116148)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-8.05,8.05,-5.9,5.9,0,0.35,mat='trim')               # rubble stone foundation
    s.walls(-6.2,5.2,-5.78,5.78,0,4.8)                         # main block, 1x3 bay gable-front
    s.roof_gable(-6.2,5.2,-5.78,5.78,4.8,8.4,axis="u",over=0.42)  # wood-shingle gable, shingled facade gable
    s.walls(5.2,7.9,-1.9,1.9,0,3.4)                            # gabled facade vestibule (NE)
    s.roof_gable(5.2,7.9,-1.9,1.9,3.4,5.0,axis="u",over=0.3)
    s.walls(5.2,7.9,1.9,5.78,0,2.85); s.walls(5.2,7.9,-5.78,-1.9,0,2.85)  # shed wings flanking vestibule
    s.roof_shed_u(5.2,7.9,1.9,5.78,3.35,2.8,over=0.22); s.roof_shed_u(5.2,7.9,-5.78,-1.9,3.35,2.8,over=0.22)
    s.walls(-7.9,-6.2,-2.0,2.0,0,3.2)                          # square rear apse (SW)
    s.roof_gable(-7.9,-6.2,-2.0,2.0,3.2,4.6,axis="u",over=0.25)
    s.walls(-7.9,-6.2,2.0,4.5,0,2.6)                           # small wing NW of apse
    s.roof_shed_u(-7.9,-6.2,2.0,4.5,2.55,3.1,over=0.2)
def openings(s):
    s.win(((7.9,-1.9),(7.9,1.9)),0.5,1.7,0.15,2.65,"door")     # double doors
    s.win(((7.9,-1.9),(7.9,1.9)),0.5,1.7,2.75,3.3)             # large rectangular transom
    for v in (-3.85,3.85): s.win(((7.9,v-1.9),(7.9,v+1.9)),0.5,0.85,1.1,2.3)  # shed-wing windows
    for v,sgn in ((-5.78,1),(5.78,-1)):
        seg=((5.2,v),(-6.2,v)) if sgn>0 else ((-6.2,v),(5.2,v))
        for u in (-3.8,0.0,3.6):
            t=(5.2-u)/11.4 if sgn>0 else (u+6.2)/11.4
            s.win(seg,t,0.85,1.5,3.9)                          # tall side 2/2 sash, 3 bays
    s.win(((-7.9,-2.0),(-6.2,-2.0)),0.5,0.8,1.2,2.6)           # apse southeast window
    s.win(((-7.9,2.0),(-7.9,-2.0)),0.5,0.8,1.2,2.6)
def shingled_gable(s,u,half,eave,ridge,step):
    # Decorative patterned shingles (Photo p.1): white-painted like the
    # weatherboard, so differentiated by trim palette + relief pattern --
    # alternating square courses and pointed/fishscale rows, clipped to
    # the gable triangle. Facade (+u) face only; rear gable stays plain.
    h=eave+0.05; i=0
    while h<ridge-0.18:
        w=half*(ridge-h-0.15)/(ridge-eave)-0.06
        if w>0.25:
            if i%2==0:  # square-shingle course
                s.seg((u,-w),(u,w),h,h+0.15,mat='trim',off=0.035)
            else:       # pointed/fishscale row: downward-pointing shingles
                v=-w+0.27
                while v<w-0.15:
                    s.B.poly(s.T(u,-half),s.T(u,half),(v+half)/(2*half),0.44,
                             [(-.5,h+0.25),(.5,h+0.25),(0,h+0.02)],'trim',0.04)
                    v+=0.5
        h+=step; i+=1
def refine(s):
    shingled_gable(s,5.2,5.78,4.8,8.4,0.32)   # facade gable patterned shingles
    shingled_gable(s,7.9,1.9,3.4,5.0,0.27)    # vestibule gable mirrors facade
    s.band(-6.2,5.2,-5.78,5.78,4.45,4.82,mat='trim',off=0.13)  # molded box cornice / dentil frieze
    for u,v in ((5.2,-5.78),(5.2,5.78),(-6.2,-5.78),(-6.2,5.78),(7.9,-1.9),(7.9,1.9)):
        s.box(u-0.15,u+0.15,v-0.15,v+0.15,0,4.8 if abs(u)<6 else 3.4,mat='trim')  # plain corner pilasters
    s.steps(((7.9,-1.9),(7.9,1.9)),0.5,w=2.2,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One-story gable-front church: eave 4.8 m, ridge 8.4 m from Photo p.1 proportions; Overture height 5.48 m is eave scale, not ridge.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
