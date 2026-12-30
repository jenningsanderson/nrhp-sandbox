#!/usr/bin/env python3
"""MANUAL bespoke: Graham House (94000888), 1942, Wilber Graham.
Read S7 + Photos pp.1,3,5,7,9. Evidence: Art Moderne, flat roof, stucco,
rounded corners, multipaned fixed/double-hung + metal sash flush with wall,
front door round window, small flat entry canopy (p.1), large horizontal
front window W of door (p.3), narrow vertical side windows at rounded
corners (pp.3,7), rear door with sidelights + multipane windows (p.5),
chimney. Large flat-roof stucco garage (2nd contributing building) is
separate in p.5 background, NOT in matched footprint - flagged, house only.
Footprint: OSM L-hexagon 15.6x10.7m on 12.7deg axis, NE notch; principal
facade = full-length south face (photo front), door E of centre.
Local u=east-ish, v=north-ish."""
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
 {'gersId':'3cfcd146-5d27-44fc-8905-dbc998432ff0','version':2,
  'outline':[[-114.3015,48.192075],[-114.301559,48.192066],[-114.301575,48.192113],[-114.30172,48.192091],[-114.301688,48.191997],[-114.301484,48.192028],[-114.3015,48.192075]]},
]
footprints.use(FOOTPRINTS)
REF,GERS="94000888","3cfcd146-5d27-44fc-8905-dbc998432ff0"
A=math.radians(12.7); EU=(math.cos(A),math.sin(A)); EV=(-math.sin(A),math.cos(A))
def T(u,v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def seg(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
H=3.85
def rounded_poly():
    # L plan with r=1.0 rounded convex corners, arc points
    corners=[(-6.85,-4.88,1),(8.71,-4.88,1),(8.71,0.45,1),(4.2,0.45,0),
             (4.2,5.78,1),(-6.85,5.78,1)]
    pts=[]
    n=len(corners)
    for i,(u,v,r) in enumerate(corners):
        pu,pv,_=corners[i-1]; nu,nv,_=corners[(i+1)%n]
        if not r: pts.append((u,v)); continue
        d1=(u-pu,v-pv); l1=math.hypot(*d1); d1=(d1[0]/l1,d1[1]/l1)
        d2=(nu-u,nv-v); l2=math.hypot(*d2); d2=(d2[0]/l2,d2[1]/l2)
        p1=(u-d1[0]*r, v-d1[1]*r); p2=(u+d2[0]*r, v+d2[1]*r)
        cen=(p1[0]+d2[0]*r, p1[1]+d2[1]*r)
        pts.append(p1)
        for k in range(1,4):
            # slerp around cen from p1 to p2
            a1=math.atan2(p1[1]-cen[1],p1[0]-cen[0]); a2=math.atan2(p2[1]-cen[1],p2[0]-cen[0])
            while a2-a1>math.pi: a2-=2*math.pi
            while a2-a1<-math.pi: a2+=2*math.pi
            aa=a1+(a2-a1)*k/4
            pts.append((cen[0]+r*math.cos(aa), cen[1]+r*math.sin(aa)))
        pts.append(p2)
    return pts
def build():
    pts,b=footprint(GERS); B=Builder(pts); yaw=math.atan2(-EU[1],EU[0])
    poly=rounded_poly()
    for i in range(len(poly)):
        a,bb=seg(*poly[i],*poly[(i+1)%len(poly)])
        B.wall(a,bb,H,"wall",0,0)
        B.strip(a,bb,H-0.18,H,"trim",0.06)      # parapet coping band
        B.strip(a,bb,0,0.3,"trim",0.04)
    # flat roof: two rectangles (main south block + north-west block)
    for (u0,v0,u1,v1) in [(-6.7,-4.73,8.56,0.45),(-6.7,0.45,4.05,5.63)]:
        B.g.quad("roof",P(T(u0,v0),H-0.05),P(T(u1,v0),H-0.05),
                 P(T(u1,v1),H-0.05),P(T(u0,v1),H-0.05),u=5,v=3,normal=[0,1,0])
    # front (south, v=-4.88): door E of centre, canopy, round door window
    a,bb=seg(-5.85,-4.88,7.71,-4.88)
    def at(u): return (u+5.85)/13.56
    B.door(a,bb,at(2.2),w=1.05,h0=0.12,h1=2.35,double=False,transom=False)
    B.disc(a,bb,at(2.2),0.5,1.72,"accent",0.1,ring=True,seg=18)   # round window
    c=T(2.2,-5.35); B.g.box("trim",[c[0],2.62,-c[1]],[2.3,0.14,1.05],yaw=yaw)  # canopy
    B.steps(a,bb,at(2.2),w=1.7,top=0.24,n=2)
    B.rect(a,bb,at(-2.6),3.4,1.05,2.55,mullions=3)                  # large multipane
    B.rect(a,bb,at(5.9),1.7,1.05,2.55,mullions=2)
    B.rect(a,bb,at(-5.2),0.65,1.0,2.6,mullions=0)                  # narrow corner sash
    # east side (u=8.71): two narrow multipane (p.7)
    a,bb=seg(8.71,-3.88,8.71,-0.55)
    for t in (0.3,0.72): B.rect(a,bb,t,0.8,1.0,2.6,mullions=1)
    # west side (u=-6.85): narrow verticals (p.3)
    a,bb=seg(-6.85,4.78,-6.85,-3.88)
    for t in (0.18,0.42,0.78): B.rect(a,bb,t,0.75,1.0,2.6,mullions=1)
    # rear north (v=5.78): door+sidelights, multipane pairs (p.5)
    a,bb=seg(3.2,5.78,-5.85,5.78)
    def atr(u): return (3.2-u)/9.05
    B.door(a,bb,atr(-1.2),w=1.0,h0=0.12,h1=2.3,double=False,transom=False)
    for u in (-2.05,-0.35): B.rect(a,bb,atr(u),0.5,0.5,2.3,mullions=0)
    for u in (-4.6,1.6): B.rect(a,bb,atr(u),1.7,1.0,2.6,mullions=2)
    # notch faces (NE): small windows
    a,bb=seg(4.2,0.45,7.71,0.45); B.rect(a,bb,0.5,1.4,1.0,2.5,mullions=1)
    a,bb=seg(4.2,5.0,4.2,0.45);  B.rect(a,bb,0.5,1.2,1.0,2.5,mullions=1)
    # chimney + vent (pp.1,9)
    c=T(-1.8,2.6); B.g.box("wall",[c[0],4.25,-c[1]],[0.65,1.15,0.65],yaw=yaw)
    c=T(-1.8,2.6); B.g.box("accent",[c[0],4.85,-c[1]],[0.8,0.12,0.8],yaw=yaw)
    c=T(5.5,-2.0); B.g.cylinder("accent",[c[0],H,-c[1]],0.09,0.55,segments=8)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Graham House",GERS,B,[0.93,0.91,0.86,1],[0.42,0.41,0.40,1],
      [0.30,0.36,0.40,1],H,4.91,
      "Manual bespoke S7+Photos pp.1,3,5,7,9. Flat-roof stucco Art Moderne, rounded corners r1m, parapet 3.85m (Overture ML 4.44m between parapet/chimney 4.91m), central-east door round window+canopy, multipane metal sash. L footprint house only; separate contributing garage not in footprint (flagged). No generator/textures.",
      texture="stucco")
