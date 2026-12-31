#!/usr/bin/env python3
"""Stein House (01000182), 420 Cedar St., Ashland.
Evidence: 1950 one-story three-bedroom modified Westchester Deluxe Lustron, 31x47 ft (8 ft longer than standard), Surf Blue porcelain-enameled steel panels, white trim, dark brown steel-shingle roof, concrete slab, west-facing front-gabled rectangular plan, projecting tripartite bay window on south wall east of SW corner, flush tripartite windows south/west/north, pairs of three-light casements east/south/north, aluminum awning over tripartite window north of front door, enameled steel-shingled awnings on triangular brackets over east and west doorways, associated three-car Lustron garage (not modelled; NumCBldg 2). Section 7 read; Photo 1 viewed (front gable, awning, door right).
MATCH: Chosen 2518742a-3397-4d69-ace8-122b98da37a8 v4, score 90.0 point-in-footprint, dist 0.0 m, area 152.2 m2, bbox 15.8x12.8 m vs documented 14.3x9.4 m/135 m2 (ML footprint oversize/L-shaped, likely porch/awnings), margin 64.9. Identity confidence high; footprint fit flagged oversize.
Frame: u east, v north, ANG=0. Stage-5 fix: documented 14.3x9.4m plan centred on ML bbox centre (-0.88,-0.15), not filling oversize 15.8x12.8m L-shaped ML bbox. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="01000182"; NAME="Stein House"; GERS="2518742a-3397-4d69-ace8-122b98da37a8"
ANG=0.0; EAVE=2.6; TOTAL=4.2; W=14.3; D=9.4  # documented 47x31 ft, NOT ML bbox
WALL=[0.42, 0.6, 0.7, 1]; ROOF=[0.3, 0.2, 0.14, 1]; ACCENT=[0.15, 0.18, 0.2, 1]; TEXTURE="metal"
ANCHOR=(-99.7641057625,37.178664275)
FOOTPRINTS=[
 {'gersId': '2518742a-3397-4d69-ace8-122b98da37a8', 'version': 4, 'outline': [[-99.764095, 37.1787206], [-99.7642049, 37.1787181], [-99.7642019, 37.1786327], [-99.7640973, 37.1786351], [-99.7640963, 37.1786052], [-99.7640266, 37.1786068], [-99.7640299, 37.1786986], [-99.7640942, 37.1786971], [-99.764095, 37.1787206]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006002b7eee6f058c08d0f0e51e0964240593cabbbe8f058c0045a153ce0964240a10216afe8f058c0833fb26fdd964240909d5cf8e6f058c07735d483dd964240a8df2af4e6f058c0a1720289dc9642408a11d3cfe5f058c0ee6b6e96dc964240a26aaadde5f058c0a56b8198df9642400d045cebe6f058c0ed31ec8bdf9642406002b7eee6f058c08d0f0e51e0964240",-99.7641057625,37.178664275)
T,_th=uv_transform(ANG)
CX,CY=-0.88,-0.15; X0,X1=CX-W/2,CX+W/2; Y0,Y1=CY-D/2,CY+D/2
Wf=((X0,Y1),(X0,Y0)); Ef=((X1,Y0),(X1,Y1)); Sf=((X0,Y0),(X1,Y0)); Nf=((X1,Y1),(X0,Y1))

def segs(s,p,q,h0,h1,mat='wall',off=0.0):  # split long walls (render depth sorting)
    n=max(1,int(math.ceil(math.hypot(q[0]-p[0],q[1]-p[1])/3.0)))
    for i in range(n):
        a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n); b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
        s.seg(a,b,h0,h1,mat,off=off)
def build():
    s=UVSculptor(PTS,T,_th)
    def tri(seg,tc,h0=0.95,h1=2.25):  # tripartite: 3 explicit lights
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]); dt=0.82/L
        for k in (-1,0,1): s.win(seg,tc+k*dt,0.72,h0,h1)
    def pair(seg,tc,h0=1.05,h1=2.2):  # pair of casements
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]); dt=0.42/L
        for k in (-1,1): s.win(seg,tc+k*dt,0.72,h0,h1)
    # Stage 1: documented-plan massing, front gable west
    for p,q in [((X0,Y0),(X1,Y0)),((X1,Y0),(X1,Y1)),((X1,Y1),(X0,Y1)),((X0,Y1),(X0,Y0))]: segs(s,p,q,0,EAVE)
    s.roof_gable(X0,X1,Y0,Y1,EAVE,TOTAL,axis='u',over=0.3)
    # Stage 2: openings
    tri(Wf,0.34); s.win(Wf,0.74,1.05,0.12,2.25,'door')       # west tripartite N of door
    tri(Sf,0.58); pair(Sf,0.86)                                # south flush tripartite + casements (bay below at 0.20)
    tri(Nf,0.30); pair(Nf,0.62); pair(Nf,0.86)
    s.win(Ef,0.40,1.05,0.12,2.25,'door'); pair(Ef,0.74)        # east door + pair of 3-light casements
    # Stage 3/5: projecting south bay WITH its tripartite window on bay face
    bx0,bx1=X0+1.1,X0+4.5
    s.box(bx0,bx1,Y0-0.45,Y0,0.55,2.4,mat='wall')
    s.box(bx0-0.08,bx1+0.08,Y0-0.53,Y0,2.4,2.52,mat='roof')
    tri(((bx0,Y0-0.45),(bx1,Y0-0.45)),0.5,0.8,2.2)
    s.win(((bx0,Y0-0.45),(bx0,Y0)),0.5,0.34,0.85,2.15)         # bay side lights
    s.win(((bx1,Y0),(bx1,Y0-0.45)),0.5,0.34,0.85,2.15)
    # Separate awnings: aluminum over west tripartite; bracketed steel over doors
    s.box(X0-0.65,X0,Y1-4.55,Y1-1.55,2.34,2.46,mat='trim')    # west window awning only
    s.box(X0-0.7,X0,Y0+1.55,Y0+3.35,2.34,2.48,mat='roof')     # west door awning
    s.box(X1,X1+0.7,Y0+2.85,Y0+4.65,2.34,2.48,mat='roof')     # east door awning
    for v in (Y0+1.7,Y0+3.2): s.box(X0-0.62,X0-0.45,v,v+0.09,1.95,2.34,mat='trim')  # triangular-bracket posts
    for v in (Y0+3.0,Y0+4.5): s.box(X1+0.45,X1+0.62,v,v+0.09,1.95,2.34,mat='trim')
    # Porcelain-enamel panel seams (2 ft panels) on south + west, subtle trim strips
    u=X0+0.61
    while u<X1-0.3:
        s.box(u,u+0.035,Y0-0.02,Y0,0.22,2.42,mat='trim'); u+=0.61
    v=Y0+0.61
    while v<Y1-0.3:
        s.box(X0-0.02,X0,v,v+0.035,0.22,2.42,mat='trim'); v+=0.61
    s.band(X0,X1,Y0,Y1,2.42,2.6,mat='trim',off=0.05)
    s.band(X0,X1,Y0,Y1,0,0.22,mat='trim',off=0.04)             # concrete slab base
    s.steps(Wf,0.74,w=1.8,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.6m/total 4.2m from Lustron form + photo proportion; Overture height 4.74m.",photo_credit="NRHP nomination Photos PDF / substitute evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
