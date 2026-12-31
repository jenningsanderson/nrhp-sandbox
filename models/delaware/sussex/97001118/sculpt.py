#!/usr/bin/env python3
"""Edgar and Rachel Ross House (413 High St., Seaford), c.1894-97. Evidence: NPS Text Sec.7 + Photos 1-8 viewed (exterior 1-3). Two-and-one-half-story brick foursquare, hipped roof with dormers on all elevations (north two-window hipped dormer, others one-window shed), one-story north+west porch with classical columns and shallow sawtooth arches, SE two-story brick ell, SW two-story clapboard ell, segmental-arch 2/1 sash, denticulated cornice, open eaves with ogee rafter ends, two parged corbeled chimneys. MATCH: top candidate point-in-footprint score 90, area 114.5 m2; rectangle read as main block + porch strips + rear ells. East one-story brick office addition lies outside this footprint and is not modelled. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="97001118"; NAME="Ross, Edgar and Rachel, House"; GERS="48c94c82-2867-48f2-9005-b1af1b768e8a"
ANG=0; EAVE=6.2; TOTAL=9.4
WALL=[0.42, 0.26, 0.22, 1]; ROOF=[0.22, 0.21, 0.23, 1]; ACCENT=[0.16, 0.2, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-75.60972256, 38.64356354)
FOOTPRINTS=[
 {'gersId': '48c94c82-2867-48f2-9005-b1af1b768e8a', 'version': 4, 'outline': [[-75.6097604, 38.6435144], [-75.6096613, 38.6435167], [-75.6096658, 38.6436372], [-75.6097649, 38.643635], [-75.6097604, 38.6435144]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000056197c5006e752c0a6400bae5e524340c248d4b004e752c0057756c15e524340571fb4c304e752c0983e2ab462524340ebef5b6306e752c0cec7b5a16252434056197c5006e752c0a6400bae5e524340",-75.60972256,38.64356354)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-3.65,5.15,-5.45,8.15,0,0.4,mat='trim')       # brick foundation plinth
    s.walls(-2.2,5.0,-0.4,6.6,0.35,6.2)                # 2.5-story brick foursquare main block (7.2x7.0, dominant)
    s.roof_hip(-2.2,5.0,-0.4,6.6,6.2,9.4,inset=2.4,over=0.5)  # steep hipped roof
    s.roof_hip(-3.65,5.15,6.35,8.15,3.05,3.85,inset=1.15,over=0.12)  # north porch hipped roof (Photo 1-2)
    s.roof_hip(-3.65,-1.95,-0.9,8.15,3.05,3.85,inset=1.15,over=0.12)  # west porch hipped roof, wraps corner
    for u in (-3.25,-0.4,2.3,4.75): s.column(u,7.8,0.35,3.05,0.13)
    for v in (-0.6,2.3,5.2): s.column(-3.3,v,0.35,3.05,0.13)
    s.walls(-3.45,0.4,-5.3,-0.4,0.35,5.0,mat='trim')   # SW clapboard ell, 2 story, subordinate
    s.roof_gable(-3.45,0.4,-5.3,-0.4,5.0,6.2,axis="v",over=0.35)
    s.walls(0.4,5.0,-5.3,-0.4,0.35,5.0)                # SE original brick ell, 2 story, subordinate
    s.roof_gable(0.4,5.0,-5.3,-0.4,5.0,6.2,axis="v",over=0.35)
def openings(s):
    north=((-2.2,6.6),(5.0,6.6))
    s.win(north,0.3,1.15,0.4,2.9,"door")
    for t in (0.08,0.58,0.86): s.win(north,t,0.95,1.0,2.85,"arch")
    for t in (0.14,0.45,0.78): s.win(north,t,0.95,3.95,5.75,"arch")  # segmental-arch 2/1 sash
    west=((-2.2,6.6),(-2.2,-0.4))
    for t in (0.3,0.72):
        s.win(west,t,0.95,1.0,2.85,"arch"); s.win(west,t,0.95,3.95,5.75,"arch")
    east=((5.0,-0.4),(5.0,6.6))
    for t in (0.35,0.75):
        s.win(east,t,0.95,1.0,2.85,"arch"); s.win(east,t,0.95,3.95,5.75,"arch")
    south=((5.0,-5.3),(-3.45,-5.3))
    for t in (0.12,0.3,0.58,0.8): s.win(south,t,0.9,0.95,2.55)
    for t in (0.18,0.45,0.72): s.win(south,t,0.9,3.35,4.8)
    s.win(south,0.45,1.05,0.4,2.75,"door")               # rear entry, brick ell
    clap=((-3.45,-0.4),(-3.45,-5.3))
    for t in (0.3,0.65):
        s.win(clap,t,0.9,0.95,2.55); s.win(clap,t,0.9,3.35,4.8)       # clapboard ell 4/4 sash
def refine(s):
    s.band(-2.2,5.0,-0.4,6.6,5.95,6.25,mat='trim',off=0.16)   # denticulated cornice / open eave
    s.box(-3.7,5.2,7.9,8.2,2.82,3.08,mat='trim')            # porch cornice / sawtooth-arch frieze line
    s.box(-3.7,-3.4,-1.05,8.2,2.82,3.08,mat='trim')
    # north dormer: two windows, hipped roof, denticulated cornice (Photo 2)
    s.walls(0.55,2.75,6.0,7.35,6.55,8.25,mat='wall',sides="NEW")
    s.roof_hip(0.55,2.75,6.0,7.35,8.25,9.05,inset=0.65,over=0.18)
    s.band(0.55,2.75,6.0,7.35,8.02,8.28,mat='trim',off=0.1)
    for u in (1.1,2.2): s.win(((0.55,7.35),(2.75,7.35)),(u-0.55)/2.2,0.72,6.85,8.0)
    # one-window shed dormers, other elevations (documented shed form, not gable)
    s.walls(-2.35,-1.0,2.55,3.75,6.55,7.95,sides="NSW"); s.roof_shed_u(-2.35,-1.0,2.55,3.75,7.95,8.45,over=0.12)
    s.win(((-2.35,2.55),(-2.35,3.75)),0.5,0.72,6.85,7.8)
    s.walls(3.8,5.15,2.55,3.75,6.55,7.95,sides="NSE"); s.roof_shed_u(3.8,5.15,2.55,3.75,8.45,7.95,over=0.12)
    s.win(((5.15,2.55),(5.15,3.75)),0.5,0.72,6.85,7.8)
    s.walls(1.05,2.25,-0.55,0.8,6.55,7.95,sides="EWS"); s.roof_shed_v(1.05,2.25,-0.55,0.8,7.95,8.45,over=0.12)
    s.win(((1.05,-0.55),(2.25,-0.55)),0.5,0.72,6.85,7.8)
    s.chimney(-0.6,3.1,7.6,9.55,w=0.8,mat='trim')            # two parged corbeled chimneys on main roof
    s.chimney(3.4,3.1,7.6,9.55,w=0.8,mat='trim')
    # surviving two-story porch off brick ell, south side (Photo 3)
    s.roof_hip(0.7,4.7,-6.15,-5.25,2.75,3.25,inset=0.7,over=0.1)
    for u in (0.95,2.7,4.45): s.column(u,-5.95,0.35,2.75,0.11)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.2 m, hipped ridge 9.4 m from Photos 1-3 (2.5 stories); Overture height 4.12 m is below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
