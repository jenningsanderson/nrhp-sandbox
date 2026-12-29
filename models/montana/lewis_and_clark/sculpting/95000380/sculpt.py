#!/usr/bin/env python3
"""Bespoke HELD rebuild: C.B. Power Bungalow 95000380. Docstring: 5-building complex; bungalow rectangular extended clipped gable, projecting eaves, east 2 shed dormers, 2 tall stone chimneys, recessed entrance clipped gable stone piers log purlins, sun porch south, cedar logs chinked, 6/1 windows, west pergola+shed dormer+third chimney, south balcony under gable French doors, stone foundation."""
import argparse, json, math, sys
from pathlib import Path
REPO=Path(__file__).resolve().parents[5]
sys.path.insert(0,str(REPO/"pipeline/manual"))
import manual_lib as ml
from manual_lib import Builder, P
# Footprint cache lives in sibling repo (restructured .cache-nrhp-match has no
# overture-montana.json); point manual_lib.ROOT there only for footprint().
ml.ROOT=Path.home()/"workspace/helena-procedural-buildings"
import build_nrhp_models as bm

REF="95000380"; NAME="Power, C. B., Bungalow"; GERS=None; HELD=True
WALL=[0.45, 0.32, 0.2, 1]; ROOF=[0.34, 0.3, 0.26, 1]; ACCENT=[0.16, 0.2, 0.22, 1]; TEXTURE="clapboard"
EAVE=4.3; TOTAL=7.4; NOTE="Held main-bungalow-only, plan 11x22m estimated from photos (no dims in text); complex unmodelled."

def walls(B,pts,h,mat="wall",h0=0.0):
    for i in range(len(pts)): B.wall(pts[i],pts[(i+1)%len(pts)],h,mat,h0)
def cap(B,pts,h,mat="roof"):
    cx=sum(p[0] for p in pts)/len(pts); cy=sum(p[1] for p in pts)/len(pts)
    for i in range(len(pts)):
        B.g.triangle(mat,P([cx,cy],h),P(pts[i],h),P(pts[(i+1)%len(pts)],h))
def rect_pts(x0,x1,y0,y1): return [[x0,y0],[x1,y0],[x1,y1],[x0,y1]]
def onion(B,x0,x1,y0,y1,h0,h1,mat="roof"):
    B.mansard_rect(x0,x1,y0,y1,h0,h1-0.7,min(x1-x0,y1-y0)*0.34,mat=mat,bell=True)
    cx,cy=(x0+x1)/2,(y0+y1)/2
    B.g.cylinder("trim",[cx,h1-0.7,-cy],0.09,0.7,segments=8)
    B.g.cylinder("trim",[cx,h1-0.35,-cy],0.22,0.22,segments=10)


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
    B.box("accent",-1.5,5.5,-13.3,-11.0,0,2.9)              # south sun porch (glazed accent)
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
    # 3 tall native-stone chimneys (trim/stone material)
    for x,y in ((4.6,-6.8),(4.6,6.8),(-4.6,0)): B.chimney(x,y,5.4,8.35,w=1.05,mat="trim")
    # log courses E/W + knee braces entrance + balcony log rail
    for edge in ([[5.5,-11.0],[5.5,11.0]],[[-5.5,11.0],[-5.5,-11.0]]):
        for h in (1.15,1.95,3.65): B.strip(edge[0],edge[1],h,h+0.12,"trim",0.04)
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

def build(stage):
    B=Builder(PTS)
    stage1(B)
    if stage>=2: stage2(B)
    if stage>=3: stage3(B)
    if stage>=4: stage4(B)  # independent judge fix, tranche E
    return B

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--stage",type=int,default=3)
    ap.add_argument("--out",default=str(Path(__file__).with_name("candidate.gltf")))
    a=ap.parse_args(); out=Path(a.out); out.parent.mkdir(parents=True,exist_ok=True)
    bm.facade_texture=ml.plain_texture(TEXTURE); bm.OUT=out.parent; bm.ROOT=out.parent
    model={"slug":out.stem,"name":NAME,"nrhpRef":REF,"buildingId":GERS,
      "photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"",
      "photoPdfPage":1,"wallColor":WALL,"roofColor":ROOF,"accentColor":ACCENT,
      "eaveHeightM":EAVE,"totalHeightM":TOTAL,"heightNote":NOTE}
    r=bm.write_gltf(model,build(a.stage).g,b"")
    d=json.loads(out.read_text()); d.setdefault("extras",{}).update(
      {"held":HELD,"stage":a.stage,"sculptOriginLocal":[0,0],
        "method":"manual bespoke sculpt.py (tranche E rebuild); manual_lib primitives; no generic generator, no photo textures"})
    d["nodes"][0].setdefault("extras",{})["held"]=HELD
    out.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"stage",a.stage,r,"held",HELD)
if __name__=="__main__": main()
