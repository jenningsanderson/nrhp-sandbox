#!/usr/bin/env python3
"""MANUAL bespoke: F.M. Mack General Store (100006367), Augusta, 210 Main St.
NPS Text/Photos PDFs return 150x90 not-digitized placeholder PNG (1965 bytes,
checked 2026-12-17) - NO nomination text/photos available via pdfhost.
Evidence instead: Historic Montana / Montana Historic Landscapes text
('frame building with paired bracketed cornice') + photographs viewed
(modern Augusta Breeze front/SE-side view; historic B/W front/SW-side view
via Historic Montana). Photo facts sculpted: white clapboard false-front
store, paired-bracket cornice, tall sign band (lettering NOT modeled),
upper clerestory band of small panes, ground storefront 4+4 large panes
flanking recessed central double door with sidelight/transom, panelled
bulkheads, side walls stepping/sloping down to a lower rear (NW) wing
with shed roof, door+window (historic photo), brick chimney on rear wing.
FOOTPRINT FLAG: Overture ML polygon is an 8-pt merged blob 29.6x21.1m
(main store + rear wing + apron); sculpted main block 11.0m wide (SE front
edge [8.77,-9.6]-[14.71,-0.47] of footprint) x 14m deep + 7x6m rear wing,
rooted on that front edge, depth NW. Parapet 6.4m by photo proportion
(door 2.2m); Overture height 5.36m ~ side eave, manifest total 8.56 rejected.
Local: u NE along front, v NW inward."""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from manual_lib import Builder, footprint, write_model, P
REF, GERS = "100006367", "d8fb204a-ac16-43aa-a02f-2e78441ed19c"
EU=(0.545,0.838); EV=(-0.838,0.545); ORIGIN=(11.74,-5.04)  # front-edge midpoint
def T(u,v): return [ORIGIN[0]+u*EU[0]+v*EV[0], ORIGIN[1]+u*EU[1]+v*EV[1]]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
PARAPET=6.4
def build():
    footprint(GERS)
    corners=[T(-5.5,0),T(5.5,0),T(5.5,14),T(-5.5,14)]
    B=Builder(corners); g=B.g
    faces={"front":S(-5.5,0,5.5,0),"ne":S(5.5,0,5.5,14),"rear":S(5.5,14,-5.5,14),"sw":S(-5.5,14,-5.5,0)}
    # main walls: front parapet full height, sides slope conceptually via stepped heights
    B.wall(*faces["front"],PARAPET,"wall",0,0)
    for name in ("ne","sw"):
        a,b=faces[name]
        # three stepped segments descending to rear (photo side wall slope)
        for i,(v0,v1,h) in enumerate([(0,5,6.15),(5,10,5.55),(10,14,4.95)]):
            seg=S(5.5 if name=="ne" else -5.5,v0,5.5 if name=="ne" else -5.5,v1)
            if name=="sw": seg=(seg[1],seg[0])
            B.wall(seg[0],seg[1],h,"wall",0,0)
    B.wall(*faces["rear"],4.95,"wall",0,0)
    # shallow shed roof sloping front->rear behind parapet
    g.quad("roof",P(T(-5.5,0.3),6.15),P(T(5.5,0.3),6.15),P(T(5.5,14),4.95),P(T(-5.5,14),4.95),u=4,v=5,normal=[0,1,0])
    f=faces["front"]
    def at(u): return (u+5.5)/11
    # cornice + paired brackets (photo: pairs at regular spacing)
    B.strip(f[0],f[1],6.05,6.4,"trim",0.22); B.strip(f[0],f[1],5.88,6.05,"trim",0.12)
    for u in (-5.0,-3.4,-1.7,0,1.7,3.4,5.0):
        for du in (-0.14,0.14):
            B.rect(f[0],f[1],at(u+du),0.16,5.55,5.92,mat="trim",trim=False,mullions=0)
    # sign band panel (blank - no lettering geometry)
    B.rect(f[0],f[1],0.5,10.2,4.95,5.55,mat="trim",trim=True,mullions=0)
    B.strip(f[0],f[1],4.82,4.95,"trim",0.10)
    # clerestory band: 4+3+4 small-pane groups either side of centre
    for u,w in [(-3.55,3.5),(0,1.9),(3.55,3.5)]:
        B.rect(f[0],f[1],at(u),w,3.85,4.72,mullions=6)
    B.strip(f[0],f[1],3.68,3.85,"trim",0.10)
    # storefront: 4 large panes each side, panelled bulkhead below
    for side in (-1,1):
        for i in range(4):
            u=side*(1.55+i*0.98)
            B.rect(f[0],f[1],at(u),0.88,1.05,3.6,mullions=0)
        B.rect(f[0],f[1],at(side*3.05),4.1,0.28,0.95,mat="wall",trim=True,mullions=3)
    # recessed centre: double door, sidelight SW, transom
    B.door(f[0],f[1],at(0.35),w=1.35,h0=0.28,h1=2.55,double=True,transom=True)
    B.rect(f[0],f[1],at(-0.75),0.65,0.95,3.6,mullions=0)
    B.steps(f[0],f[1],at(0.35),w=2.2,top=0.28,n=2)
    # hanging sign blade (blank) perpendicular at centre, as in modern photo
    c=T(0.35,-0.75); yaw=math.atan2(-EU[1],EU[0])
    g.box("trim",[c[0],4.35,-c[1]],[0.08,0.95,1.5],yaw=yaw)
    # NE side: plain clapboard, 2 small windows high (photo mostly blank)
    ne=faces["ne"]
    for v in (4.5,10.5):
        B.rect(ne[0],ne[1],v/14,0.85,2.6,3.9,mullions=1)
    # SW side: door+window toward rear (historic photo), 1 window mid
    sw=faces["sw"]  # from rear to front
    B.rect(sw[0],sw[1],0.35,0.9,1.5,3.0,mullions=1)
    B.door(sw[0],sw[1],0.78,w=0.95,h0=0.15,h1=2.3,transom=False)
    # rear wing (NW, offset SW): 1-storey shed-roofed, from historic photo
    wing=[T(-5.5,14),T(1.5,14),T(1.5,20),T(-5.5,20)]
    B2c=(sum(p[0] for p in wing)/4,sum(p[1] for p in wing)/4)
    old=B.c; B.c=B2c
    for seg in [S(-5.5,14,-5.5,20),S(-5.5,20,1.5,20),S(1.5,20,1.5,14)]:
        B.wall(seg[0],seg[1],3.1,"wall",0,0)
    g.quad("roof",P(T(-5.8,13.8),3.55),P(T(1.8,13.8),3.55),P(T(1.8,20.3),2.95),P(T(-5.8,20.3),2.95),u=3,v=3,normal=[0,1,0])
    seg=S(-5.5,20,1.5,20); B.rect(seg[0],seg[1],0.3,0.85,1.3,2.6,mullions=1)
    B.c=old
    # brick chimney on rear wing + small stack on main roof rear
    for u,v,h in [(-3.5,18.5,4.6),(3.8,12.5,6.0)]:
        c=T(u,v); g.box("accent",[c[0],h-0.7,-c[1]],[0.55,1.4,0.55],yaw=math.atan2(-EU[1],EU[0]))
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"F.M. Mack General Store",GERS,B,
      [0.92,0.90,0.85,1],[0.42,0.40,0.38,1],[0.20,0.26,0.30,1],5.9,PARAPET,
      "Manual bespoke; NPS Text/Photos PDFs are not-digitized placeholder PNGs, so sculpted from Historic Montana text + modern/historic photographs viewed (labelled). White clapboard false-front frame store, paired-bracket cornice, sign+clerestory bands, 4+4 storefront panes, central double door, lower rear wing. Footprint merged blob flagged; model rooted on SE front edge. No generator, no photo textures.",
      texture="clapboard")
