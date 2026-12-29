#!/usr/bin/env python3
"""Bespoke rebuild: Wolf Creek Hotel 97001381. Docstring/index: 2.5-storey rectangular high hipped roof wide clapboards, shallow hipped front porch turned posts concrete floor, two doorways, 2nd-storey heads tie cornice, two hipped front dormers 1/1, cupola lost, east shed porch T-111; attached log house west front gable full porch square posts drop siding brown (judge), 2/2 flanking door, gable window. Front south Main St, 5 upper bays."""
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

REF="97001381"; NAME="Wolf Creek Hotel"; GERS='0b214590-7535-441b-af40-70573b0a6e71'; HELD=False
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.42, 0.29, 0.18, 1]; TEXTURE="clapboard"
EAVE=6.0; TOTAL=9.3; NOTE="Eave 6.0 Overture height; ridge 9.3 photo-estimated; log house west attached."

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


PTS,_b=ml.footprint(GERS)  # main block; log house 38a5c899 west, offset approx
def stage1(B):
    walls(B,PTS,6.0)
    B.hip(-11.0,10.0,-7.3,7.5,6.0,9.3,4.2)                 # high hipped roof over bbox
    # front (south) porch along edge PTS0->PTS1, shallow hip slab + posts zone
    B.box("roof",-11.2,8.4,-9.15,-6.2,3.05,3.38)
    B.box("trim",-11.2,8.4,-9.15,-6.2,0,0.22)               # concrete floor
    # attached log house west (brown accent walls), front gable south
    log=rect_pts(-20.6,-11.3,-4.9,4.3)
    walls(B,log,4.55,mat="accent")
    B.gable(-20.6,-11.3,-4.9,4.3,4.55,7.15,axis="y",gable_mat="accent")
    B.box("roof",-20.8,-11.1,-6.55,-4.9,2.75,3.02)          # log porch roof
    B.box("accent",9.2,11.15,-4.6,1.8,0,2.85)               # east T-111 shed porch
    B.box("roof",9.05,11.3,-4.75,1.95,2.85,3.12)
def stage2(B):
    S=[PTS[0],PTS[1]]                                        # south front
    B.door(S[0],S[1],0.50,w=1.25,h0=0.22,h1=2.85)           # centre stair hall
    B.door(S[0],S[1],0.82,w=1.25,h0=0.22,h1=2.85)           # east lobby
    for t in (0.10,0.28,0.66): B.rect(S[0],S[1],t,1.05,0.95,2.75,mat="roof")
    for t in (0.10,0.28,0.46,0.64,0.84):                    # 5 upper bays, heads to cornice
        B.rect(S[0],S[1],t,1.0,3.85,5.85,mat="roof")
    for x in (-10.6,-7.6,-4.6,-1.6,1.4,4.4,7.6): B.column(x,-8.85,0.22,3.05,r=0.09)
    # two hipped front dormers on south slope
    for x in (-6.2,2.6):
        B.box("wall",x-0.85,x+0.85,-6.55,-5.15,6.55,7.85)
        B.hip(x-0.85,x+0.85,-6.55,-5.15,7.85,8.55,0.55,over=0.16)
        B.rect([x-0.85,-6.55],[x+0.85,-6.55],0.5,0.85,6.85,7.7,mat="roof")
    E=[PTS[1],PTS[2]]
    for t in (0.35,0.7): B.rect(E[0],E[1],t,1.0,3.85,5.85,mat="roof")
    # log house door + 2/2 flanking + gable window
    LS=[[-20.6,-4.9],[-11.3,-4.9]]
    B.door(LS[0],LS[1],0.5,w=1.1,h0=0.15,h1=2.6)
    for t in (0.20,0.80): B.rect(LS[0],LS[1],t,0.95,1.05,2.65,mat="roof")
    B.rect(LS[0],LS[1],0.5,0.85,4.95,6.05,mat="roof")
    for x in (-20.2,-17.6,-15.0,-12.4): B.column(x,-6.35,0.1,2.75,r=0.11,square=True)
def stage3(B):
    # cornice + cornerboards main; drop-siding courses log house (judge material split)
    S=[PTS[0],PTS[1]]; B.strip(S[0],S[1],5.82,6.08,"trim",0.09)
    LS=[[-20.6,-4.9],[-11.3,-4.9]]
    for h in (0.85,1.55,2.95,3.65,4.3): B.strip(LS[0],LS[1],h,h+0.12,"trim",0.05)
    LW=[[-20.6,4.3],[-20.6,-4.9]]
    for h in (0.85,1.55,2.95,3.65): B.strip(LW[0],LW[1],h,h+0.12,"trim",0.05)
    B.chimney(-3.0,1.5,8.0,9.85,w=0.75); B.chimney(-16.0,0.5,6.2,7.8,w=0.7)
    B.steps(S[0],S[1],0.5,w=2.4,top=0.35,n=2)


def stage4(B):
    # JUDGE FIX: east wall blank, porch fascia/upper bays weak; add east
    # windows, porch fascia and upper-bay head trim.
    E=[PTS[1],PTS[2]]
    for t in (0.35,0.7): B.rect(E[0],E[1],t,1.0,0.95,2.75,mat="roof")
    B.box("trim",-11.2,8.4,-9.22,-9.08,2.82,3.10)
    S=[PTS[0],PTS[1]]; B.strip(S[0],S[1],3.62,3.85,"trim",0.09)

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
