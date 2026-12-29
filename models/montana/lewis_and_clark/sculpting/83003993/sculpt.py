#!/usr/bin/env python3
"""Bespoke HELD rebuild: Gilman State Bank 83003993. Docstring: one-storey rectangular brick Prairie, 30x60ft, primary N+E, red corbelling vs buff pressed brick, pilasters red bases/crowns, water table/stringcourse, metal cornice parapet coping, N entrance+2 windows sign, E rear entrance+4 windows+1, large fixed+transom, basement windows, flat roof chimney rear S. Caption E/W discrepancy flagged, modelled east per Section 7."""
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

REF="83003993"; NAME="Gilman State Bank"; GERS=None; HELD=True
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.55, 0.26, 0.18, 1]; TEXTURE="brick"
EAVE=5.4; TOTAL=5.4; NOTE="Held nomination-form 30x60ft, parapet 5.4 estimated; not sited (no footprint at Main St site)."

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


PTS=rect_pts(-4.57,4.57,-9.145,9.145)  # 30ft wide (N front) x 60ft deep
def stage1(B):
    walls(B,PTS,5.4); cap(B,PTS,5.15,"roof")                # flat roof below parapet
    for i in range(4): B.strip(PTS[i],PTS[(i+1)%4],5.15,5.52,"trim",0.10)  # coping
def stage2(B):
    N=[[-4.57,9.145],[4.57,9.145]]
    B.door(N[0],N[1],0.5,w=1.5,h0=0.55,h1=3.35,double=True)
    for t in (0.16,0.84):
        B.rect(N[0],N[1],t,1.65,1.15,3.85,mat="roof",mullions=2)   # large fixed+transom
        B.rect(N[0],N[1],t,1.25,0.12,0.62,mat="roof")              # basement window
    E=[[4.57,-9.145],[4.57,9.145]]
    for t in (0.18,0.40,0.62,0.84): B.rect(E[0],E[1],t,1.35,1.15,3.85,mat="roof",mullions=2)
    B.door(E[0],E[1],0.055,w=1.15,h0=0.55,h1=3.1)                  # rear entrance (S end)
    B.rect(E[0],E[1],0.955,1.1,1.15,3.6,mat="roof")
    B.steps(N[0],N[1],0.5,w=2.6,top=0.55,n=3)
def stage3(B):
    # red pilasters bases/crowns N+E, water table, stringcourse, cornice, sign band
    N=[[-4.57,9.145],[4.57,9.145]]; E=[[4.57,-9.145],[4.57,9.145]]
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
    N=[[-4.57,9.145],[4.57,9.145]]; E=[[4.57,-9.145],[4.57,9.145]]
    for i in range(14):
        t=0.04+i*0.07
        B.poly(N[0],N[1],t,0.28,[(-.5,4.82),(.5,4.82),(.5,5.12),(-.5,5.12)],"accent",0.14)
    for t in (0.18,0.40,0.62,0.84):
        B.rect(E[0],E[1],t,1.1,0.12,0.62,mat="roof")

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
