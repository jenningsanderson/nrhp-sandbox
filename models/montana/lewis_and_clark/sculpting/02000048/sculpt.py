#!/usr/bin/env python3
"""Bespoke rebuild: Montana State Arsenal 02000048. Evidence index group/judge: Art Moderne 1940-42, 7-bay, flat roof/parapet, raised arched drill-hall roof, white+blue/black/gray bands, 4 pilasters beyond roofline, 3 double doors, window counts front 3/1/2 east 8/9 west 5/5 north 6/6, signage band+flagpole (judge), footprint rotated ~29deg front SE stepped, 148x153ft nomination vs 2355m2 footprint."""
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

REF="02000048"; NAME="Montana State Arsenal, Armory and Drill Hall"; GERS='16e71681-e607-4dd2-8514-3d012f5ef647'; HELD=False
WALL=[0.86, 0.84, 0.8, 1]; ROOF=[0.45, 0.46, 0.47, 1]; ACCENT=[0.14, 0.22, 0.34, 1]; TEXTURE="stucco"
EAVE=8.6; TOTAL=13.2; NOTE="Eave 8.6 photo/story (Overture 5.98 understates two tall storeys); drill-hall vault to ~13.2 estimated."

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


PTS,_b=ml.footprint(GERS)
def stage1(B):
    walls(B,PTS,8.6); cap(B,PTS,8.6,"roof")
    # raised arched drill-hall vault: axis parallel SE front (dir ~ (1,0.35)),
    # arc across perpendicular; centreline from (-16,-6) to (16,5)
    import math as m
    ax,ay=0.94,0.33; px,py=-0.33,0.94
    for i in range(9):
        a0=m.pi*i/9; a1=m.pi*(i+1)/9
        o0=15*m.cos(a0); o1=15*m.cos(a1)
        h0=8.6+4.6*m.sin(a0); h1=8.6+4.6*m.sin(a1)
        p=lambda s,o:[s*ax+o*px, s*ay+o*py]
        B.roof_quad("roof",(p(-19,o0),h0),(p(19,o0),h0),(p(19,o1),h1),(p(-19,o1),h1))
def stage2(B):
    # SE front edges (footprint pts indices): 10->11 entry bay, 11->12 east flank
    F=[PTS[10],PTS[11]]; E=[PTS[11],PTS[12]]
    for t in (0.30,0.50,0.70):                              # 3 double doors
        B.door(F[0],F[1],t,w=1.9,h0=0.0,h1=3.3,double=True,transom=True)
    for t in (0.14,0.86): B.rect(F[0],F[1],t,1.5,1.2,4.4,mullions=3)
    for t in (0.22,0.5,0.78): B.rect(F[0],F[1],t,1.6,5.4,7.9,mullions=3)
    for t in (0.25,0.55,0.85):                              # east flank bays kept (judge)
        B.rect(E[0],E[1],t,1.4,1.2,4.4,mullions=2); B.rect(E[0],E[1],t,1.4,5.4,7.9,mullions=2)
    # west + north window rhythms (counts simplified to visible edges)
    W=[PTS[1],PTS[2]]
    for t in (0.2,0.45,0.7,0.9): B.rect(W[0],W[1],t,1.4,1.4,4.6,mullions=2)
    N=[PTS[17],PTS[0]]
    for t in (0.25,0.55,0.85): B.rect(N[0],N[1],t,1.4,1.4,4.6,mullions=2)
    # 4 pilasters beyond roofline on front (rotated boxes)
    import math as m
    yaw=m.atan2(-(F[1][1]-F[0][1]),F[1][0]-F[0][0])
    for t in (0.08,0.40,0.60,0.92):
        x=F[0][0]+(F[1][0]-F[0][0])*t; y=F[0][1]+(F[1][1]-F[0][1])*t
        B.g.box("trim",[x,4.9,-y],[0.85,9.8,0.85],yaw=yaw)
def stage3(B):
    F=[PTS[10],PTS[11]]
    B.strip(F[0],F[1],4.75,5.15,"accent",0.08)              # blue/black band
    B.strip(F[0],F[1],8.15,8.62,"accent",0.08)              # parapet band
    B.strip(F[0],F[1],6.05,6.85,"trim",0.09)                # signage band, lettering not fabricated
    B.steps(F[0],F[1],0.5,w=5.0,top=0.45,n=3)
    # flagpole before entry
    x=F[0][0]+(F[1][0]-F[0][0])*0.5+2.2; y=F[0][1]+(F[1][1]-F[0][1])*0.5-3.4
    B.g.cylinder("trim",[x,0,-y],0.07,11.0,segments=8)
    B.box("accent",x,x+1.7,y-0.03,y+0.03,9.9,10.75)         # flag slab (no emblem fabricated)


def stage4(B):
    # JUDGE FIX: 7-bay front / east flank rhythm unreadable; add bay divisions
    # and extra east-flank + front upper windows within documented counts.
    F=[PTS[10],PTS[11]]; E=[PTS[11],PTS[12]]
    for t in (0.20,0.35,0.50,0.65,0.80):
        B.poly(F[0],F[1],t,0.22,[(-.5,0),(.5,0),(.5,8.15),(-.5,8.15)],"trim",0.10)
    for t in (0.40,0.70):
        B.rect(E[0],E[1],t,1.4,1.2,4.4,mullions=2)
        B.rect(E[0],E[1],t,1.4,5.4,7.9,mullions=2)
    B.strip(E[0],E[1],4.75,5.15,"accent",0.08)
    B.strip(E[0],E[1],8.15,8.62,"accent",0.08)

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
