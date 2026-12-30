#!/usr/bin/env python3
"""Bespoke rebuild: Algeria Shrine Temple 88000434. Evidence: index group/judge (Moorish Revival 1921, 35x50ft recessed Moorish arch, 5 arched double doors, west minaret 175ft, east onion dome, red brick first floor, buff diamond brick above, barrel-vault auditorium, north 10 circular windows; judge fix light recess/dark tracery, distinct vault, stacked tower windows, diamond grid). Footprint 3590m2 Helena Civic Center, south front."""
import argparse, json, math, sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import polygon_walls, polygon_cap, rect_pts, onion_dome, ModelSpec, cli_main
import footprints
FOOTPRINTS=[
 {'gersId':'0e68ba88-65ff-4ab0-a54a-5c3d34eb55f6','version':2,
  'outline':[[-112.0402274,46.5951792],[-112.0408559,46.5951769],[-112.0408551,46.5950764],[-112.0408544,46.5949777],[-112.0408733,46.5949776],[-112.0408727,46.5949009],[-112.0408599,46.5949009],[-112.0408587,46.594742],[-112.0408582,46.5946708],[-112.0408879,46.5946707],[-112.0408868,46.5945291],[-112.0405578,46.5945303],[-112.0405195,46.5945304],[-112.0405198,46.5945615],[-112.0403801,46.5945621],[-112.040381,46.5946777],[-112.0403333,46.5946779],[-112.0403336,46.5947089],[-112.0402619,46.5947092],[-112.0401138,46.5947098],[-112.0401145,46.5947953],[-112.0401417,46.5947952],[-112.0401422,46.5948522],[-112.0401172,46.5948523],[-112.0401186,46.5950294],[-112.0401612,46.5950292],[-112.0401621,46.5951395],[-112.0402271,46.5951392],[-112.0402274,46.5951792]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from manual_lib import Builder, P
import build_nrhp_models as bm

REF="88000434"; NAME="Algeria Shrine Temple"; GERS='0e68ba88-65ff-4ab0-a54a-5c3d34eb55f6'; HELD=False
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
EAVE=9.11; TOTAL=53.3; NOTE="Wall 9.11 Overture; west minaret 175ft=53.3m nomination; barrel vault 48ft auditorium."

walls, cap, onion = polygon_walls, polygon_cap, onion_dome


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

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, NOTE, photo_credit='NRHP nomination Photos PDF')
def main():
    cli_main(SPEC, build, Path(__file__).parent, wall_color_from_stage=None,
             extras_factory=lambda stage: {"held":HELD,"stage":stage,"sculptOriginLocal":[0,0],
        "method":"manual bespoke sculpt.py (tranche E rebuild); manual_lib primitives; no generic generator, no photo textures"},
             held=HELD, set_bm_root=True, final_stage=4)
if __name__=="__main__": main()
