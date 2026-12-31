#!/usr/bin/env python3
"""Jerome Cooperative Creamery (83002338), 313 S. Birch St., Jerome, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-22). Lava-rock creamery extends approx 112 ft facing east on South Birch Street, about 75 ft deep, two sections each approx 56 ft wide: north one story, south two stories, each flat roof behind low battlement with centered triangular pediment, angled concrete coping, date panels 1924 south / 1933 north, random rubble black dressed stones with white-beaded mortar lines, concrete course below second-story windows, centered door each section with wide concrete name panel above, concrete quoins at doors and SE/NE corners, paired double-hung windows north, glass-brick-filled openings south, five casement windows in upper north section. Photo: view from northeast, battlement parapets, quoins, paired windows.
MATCH: Point-in-footprint but outline is 5743 m2 merged processing-plant fabric (118.7x70.4 m); documented 34.1x22.9 m lava-rock block inset at east frontage toward NRHP point, plant additions demoted/omitted, outline not filled. Chosen GERS 32a99c9e-87d9-434f-931b-ec57a61cad8c v4, score 90.0, dist 0.0 m, area 5743.4 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.5230433, 42.7224532), never the NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002338"; NAME='Jerome Cooperative Creamery'; GERS="32a99c9e-87d9-434f-931b-ec57a61cad8c"
ANG=0; EAVE=7.6; TOTAL=8.3
WALL=[0.2, 0.18, 0.16, 1]; ROOF=[0.32, 0.3, 0.27, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.5230433,42.7224532)
FOOTPRINTS=[{'gersId': '32a99c9e-87d9-434f-931b-ec57a61cad8c', 'version': 4, 'outline': [[-114.522244, 42.722229], [-114.52225, 42.722613], [-114.522982, 42.722607], [-114.522985, 42.722848], [-114.523691, 42.722842], [-114.523686, 42.722529], [-114.523367, 42.722531], [-114.523366, 42.722498], [-114.523568, 42.722496], [-114.523566, 42.722372], [-114.523324, 42.722374], [-114.523322, 42.722214], [-114.522635, 42.72222], [-114.522637, 42.722325], [-114.522535, 42.722326], [-114.522534, 42.722227], [-114.522244, 42.722229]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000011000000102219726ca15cc0849cf7ff715c45408195438b6ca15cc00d5531957e5c454063997e8978a15cc02b6edc627e5c45401cd3139678a15cc050fd8348865c4540698d412784a15cc06e162f16865c4540e0d7481284a15cc0afb48cd47b5c45408f334dd87ea15cc04fac53e57b5c4540a7751bd47ea15cc074b680d07a5c4540db4e5b2382a15cc0d3beb9bf7a5c45400bd3f71a82a15cc0e7c589af765c4540904df2237ea15cc088bd50c0765c4540bfd18e1b7ea15cc04f5b2382715c4540ad2f12da72a15cc0314278b4715c45407eab75e272a15cc0a60a4625755c4540fc00a43671a15cc07786a92d755c45401343723271a15cc0e3a430ef715c4540102219726ca15cc0849cf7ff715c4540",-114.5230433,42.7224532)
T,_th=uv_transform(ANG)

def op(s,u,v,w,h0,h1,nx,ny,mat="accent",lintel=True):
    # plain dark sash quad, proud of the wall on its explicit outward normal
    du,dv=-ny,nx; o=0.07
    pts=[(u-du*w/2+nx*o,v-dv*w/2+ny*o,h0),(u+du*w/2+nx*o,v+dv*w/2+ny*o,h0),
         (u+du*w/2+nx*o,v+dv*w/2+ny*o,h1),(u-du*w/2+nx*o,v-dv*w/2+ny*o,h1)]
    s.B.g.quad(mat,*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
    if lintel:
        lw=w+0.24; o2=0.085
        pts=[(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1),(u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1),
             (u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1+0.16),(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1+0.16)]
        s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
def door(s,u,v,w,nx,ny,h0=0.05,h1=2.25):
    op(s,u,v,w,h0,h1,nx,ny,mat="roof")
def cap(s,u0,u1,v0,v1,h,mat="roof"):
    s.B.g.quad(mat,P(s.T(u0,v0),h),P(s.T(u1,v0),h),P(s.T(u1,v1),h),P(s.T(u0,v1),h),normal=[0,1,0])

def massing(s):
    s.walls(15.0,38.0,-25.0,-8.0,0,7.6)
    cap(s,15.0,38.0,-25.0,-8.0,7.6)
    s.walls(15.0,38.0,-8.0,9.0,0,5.8)
    cap(s,15.0,38.0,-8.0,9.0,5.8)
    s.box(37.7,38.15,-25.0,-8.0,7.6,8.05,mat='wall')
    s.box(37.7,38.15,-8.0,9.0,5.8,6.25,mat='wall')

def openings(s):
    door(s,38.0,-16.5,1.6,1,0,h1=2.7)
    door(s,38.0,0.5,1.6,1,0,h1=2.7)
    for v in (-22.5,-19.5,-13.5,-10.5): op(s,38.0,v,1.5,1.0,2.9,1,0); op(s,38.0,v,1.3,4.4,6.4,1,0,mat='trim')
    for v in (-5.5,-2.5,3.5,6.5): op(s,38.0,v,1.5,1.0,2.9,1,0)
    for v in (-6.0,-3.0,0.5,3.5,6.5): op(s,38.0,v,1.1,3.9,5.3,1,0)
    for u in (20.0,26.0,32.0): op(s,u,9.0,1.3,1.0,2.9,0,1); op(s,u,-25.0,1.3,1.0,2.9,0,-1); op(s,u,-25.0,1.2,4.4,6.4,0,-1)
    for v in (-20.0,-14.0): op(s,15.0,v,1.3,1.0,2.9,-1,0)

def details(s):
    # Stage 6: centred battlement pediments as deep stepped stone prisms
    # (not flat trim triangles), framed name/date panels, alternating
    # concrete quoins, denser merlons with coping. Apex heights unchanged.
    for (vc,h) in ((-16.5,8.05),(0.5,6.25)):
        base,apex,hw=h-0.08,h+1.05,2.3
        for i in range(4):  # panelised stone pediment face, proud of parapet
            a=vc-hw+2*hw*i/4; b=vc-hw+2*hw*(i+1)/4
            s.B.g.triangle('wall',P(s.T(38.3,a),base),P(s.T(38.3,b),base),P(s.T(38.3,vc),apex))
            s.B.g.triangle('wall',P(s.T(37.5,b),base),P(s.T(37.5,a),base),P(s.T(37.5,vc),apex))
        for sgn in (-1,1):  # angled concrete coping along both slopes
            for i in range(2):
                t0,t1=i/2,(i+1)/2
                v0,v1=vc+sgn*hw*(1-t0),vc+sgn*hw*(1-t1)
                h0,h1=base+(apex-base)*t0,base+(apex-base)*t1
                s.B.g.quad('trim',P(s.T(38.36,v0),h0),P(s.T(38.36,v1),h1),
                           P(s.T(37.44,v1),h1),P(s.T(37.44,v0),h0),
                           normal=[0.35,0.9,-sgn*0.25])
            # stepped battlement shoulders flanking the pediment
            s.box(37.55,38.28,vc+sgn*2.3-0.45,vc+sgn*2.3+0.45,base,h+0.4,mat='wall')
            s.box(37.5,38.34,vc+sgn*2.3-0.5,vc+sgn*2.3+0.5,h+0.4,h+0.5,mat='trim')
            s.box(37.55,38.28,vc+sgn*3.25-0.45,vc+sgn*3.25+0.45,base,h+0.2,mat='wall')
            s.box(37.5,38.34,vc+sgn*3.25-0.5,vc+sgn*3.25+0.5,h+0.2,h+0.3,mat='trim')
        # framed date panel centred in the pediment peak (1924 S / 1933 N)
        for i in range(2):
            a=vc-0.68+0.68*i
            s.box(38.28,38.38,a,a+0.68,h+0.2,h+0.72,mat='trim')
        s.box(38.38,38.43,vc-0.5,vc+0.5,h+0.3,h+0.62,mat='accent')
        for dv in (-0.33,-0.11,0.11,0.33):  # incised date ticks, no lettering
            s.box(38.43,38.46,vc+dv-0.035,vc+dv+0.035,h+0.36,h+0.56,mat='trim')
        # wide framed name panel above each centred door, panelised
        for i in range(5):
            a=vc-2.8+1.12*i
            s.box(37.95,38.28,a,a+1.12,3.05,3.62,mat='trim')
            s.box(38.28,38.33,a,a+1.12,3.17,3.5,mat='roof')
            s.box(38.33,38.37,a,a+1.12,3.54,3.62,mat='trim')
            s.box(38.33,38.37,a,a+1.12,3.05,3.13,mat='trim')
        for dv in (-2.8,2.8):
            s.box(38.28,38.38,vc+dv-0.14,vc+dv+0.14,2.98,3.69,mat='trim')
        dv=-2.45
        while dv<2.5:  # incised inscription ticks, no lettering modelled
            s.box(38.33,38.36,vc+dv-0.03,vc+dv+0.03,3.24,3.43,mat='accent')
            dv+=0.35
        # alternating long/short concrete quoins flanking the door
        for dv in (-1.12,1.12):
            for i in range(6):
                wdt=0.64 if i%2==0 else 0.44
                s.box(37.92,38.32,vc+dv-wdt/2,vc+dv+wdt/2,0.1+i*0.48,0.52+i*0.48,mat='trim')
    # glass-brick infill grid on the south upper openings
    for v in (-22.5,-19.5,-13.5,-10.5):
        for dv in (-0.33,0.0,0.33):
            s.box(38.09,38.15,v+dv-0.03,v+dv+0.03,4.45,6.35,mat='accent')
        for hh in (4.9,5.4,5.9):
            s.box(38.09,38.15,v-0.62,v+0.62,hh-0.03,hh+0.03,mat='accent')
    v=-24.3
    while v<8.7:  # denser battlement merlons, concrete coping caps
        h=8.05 if v<-8 else 6.25
        if abs(v+16.5)>4.0 and abs(v-0.5)>4.0:
            s.box(37.68,38.2,v-0.46,v+0.46,h,h+0.42,mat='wall')
            s.box(37.62,38.26,v-0.52,v+0.52,h+0.42,h+0.52,mat='trim')
        v+=1.45
    s.band(15.0,38.0,-25.0,-8.0,3.65,3.95,mat='trim',off=0.09)
    s.band(15.0,38.0,-8.0,9.0,3.65,3.95,mat='trim',off=0.09)
    # alternating corner quoins, SE (full height) and NE
    for (vc,top) in ((-24.78,7.6),(8.78,5.8)):
        i=0
        while 0.1+i*0.62<top-0.3:
            wdt=0.72 if i%2==0 else 0.5
            s.box(37.82,38.3,vc-wdt/2,vc+wdt/2,0.1+i*0.62,0.64+i*0.62,mat='trim')
            i+=1

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.3m from documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
