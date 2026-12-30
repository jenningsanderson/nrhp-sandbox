#!/usr/bin/env python3
"""MANUAL bespoke: Kalispell--American Laundry (94000895), 1919, 121 First Ave E.
Read S7 + Photos pp.1,3,5,7,9. Evidence: one-story orange brick Prairie
commercial, stepped parapeted roof w/ concrete+metal coping, concrete
foundation, red brick trim soldier rows in belt above awning + below front
windows, metal awning on wooden brackets, terra cotta signboard above
front entrance (blank panel modeled, no lettering), multi-paned fixed
windows w/ transoms in groups of two and three, front double doors replaced
by single door w/ sidelights, two large bay doors at rear, high pressed-
metal ceiling central portion; front offices, central laundry, rear
heating/storage/delivery. Photos: symmetrical west front groups 3-2-door-
2-3, stepped parapet center, full-width awning (pp.1,3), plain painted
south side wall (p.3), rear bay doors + low gabled/sloped roof + skylights
(pp.5,7,9).
Grid rotated 13.5deg: u east (depth), v south along west front 15.3m.
Depth 28m from front/central/rear plan + side-photo proportion.
Height: parapet 4.9m, stepped center 5.88m by door proportion; manifest
9.0m class-default rejected for one story (flagged).
FOOTPRINT FLAG (major): polygon 43m long w/ stepped south lobe merging
east/south neighbours; west front edge 15.3m is true facade, sculpted
15.3x28m rectangle, merged remainder excluded."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math,sys
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from manual_lib import Builder,footprint,write_model,P
import footprints
FOOTPRINTS=[
 {'gersId':'dd7bc128-c103-44b1-9cd9-aa361f274178','version':1,
  'outline':[[-114.3112447,48.197712],[-114.3116466,48.1976473],[-114.3115978,48.1975128],[-114.311428,48.1975401],[-114.3114039,48.1974736],[-114.3111285,48.1975179],[-114.3110105,48.1975369],[-114.3110834,48.197738],[-114.3112447,48.197712]]},
]
footprints.use(FOOTPRINTS)
REF,GERS="94000895","dd7bc128-c103-44b1-9cd9-aa361f274178"
PAR=4.9; NW=(-25.02,4.89); EU=(0.972,0.233); EV=(0.233,-0.972); U,V=28.0,15.3
def T(u,v): return [NW[0]+u*EU[0]+v*EV[0],NW[1]+u*EU[1]+v*EV[1]]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    faces={"west":S(0,0,0,V),"north":S(0,0,U,0),"east":S(U,0,U,V),"south":S(U,V,0,V)}
    for name,seg in faces.items():
        B.wall(seg[0],seg[1],PAR if name=="west" else 4.55,"wall")
        B.strip(seg[0],seg[1],0,0.45,"trim",0.05)  # concrete foundation
    # painted plain south side (photo p.3) overlay
    B.wall(faces["south"][0],faces["south"][1],4.55,"trim",h0=0.45,off=0.03)
    # sloped roof behind parapet, front high to rear low + skylights (p.9)
    a,bb,c,d=T(0,0),T(U,0),T(U,V),T(0,V)
    g.quad("roof",P(a,4.78),P(bb,4.30),P(c,4.30),P(d,4.78),u=6,v=3,normal=[0,1,0])
    for u in (11,20):
        cpt=T(u,V/2); yaw=math.atan2(-EU[1],EU[0])
        g.box("accent",[cpt[0],4.72,-cpt[1]],[2.6,0.42,1.7],yaw=yaw)  # skylight
    cpt=T(24,3); g.cylinder("accent",[cpt[0],4.35,-cpt[1]],0.17,1.5,segments=8)  # boiler stack
    # stepped parapet center front (3 steps) + coping
    w=faces["west"]
    B.strip(w[0],w[1],PAR-0.16,PAR,"trim",0.10)
    for (t0,t1,h) in [(0.24,0.76,5.28),(0.33,0.67,5.58),(0.42,0.58,5.88)]:
        seg=S(0,V*t0,0,V*t1); B.wall(seg[0],seg[1],h,"wall",h0=PAR-0.05,off=0.02)
        B.strip(seg[0],seg[1],h-0.14,h,"trim",0.10)
    # terra cotta signboard blank + red-brick soldier belts (accent)
    B.rect(w[0],w[1],0.5,6.2,4.02,4.68,mat="trim",trim=False,mullions=0)
    B.strip(w[0],w[1],3.62,3.92,"accent",0.07)
    B.strip(w[0],w[1],0.62,0.88,"accent",0.07)
    # metal awning full width on wooden brackets, sloped
    a1=T(-1.15,0.35); b1=T(-1.15,V-0.35); a2=T(0.02,0.35); b2=T(0.02,V-0.35)
    g.quad("roof",P(a1,2.98),P(b1,2.98),P(b2,3.48),P(a2,3.48),u=6,v=1)
    for i in range(8):
        v=1.0+i*(V-2)/7; cpt=T(-0.55,v); yaw=math.atan2(-EU[1],EU[0])
        g.box("accent",[cpt[0],2.82,-cpt[1]],[1.05,0.11,0.11],yaw=yaw)
    # front fenestration groups 3-2-door-2-3, transoms
    for t,wd,mul in [(0.145,2.7,2),(0.335,1.8,1),(0.665,1.8,1),(0.855,2.7,2)]:
        B.rect(w[0],w[1],t,wd,0.95,2.72,mullions=mul)
        B.rect(w[0],w[1],t,wd,2.78,3.18,mat="trim",trim=False,mullions=mul+1)
    B.door(w[0],w[1],0.5,w=1.15,h0=0.08,h1=2.72,transom=False)
    for t in (0.452,0.548): B.rect(w[0],w[1],t,0.42,0.55,2.72,mullions=0)  # sidelights
    B.rect(w[0],w[1],0.5,1.9,2.82,3.22,mat="trim",trim=False,mullions=2)
    # north side: grouped multi-pane windows; south side sparse small windows
    n=faces["north"]
    for u in (5,10.5,16,21.5):
        B.rect(n[0],n[1],u/U,2.6,1.35,3.35,mullions=3)
    s=faces["south"]  # east->west
    for u in (8,17,24):
        B.rect(s[0],s[1],1-u/U,1.7,1.7,3.25,mullions=2)
    # east rear: two large bay doors + small multi-pane window (pp.7,9)
    e=faces["east"]
    for t in (0.28,0.68):
        B.rect(e[0],e[1],t,3.3,0.05,3.25,mat="trim",mullions=1)
        B.rect(e[0],e[1],t,3.3,2.55,3.25,mat="accent",trim=False,mullions=4)
    B.rect(e[0],e[1],0.90,1.7,1.85,2.75,mullions=2)
    B.door(e[0],e[1],0.68,w=0.95,h0=0.05,h1=2.2,transom=False)
    return B
if __name__=="__main__":
    B=build(); write_model(REF,"Kalispell--American Laundry",GERS,B,
      [0.70,0.43,0.28,1],[0.34,0.33,0.32,1],[0.20,0.16,0.14,1],PAR,5.88,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. One-story orange brick Prairie commercial 15.3m west front x28m depth, stepped parapet 5.88/4.9 by photo proportion (9m class-default rejected), blank terra-cotta signboard, soldier belts, full-width metal awning on brackets, window groups 3-2-door-2-3 w/ transoms+sidelights, rear bay doors, skylights. Footprint merged east/south neighbours excluded - flagged. No generator, no photo textures, no lettering.",texture="brick")
