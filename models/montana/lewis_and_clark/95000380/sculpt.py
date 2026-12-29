#!/usr/bin/env python3
"""Bespoke HELD rebuild: C.B. Power Bungalow 95000380. Docstring: 5-building complex; bungalow rectangular extended clipped gable, projecting eaves, east 2 shed dormers, 2 tall stone chimneys, recessed entrance clipped gable stone piers log purlins, sun porch south, cedar logs chinked, 6/1 windows, west pergola+shed dormer+third chimney, south balcony under gable French doors, stone foundation."""
import argparse, json, math, sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import polygon_walls, polygon_cap, rect_pts, onion_dome, ModelSpec, cli_main
import manual_lib as ml
from manual_lib import Builder, P
# Footprint cache lives in sibling repo (restructured .cache-nrhp-match has no
# overture-montana.json); point manual_lib.ROOT there only for footprint().
ml.ROOT=Path.home()/"workspace/helena-procedural-buildings"
import build_nrhp_models as bm

REF="95000380"; NAME="Power, C. B., Bungalow"; GERS="c21c2542-f651-406c-87c6-4a6ff2d6646a"; HELD=True  # pending judge (was premature False)
ANCHOR_LON=-112.06816142173028; ANCHOR_LAT=47.04658408277653  # footprint centroid, Overture 2026-12-16.0 ML
PHI_DEG=-31.0  # local +x (east facade normal) CCW from east; long axis NNW-SSE per footprint min-rect
SCALE_X=0.88; SCALE_Y=0.68  # main block 11x22 est -> 9.7x15.0m, vs footprint min-rect 10.2x14.6m/138m2
WALL=[0.45, 0.32, 0.2, 1]; ROOF=[0.34, 0.3, 0.26, 1]; ACCENT=[0.16, 0.2, 0.22, 1]; TEXTURE="clapboard"
EAVE=4.3; TOTAL=7.4; NOTE="Rematched round6 to larger of 2 footprints inside NAD27-corrected nomination boundary at Bungalow Dr terminus; main block scaled 9.7x15.0m, porches project beyond ML polygon; other complex buildings unmodelled."

walls, cap, onion = polygon_walls, polygon_cap, onion_dome


PTS=rect_pts(-5.5,5.5,-11.0,11.0)  # estimated 11x22m, ridge N-S, east=+x
def stage1(B):
    B.box("trim",-5.68,5.68,-11.18,11.18,0,0.65)            # stone foundation
    walls(B,PTS,4.3,h0=0.65)
    # clipped gable (jerkinhead): main slopes + clipped end slopes
    for s in (-1,1):
        B.roof_quad("roof",([s*5.95,-11.45],4.3),([s*5.95,11.45],4.3),([0,9.2],7.4),([0,-9.2],7.4))
    for s in (-1,1):
        B.g.triangle("roof",P([-5.95,s*11.45],4.3),P([5.95,s*11.45],4.3),P([0,s*9.2],7.4))
        B.g.triangle("wall",P([-5.5,s*11.0],4.3),P([5.5,s*11.0],4.3),P([0,s*11.0],6.55))
    B.box("wall",5.5,8.0,-2.2,2.2,0,3.15)                   # east entrance porch mass
    B.gable(5.5,8.0,-2.2,2.2,3.15,4.35,axis="x",over=0.2)
    if STAGE>=7:
        B.box("wall",-1.5,5.5,-13.3,-11.0,0,2.9)            # sun porch mass (glazing stage7)
    else:
        B.box("accent",-1.5,5.5,-13.3,-11.0,0,2.9)          # south sun porch (glazed accent)
    B.box("roof",-1.7,5.7,-13.5,-10.9,2.9,3.18)
def stage2(B):
    E=[[5.5,-11.0],[5.5,11.0]]
    B.door([8.0,-2.2],[8.0,2.2],0.5,w=1.3,h0=0.35,h1=2.8)
    for t in (0.14,0.30,0.70,0.86): B.rect(E[0],E[1],t,1.05,1.25,3.35,mullions=2)
    W=[[-5.5,11.0],[-5.5,-11.0]]
    for t in (0.18,0.38,0.62,0.82): B.rect(W[0],W[1],t,1.05,1.25,3.35,mullions=2)
    # east 2 shed dormers + west shed dormer
    for y in (-6.8,6.8):
        B.box("wall",3.4,5.75,y-1.5,y+1.5,5.15,6.35)
        B.box("roof",3.25,5.95,y-1.65,y+1.65,6.35,6.62)
        B.rect([5.75,y-1.5],[5.75,y+1.5],0.5,1.7,5.4,6.2,mullions=2)
    B.box("wall",-5.75,-3.4,-1.6,1.6,5.15,6.35); B.box("roof",-5.95,-3.25,-1.75,1.75,6.35,6.62)
    B.rect([-5.75,1.6],[-5.75,-1.6],0.5,1.7,5.4,6.2,mullions=2)
    # stone piers flared + log purlins at entrance
    for y in (-2.0,2.0):
        B.box("trim",7.55,8.25,y-0.35,y+0.35,0,3.15)
        B.box("trim",7.4,8.4,y-0.5,y+0.5,0,0.55)
    # south balcony under gable + French doors
    B.box("wall",-2.2,2.2,-11.85,-11.0,3.55,3.8)
    B.door([2.2,-11.0],[-2.2,-11.0],0.5,w=1.7,h0=3.8,h1=5.9,double=True,transom=True)
    # west pergola posts
    for y in (-7.5,-4.5,-1.5,1.5,4.5,7.5): B.column(-7.6,y,0,2.85,r=0.13,square=True)
    B.box("wall",-7.85,-5.5,-8.0,8.0,2.85,3.08)
