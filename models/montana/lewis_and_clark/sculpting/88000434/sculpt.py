#!/usr/bin/env python3
"""Bespoke rebuild: Algeria Shrine Temple 88000434. Evidence: index group/judge (Moorish Revival 1921, 35x50ft recessed Moorish arch, 5 arched double doors, west minaret 175ft, east onion dome, red brick first floor, buff diamond brick above, barrel-vault auditorium, north 10 circular windows; judge fix light recess/dark tracery, distinct vault, stacked tower windows, diamond grid). Footprint 3590m2 Helena Civic Center, south front."""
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

REF="88000434"; NAME="Algeria Shrine Temple"; GERS='0e68ba88-65ff-4ab0-a54a-5c3d34eb55f6'; HELD=False
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
EAVE=9.11; TOTAL=53.3; NOTE="Wall 9.11 Overture; west minaret 175ft=53.3m nomination; barrel vault 48ft auditorium."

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
    walls(B,PTS,9.11); cap(B,PTS,9.11,"roof")
    # barrel vault over auditorium: arc strips, axis N-S, x -19..7, y -24..26
    import math as m
    for i in range(9):
        a0=m.pi*i/9; a1=m.pi*(i+1)/9
        x0=-6+13*m.cos(a0); x1=-6+13*m.cos(a1)
        h0=9.11+5.2*m.sin(a0); h1=9.11+5.2*m.sin(a1)
        B.roof_quad("roof",([x0,-24],h0),([x0,26],h0),([x1,26],h1),([x1,-24],h1))
    # south flanking towers + west minaret shaft + east onion dome base
    B.box("wall",-28.6,-24.6,-39.6,-35.6,0,14.5)
    B.box("wall",-6.4,-2.4,-39.6,-35.6,0,14.5)
    onion(B,-6.4,-2.4,-39.6,-35.6,14.5,19.5)
    B.box("wall",-28.9,-25.1,-39.9,-36.1,14.5,38.0)       # minaret shaft
    B.box("trim",-29.5,-24.5,-40.5,-35.5,38.0,39.0)       # balcony
    B.box("wall",-28.4,-25.6,-39.4,-36.6,39.0,46.5)
    onion(B,-28.6,-25.4,-39.6,-36.4,46.5,53.3)
    B.box("wall",16.5,24.5,-16.5,-8.5,9.11,13.0)          # east dome drum (1938-39 addition side)
    onion(B,16.0,25.0,-17.0,-8.0,13.0,19.0)
def stage2(B):
    S=[[-24.6,-38.1],[-6.4,-38.1]]                        # south front between towers
    # light recessed Moorish arch panel + dark blind-arch tracery (judge fix)
    B.poly(S[0],S[1],0.5,11.0,[(-.5,2.6),(.5,2.6),(.5,8.2),(0,10.6),(-.5,8.2)],"trim",0.10)
    for t in (0.30,0.42,0.5,0.58,0.70):
        B.arch(S[0],S[1],t,1.5,4.6,8.6,mat="accent")
    for i,t in enumerate((0.14,0.32,0.5,0.68,0.86)):       # 5 arched double doors
        B.arch(S[0],S[1],t,1.9,0.0,3.6,mat="accent")
        B.poly(S[0],S[1],t,0.09,[(-.5,0),(.5,0),(.5,3.3),(-.5,3.3)],"trim",0.16)
    # stacked tower windows W minaret + E tower
    for h0 in (5,11,18,25,32):
        B.rect([-28.9,-39.9],[-25.1,-39.9],0.5,0.95,h0,h0+2.4)
    for h0 in (5,10):
        B.rect([-6.4,-39.6],[-2.4,-39.6],0.5,0.95,h0,h0+2.4)
    # north 10 circular windows
    N=[[22.9,33.69],[-25.18,33.44]]
    for i in range(10): B.disc(N[0],N[1],0.06+i*0.098,1.25,6.8,"accent",0.09,ring=True,seg=14)
    # side windows W/E walls
    W=[[-25.39,-14.64],[-25.06,11.42]]
    for t in (0.15,0.38,0.62,0.85): B.arch(W[0],W[1],t,1.4,2.2,6.4)
    E=[[31.33,-2.45],[31.22,17.13]]
    for t in (0.2,0.5,0.8): B.rect(E[0],E[1],t,1.5,2.4,6.2)
def stage3(B):
    S=[[-27.54,-38.17],[-2.38,-38.04]]
    B.strip(S[0],S[1],4.35,4.75,"trim",0.07)               # stringcourse red/buff division
    # diamond brick band: small rotated squares (boxes yaw 45deg) along parapet
    for i in range(18):
        x=-26.5+i*1.42
        B.g.box("trim",[x,8.35,38.28],[0.62,0.62,0.14],yaw=0.785)
    B.strip(S[0],S[1],9.0,9.45,"trim",0.10)                # parapet coping
    # balcony rail posts on minaret + crescent finial disc
    for i in range(9):
        B.column(-29.3+i*0.6,-40.3,39.0,40.0,r=0.05)
    B.disc([-28.6,-39.6],[-25.4,-39.6],0.5,0.85,54.15,"trim",0.3,seg=14)
    # vault end lunette S
    B.disc([-19,-24],[7,-24],0.5,4.2,11.4,"accent",0.12,ring=True,seg=18)


def stage4(B):
    # JUDGE FIX: buff diamond-brick upper storey was only a parapet band and
    # side walls blank; add buff upper band, diamond rows, side arched windows.
    S=[[-24.6,-38.1],[-6.4,-38.1]]
    B.strip(S[0],S[1],4.75,8.95,"trim",0.045)
    for row,h in enumerate((5.6,6.9,8.2)):
        for i in range(12):
            x=-23.6+i*1.5+(0.75 if row%2 else 0)
            B.g.box("accent",[x,h,38.22],[0.55,0.55,0.12],yaw=0.785)
    W=[[-25.39,-14.64],[-25.06,11.42]]; E=[[31.33,-2.45],[31.22,17.13]]
    for t in (0.27,0.50,0.73): B.arch(W[0],W[1],t,1.4,2.2,6.4)
    for t in (0.35,0.65): B.arch(E[0],E[1],t,1.5,2.4,6.8)
    # re-state Moorish recess tracery proud of buff band
    for t in (0.30,0.42,0.5,0.58,0.70):
        B.arch(S[0],S[1],t,1.5,4.6,8.6,mat="accent")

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
