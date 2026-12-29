#!/usr/bin/env python3
"""Bespoke HELD rebuild: Silver Creek School 80004273. Index heldReason merged footprint contradicts nomination; group/judge: 1888 brick-veneer, steep gable front west, gabled vestibule, diamond gable window, side windows (judge photo 3 south), lower north addition 3 windows, belfry gone 1979 not modelled, rock foundation, original 50x42ft vs merged 16.8x10.2m candidate fd0040cc rejected for siting."""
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

REF="80004273"; NAME="Silver Creek School"; GERS=None; HELD=True
WALL=[0.5, 0.26, 0.2, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.14, 0.18, 0.21, 1]; TEXTURE="brick"
EAVE=4.6; TOTAL=8.05; NOTE="Held evidence-form: nomination 50x42ft main; eave 4.6 ridge 8.05 estimated; not sited on merged footprint."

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


# Nomination-form plan (NOT merged candidate footprint): main 15.24x12.8m
PTS=rect_pts(-7.62,7.62,-6.4,6.4)
def stage1(B):
    B.box("trim",-7.78,7.78,-6.56,6.56,0,0.75)             # rock foundation
    walls(B,PTS,4.6)
    B.gable(-7.62,7.62,-6.4,6.4,4.6,8.05,axis="x")         # ridge E-W, gable front west
    B.box("wall",-4.5,4.5,6.4,10.0,0,3.4)                  # lower north 1920s addition
    B.gable(-4.5,4.5,6.4,10.0,3.4,5.1,axis="x")
    B.box("wall",-9.35,-7.62,-1.7,1.7,0,3.15)              # entry vestibule west
    B.gable(-9.35,-7.62,-1.7,1.7,3.15,4.55,axis="x",over=0.18)
def stage2(B):
    W=[[-9.35,-1.7],[-9.35,1.7]]
    B.door(W[0],W[1],0.5,w=1.25,h0=0.55,h1=2.95,double=True)
    B.steps(W[0],W[1],0.5,w=2.2,top=0.55,n=3)
    S=[[7.62,-6.4],[-7.62,-6.4]]
    for t in (0.22,0.5,0.78): B.rect(S[0],S[1],t,1.05,1.25,3.95)   # 3 south (photo, judge)
    E=[[7.62,-6.4],[7.62,6.4]]
    for t in (0.3,0.7): B.rect(E[0],E[1],t,1.05,1.25,3.95)
    NA=[[4.5,10.0],[-4.5,10.0]]
    for t in (0.22,0.5,0.78): B.rect(NA[0],NA[1],t,0.95,1.05,2.95) # addition 3 windows
    # diamond gable window west (true diamond outline)
    B.poly([-7.62,-6.4],[-7.62,6.4],0.5,1.5,[ (0,5.15),(.5,6.15),(0,7.15),(-.5,6.15)],"accent",0.10)
def stage3(B):
    B.chimney(3.8,0,6.4,8.75,w=0.8)
    # vestibule widened trim frame + diamond trim ring segments
    B.strip([-9.35,-1.7],[-9.35,1.7],3.02,3.22,"trim",0.07)
    for s in (-1,1):
        B.poly([-7.62,-6.4],[-7.62,6.4],0.5+s*0.055,0.16,[(-.5,5.35),(.5,5.35),(.5,6.95),(-.5,6.95)],"trim",0.12)
    # corner boards + eave trim
    for x,y in ((-7.62,-6.4),(7.62,-6.4),(7.62,6.4),(-7.62,6.4)):
        B.box("trim",x-0.11,x+0.11,y-0.11,y+0.11,0.75,4.6)
    B.strip([7.62,-6.4],[-7.62,-6.4],4.38,4.62,"trim",0.06)


def stage4(B):
    # JUDGE FIX (held form): south windows/vestibule plain; add trim frames,
    # vestibule gable trim and north-addition eave line. Siting unchanged.
    S=[[7.62,-6.4],[-7.62,-6.4]]
    for t in (0.22,0.5,0.78):
        B.strip(S[0],S[1],3.95,4.12,"trim",0.10)
    B.strip([-9.35,-1.7],[-9.35,1.7],2.95,3.18,"trim",0.12)
    B.strip([4.5,10.0],[-4.5,10.0],3.22,3.42,"trim",0.07)
    B.disc([-7.62,-6.4],[-7.62,6.4],0.5,1.7,6.15,"trim",0.06,ring=True,seg=4)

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
