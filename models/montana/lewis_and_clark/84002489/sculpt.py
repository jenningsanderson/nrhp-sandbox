#!/usr/bin/env python3
"""Bespoke rebuild: Methodist-Episcopal Church Marysville 84002489. Docstring/index: one-storey rectangular steep gable, square central belfry over projecting west vestibule (~6ft), paired doors transom, 2 windows flank entry, 3 6/6 each N/S, flared pyramidal belfry ball-spire louvered, clapboard weathered, east board-and-batten 1958, sandstone foundation, chimney NW roof. Footprint assumptive 13.5x7.5m Grand/3rd."""
import argparse, json, math, sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import polygon_walls, polygon_cap, rect_pts, onion_dome, ModelSpec, cli_main
import footprints
FOOTPRINTS=[
 {'gersId':'8c0bdb19-1569-4511-9ba3-05b0feeb8fd4','version':1,
  'outline':[[-112.2999682,46.7503482],[-112.3001396,46.7503164],[-112.3001137,46.750251],[-112.2999423,46.7502828],[-112.2999682,46.7503482]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from manual_lib import Builder, P
import build_nrhp_models as bm

REF="84002489"; NAME="Methodist-Episcopal Church of Marysville"; GERS='8c0bdb19-1569-4511-9ba3-05b0feeb8fd4'; HELD=True  # judge-demoted tranche E: footprintFit 2.5<3, assumptive identity unconfirmed
WALL=[0.58, 0.52, 0.44, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.16, 0.2, 0.22, 1]; TEXTURE="clapboard"
EAVE=3.9; TOTAL=9.6; NOTE="Heights photo-estimated (no Overture height): eave 3.9 ridge 7.2 belfry cap 8.9 finial 9.6."

walls, cap, onion = polygon_walls, polygon_cap, onion_dome


PTS,_b=ml.footprint(GERS)
# local frame: u along nave axis (west=-u), v across; origin footprint centroid
import math as _m
_A=[-0.966,0.259]; _V=[-0.259,-0.966]
def Q(u,v): return [u*_A[0]+v*_V[0], u*_A[1]+v*_V[1]]
def stage1(B):
    walls(B,PTS,3.9,h0=0.45)
    for i in range(len(PTS)): B.wall(PTS[i],PTS[(i+1)%len(PTS)],0.45,"trim",0.0)  # sandstone found.
    # steep gable roof ridge along u
    for s in (-1,1):
        B.roof_quad("roof",(Q(-7.0,s*3.95),3.9),(Q(7.0,s*3.95),3.9),(Q(7.0,0),7.2),(Q(-7.0,0),7.2))
    for u in (-6.77,6.77):
        B.g.triangle("wall",P(Q(u,-3.62),3.9),P(Q(u,3.62),3.9),P(Q(u,0),7.2))
    # projecting west vestibule (~6ft=1.83m)
    vest=[Q(-8.6,-1.9),Q(-6.77,-1.9),Q(-6.77,1.9),Q(-8.6,1.9)]
    walls(B,vest,3.5,h0=0.45)
    for s in (-1,1):
        B.roof_quad("roof",(Q(-8.75,s*2.05),3.5),(Q(-6.6,s*2.05),3.5),(Q(-6.6,0),4.85),(Q(-8.75,0),4.85))
    # square belfry over vestibule + flared pyramidal cap
    bel=[Q(-8.35,-1.25),Q(-6.95,-1.25),Q(-6.95,1.25),Q(-8.35,1.25)]
    walls(B,bel,7.55,h0=4.55)
    cx,cy=Q(-7.65,0)
    for i in range(4):
        B.g.triangle("roof",P(bel[i],7.55),P(bel[(i+1)%4],7.55),P([cx,cy],8.9))
def stage2(B):
    W=[Q(-8.6,-1.9),Q(-8.6,1.9)]
    B.door(W[0],W[1],0.5,w=1.5,h0=0.45,h1=2.95,double=True)
    B.steps(W[0],W[1],0.5,w=2.3,top=0.45,n=3)
    for t in (0.16,0.84): B.rect(W[0],W[1],t,0.8,1.25,2.95)     # flank entry
    for s,edge in ((1,[Q(-6.77,3.62),Q(6.77,3.62)]),(-1,[Q(6.77,-3.62),Q(-6.77,-3.62)])):
        for t in (0.22,0.5,0.78): B.rect(edge[0],edge[1],t,1.0,1.25,3.35,mullions=2)  # 3 each side
    E=[Q(6.77,-3.62),Q(6.77,3.62)]
    B.rect(E[0],E[1],0.5,0.95,4.9,6.1)                          # east gable window (inferred)
    # belfry louver openings W + sides (dark accent panels)
    BW=[Q(-8.35,-1.25),Q(-8.35,1.25)]
    B.rect(BW[0],BW[1],0.5,1.25,5.55,7.25,trim=True,mullions=0)
    for edge in ([Q(-8.35,1.25),Q(-6.95,1.25)],[Q(-6.95,-1.25),Q(-8.35,-1.25)]):
        B.rect(edge[0],edge[1],0.5,1.05,5.55,7.25,mullions=0)
def stage3(B):
    cx,cy=Q(-7.65,0)
    B.g.cylinder("trim",[cx,8.9,-cy],0.30,0.34,segments=12)     # ball finial
    B.g.cylinder("trim",[cx,9.2,-cy],0.055,0.45,segments=8)     # spire
    # louver slats west belfry
    BW=[Q(-8.35,-1.25),Q(-8.35,1.25)]
    for h in (5.85,6.2,6.55,6.9): B.strip(BW[0],BW[1],h,h+0.11,"trim",0.13)
    # east board-and-batten battens
    E=[Q(6.77,-3.62),Q(6.77,3.62)]
    for i in range(11):
        t=0.05+i*0.09; B.poly(E[0],E[1],t,0.13,[(-.5,0.45),(.5,0.45),(.5,3.9),(-.5,3.9)],"trim",0.06)
    ch=Q(-5.6,-2.2); B.chimney(ch[0],ch[1],4.9,7.55,w=0.65)     # NW roof chimney approx
    # corner boards omitted: axis-aligned boxes dangled off rotated footprint (render check)


def stage4(B):
    # JUDGE FIX: side 6/6 rhythm + belfry louvers weak in render; add rotated-
    # frame corner boards, side window heads and side louver slats.
    for s,edge in ((1,[Q(-6.77,3.62),Q(6.77,3.62)]),(-1,[Q(6.77,-3.62),Q(-6.77,-3.62)])):
        B.strip(edge[0],edge[1],3.35,3.55,"trim",0.09)
        for t in (0.03,0.97):
            B.poly(edge[0],edge[1],t,0.24,[(-.5,0.45),(.5,0.45),(.5,3.9),(-.5,3.9)],"trim",0.08)
    for edge in ([Q(-8.35,1.25),Q(-6.95,1.25)],[Q(-6.95,-1.25),Q(-8.35,-1.25)]):
        for h in (5.85,6.2,6.55,6.9): B.strip(edge[0],edge[1],h,h+0.11,"trim",0.13)


# ===== STAGE 6: identity confirmed, vestibule inside footprint =====
# Latest Overture 2026-12-16.0: 8c0bdb19 unchanged (102 m2, centroid
# -112.300041,46.750300). Confirmation: historical marker at Grand & 3rd
# (46.75035,-112.30020), marker postal address 287 Grand Street, and the
# Overture 287 Grand Street address point (-112.300079,46.750288) lies
# inside this footprint; satellite imagery shows the E-W ridge church
# SE of Grand/3rd. Former assumptive label superseded by address/marker/
# imagery convergence. Stage 6 rebuilds with total length = footprint
# long axis 13.5 m (nave 11.65 + 1.85 m vestibule ~6 ft per text) so the
# vestibule/belfry no longer stand proud of the polygon.
ANCHOR_LON=-112.300041; ANCHOR_LAT=46.750300
def stage6(B):
    # u: west(-) to east(+), v: north(-) to south(+) in Q frame
    nave=[Q(-4.9,-3.62),Q(6.75,-3.62),Q(6.75,3.62),Q(-4.9,3.62)]
    walls(B,nave,3.9,h0=0.45)
    for i in range(4): B.wall(nave[i],nave[(i+1)%4],0.45,"trim",0.0)
    for s in (-1,1):
        B.roof_quad("roof",(Q(-5.05,s*3.85),3.9),(Q(6.9,s*3.85),3.9),(Q(6.9,0),7.2),(Q(-5.05,0),7.2))
    for u in (-4.9,6.75):
        B.g.triangle("wall",P(Q(u,-3.62),3.9),P(Q(u,3.62),3.9),P(Q(u,0),7.2))
    vest=[Q(-6.75,-1.9),Q(-4.9,-1.9),Q(-4.9,1.9),Q(-6.75,1.9)]
    walls(B,vest,3.5,h0=0.45)
    for i in range(4): B.wall(vest[i],vest[(i+1)%4],0.45,"trim",0.0)
    for s in (-1,1):
        B.roof_quad("roof",(Q(-6.85,s*2.05),3.5),(Q(-4.8,s*2.05),3.5),(Q(-4.8,0),4.85),(Q(-6.85,0),4.85))
    bel=[Q(-6.45,-1.25),Q(-5.05,-1.25),Q(-5.05,1.25),Q(-6.45,1.25)]
    walls(B,bel,7.55,h0=4.55)
    cx,cy=Q(-5.75,0)
    for i in range(4):
        B.g.triangle("roof",P(bel[i],7.55),P(bel[(i+1)%4],7.55),P([cx,cy],8.9))
    W=[Q(-6.75,-1.9),Q(-6.75,1.9)]
    B.door(W[0],W[1],0.5,w=1.5,h0=0.45,h1=2.95,double=True)
    B.steps(W[0],W[1],0.5,w=2.3,top=0.45,n=3)
    for t in (0.16,0.84): B.rect(W[0],W[1],t,0.8,1.25,2.95)   # flank entry 4/4
    for s,edge in ((-1,[Q(-4.9,-3.62),Q(6.75,-3.62)]),(1,[Q(6.75,3.62),Q(-4.9,3.62)])):
        for t in (0.22,0.5,0.78): B.rect(edge[0],edge[1],t,1.0,1.25,3.35,mullions=2)
        B.strip(edge[0],edge[1],3.35,3.55,"trim",0.09)
    E=[Q(6.75,-3.62),Q(6.75,3.62)]
    for i in range(11):  # east board-and-batten (1958 rebuild)
        t=0.05+i*0.09; B.poly(E[0],E[1],t,0.13,[(-.5,0.45),(.5,0.45),(.5,3.9),(-.5,3.9)],"trim",0.06)
    BW=[Q(-6.45,-1.25),Q(-6.45,1.25)]
    B.rect(BW[0],BW[1],0.5,1.25,5.55,7.25,trim=True,mullions=0)
    for edge in ([Q(-6.45,1.25),Q(-5.05,1.25)],[Q(-5.05,-1.25),Q(-6.45,-1.25)]):
        B.rect(edge[0],edge[1],0.5,1.05,5.55,7.25,mullions=0)
        for h in (5.85,6.2,6.55,6.9): B.strip(edge[0],edge[1],h,h+0.11,"trim",0.13)
    for h in (5.85,6.2,6.55,6.9): B.strip(BW[0],BW[1],h,h+0.11,"trim",0.13)
    B.g.cylinder("trim",[cx,8.9,-cy],0.30,0.34,segments=12)   # ball finial
    B.g.cylinder("trim",[cx,9.2,-cy],0.055,0.45,segments=8)   # spire
    ch=Q(-3.6,-2.2); B.chimney(ch[0],ch[1],4.9,7.55,w=0.65)   # NW roof chimney

def build(stage):
    B=Builder(PTS)
    if stage>=6: stage6(B)
    else:
        stage1(B)
        if stage>=2: stage2(B)
        if stage>=3: stage3(B)
        if stage>=4: stage4(B)
    return B

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, NOTE, photo_credit='NRHP nomination Photos PDF')
def main():
    cli_main(SPEC, build, Path(__file__).parent, wall_color_from_stage=None,
             extras_factory=lambda stage: {"held":HELD,"stage":stage,"sculptOriginLocal":[0,0],"overtureBuildingId":GERS,"overtureRelease":"2026-12-16.0","sculptOriginLonLat":[-112.300041,46.750300],"stage6":'identity confirmed: 287 Grand address point inside 8c0bdb19, marker Grand&3rd, satellite ridge; total length=footprint 13.5m incl vestibule; held pending judge',
        "method":"manual bespoke sculpt.py (tranche E rebuild); manual_lib primitives; no generic generator, no photo textures"},
             held=HELD, set_bm_root=True, final_stage=6)
if __name__=="__main__": main()
