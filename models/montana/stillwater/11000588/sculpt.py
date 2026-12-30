#!/usr/bin/env python3
"""MANUAL bespoke: Atlas Block (11000588), Columbus, 1916-era sandstone
Western Commercial. Read S7 + nomination photos embedded in Text PDF
pp.28,33,35,37,39,41 (Photos PDF is NPS not-digitized placeholder PNG).
Evidence: faces south onto Pike Ave; two bays, west Atlas Bar 25x140ft,
east Annin&Banks 20x104ft (stepped north end); flat membrane roof, 2 brick
chimneys near rear; rusticated pilasters at ends+centre capped ~1ft above
facade; quoins west corner; deep recessed entries, display windows, fixed
metal awning (west) / wood pent roof (east), 4-light transom band, polished
band, profiled cornice between floors; upper each bay triple 1/1 sash with
transoms, shutters, wide lintels; checkerboard frieze; west wall 5 lower +
2 upper windows, Atlas north wall 4 upper + 3 lower + door, exposed east
wall of Atlas Bar 2+2, Annin north wall 3 upper + central door flanked by
square windows.
FOOTPRINT FLAG (MAJOR): Overture ML polygon south edge 39.7m vs nominated
frontage 45ft=13.7m - merged row incl. Mercantile (east) and 1-storey
neighbour (west); depth ~40.6m matches Atlas Bar 140ft. Model is evidence
form 13.7m wide centred on south edge, stepped depths 42.7/31.7m, facade
along south edge (Pike Ave frontage, not longest edge). Overture height
6.09m too low for 2 tall storeys+frieze in photos; parapet 7.4m by photo
proportion, pilaster caps 7.7m, chimneys 8.6m.
Local: u along Pike Ave ESE, v NNE into block. Origin south-edge midpoint.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'0f4993de-73cd-42a5-b4b0-e08c95706075','version':4,
  'outline':[[-109.252961,45.6370858],[-109.2524661,45.6369982],[-109.2523333,45.6373648],[-109.252535,45.6374005],[-109.2525637,45.6373212],[-109.2526721,45.6373404],[-109.252673,45.6373378],[-109.2527537,45.6373521],[-109.2527275,45.6374243],[-109.2528318,45.6374428],[-109.252961,45.6370858]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "11000588", "0f4993de-73cd-42a5-b4b0-e08c95706075"
EU=(0.970,-0.244); EV=(0.244,0.970); ORIGIN=(-5.25,-18.55)
def T(u,v): return [ORIGIN[0]+u*EU[0]+v*EV[0], ORIGIN[1]+u*EU[1]+v*EV[1]]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
PARAPET=7.4
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    B.c=tuple(T(0,18))
    # stepped plan: west u -6.85..0.76 (25ft) depth42.7; east 0.76..6.85(20ft) depth31.7
    plan=[(-6.85,0),(6.85,0),(6.85,31.7),(0.76,31.7),(0.76,42.7),(-6.85,42.7)]
    for i in range(len(plan)):
        a=T(*plan[i]); c=T(*plan[(i+1)%len(plan)])
        B.wall(a,c,PARAPET,"wall",0,0)
        B.strip(a,c,0,0.45,"trim",0.05)                 # sandstone foundation
        B.strip(a,c,PARAPET-0.28,PARAPET,"trim",0.10)   # cap course
    # flat membrane roof (two slabs at stepped depths)
    for (u0,u1,v1) in [(-6.85,0.76,42.7),(0.76,6.85,31.7)]:
        a,bb,c,d=T(u0,0),T(u1,0),T(u1,v1),T(u0,v1)
        g.quad("roof",P(a,7.15),P(bb,7.15),P(c,7.15),P(d,7.15),u=4,v=8,normal=[0,1,0])
    f=S(-6.85,0,6.85,0)
    def at(u): return (u+6.85)/13.7
    # pilasters ends+centre, caps above parapet
    for u in (-6.55,0.76,6.55):
        B.rect(f[0],f[1],at(u),0.62,0,7.7,mat="wall",trim=False,mullions=0)
        B.rect(f[0],f[1],at(u),0.78,7.55,7.72,mat="trim",trim=False,mullions=0)
    # quoins west corner (alternating blocks on west return)
    w=S(-6.85,0,-6.85,42.7)
    for i in range(9):
        B.rect(w[0],w[1],0.012,0.55,0.5+i*0.75,1.05+i*0.75,mat="trim",trim=False,mullions=0)
    # checkerboard frieze band + cornice between floors + polished band
    B.strip(f[0],f[1],6.55,7.05,"trim",0.09)
    for i in range(26):
        if i%2==0:
            B.rect(f[0],f[1],(i+0.5)/26,0.42,6.60,7.0,mat="accent",trim=False,mullions=0)
    B.strip(f[0],f[1],3.85,4.12,"trim",0.20)   # profiled cornice
    B.strip(f[0],f[1],3.62,3.85,"trim",0.10)   # polished band
    # upper triple windows per bay with shutters + lintels
    for uc in (-3.05,3.80):
        B.rect(f[0],f[1],at(uc),3.1,6.28,6.52,mat="trim",trim=False,mullions=0)  # wide lintel
        for du in (-1.02,0,1.02):
            B.rect(f[0],f[1],at(uc+du),0.82,4.55,6.25,mullions=0)
        for du in (-1.85,1.85):  # dark shutters
            B.rect(f[0],f[1],at(uc+du),0.55,4.55,6.25,mat="accent",trim=False,mullions=0)
    # vertical stone block between west lintels (text)
    B.rect(f[0],f[1],at(-3.05),0.35,6.25,6.55,mat="wall",trim=False,mullions=0)
    # ground storefronts: recessed entry simulated by dark recess panel +
    # canted display windows (angled quads), doors, secondary doors
    def storefront(uc,half,awning_mat):
        # recess shadow
        B.rect(f[0],f[1],at(uc),half*2-0.4,0.15,3.35,mat="accent",trim=False,mullions=0)
        # display windows either side of central door
        for sgn in (-1,1):
            B.rect(f[0],f[1],at(uc+sgn*half*0.58),half*0.72,0.85,2.95,mullions=2)
            B.rect(f[0],f[1],at(uc+sgn*half*0.58),half*0.72,0.25,0.85,mat="trim",trim=False,mullions=0)  # apron
        B.door(f[0],f[1],at(uc),w=1.15,h0=0.15,h1=2.75,transom=True)
        # transom band above
        B.rect(f[0],f[1],at(uc),half*2-0.3,3.25,3.60,mullions=3)
        # awning / pent roof: sloped quad projecting south
        a=T(uc-half,0); bb=T(uc+half,0); a2=T(uc-half,-1.15); b2=T(uc+half,-1.15)
        g.quad(awning_mat,P(a,3.30),P(bb,3.30),P(b2,2.85),P(a2,2.85),u=4,v=1)
    storefront(-3.05,3.55,"accent")   # west fixed metal awning
    storefront(3.80,2.80,"roof")     # east wood pent roof (shingle colour)
    # secondary entrances at ends of west bay
    B.door(f[0],f[1],at(-6.05),w=0.95,h0=0.15,h1=2.6,transom=False)
    B.door(f[0],f[1],at(0.05),w=0.95,h0=0.15,h1=2.6,transom=False)
    # projecting sign at centre pilaster
    c=T(0.76,-0.55); yaw=math.atan2(-EU[1],EU[0])
    g.box("accent",[c[0],5.4,-c[1]],[0.12,1.7,1.0],yaw=yaw)
    # west wall: 5 lower (boarded=trim), 2 upper near rear
    for i,v in enumerate((6,13,20,27,34)):
        B.rect(w[0],w[1],v/42.7,1.05,1.1,2.9,mat="trim" if i<3 else "accent",mullions=0)
    for v in (36,40):
        B.rect(w[0],w[1],v/42.7,1.05,4.7,6.3,mullions=0)
    # Atlas north wall: 4 upper, 3 lower + door
    n1=S(0.76,42.7,-6.85,42.7)
    for i in range(4): B.rect(n1[0],n1[1],(i+0.5)/4,1.05,4.7,6.3,mullions=0)
    for t in (0.18,0.42,0.66): B.rect(n1[0],n1[1],t,1.05,1.1,2.9,mat="trim",mullions=0)
    B.door(n1[0],n1[1],0.88,w=1.0,h0=0.15,h1=2.7,transom=True)
    # exposed east wall of Atlas Bar (step face u=0.76, v31.7..42.7): 2+2
    st=S(0.76,31.7,0.76,42.7)
    for t in (0.3,0.75):
        B.rect(st[0],st[1],t,1.05,4.7,6.3,mullions=0)
        B.rect(st[0],st[1],t,1.05,1.1,2.9,mat="trim",mullions=0)
    # Annin north wall: 3 upper, central door + square windows
    n2=S(6.85,31.7,0.76,31.7)
    for t in (0.2,0.5,0.8): B.rect(n2[0],n2[1],t,1.05,4.7,6.3,mullions=0)
    B.door(n2[0],n2[1],0.5,w=1.4,h0=0.15,h1=2.7,double=True,transom=True)
    for t in (0.18,0.82): B.rect(n2[0],n2[1],t,1.1,1.4,2.7,mullions=0)
    # east party wall: plain (against Mercantile)
    # two brick chimneys near rear + vent caps west roofline
    for (u,v) in [(-4.5,39),(3.5,28.5)]:
        c=T(u,v); g.box("accent",[c[0],7.9,-c[1]],[0.85,1.5,0.85],yaw=yaw)
        g.box("trim",[c[0],8.62,-c[1]],[1.0,0.16,1.0],yaw=yaw)
    for v in (8,16,24,32):
        c=T(-6.6,v); g.box("accent",[c[0],7.45,-c[1]],[0.5,0.35,0.7],yaw=yaw)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Atlas Block",GERS,B,
      [0.84,0.74,0.58,1],[0.38,0.36,0.34,1],[0.20,0.18,0.16,1],PARAPET,8.7,
      "Manual bespoke from S7 + Text-PDF photos pp.28,33,35,37,39,41 (Photos PDF not-digitized placeholder). Sandstone 2-storey Western Commercial, stepped 25x140ft west / 20x104ft east sections, flat roof, pilasters, checkerboard frieze, triple upper sash, recessed storefronts, awning/pent roof, 2 chimneys. Parapet 7.4m by photo proportion (Overture ML height 6.09m rejected as too low); total 8.7m chimney. FOOTPRINT MAJOR MISMATCH: ML polygon merged row 39.7m frontage vs 13.7m nominated; evidence form centred on south Pike Ave edge. No generator, no photo textures.",
      texture="ashlar")
