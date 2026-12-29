#!/usr/bin/env python3
"""Bespoke HELD rebuild: Lincoln Community Hall 86003674. Index heldReason polygon cannot contain octagon+vestibule+rear addition; group/judge: 1918 octagonal log hall, 8-sided conical roof, 24ft sides each horizontal sliding window, dull red logs, south gabled vestibule double doors white frame (judge), 1920 rear log addition, east clapboard wing, west shed; shrinking octagon to fit polygon would contradict nomination."""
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

REF="86003674"; NAME="Lincoln Community Hall"; GERS=None; HELD=True
WALL=[0.45, 0.25, 0.18, 1]; ROOF=[0.32, 0.28, 0.24, 1]; ACCENT=[0.15, 0.19, 0.22, 1]; TEXTURE="clapboard"
EAVE=4.2; TOTAL=11.3; NOTE="Held evidence-form: octagon 24ft sides, conical apex 11.3 estimated; candidate polygon cannot contain form."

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


import math as _m
_R=7.315/(2*_m.sin(_m.pi/8))  # 24ft side -> circumradius 9.56, flats 17.66
PTS=[[_R*_m.cos(_m.pi/8+i*_m.pi/4),_R*_m.sin(_m.pi/8+i*_m.pi/4)] for i in range(8)]
def stage1(B):
    walls(B,PTS,4.2)
    for i in range(8):                                      # 8-sided conical roof
        B.g.triangle("roof",P(PTS[i],4.2),P(PTS[(i+1)%8],4.2),P([0,0],11.3))
    B.box("wall",-2.1,2.1,-11.6,-8.55,0,3.2)               # south vestibule
    B.gable(-2.1,2.1,-11.6,-8.55,3.2,4.7,axis="y",over=0.2)
    B.box("wall",-4.6,4.6,8.55,13.4,0,3.6)                 # 1920 rear (north) log addition
    B.gable(-4.6,4.6,8.55,13.4,3.6,5.4,axis="x")
    B.box("trim",8.55,13.6,-3.4,3.4,0,3.5)                 # east clapboard wing (pale)
    B.gable(8.55,13.6,-3.4,3.4,3.5,5.2,axis="x")
    B.box("wall",-12.6,-8.55,-2.6,2.6,0,2.9)               # west shed
    B.box("roof",-12.85,-8.4,-2.85,2.85,2.9,3.25)
def stage2(B):
    for i in range(8):                                      # horizontal sliding window/facet
        a,b=PTS[i],PTS[(i+1)%8]
        if i==5: continue                                   # south facet behind vestibule
        B.rect(a,b,0.5,3.4,1.75,3.15,mullions=2)
    S=[[-2.1,-11.6],[2.1,-11.6]]
    B.door(S[0],S[1],0.5,w=1.8,h0=0.15,h1=2.85,double=True,transom=False)
    B.steps(S[0],S[1],0.5,w=2.6,top=0.3,n=2)
    E=[[13.6,-3.4],[13.6,3.4]]
    for t in (0.3,0.7): B.rect(E[0],E[1],t,1.0,1.2,2.9)
    NA=[[4.6,13.4],[-4.6,13.4]]
    for t in (0.28,0.72): B.rect(NA[0],NA[1],t,1.0,1.2,3.0)
def stage3(B):
    # log courses on octagon facets + white vestibule door frame (judge fix)
    for i in range(8):
        a,b=PTS[i],PTS[(i+1)%8]
        for h in (0.9,1.6,3.55): B.strip(a,b,h,h+0.13,"trim",0.045)
    S=[[-2.1,-11.6],[2.1,-11.6]]
    B.strip(S[0],S[1],2.95,3.18,"trim",0.09)
    for t in (0.18,0.82): B.poly(S[0],S[1],t,0.24,[(-.5,0.1),(.5,0.1),(.5,3.0),(-.5,3.0)],"trim",0.10)
    B.g.cylinder("trim",[0,11.3,0],0.10,0.85,segments=8)    # apex finial
    B.chimney(0,11.0,4.6,6.4,w=0.7)


def stage4(B):
    # JUDGE FIX (held form): east clapboard wing read as blank pale block;
    # add clapboard courses and vestibule gable trim. Siting unchanged.
    E=[[13.6,-3.4],[13.6,3.4]]
    for h in (0.8,1.5,2.2,3.15): B.strip(E[0],E[1],h,h+0.12,"accent",0.06)
    for t in (0.3,0.7): B.rect(E[0],E[1],t,1.0,1.2,2.9)
    B.strip([-2.1,-11.6],[2.1,-11.6],3.05,3.30,"trim",0.12)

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
