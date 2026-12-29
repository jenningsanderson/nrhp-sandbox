#!/usr/bin/env python3
"""Bespoke HELD rebuild: Thomas P. Regan Cabin 02001686. Docstring: single-storey L-plan peeled logs saddle-notched, rubblestone foundation/retaining/deck SW wrap, massive battered rubblestone chimney, moderate roof exposed rafter tails wood shingles gable projections, S2 N1 E1 paired 4/4 windows shutters, E main door, kitchen rear projection."""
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

REF="02001686"; NAME="Regan, Thomas P., Cabin"; GERS=None; HELD=True
WALL=[0.48, 0.36, 0.24, 1]; ROOF=[0.38, 0.33, 0.27, 1]; ACCENT=[0.16, 0.2, 0.22, 1]; TEXTURE="clapboard"
EAVE=2.9; TOTAL=4.9; NOTE="Held evidence-form, plan 9.5x6m estimated; no footprint within 350m, not sited."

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


PTS=rect_pts(-4.75,4.75,-3.0,3.0)  # estimated main 9.5x6m, ridge E-W, east door
def stage1(B):
    B.box("trim",-4.95,4.95,-3.2,3.2,0,0.55)                # rubblestone foundation
    walls(B,PTS,2.9,h0=0.55)
    B.gable(-4.75,4.75,-3.0,3.0,2.9,4.9,axis="x",over=0.45) # projecting gable ends
    B.box("wall",-3.6,-0.6,3.0,5.6,0.55,2.55)               # rear kitchen projection (L)
    B.gable(-3.6,-0.6,3.0,5.6,2.55,3.85,axis="y",over=0.3)
    B.box("trim",-5.9,1.5,-4.55,-3.0,0,0.5)                 # SW deck in stone foundation wall
    B.box("trim",-5.9,-4.75,-3.0,0.8,0,0.5)
    # massive battered stone chimney: stacked shrinking boxes
    B.box("trim",2.7,4.35,-1.05,1.05,0,2.2)
    B.box("trim",2.9,4.2,-0.88,0.88,2.2,4.1)
    B.box("trim",3.08,4.05,-0.72,0.72,4.1,5.85)
def stage2(B):
    E=[[4.75,-3.0],[4.75,3.0]]
    B.door(E[0],E[1],0.5,w=1.1,h0=0.55,h1=2.65)
    B.rect(E[0],E[1],0.18,1.25,1.15,2.45,mullions=2)        # paired 4/4 east
    S=[[4.75,-3.0],[-4.75,-3.0]]
    for t in (0.30,0.72): B.rect(S[0],S[1],t,1.25,1.15,2.45,mullions=2)
    N=[[-4.75,3.0],[4.75,3.0]]
    B.rect(N[0],N[1],0.72,1.25,1.15,2.45,mullions=2)
    B.steps(E[0],E[1],0.5,w=1.9,top=0.55,n=3)               # stone entry steps
def stage3(B):
    # log courses, shutters, exposed rafter tails, deck boards line
    for edge in ([[4.75,-3.0],[-4.75,-3.0]],[[-4.75,3.0],[4.75,3.0]]):
        for h in (1.0,1.75,2.62): B.strip(edge[0],edge[1],h,h+0.11,"trim",0.04)
    S=[[4.75,-3.0],[-4.75,-3.0]]
    for t in (0.30,0.72):
        for dt in (-0.085,0.085):
            B.poly(S[0],S[1],t+dt,0.55,[(-.5,1.1),(.5,1.1),(.5,2.5),(-.5,2.5)],"wall",0.09)
    for i in range(11):                                      # rafter tails S eave
        x=-4.5+i*0.9; B.box("wall",x-0.07,x+0.07,-3.62,-3.05,2.72,2.9)
    for i in range(8):
        x=-5.7+i*0.95; B.box("wall",x,x+0.72,-4.5,-3.05,0.5,0.62)  # decking


def stage4(B):
    # JUDGE FIX (held form): east entry plain, chimney cap missing; add east
    # shutters and stone chimney cap. Siting unchanged.
    E=[[4.75,-3.0],[4.75,3.0]]
    for dt in (-0.14,0.14):
        B.poly(E[0],E[1],0.18+dt,0.5,[(-.5,1.1),(.5,1.1),(.5,2.5),(-.5,2.5)],"wall",0.09)
    B.box("trim",2.95,4.18,-0.85,0.85,5.85,6.08)
    B.strip(E[0],E[1],2.62,2.78,"trim",0.08)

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
