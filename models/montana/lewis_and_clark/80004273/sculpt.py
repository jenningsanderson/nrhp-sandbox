#!/usr/bin/env python3
"""Bespoke HELD rebuild: Silver Creek School 80004273. Index heldReason merged footprint contradicts nomination; group/judge: 1888 brick-veneer, steep gable front west, gabled vestibule, diamond gable window, side windows (judge photo 3 south), lower north addition 3 windows, belfry gone 1979 not modelled, rock foundation, original 50x42ft vs merged 16.8x10.2m candidate fd0040cc rejected for siting."""
import argparse, json, math, sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import polygon_walls, polygon_cap, rect_pts, onion_dome, ModelSpec, cli_main
import manual_lib as ml
from manual_lib import Builder, P
# Footprint cache lives in sibling repo (restructured .cache-nrhp-match has no
# overture-montana.json); point manual_lib.ROOT there only for footprint().
ml.ROOT=Path.home()/"workspace/helena-procedural-buildings"
import build_nrhp_models as bm

REF="80004273"; NAME="Silver Creek School"; GERS=None; HELD=True
WALL=[0.5, 0.26, 0.2, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.14, 0.18, 0.21, 1]; TEXTURE="brick"
EAVE=4.6; TOTAL=8.05; NOTE="Held evidence-form: nomination 50x42ft main; eave 4.6 ridge 8.05 estimated; not sited on merged footprint."

walls, cap, onion = polygon_walls, polygon_cap, onion_dome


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


# ===== STAGE 6: footprint split inside merged rectangle, reoriented =====
# Latest Overture 2026-12-16.0: fd0040cc unchanged (16.8x10.2 m rectangle,
# centroid -112.008566,46.660090) and contains the 1635 Sierra Road East
# address point. Place point "Little Red Schoolhouse" sits on the southern
# shelter (e4f48eb8), rejected. Satellite imagery: steep main roof WEST
# with ridge N-S (gable front SOUTH), lower EAST wing; sign text confirms
# "east wing and kitchen added in the 1920s". Front photo: gable front,
# vestibule, diamond window, addition left (=east), 3 tall + 1 small side
# windows right (=west). Nomination 50x42 ft contradicts polygon depth;
# polygon is size truth, split at imagery roof break x=+0.4.
GERS="fd0040cc-89b5-49c7-bcf9-f1049c358cb9"
ANCHOR_LON=-112.008566; ANCHOR_LAT=46.660090
STAGE=6
def stage6(B):
    if STAGE>=7:
        # split, inset foundations (was full-rectangle slab): main + addition
        B.box("trim",-8.25,0.25,-5.0,5.0,0,0.62)
        B.box("trim",0.55,8.25,-4.2,4.2,0,0.55)
        for h in (0.22,0.44):
            B.strip([-8.25,-5.0],[0.25,-5.0],h,h+0.09,"accent",0.05)  # rock courses
    else:
        B.box("trim",-8.4,8.4,-5.1,5.1,0,0.7)  # rock foundation, merged rect
    # main block west, south wall recessed so vestibule stays in polygon
    walls(B,rect_pts(-8.4,0.4,-3.9,5.1),4.6)
    B.gable(-8.4,0.4,-3.9,5.1,4.6,8.0,axis="y",over=0.25)   # ridge N-S, gable S
    # east addition (1920s kitchen/room), lower, shed/gable roof
    ay=3.7 if STAGE>=8 else 4.3  # stage8: addition inset in depth, subordinate
    if STAGE>=8:
        B.box("wall",0.4,8.4,-ay,ay,0,2.55)
        B.gable(0.4,8.4,-ay,ay,2.55,3.25,axis="x",over=0.12)
        B.strip([8.4,-ay],[0.4,-ay],2.35,2.58,"trim",0.07)
        B.box("trim",0.28,0.52,-ay,ay,0,3.1)          # split-line junction band x=0.4
    elif STAGE>=7:  # shrink/lower addition roof read vs main block
        B.box("wall",0.4,8.4,-4.3,4.3,0,2.75)
        B.gable(0.4,8.4,-4.3,4.3,2.75,3.6,axis="x",over=0.15)
        B.strip([8.4,-4.3],[0.4,-4.3],2.55,2.78,"trim",0.07)  # addition eave trim
    else:
        B.box("wall",0.4,8.4,-4.3,4.3,0,3.1)
        B.gable(0.4,8.4,-4.3,4.3,3.1,4.35,axis="x",over=0.2)
    # entry vestibule south; stage7 recessed so steps stay in polygon
    vy=-4.3 if STAGE>=7 else -5.1
    B.box("wall",-5.7,-2.3,vy,-3.2 if STAGE>=7 else -3.9,0,3.15)
    B.gable(-5.7,-2.3,vy,-3.2 if STAGE>=7 else -3.9,3.15,4.5,axis="y",over=0.18)
    S=[[-5.7,vy],[-2.3,vy]]
    B.door(S[0],S[1],0.5,w=1.15,h0=0.55,h1=2.8)
    B.steps(S[0],S[1],0.5,w=2.0,top=0.55,n=2 if STAGE>=7 else 3)
    B.rect(S[0],S[1],0.5,0.8,2.85,3.35,mullions=2)          # transom lights (photo)
    # diamond gable window, south
    B.poly([-8.4,-3.9],[0.4,-3.9],0.5,1.5,[(0,5.2),(.5,6.2),(0,7.2),(-.5,6.2)],"accent",0.10)
    B.disc([-8.4,-3.9],[0.4,-3.9],0.5,1.75,6.2,"trim",0.06,ring=True,seg=4)
    # west side: 3 tall + 1 small north (front photo right side)
    W=[[-8.4,5.1],[-8.4,-3.9]]
    for t in (0.30,0.55,0.80): B.rect(W[0],W[1],t,1.0,1.3,3.95)
    B.rect(W[0],W[1],0.10,0.8,1.6,3.2)
    # north rear 2, east main above addition 1
    N=[[0.4,5.1],[-8.4,5.1]]
    for t in (0.3,0.7): B.rect(N[0],N[1],t,1.0,1.3,3.95)
    # addition: south 3 (photo left), east 1, north 2
    AS=[[8.4,-ay],[0.4,-ay]]
    for t in (0.22,0.5,0.78): B.rect(AS[0],AS[1],t,0.95,1.0,2.45 if STAGE>=8 else 2.7)
    B.rect([8.4,-ay],[8.4,ay],0.5,0.95,1.0,2.45 if STAGE>=8 else 2.7)
    AN=[[0.4,ay],[8.4,ay]]
    for t in (0.3,0.7): B.rect(AN[0],AN[1],t,0.95,1.0,2.45 if STAGE>=8 else 2.7)
    if STAGE>=8:  # fenestration/brick read: sill+head bands, brick courses S/W
        B.strip(AS[0],AS[1],0.82,1.0,"trim",0.08); B.strip(AS[0],AS[1],2.45,2.62,"trim",0.08)
        B.strip(W[0],W[1],1.08,1.3,"trim",0.08); B.strip(W[0],W[1],3.95,4.18,"trim",0.08)
        for h in (1.0,2.0,3.0,4.0):
            B.strip([-8.4,-3.9],[0.4,-3.9],h,h+0.09,"accent",0.05)
            B.strip(W[0],W[1],h,h+0.09,"accent",0.05)
    # restored belfry at south ridge (bell/belfry reinstalled post-1980)
    B.box("wall",-4.55,-3.45,-3.6,-2.5,7.35,8.55)
    for i,(a,b) in enumerate([([-4.55,-3.6],[-3.45,-3.6]),([-3.45,-3.6],[-3.45,-2.5]),([-3.45,-2.5],[-4.55,-2.5]),([-4.55,-2.5],[-4.55,-3.6])]):
        B.g.triangle("roof",P(a,8.55),P(b,8.55),P([-4.0,-3.05],9.55))
    B.rect([-4.55,-3.6],[-3.45,-3.6],0.5,0.7,7.7,8.35,mullions=0)
    B.chimney(-1.2,3.6,6.2,8.7,w=0.75)                      # rear chimney (photo)
    for x,y in ((-8.4,-3.9),(0.4,-3.9),(-8.4,5.1),(0.4,5.1)):
        B.box("trim",x-0.11,x+0.11,y-0.11,y+0.11,0.7,4.6)   # corner boards

