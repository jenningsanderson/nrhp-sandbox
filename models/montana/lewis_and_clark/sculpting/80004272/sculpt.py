#!/usr/bin/env python3
"""Bespoke rebuild: T.H. Kleinschmidt House 80004272. Evidence: index synthesis/photoSynthesis + old script docstring only. 2.5-storey red brick, rubble basement, NE square tower quasi-onion roof, north Gingerbread gable loggia, curved E porch, cross gables, fish-scale attic, tall chimneys. Footprint plain 14.38x15.25m rectangle (mismatch flagged: tower/porch proud)."""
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

REF="80004272"; NAME="Kleinschmidt, T. H., House"; GERS='fcb2e424-6621-48f7-a270-9c3fb0609ae1'; HELD=False
WALL=[0.52, 0.24, 0.18, 1]; ROOF=[0.23, 0.2, 0.19, 1]; ACCENT=[0.13, 0.17, 0.2, 1]; TEXTURE="brick"
EAVE=7.7; TOTAL=13.9; NOTE="Eave 7.7/gables 11.7/onion 13.9 by photo proportion; Overture height 6.07 below brick eave."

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


PTS,_b=ml.footprint(GERS)  # x +-7.19, y +-7.63
def stage1(B):
    B.box("trim",-7.35,7.35,-7.79,7.79,0,1.05)            # rubble basement proud
    walls(B,PTS,7.7)
    B.gable(-7.19,1.6,-7.63,7.63,7.7,11.7,axis="y")       # main N-S gable, N gable W-of-centre
    B.gable(-7.19,7.19,-7.63,0.5,7.7,11.2,axis="x")       # cross gable S/E-W
    B.box("wall",3.2,8.05,3.4,8.45,0,9.3)                 # NE tower, proud of rectangle
    onion(B,3.2,8.05,3.4,8.45,9.3,13.9)
    B.box("wall",-7.19,3.2,7.63,9.35,0,3.15)              # north porch block
    B.box("wall",7.19,8.75,-3.5,7.63,0,3.15)              # east porch strip (curve simplified)
    B.hip(-7.19,3.2,7.63,9.35,3.15,4.15,0.9)
    B.box("roof",7.05,8.9,-3.65,7.78,3.15,3.42)
def stage2(B):
    N=[[-7.19,7.63],[3.2,7.63]]; E=[[7.19,-7.63],[7.19,3.4]]
    S=[[7.19,-7.63],[-7.19,-7.63]]; W=[[-7.19,-7.63],[-7.19,7.63]]
    B.door(N[0],N[1],0.30,w=1.7,h0=1.05,h1=3.35,double=True)   # paired panelled doors
    for t in (0.08,0.52,0.78):
        B.arch(N[0],N[1],t,0.95,1.35,3.9); B.rect(N[0],N[1],t,0.9,4.55,6.9)
    B.rect(N[0],N[1],0.30,0.9,4.55,6.9)
    # tower paired N / single E windows, shingled attic band
    TN=[[3.2,8.45],[8.05,8.45]]; TE=[[8.05,8.45],[8.05,3.4]]
    for t in (0.32,0.68): B.rect(TN[0],TN[1],t,0.85,4.6,6.9); B.arch(TN[0],TN[1],t,0.85,1.4,3.8)
    B.rect(TE[0],TE[1],0.5,0.9,4.6,6.9); B.arch(TE[0],TE[1],0.5,0.9,1.4,3.8)
    B.strip(TN[0],TN[1],7.75,9.25,"trim",0.06); B.strip(TE[0],TE[1],7.75,9.25,"trim",0.06)
    # east dining bay: projecting, semicircular head + stained transom (accent)
    B.box("wall",7.19,7.95,-2.4,0.6,0,4.4)
    B.arch([7.95,-2.4],[7.95,0.6],0.5,1.7,1.25,4.05)
    for t in (0.18,0.82): B.rect(E[0],E[1],t,0.9,4.55,6.9)
    for t in (0.18,0.42,0.66,0.88):
        B.rect(S[0],S[1],t,0.9,1.35,3.8); B.rect(S[0],S[1],t,0.9,4.55,6.9)
    for t in (0.2,0.5,0.8):
        B.rect(W[0],W[1],t,0.9,1.35,3.8); B.rect(W[0],W[1],t,0.9,4.55,6.9)
    # porch columns N + E
    for x in (-6.6,-4.2,-1.8,0.6,2.9): B.column(x,9.15,0.25,3.15,r=0.10)
    for y in (-3.0,-0.5,2.0,4.5,7.0): B.column(8.55,y,0.25,3.15,r=0.10)
    # north gable loggia: dark recess panel + fanlight disc in peak
    B.poly([-7.19,7.63],[1.6,7.63],0.5,2.6,[(-.5,8.0),(.5,8.0),(.5,10.1),(-.5,10.1)],"accent",0.09)
    B.disc([-7.19,7.63],[1.6,7.63],0.5,1.15,10.85,"accent",0.1,ring=True)
def stage3(B):
    for x,y in ((-5.6,2.5),(-1.0,-4.5),(4.6,-4.8)): B.chimney(x,y,8.6,12.35,w=0.85)
    # fish-scale attic bands under eaves (trim strips; single trim material)
    for a,b in (([-7.19,7.63],[3.2,7.63]),([7.19,-7.63],[7.19,3.4]),
                ([7.19,-7.63],[-7.19,-7.63]),([-7.19,-7.63],[-7.19,7.63])):
        B.strip(a,b,7.05,7.68,"trim",0.05)
    # entry gable spindle arch over porch + west loggia arcade (triple arch)
    B.gable(-4.6,-1.2,7.5,9.5,4.0,5.5,axis="y",over=0.15)
    B.arch([-4.6,9.5],[-1.2,9.5],0.5,2.2,3.15,4.55,mat="trim")
    W=[[-7.19,-7.63],[-7.19,7.63]]
    for t in (0.36,0.5,0.64): B.arch(W[0],W[1],t,1.15,1.1,3.5)
    B.strip(W[0],W[1],3.6,3.85,"trim",0.55)   # west loggia balcony slab line
    for i in range(7): B.column(-7.72,-2.6+i*0.85,3.85,5.0,r=0.055)
    B.steps([-7.19,7.63],[3.2,7.63],0.30,w=2.4,top=1.05,n=4)


def stage4(B):
    # JUDGE FIX: porch/loggia + tower read as flat slabs; add porch fascia,
    # semicircular first-floor heads, tower attic band and rubble basement line.
    B.strip([-7.19,9.35],[3.2,9.35],2.95,3.28,"trim",0.06)
    B.strip([8.75,-3.5],[8.75,7.63],2.95,3.28,"trim",0.06)
    for t in (0.08,0.52,0.78):
        B.disc([-7.19,7.63],[3.2,7.63],t,0.95,3.95,"trim",0.10,ring=True,seg=14)
    B.strip([3.2,8.45],[8.05,8.45],9.05,9.45,"trim",0.08)
    B.strip([8.05,8.45],[8.05,3.4],9.05,9.45,"trim",0.08)
    for a,b in (([-7.35,7.79],[7.35,7.79]),([7.35,-7.79],[-7.35,-7.79]),
                ([-7.35,-7.79],[-7.35,7.79])):
        B.strip(a,b,0.82,1.08,"accent",0.05)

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
