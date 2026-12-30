#!/usr/bin/env python3
"""Bespoke HELD rebuild: Gilman State Bank 83003993. Docstring: one-storey rectangular brick Prairie, 30x60ft, primary N+E, red corbelling vs buff pressed brick, pilasters red bases/crowns, water table/stringcourse, metal cornice parapet coping, N entrance+2 windows sign, E rear entrance+4 windows+1, large fixed+transom, basement windows, flat roof chimney rear S. Caption E/W discrepancy flagged, modelled east per Section 7."""
import argparse, json, math, sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import polygon_walls, polygon_cap, rect_pts, onion_dome, ModelSpec, cli_main
import footprints
FOOTPRINTS=[
 {'gersId':'8275edac-6a9d-4bbd-8485-2c5a4e907ce0','version':4,
  'outline':[[-112.3603796,47.5137409],[-112.3602697,47.5137386],[-112.3602623,47.5139025],[-112.3603721,47.5139048],[-112.3603796,47.5137409]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from manual_lib import Builder, P
# Footprint cache lives in sibling repo (restructured .cache-nrhp-match has no
# overture-montana.json); point manual_lib.ROOT there only for footprint().
ml.ROOT=Path.home()/"workspace/helena-procedural-buildings"
import build_nrhp_models as bm

REF="83003993"; NAME="Gilman State Bank"
# STAGE 7 IDENTITY RESOLVED (see README): bank is the WEST footprint
# 8275edac (Microsoft ML), NOT east OSM d427549c. Satellite roof, 2235
# Gilman Main St address point and Waymarking GPS all fall in/on west;
# east rectangle is empty dirt between bank and Center St.
GERS="8275edac-6a9d-4bbd-8485-2c5a4e907ce0"; HELD=True  # pending judge
ANCHOR_LON=-112.36032092568146; ANCHOR_LAT=47.513821687580645  # west footprint area centroid, Overture 2026-12-16.0
PHI_DEG=-1.8  # local +x angle CCW from east; long axis ~N (west polygon tilt), east facade to Center St
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.55, 0.26, 0.18, 1]; TEXTURE="brick"
EAVE=5.4; TOTAL=5.4; NOTE="Stage7 identity resolved: WEST ML footprint 8275edac 8.27x18.13m/150m2 at Main/Center SW corner (nomination 30x60ft, primary N+E, party S+W); east OSM d427549c is empty lot, rejected; parapet 5.4 estimated; held pending judge."

walls, cap, onion = polygon_walls, polygon_cap, onion_dome


PTS=rect_pts(-4.135,4.135,-9.065,9.065)  # west polygon 8.27x18.13m (nomination 30x60ft)
def stage1(B):
    walls(B,PTS,5.4); cap(B,PTS,5.15,"roof")                # flat roof below parapet
    for i in range(4): B.strip(PTS[i],PTS[(i+1)%4],5.15,5.52,"trim",0.10)  # coping
def stage2(B):
    N=[[-4.135,9.065],[4.135,9.065]]
    B.door(N[0],N[1],0.5,w=1.5,h0=0.55,h1=3.35,double=True)
    for t in (0.16,0.84):
        B.rect(N[0],N[1],t,1.65,1.15,3.85,mat="roof",mullions=2)   # large fixed+transom
        B.rect(N[0],N[1],t,1.25,0.12,0.62,mat="roof")              # basement window
    E=[[4.135,-9.065],[4.135,9.065]]
    for t in (0.18,0.40,0.62,0.84): B.rect(E[0],E[1],t,1.35,1.15,3.85,mat="roof",mullions=2)
    B.door(E[0],E[1],0.055,w=1.15,h0=0.55,h1=3.1)                  # rear entrance (S end)
    B.rect(E[0],E[1],0.955,1.1,1.15,3.6,mat="roof")
    B.steps(N[0],N[1],0.5,w=2.6,top=0.55,n=2)  # stoop projects N, real feature, labelled
def stage3(B):
    # red pilasters bases/crowns N+E, water table, stringcourse, cornice, sign band
    N=[[-4.135,9.065],[4.135,9.065]]; E=[[4.135,-9.065],[4.135,9.065]]
    for edge,ts in ((N,(0.03,0.34,0.66,0.97)),(E,(0.03,0.29,0.51,0.73,0.97))):
        for t in ts:
            B.poly(edge[0],edge[1],t,0.55,[(-.5,0.55),(.5,0.55),(.5,4.75),(-.5,4.75)],"accent",0.09)
            B.poly(edge[0],edge[1],t,0.72,[(-.5,0.30),(.5,0.30),(.5,0.62),(-.5,0.62)],"accent",0.11)
            B.poly(edge[0],edge[1],t,0.72,[(-.5,4.55),(.5,4.55),(.5,4.9),(-.5,4.9)],"accent",0.11)
    for edge in (N,E):
        B.strip(edge[0],edge[1],0.72,0.98,"accent",0.08)   # water table
        B.strip(edge[0],edge[1],4.02,4.28,"accent",0.08)   # stringcourse
        B.strip(edge[0],edge[1],4.82,5.15,"trim",0.12)     # pressed-metal cornice
    B.strip(N[0],N[1],4.30,4.78,"trim",0.10)               # sign band, lettering not fabricated
    B.chimney(0,-7.6,5.15,6.55,w=0.8)


def stage4(B):
    # JUDGE FIX (held form): north front sign/cornice plain; add dentil row
    # and east basement windows. Siting unchanged.
    N=[[-4.135,9.065],[4.135,9.065]]; E=[[4.135,-9.065],[4.135,9.065]]
    for i in range(14):
        t=0.04+i*0.07
        B.poly(N[0],N[1],t,0.28,[(-.5,4.82),(.5,4.82),(.5,5.12),(-.5,5.12)],"accent",0.14)
    for t in (0.18,0.40,0.62,0.84):
        B.rect(E[0],E[1],t,1.1,0.12,0.62,mat="roof")

def stage6(B):
    # ROUND 6 rematch fix: east egg-and-dart dentil row (Section 7), parapet
    # pilaster-echo caps N+E, plain S/W party-wall bands, proud concrete sign
    # panel (lettering not fabricated), south chimney batter.
    N=[[-4.135,9.065],[4.135,9.065]]; E=[[4.135,-9.065],[4.135,9.065]]
    for i in range(26):
        t=0.03+i*0.037
        B.poly(E[0],E[1],t,0.28,[(-.5,4.82),(.5,4.82),(.5,5.12),(-.5,5.12)],"accent",0.14)
    for edge,ts in ((N,(0.03,0.34,0.66,0.97)),(E,(0.03,0.29,0.51,0.73,0.97))):
        for t in ts:
            B.poly(edge[0],edge[1],t,0.72,[(-.5,5.15),(.5,5.15),(.5,5.52),(-.5,5.52)],"accent",0.13)
    W=[[-4.135,9.065],[-4.135,-9.065]]; S=[[4.135,-9.065],[-4.135,-9.065]]
    for edge in (W,S):  # party walls: plain, no openings (Section 7)
        B.strip(edge[0],edge[1],0.72,0.98,"accent",0.05)
        B.strip(edge[0],edge[1],4.82,5.15,"trim",0.08)
    B.strip(N[0],N[1],4.34,4.74,"trim",0.16)  # cast-concrete sign panel, proud
    B.box("accent",-0.55,0.55,-8.15,-7.05,5.15,5.7)  # chimney batter base

def build(stage):
    B=Builder(PTS)
    stage1(B)
    if stage>=2: stage2(B)
    if stage>=3: stage3(B)
    if stage>=4: stage4(B)  # independent judge fix, tranche E
    if stage>=6: stage6(B)  # round 6 rematch fix, sculptor not judge
    if stage>=6:  # rotate local frame into plan (glTF x=east, z=-north)
        th=math.radians(PHI_DEG); c,sn=math.cos(th),math.sin(th)
        for bucket in B.g.materials.values():
            p=bucket["positions"]; n=bucket["normals"]
            for i in range(0,len(p),3):
                u,v=p[i],-p[i+2]; p[i]=u*c-v*sn; p[i+2]=-(u*sn+v*c)
                nu,nv=n[i],-n[i+2]; n[i]=nu*c-nv*sn; n[i+2]=-(nu*sn+nv*c)
    return B

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, NOTE, photo_credit='NRHP nomination Photos PDF')
def main():
    cli_main(SPEC, build, Path(__file__).parent, wall_color_from_stage=6,
             extras_factory=lambda stage: {"held":HELD,"stage":stage,"sculptOriginLocal":[0,0],"sculptOriginLonLat":[ANCHOR_LON,ANCHOR_LAT],"phiDeg":PHI_DEG,"overtureBuildingId":GERS,"overtureRelease":"2026-12-16.0","footprint":"8.27x18.13m 150m2 Microsoft ML 8275edac (west); east OSM d427549c w1083238379 rejected as empty lot","stage7":"identity resolved WEST: satellite white roof inside west polygon, east rectangle empty dirt to Center St; NAD 2235 Gilman Main St point (-112.360306,47.513790) inside west; Waymarking GPS (-112.360300,47.513917) at west north edge; nomination corner Main+Center, primary N+E party S+W; re-anchored west centroid, held pending judge","heightNote":NOTE,"inference":"manual bespoke sculpt; no photo textures",
        "method":"manual bespoke sculpt.py (tranche E rebuild); manual_lib primitives; no generic generator, no photo textures"},
             held=HELD, set_bm_root=True, final_stage=6)
if __name__=="__main__": main()
