#!/usr/bin/env python3
"""Bespoke HELD rebuild: Former Montana Executive Mansion 70000357. Index heldReason only: candidate 95eeca2a already Kluge House 70000358, 65m2 cannot be 3-storey 20-room mansion; needs rematch. No docstring, no synthesis in index. Form below is explicitly inferred placeholder massing (symmetrical 5-bay 3-storey, hip roof, portico) to document attempt, NOT evidence of facade/material."""
import argparse, json, math, sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import polygon_walls, polygon_cap, rect_pts, onion_dome, ModelSpec, cli_main
import footprints
FOOTPRINTS=[
 {'gersId':'0b7daa55-8f2a-49f1-8b7c-5553a4ab61a4','version':2,
  'outline':[[-112.0351786,46.5879379],[-112.035268,46.5878264],[-112.0350648,46.5877495],[-112.0349755,46.5878609],[-112.0351786,46.5879379]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from manual_lib import Builder, P
# Footprint cache lives in sibling repo (restructured .cache-nrhp-match has no
# overture-montana.json); point manual_lib.ROOT there only for footprint().
ml.ROOT=Path.home()/"workspace/helena-procedural-buildings"
import build_nrhp_models as bm

REF="70000357"; NAME="Former Montana Executive Mansion"; GERS=None; HELD=True
WALL=[0.52, 0.33, 0.24, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.15, 0.19, 0.22, 1]; TEXTURE="brick"
EAVE=10.5; TOTAL=13.6; NOTE="Held evidence-form ONLY: 3-storey 20-room mansion per index; all dims/material inferred, not sited."

walls, cap, onion = polygon_walls, polygon_cap, onion_dome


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


# ===== STAGE 6: REMATCH to true mansion at 304 N Ewing =====
# Index/NRHP locator point (-112.048060,46.581319) is ~1.24 km SW of the
# mansion (6th & Ewing per nomination; 304 North Ewing Street). Latest
# Overture 2026-12-16.0 at the true site: GERS
# 0b7daa55-8f2a-49f1-8b7c-5553a4ab61a4 named "Original Governor's Mansion"
# (OSM w493738878, 251 m2, bbox 22.5x21.0 m rotated quad, height 7.48 m,
# centroid -112.035122,46.587844) containing the 304 N Ewing address
# point; place "Original Governor's Mansion" 304 N Ewing St adjacent.
# Nomination text + 1970 photos read/viewed this round: three-storey
# pressed brick/terra cotta/stone, Cass Gilbert, offset roof with turrets/
# cupolas/chimneys, wraparound porch (front east to Ewing), steep gable
# dormer with inset balcony on south elevation, large arched opening on
# north side, stone foundation, circular dining room. Carriage house is a
# separate building, not modelled in this footprint.
GERS="0b7daa55-8f2a-49f1-8b7c-5553a4ab61a4"
ANCHOR_LON=-112.035122; ANCHOR_LAT=46.587844
EAVE=9.6; TOTAL=14.6
NOTE="Rematched stage6 to 0b7daa55 Original Governor's Mansion, 304 N Ewing (contains address point); nomination+1970 photos; eave 9.6/total 14.6 photo-estimated; held pending judge."
STAGE=6
def stage6(B):
    # u axis SE along Ewing frontage, v axis NE (front = +v, east corner +u)
    U=(0.876,-0.482); V=(0.482,0.876)
    def Q(u,v): return [u*U[0]+v*V[0],u*U[1]+v*V[1]]
    def rect_uv(u0,u1,v0,v1): return [Q(u0,v0),Q(u1,v0),Q(u1,v1),Q(u0,v1)]
    # stone foundation + main block inset for wraparound porch E(+u)/front(+v)
    walls(B,rect_uv(-8.6,8.6,-6.8,6.8),1.1,mat="trim")
    main=rect_uv(-8.6,6.2,-6.8,4.4)
    walls(B,main,9.6,h0=1.1)
    # offset steep hip roof over main block
    eave=[Q(-8.9,-7.1),Q(6.5,-7.1),Q(6.5,4.7),Q(-8.9,4.7)]
    ridge=[Q(-5.2,-1.35),Q(2.8,-1.35)]
    B.roof_quad("roof",(eave[0],9.6),(eave[1],9.6),(ridge[1],14.2),(ridge[0],14.2))
    B.roof_quad("roof",(eave[2],9.6),(eave[3],9.6),(ridge[0],14.2),(ridge[1],14.2))
    B.g.triangle("roof",P(eave[1],9.6),P(eave[2],9.6),P(ridge[1],14.2))
    B.g.triangle("roof",P(eave[3],9.6),P(eave[0],9.6),P(ridge[0],14.2))
    # wraparound porch: front (+v) and east (+u) strips inside polygon
    B.box("trim",0,0,0,0,0,0) if False else None
    for pts in (rect_uv(-8.6,8.6,4.4,6.8),rect_uv(6.2,8.6,-6.8,4.4)):
        walls(B,pts,1.1,mat="trim")
        if STAGE>=7:
            pass  # sloped porch roofs below (was thin flat slab)
        else:
            B.roof_quad("roof",(pts[0],4.35),(pts[1],4.35),(pts[2],4.35),(pts[3],4.35))
    if STAGE>=7:
        # real porch roof form: shed slopes from wall (4.95) to eave (4.35)
        # front (+v) slope, east (+u) slope, fascia bands, brackets
        B.roof_quad("roof",(Q(-8.6,6.95),4.35),(Q(8.6,6.95),4.35),(Q(8.6,4.4),4.95),(Q(-8.6,4.4),4.95))
        B.roof_quad("roof",(Q(8.75,-6.8),4.35),(Q(8.75,4.4),4.35),(Q(6.2,4.4),4.95),(Q(6.2,-6.8),4.95))
        B.strip(Q(-8.6,6.8),Q(8.6,6.8),4.12,4.38,"trim",0.08)
        B.strip(Q(8.6,-6.8),Q(8.6,4.4),4.12,4.38,"trim",0.08)
    for u in (-8.2,-5.5,-2.8,0.0,2.8,5.5,8.2):
        x,y=Q(u,6.55); B.column(x,y,1.1,4.35,r=0.14)
    for v in (-6.4,-3.6,-0.8,2.0):
        x,y=Q(8.35,v); B.column(x,y,1.1,4.35,r=0.14)
    # corner turret at east corner (+u,+v) with conical cap
    tx,ty=Q(7.3,5.4)
    B.g.cylinder("wall",[tx,0,-ty],1.55,11.2,segments=14)
    B.g.cone("roof",[tx,11.2,-ty],1.85,3.4,segments=14)
    if STAGE>=7:
        # turret openings (was blank cylinder): tangent-segment windows
        # facing front(+v), corner, east(+u) in uv frame, three floors
        import math as _m
        for ang_deg in (90,45,0):  # direction in uv: 90=+v front, 0=+u east
            a=_m.radians(ang_deg)
            du,dv=_m.cos(a),_m.sin(a); pu,pv=-dv,du
            cu,cv=7.3+du*1.55,5.4+dv*1.55
            seg=(Q(cu-pu*0.55,cv-pv*0.55),Q(cu+pu*0.55,cv+pv*0.55))
            # outward check: segment order for B.arch outward normal
            B.arch(seg[1],seg[0],0.5,0.8,1.7,4.0)
            B.rect(seg[1],seg[0],0.5,0.75,5.1,7.3)
            B.rect(seg[1],seg[0],0.5,0.7,8.0,9.6)
        B.strip(Q(-8.6,4.4),Q(6.2,4.4),7.35,7.55,"trim",0.06)  # lintel band
    # steep gable dormer + inset balcony on south (-v) elevation
    d=rect_uv(0.6,4.6,-6.9,-4.6)
    walls(B,d,12.6,h0=9.4)
    B.g.triangle("wall",P(Q(0.6,-6.9),12.6),P(Q(4.6,-6.9),12.6),P(Q(2.6,-6.9),14.6))
    B.roof_quad("roof",(Q(0.6,-6.9),12.6),(Q(2.6,-6.9),14.6),(Q(2.6,-4.4),14.6),(Q(0.6,-4.4),12.6))
    B.roof_quad("roof",(Q(2.6,-6.9),14.6),(Q(4.6,-6.9),12.6),(Q(4.6,-4.4),12.6),(Q(2.6,-4.4),14.6))
    S=[Q(0.6,-6.9),Q(4.6,-6.9)]
    for t in (0.32,0.68): B.arch(S[0],S[1],t,0.95,10.1,12.3)
    # fenestration: front (+v), south (-v), north-west (-u arch), rear (-v/-u)
    F=[Q(-8.6,4.4),Q(6.2,4.4)]
    B.door(F[0],F[1],0.72,w=1.5,h0=1.1,h1=4.0,double=True)
    for t in (0.14,0.34,0.54):
        B.arch(F[0],F[1],t,1.05,1.7,4.0); B.rect(F[0],F[1],t,1.0,5.1,7.3); B.rect(F[0],F[1],t,0.95,8.0,9.35)
    for t in (0.72,0.9):
        B.rect(F[0],F[1],t,1.0,5.1,7.3); B.rect(F[0],F[1],t,0.95,8.0,9.35)
    SB=[Q(6.2,-6.8),Q(-8.6,-6.8)]
    for t in (0.16,0.38,0.62,0.84):
        B.arch(SB[0],SB[1],t,1.05,1.7,4.0); B.rect(SB[0],SB[1],t,1.0,5.1,7.3)
    NW=[Q(-8.6,-6.8),Q(-8.6,4.4)]
    B.arch(NW[0],NW[1],0.5,2.6,1.4,5.6)                     # large north arch (photo 2)
    for t in (0.22,0.78):
        B.arch(NW[0],NW[1],t,1.0,1.7,4.0); B.rect(NW[0],NW[1],t,0.95,5.4,7.5)
    E=[Q(6.2,-6.8),Q(6.2,4.4)]
    for t in (0.3,0.65):
        B.arch(E[0],E[1],t,1.0,1.7,4.0); B.rect(E[0],E[1],t,0.95,5.1,7.3)
    # floor bands, chimneys, cupola
    for h in (4.55,7.65,9.35):
        B.strip(F[0],F[1],h,h+0.26,"trim",0.07); B.strip(SB[0],SB[1],h,h+0.26,"trim",0.07)
    for u,v in ((-4.5,-1.0),(1.5,0.5)):
        x,y=Q(u,v); B.chimney(x,y,12.6,15.3,w=0.9)
    x,y=Q(-1.2,-1.35)
    B.g.cylinder("wall",[x,14.2,-y],0.85,1.1,segments=10)
    B.g.cone("roof",[x,15.3,-y],1.05,1.3,segments=10)
    B.steps(F[0],F[1],0.72,w=2.6,top=1.1,n=4)

def build(stage):
    global STAGE; STAGE=stage
    B=Builder(PTS)
    if stage>=6: stage6(B)
    else:
        stage1(B)
        if stage>=2: stage2(B)
        if stage>=3: stage3(B)
    return B

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, NOTE, photo_credit='NRHP nomination Photos PDF')
def main():
    cli_main(SPEC, build, Path(__file__).parent, wall_color_from_stage=7,
             extras_factory=lambda stage: {"held":HELD,"stage":stage,"sculptOriginLocal":[0,0],"overtureBuildingId":GERS,"overtureRelease":"2026-12-16.0","sculptOriginLonLat":[-112.035122,46.587844],"stage6":"rematch 0b7daa55 Original Governor's Mansion 304 N Ewing; index point 1.24km off; nomination+1970 photos; held pending judge","stage7":"pressed-brick wall baseColorFactor; turret openings 3 floors x3 faces; sloped porch roofs+fascia (was flat slab); stale inferred/not-sited heightNote replaced; held pending judge","heightNote":NOTE,"inference":"manual bespoke sculpt; no photo textures",
        "method":"manual bespoke sculpt.py (tranche E rebuild); manual_lib primitives; no generic generator, no photo textures"},
             held=HELD, set_bm_root=True, final_stage=7)
if __name__=="__main__": main()