def build(stage):
    global STAGE; STAGE=stage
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
    cli_main(SPEC, build, Path(__file__).parent, wall_color_from_stage=7,
             extras_factory=lambda stage: {"held":HELD,"stage":stage,"sculptOriginLocal":[0,0],"overtureBuildingId":GERS,"overtureRelease":"2026-12-16.0","sculptOriginLonLat":[-112.008566,46.660090],"stage6":'rematch fd0040cc contains 1635 Sierra Rd E address; split main W/east addition in merged rectangle; gable front south per satellite+photo; held pending judge',"stage7":'red-brick wall baseColorFactor; east addition roof lowered/shrunk vs main; vestibule recessed, steps inside polygon; split inset rock foundations; belfry is restored current-form, not nomination-era; held pending judge',"stage8":'east addition inset in depth (y +-3.7) and lowered (eave 2.55/ridge 3.25) subordinate to steep main; split-line junction band at x=0.4; sill/head bands + brick courses; two-panel iteration-8; held pending judge',"footprintDecomposition":{"mainWest":"x[-8.4,0.4] y[-3.9,5.1] steep gable S","eastAddition1920s":"x[0.4,8.4] y[-3.7,3.7] inset in merged rectangle","vestibule":"x[-5.7,-2.3] south, steps inside polygon","splitLine":"x=0.4 imagery roof break; nomination 50x42ft vs polygon depth labelled polygon-truth"},"belfryNote":'restored post-1980 current form, labelled',"inference":'manual bespoke sculpt; no photo textures',
        "method":"manual bespoke sculpt.py (tranche E rebuild); manual_lib primitives; no generic generator, no photo textures"},
             held=HELD, set_bm_root=True, final_stage=7)
if __name__=="__main__": main()
