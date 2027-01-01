#!/usr/bin/env python3
"""Odessa Jail (86001916), Main and Second Sts., Odessa.
Evidence: 1913 one-story square jail, approx 18x18 ft (5.49x5.49 m), stretcher-bonded
soft yellow brick, simple brick cornice on three sides, rectangular openings with
concrete-covered sills/lintels, west entrance single-leaf barred door with iron-plate
inner door, double-hung windows with metal grates and iron bars on north/west/south,
two cage cells inside. Nomination Section 7 read; Photos PDF viewed (west door close-up
looking east, caption page; no full elevation/roof view). Mapillary search 300 m: 0 images.
MATCH: GERS da43b770-8bfd-4153-9aff-4c68f4ca58af v4 score 21.8 dist 18.2m area 115.5m2
sources ['Microsoft ML Buildings'] evidence ['dist 18.2m']. Nearest footprint <=25m at
Main/Second NE-corner site, assumptive; footprint 14.3x8.5m is ~3.8x documented 30m2
plan (ML merged/inflated, possibly jail+adjacent park structure), so documented square
is modelled in the western portion aligned to footprint west edge, identity_held.
Rejected: 309m2 unnamed 35.3m south, 46.5m2 37.9m north (house-like, h6.1m),
named Odessa Post Office/Town Offices 144-167m north.
Anchor = footprint ring vertex-mean (-96.32884185,45.26002315), never NRHP point.
Frame: u at -1deg (footprint long axis E-W); jail bounds u -7.0..-1.51, v -2.75..2.75 m.
Roof form undocumented (cornice on 3 sides, no roof photo): low flat roof behind
parapet/cornice inferred and flagged. No procedural generator."""
import math, sys
from pathlib import Path
REF="86001916"; NAME="Odessa Jail"; GERS="da43b770-8bfd-4153-9aff-4c68f4ca58af"
ANG=-1.0; EAVE=3.6; TOTAL=3.9
U0,U1,V0,V1=-7.0,-1.51,-2.75,2.75
WALL=[0.78,0.64,0.42,1]; ROOF=[0.36,0.34,0.32,1]; ACCENT=[0.18,0.17,0.16,1]; TEXTURE="brick"
ANCHOR=(-96.32884185,45.26002315)
FOOTPRINTS=[{'gersId':'da43b770-8bfd-4153-9aff-4c68f4ca58af','version':4,'outline':[[-96.328933,45.259988],[-96.3287534,45.2599847],[-96.3287507,45.2600583],[-96.3289303,45.2600616],[-96.328933,45.259988]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d064ff3c0d1558c01dad6a4947a14640b95cb34b0a1558c0edfabb2d47a14640604260400a1558c0d4c6229749a14640764aac310d1558c00479d1b249a14640d064ff3c0d1558c01dad6a4947a14640",-96.32884185,45.26002315)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: documented 18ft square massing in west of oversize footprint, flat roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.12,U1+0.12,V0-0.12,V1+0.12,EAVE,TOTAL,mat='roof')
    # Stage 2: west barred door + grated double-hung windows N/W/S (none documented E)
    W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
    s.win(W,0.62,1.0,0.05,2.25,'door')
    s.win(W,0.22,0.85,1.25,2.55)
    for t in (0.28,0.72):
        s.win(N,t,0.85,1.25,2.55); s.win(S,t,0.85,1.25,2.55)
    # Stage 3: brick cornice 3 sides (N/W/S), concrete lintels/sills, iron bars, step
    s.band(U0,U1,V0,V1,3.28,3.6,mat='accent',off=0.09)
    s.box(U0-0.14,U0-0.02,-1.35,0.15,2.3,2.62,mat='trim')  # west door lintel (photo)
    for v in (-1.55,0.95):
        s.box(U0-0.1,U0-0.02,v,v+0.95,2.58,2.74,mat='trim')
    for u in (-5.95,-3.55):
        s.box(u,u+0.95,V1+0.02,V1+0.1,2.58,2.74,mat='trim')
        s.box(u,u+0.95,V0-0.1,V0-0.02,2.58,2.74,mat='trim')
    for i in range(7):  # door bars
        s.column(U0-0.09,-0.95+i*0.14,0.1,2.2,0.018,mat='accent')
    for u in (-5.75,-5.5,-5.25,-3.35,-3.1,-2.85):
        s.column(u,V1+0.08,1.28,2.52,0.016,mat='accent')
        s.column(u,V0-0.08,1.28,2.52,0.016,mat='accent')
    s.steps(((U0,V1),(U0,V0)),0.62,w=1.5,top=0.3,n=2)
    s.band(U0,U1,V0,V1,0,0.35,mat='trim',off=0.04)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 3.9m inferred: one-story brick jail, door photo proportion; roof form undocumented, flat behind cornice.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