def stage3(B):
    if STAGE>=7:
        # chimneys rescaled/relocated clear of dormers, stone-grey (roof mat)
        for x,y in ((4.3,-9.7),(4.3,9.7),(-4.3,3.4)): B.chimney(x,y,5.2,8.1,w=0.8,mat="roof")
    else:
        for x,y in ((4.6,-6.8),(4.6,6.8),(-4.6,0)): B.chimney(x,y,5.4,8.35,w=1.05,mat="trim")
    # log courses E/W + knee braces entrance + balcony log rail
    for edge in ([[5.5,-11.0],[5.5,11.0]],[[-5.5,11.0],[-5.5,-11.0]]):
        hs=(1.35,2.75) if STAGE>=7 else (1.15,1.95,3.65)  # chink less regular
        for h in hs: B.strip(edge[0],edge[1],h,h+0.09,"trim",0.04)
    for y in (-2.0,2.0): B.box("wall",6.9,7.9,y-0.09,y+0.09,2.55,3.3)
    for i in range(7): B.column(-2.0+i*0.67,-11.75,3.8,4.65,r=0.055)
    B.box("wall",-2.2,2.2,-11.85,-11.65,4.6,4.78)
    B.steps([8.0,-2.2],[8.0,2.2],0.5,w=2.6,top=0.35,n=2)


def stage4(B):
    # JUDGE FIX (held form): south sun porch read as solid dark block; add
    # glazing mullions/sill so it reads glazed. Complex/siting unchanged.
    S=[[-1.5,-13.3],[5.5,-13.3]]
    for t in (0.12,0.32,0.52,0.72,0.92):
        B.poly(S[0],S[1],t,0.18,[(-.5,0.35),(.5,0.35),(.5,2.75),(-.5,2.75)],"trim",0.09)
    B.strip(S[0],S[1],2.62,2.85,"trim",0.09)
    B.strip(S[0],S[1],0.28,0.48,"trim",0.09)

