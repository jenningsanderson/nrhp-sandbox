#!/usr/bin/env python3
"""MANUAL bespoke: Andrus Hotel (100004711), Dillon, 1917-18, Jesse Warren.
Read S7 + nomination photos embedded in Text PDF pp.38-48 (Photos PDF returned
a 150x90 PNG placeholder, not a digitized photo set - labelled in review).
Evidence: 3-story two-part commercial block, Renaissance Revival elements, flat
roof, rectangular 115x75 ft (35.1x22.9m) footprint, long axis NW-SE; blond brick
veneer + decorative brickwork on two primary street elevations (SW 'west' 5 bays
on E. Glendale, SE 'south' 3 bays on S. Idaho), original concrete on secondary
NE/NW elevations, raised red-brick panels framing paired upper windows, red
herringbone spandrels w/ cast-stone tile ornaments, metal-clad bracketed cornice
wrapping primary elevations, stepped parapet capped red brick, cast-stone
'19 ANDRUS HOTEL 17' nameplate centred over hotel entry, ground storefronts w/
red brick + metal awnings, vertical blade sign on south, concrete chimney at
back, NW concrete elevation paired windows + fire-escape ladder + loading dock,
NE concrete elevation central recessed bay.
FOOTPRINT: Overture 36.0x23.1m matches 115x75 ft - fits.
Heights by photo proportion (tall ground + 2 upper + cornice/parapet): cornice
10.4m, stepped parapet 11.7m; Overture ML 8.48m rejected as too low, flagged.
Local: u along SW facade NW->SE (0..36), v inward NE (0..23.1). Primary SW v=0,
primary SE u=36, concrete NE v=23.1, concrete NW u=0.
Materials: wall=blond brick, roof=red brick (panels/parapet cap/flat roof),
trim=cast stone/concrete light, accent=dark glass/metal."""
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
from manual_lib import Builder, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'7036c83d-7bfa-4988-9bf5-0e9fdb854461','version':2,
  'outline':[[-112.6378031,45.2167195],[-112.6374533,45.2165087],[-112.6372601,45.2166665],[-112.6376098,45.2168783],[-112.6378031,45.2167195]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100004711", "7036c83d-7bfa-4988-9bf5-0e9fdb854461"
ORIGIN=(-21.3,2.9); EU=(0.761,-0.649); EV=(0.649,0.761)
def T(u,v): return [ORIGIN[0]+u*EU[0]+v*EV[0], ORIGIN[1]+u*EU[1]+v*EV[1]]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
CORNICE, PARAPET = 10.4, 11.7
def build():
    corners=[T(0,0),T(36,0),T(36,23.1),T(0,23.1)]
    B=Builder(corners); g=B.g
    def box_uv(u,v,w,d,h0,h1,mat="wall"):
        c=T(u,v); yaw=math.atan2(-EU[1],EU[0])
        g.box(mat,[c[0],(h0+h1)/2,-c[1]],[w,h1-h0,d],yaw=yaw)
    faces={"sw":S(0,0,36,0),"se":S(36,0,36,23.1),"ne":S(36,23.1,0,23.1),"nw":S(0,23.1,0,0)}
    # primary blond brick, secondary concrete (trim material walls)
    B.wall(*faces["sw"],CORNICE,"wall",0,0); B.wall(*faces["se"],CORNICE,"wall",0,0)
    B.wall(*faces["ne"],CORNICE-0.3,"trim",0,0); B.wall(*faces["nw"],CORNICE-0.3,"trim",0,0)
    # blond wrap ~10ft around NW corner onto concrete (text)
    seg=S(0,3.0,0,0); B.wall(seg[0],seg[1],CORNICE,"wall",0,0.05)
    # flat roof slab + parapet ring (stepped on primary)
    a,b,c,d=T(0,0),T(36,0),T(36,23.1),T(0,23.1)
    g.quad("accent",P(a,10.15),P(b,10.15),P(c,10.15),P(d,10.15),u=8,v=5,normal=[0,1,0])
    for name,seg in faces.items():
        h=11.0 if name in ("sw","se") else 10.55
        B.strip(seg[0],seg[1],CORNICE-0.15,h,"wall" if name in ("sw","se") else "trim",0.10)
        B.strip(seg[0],seg[1],h-0.18,h,"roof",0.16)     # red brick cap
    # stepped centre parapet + nameplate on SW; smaller steps on SE
    def parapet_step(seg,t,w,h):
        B.rect(seg[0],seg[1],t,w,CORNICE,h,mat="wall",trim=False,mullions=0)
        B.rect(seg[0],seg[1],t,w+0.15,h-0.18,h,mat="roof",trim=False,mullions=0)
    parapet_step(faces["sw"],0.5,9.0,PARAPET)
    parapet_step(faces["sw"],0.5,13.0,11.35)
    box_uv(18,-0.16,8.6,0.34,10.55,11.72,"wall"); box_uv(18,-0.30,7.6,0.16,10.85,11.5,"trim")  # stepped parapet + nameplate
    parapet_step(faces["se"],0.5,7.0,11.45); parapet_step(faces["se"],0.5,10.5,11.2)
    for name in ("sw","se"):
        seg=faces[name]
        for t in (0.015,0.985): parapet_step(seg,t,1.6,11.3)
    # bracketed cornice on primary: strips + dentil brackets
    for name in ("sw","se"):
        seg=faces[name]
        B.strip(seg[0],seg[1],9.95,10.15,"trim",0.30)
        B.strip(seg[0],seg[1],10.15,CORNICE,"trim",0.20)
        n=44 if name=="sw" else 28
        for i in range(n):
            B.rect(seg[0],seg[1],(i+0.5)/n,0.28,9.62,9.95,mat="trim",trim=False,mullions=0)
        # red soldier string course above storefront cornice
        B.strip(seg[0],seg[1],4.35,4.62,"roof",0.14)
        B.strip(seg[0],seg[1],4.12,4.35,"trim",0.20)
    # ---- primary bays: SW 5, SE 3; red panels + paired windows + spandrels
    def primary_bays(seg,nbays,length):
        for i in range(nbays):
            t=(i+0.5)/nbays; bw=length/nbays
            # raised red panel spanning floors 2-3
            B.rect(seg[0],seg[1],t,bw*0.62,4.75,9.6,mat="roof",trim=False,mullions=0)
            # herringbone spandrel between floors w/ cast stone ornaments
            B.rect(seg[0],seg[1],t,bw*0.5,6.85,7.55,mat="wall",trim=False,mullions=0)
            for dt in (-bw*0.22/length,0,bw*0.22/length):
                B.rect(seg[0],seg[1],t+dt,0.34,7.02,7.38,mat="trim",trim=False,mullions=0)
            # paired windows each upper floor
            for h0,h1 in [(5.15,6.75),(7.85,9.35)]:
                for dt in (-bw*0.14/length,bw*0.14/length):
                    B.rect(seg[0],seg[1],t+dt,0.95,h0,h1,mullions=0)
            # ground storefront glass + door
            B.rect(seg[0],seg[1],t,bw*0.78,0.55,3.55,mullions=2)
            B.rect(seg[0],seg[1],t,bw*0.78,3.62,4.05,mat="trim",trim=False,mullions=3)  # clerestory
        # red brick piers between storefronts
        for i in range(nbays+1):
            B.rect(seg[0],seg[1],i/nbays,0.85,0,4.12,mat="roof",trim=False,mullions=0)
    primary_bays(faces["sw"],5,36); primary_bays(faces["se"],3,23.1)
    # awnings along primary (sloped slabs)
    def awning(u0,v0,u1,v1,du,dv):
        # quad from wall at 3.95 out/down to 3.45
        B.roof_quad("accent",(T(u0,v0),3.95),(T(u1,v1),3.95),(T(u1+du,v1+dv),3.4),(T(u0+du,v0+dv),3.4))
    awning(0.5,0,35.5,0,0,-1.7); awning(36,0.5,36,22.6,1.7,0)
    # central hotel entry SW (under nameplate) + business doors
    B.door(faces["sw"][0],faces["sw"][1],0.5,w=2.0,h0=0.1,h1=3.5,double=True,transom=False)
    for t in (0.1,0.3,0.7,0.9):
        B.door(faces["sw"][0],faces["sw"][1],t,w=1.15,h0=0.1,h1=3.2,transom=False)
    for t in (0.17,0.83):
        B.door(faces["se"][0],faces["se"][1],t,w=1.15,h0=0.1,h1=3.2,transom=False)
    # vertical blade sign on SE facade (text: spans floors 2-3)
    box_uv(36.55,11.5,0.28,1.15,4.9,9.4,"accent")
    box_uv(36.55,11.5,0.34,0.5,9.4,9.75,"roof")
    # ---- NE concrete elevation: central recessed bay + single windows
    ne=faces["ne"]
    B.rect(ne[0],ne[1],0.5,13.0,4.6,9.9,mat="accent",trim=False,mullions=0)  # recess shadow panel
    B.rect(ne[0],ne[1],0.5,12.4,4.75,9.75,mat="trim",trim=False,mullions=0)
    for i in range(7):
        t=0.08+i*0.14
        for h0,h1 in [(5.2,6.8),(7.9,9.4)]:
            B.rect(ne[0],ne[1],t,1.0,h0,h1,mullions=0)
    for t in (0.25,0.75):  # boarded ground openings
        B.rect(ne[0],ne[1],t,1.3,0.8,3.2,mat="roof",trim=False,mullions=0)
    # ---- NW concrete elevation: 5 paired upper + small bath windows, doors, dock, fire escape
    nw=faces["nw"]
    for i in range(5):
        t=0.14+i*0.18
        for h0,h1 in [(5.2,6.8),(7.9,9.4)]:
            for dt in (-0.028,0.028):
                B.rect(nw[0],nw[1],t+dt,0.85,h0,h1,mullions=0)
            if i<4: B.rect(nw[0],nw[1],t+0.09,0.6,h0+0.35,h1-0.2,mullions=0)
    for t in (0.2,0.5,0.8):
        B.door(nw[0],nw[1],t,w=1.15,h0=0.1,h1=3.0,transom=True)
    B.rect(nw[0],nw[1],0.93,2.6,0.1,3.3,mat="roof",trim=False,mullions=0)  # infilled loading dock
    # hopper windows in blond wrap
    for h0 in (5.6,8.6):
        seg=S(0,3.0,0,0); B.rect(seg[0],seg[1],0.5,1.5,h0,h0+0.75,mullions=1)
    # fire-escape ladder + landings on NW
    for h in (4.85,7.55):
        box_uv(-0.55,18.5,1.0,2.4,h,h+0.12,"accent")
    box_uv(-0.85,18.5,0.1,0.7,0.4,9.6,"accent")
    # concrete chimney at back (NE side)
    box_uv(9.0,21.6,1.3,1.3,9.8,12.6,"trim")
    box_uv(9.0,21.6,1.5,1.5,12.45,12.65,"roof")
    # lightwell hint: recessed dark court in flat roof centre
    box_uv(18,11.5,7.0,5.0,10.16,10.34,"accent")
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Andrus Hotel",GERS,B,
      [0.78,0.66,0.42,1],[0.55,0.28,0.20,1],[0.18,0.22,0.26,1],CORNICE,PARAPET,
      "Manual bespoke from S7+Text-PDF photos pp.38-48 viewed (Photos PDF is placeholder PNG, labelled). 3-story blond-brick Renaissance Revival block 115x75ft, red-brick window panels/spandrels, bracketed cornice, stepped parapet w/ nameplate, storefront awnings, blade sign, concrete secondary elevations. Cornice 10.4/parapet 11.7m by photo proportion (Overture ML 8.48 rejected, flagged). Footprint fits. No generator, no photo textures.",
      texture="brick")
