#!/usr/bin/env python3
"""Bespoke HELD rebuild: Former Montana Executive Mansion 70000357. Index heldReason only: candidate 95eeca2a already Kluge House 70000358, 65m2 cannot be 3-storey 20-room mansion; needs rematch. No docstring, no synthesis in index. Form below is explicitly inferred placeholder massing (symmetrical 5-bay 3-storey, hip roof, portico) to document attempt, NOT evidence of facade/material."""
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

REF="70000357"; NAME="Former Montana Executive Mansion"; GERS=None; HELD=True
WALL=[0.52, 0.33, 0.24, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.15, 0.19, 0.22, 1]; TEXTURE="brick"
EAVE=10.5; TOTAL=13.6; NOTE="Held evidence-form ONLY: 3-storey 20-room mansion per index; all dims/material inferred, not sited."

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


PTS=rect_pts(-8.0,8.0,-6.5,6.5)  # inferred 16x13m, labelled inference
def stage1(B):
    B.box("trim",-8.2,8.2,-6.7,6.7,0,0.9)
    walls(B,PTS,10.5)
    B.hip(-8.0,8.0,-6.5,6.5,10.5,13.6,3.4)
    B.box("wall",-2.6,2.6,-8.1,-6.5,0,10.5)                 # central projecting bay S
    B.box("wall",-3.4,3.4,-9.7,-8.1,0,4.1)                  # portico block
    B.hip(-3.4,3.4,-9.7,-8.1,4.1,5.15,0.8)
def stage2(B):
    S=[[-8.0,-6.5],[-2.6,-6.5]]; S2=[[2.6,-6.5],[8.0,-6.5]]
    for edge in (S,S2):
        for t in (0.28,0.72):
            for h0 in (1.5,4.9,8.1): B.rect(edge[0],edge[1],t,1.05,h0,h0+2.15)
    C=[[-2.6,-8.1],[2.6,-8.1]]
    B.door(C[0],C[1],0.5,w=1.7,h0=0.9,h1=3.6,double=True)
    for h0 in (4.9,8.1): B.rect(C[0],C[1],0.5,1.25,h0,h0+2.15)
    for edge in ([[8.0,-6.5],[8.0,6.5]],[[-8.0,6.5],[-8.0,-6.5]],[[8.0,6.5],[-8.0,6.5]]):
        for t in (0.25,0.5,0.75):
            for h0 in (1.5,4.9,8.1): B.rect(edge[0],edge[1],t,1.0,h0,h0+2.15)
    for x in (-3.0,-1.5,0,1.5,3.0): B.column(x,-9.45,0.9,4.1,r=0.13)
def stage3(B):
    for h in (4.45,7.65,10.25):
        B.strip([-8.0,-6.5],[8.0,-6.5],h,h+0.28,"trim",0.07)  # floor bands/cornice
    for x in (-5.2,0,5.2):                                    # dormers S slope
        B.box("wall",x-0.7,x+0.7,-5.6,-4.4,11.15,12.25)
        B.gable(x-0.7,x+0.7,-5.6,-4.4,12.25,12.95,axis="y",over=0.14)
        B.rect([x-0.7,-5.6],[x+0.7,-5.6],0.5,0.75,11.4,12.1)
    B.chimney(-5.8,2.5,11.6,14.15,w=0.85); B.chimney(5.8,2.5,11.6,14.15,w=0.85)
    B.steps([-2.6,-8.1],[2.6,-8.1],0.5,w=3.2,top=0.9,n=4)


def build(stage):
    B=Builder(PTS)
    stage1(B)
    if stage>=2: stage2(B)
    if stage>=3: stage3(B)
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