STAGE=6
def stage6(B):
    # ROUND 6 complex-ID fix: north gable timber/shingle band + window pair
    # (Section 7 north side), east entrance globe-light globes, west pergola
    # cross beams, south sun-porch side glazing. Siting via scale+rotate below.
    N=[[-5.5,11.0],[5.5,11.0]]
    B.strip(N[0],N[1],3.55,4.3,"trim",0.08)
    for t in (0.35,0.65): B.rect(N[0],N[1],t,1.05,1.25,3.35,mullions=2)
    for y in (-1.4,0.0,1.4): B.g.cylinder("trim",[7.9,3.35,-y],0.17,0.34,segments=10)
    for y in (-6.0,-3.0,0.0,3.0,6.0): B.box("wall",-7.85,-5.5,y-0.09,y+0.09,3.08,3.26)
    SE=[[5.5,-13.3],[5.5,-11.0]]
    for t in (0.25,0.55,0.85):
        B.poly(SE[0],SE[1],t,0.18,[(-.5,0.35),(.5,0.35),(.5,2.75),(-.5,2.75)],"trim",0.09)
    if STAGE>=7:
        # sun porch glazing panels S+E+W proud of log mass (was dark block)
        S=[[-1.5,-13.3],[5.5,-13.3]]
        for t in (0.16,0.38,0.62,0.86): B.rect(S[0],S[1],t,1.25,0.55,2.6,mullions=2)
        for t in (0.3,0.7): B.rect(SE[0],SE[1],t,0.85,0.55,2.6,mullions=1)
        SW=[[-1.5,-11.0],[-1.5,-13.3]]
        B.rect(SW[0],SW[1],0.5,0.85,0.55,2.6,mullions=1)
        # south balcony + French doors read: pale rail, posts, glazed doors
        B.box("trim",-2.2,2.2,-11.9,-11.7,4.55,4.78)
        for i in range(7): B.column(-2.0+i*0.67,-11.8,3.8,4.65,r=0.06)
        for x in (-1.9,1.9): B.column(x,-11.8,2.9,3.8,r=0.09,square=True)
        FD=[[2.2,-11.0],[-2.2,-11.0]]
        for t in (0.38,0.62): B.rect(FD[0],FD[1],t,0.85,3.95,5.75,mullions=2)
        B.strip(FD[0],FD[1],5.85,6.05,"trim",0.09)
        # east fenestration: lintels + shutters on existing bays
        E=[[5.5,-11.0],[5.5,11.0]]
        B.strip(E[0],E[1],3.42,3.62,"trim",0.07)
        for t in (0.14,0.30,0.70,0.86):
            for dt in (-0.045,0.045):
                B.poly(E[0],E[1],t+dt,0.42,[(-.5,1.25),(.5,1.25),(.5,3.35),(-.5,3.35)],"accent",0.06)
    if STAGE>=8:
        # pergola read: thick log posts, double beam, dense rafters, braces
        for y in (-7.5,-4.5,-1.5,1.5,4.5,7.5):
            B.column(-7.6,y,0,3.0,r=0.19,square=True)
            B.box("wall",-7.6,-5.5,y-0.10,y+0.10,2.62,2.85)  # knee brace beam
        B.box("wall",-7.95,-7.25,-8.1,8.1,2.95,3.22)          # outer beam
        for y in [x*1.0-7.5 for x in range(16)]:
            B.box("wall",-8.0,-5.45,y-0.08,y+0.08,3.22,3.40)  # rafters
        # balcony read: deep deck edge, thick rail/posts, framed French doors
        B.box("trim",-2.35,2.35,-12.0,-11.55,3.45,3.85)
        B.box("trim",-2.35,2.35,-12.0,-11.78,4.55,4.85)
        for i in range(9): B.column(-2.1+i*0.525,-11.89,3.85,4.62,r=0.075)
        for x in (-2.05,2.05): B.column(x,-11.85,2.85,3.85,r=0.13,square=True)
        FD=[[2.2,-11.0],[-2.2,-11.0]]
        B.strip(FD[0],FD[1],3.82,4.02,"trim",0.12); B.strip(FD[0],FD[1],5.72,5.95,"trim",0.12)
        # sun-porch roof edge + entrance pier caps (material separation)
        B.box("trim",-1.85,5.85,-13.65,-13.35,2.85,3.22)
        for y in (-2.0,2.0): B.box("trim",7.35,8.45,y-0.55,y+0.55,3.05,3.32)

def build(stage):
    global STAGE; STAGE=stage
    B=Builder(PTS)
    stage1(B)
    if stage>=2: stage2(B)
    if stage>=3: stage3(B)
    if stage>=4: stage4(B)  # independent judge fix, tranche E
    if stage>=6: stage6(B)  # round 6 rematch fix, sculptor not judge
    if stage>=6:  # scale to footprint, rotate local frame into plan
        th=math.radians(PHI_DEG); c,sn=math.cos(th),math.sin(th)
        for bucket in B.g.materials.values():
            p=bucket["positions"]; n=bucket["normals"]
            for i in range(0,len(p),3):
                u,v=p[i]*SCALE_X,-p[i+2]*SCALE_Y; p[i]=u*c-v*sn; p[i+2]=-(u*sn+v*c)
                nu,nv=n[i],-n[i+2]; n[i]=nu*c-nv*sn; n[i+2]=-(nu*sn+nv*c)
    return B

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, NOTE, photo_credit='NRHP nomination Photos PDF')
def main():
    cli_main(SPEC, build, Path(__file__).parent, wall_color_from_stage=6,
             extras_factory=lambda stage: {"held":HELD,"stage":stage,"sculptOriginLocal":[0,0],"sculptOriginLonLat":[ANCHOR_LON,ANCHOR_LAT],"phiDeg":PHI_DEG,"overtureRelease":"2026-12-16.0","footprint":"ML 138m2 min-rect 10.2x14.6m; south 649cbaa2 68m2 = outbuilding, not main","overtureBuildingId":GERS,"complexPartial":True,"stage7":"chimneys rescaled/relocated clear of dormers, stone-grey; sun porch glazed panels S+E+W; south balcony rail/posts+French-door glazing; east lintels/shutters; chink courses reduced; main-house-only complex-partial, held pending judge","stage8":"pergola thickened (square log posts, double beam, 16 rafters, braces); balcony deep deck/thick rail+posts/framed French doors; sun-porch roof edge + entrance pier caps; main-house-only complex-partial label retained; two-panel iteration-8; held pending judge","footprintDecomposition":{"mainHouse":"scaled 9.7x15.0m on ML polygon c21c2542 138m2","projectionsBeyondPolygon":"east entrance porch, south sun porch/balcony, west pergola (real features, labelled)","complex":"other 4 buildings unmodelled, south 649cbaa2 outbuilding not main"},"inference":"manual bespoke sculpt; no photo textures; other 4 complex buildings unmodelled",
        "method":"manual bespoke sculpt.py (tranche E rebuild); manual_lib primitives; no generic generator, no photo textures"},
             held=HELD, set_bm_root=True, final_stage=6)
if __name__=="__main__": main()
