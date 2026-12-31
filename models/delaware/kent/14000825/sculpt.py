#!/usr/bin/env python3
"""St. Stephen's P.E. Church (110 Fleming St., Harrington), 1876 Carpenter Gothic. Evidence: NPS Text Sec.7 + embedded Photos 1-16 viewed (exterior 1-9). Small wood-frame church, red board-and-batten, steep A-frame composite-shingle roof, three bays wide x four long, circular stained-glass window at west gable apex with louver above, projected baptistery replacing west entrance, SW bell tower with X-shaped cross bracing, open belfry and steep saddle cap, SW side double-door entrance, modern SE lean-to office/vestry, east three-part arched window. MATCH: top candidate point-in-footprint score 90, area 130.5 m2; footprint = nave + SE lean-to; bell tower projects just south of the footprint south edge (ML omission) and is modelled from photos, flagged. Detached gambrel storage unit (candidate 95a22674, north) noncontributing, excluded. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="14000825"; NAME="St. Stephen's P.E. Church"; GERS="3d9b86b6-d49d-4b8a-a161-254ea6c8f550"
ANG=0; EAVE=3.0; TOTAL=8.6
WALL=[0.55, 0.16, 0.14, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.25, 0.3, 0.42, 1]; TEXTURE="clapboard"
ANCHOR=(-75.57830662857143, 38.92519148571428)
FOOTPRINTS=[
 {'gersId': '3d9b86b6-d49d-4b8a-a161-254ea6c8f550', 'version': 4, 'outline': [[-75.5782961, 38.92518], [-75.5782953, 38.9251529], [-75.5782266, 38.925154], [-75.5782292, 38.925249], [-75.5784025, 38.9252462], [-75.5784006, 38.9251783], [-75.5782961, 38.92518]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000e139a5cd02e552c0e674594c6c7643408d3b4aca02e552c058a604696b764340582b24aa01e552c0bde13e726b764340e7e50bb501e552c00fd4298f6e7643402d5beb8b04e552c0c7dfac776e764340273ff38304e552c004bc163e6c764340e139a5cd02e552c0e674594c6c764340",-75.57830662857143,38.92519148571428)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-8.45,6.95,-4.35,6.35,0,0.3,mat='trim')        # foundation
    s.walls(-6.6,6.8,-1.4,6.2,0.25,3.0)                  # rectangular nave, 3 bays x 4 bays
    s.roof_gable(-6.6,6.8,-1.4,6.2,3.0,7.6,axis="u",over=0.45)  # steep A-frame / Carpenter Gothic
    s.walls(-8.3,-6.6,1.15,3.65,0.25,2.55)               # projected baptistery, west centre
    s.roof_shed_u(-8.45,-6.5,1.05,3.75,2.5,3.25,over=0.12)
    s.walls(1.0,6.9,-4.2,-1.4,0.25,2.5)                  # modern SE lean-to office/vestry
    s.roof_shed_v(1.0,6.9,-4.2,-1.4,2.35,3.15,over=0.25)
    s.walls(-7.6,-5.9,-3.0,-1.25,0.25,4.55)              # SW bell-tower base
def openings(s):
    west=((-6.6,6.2),(-6.6,-1.4))
    for v in (0.15,4.65): s.win(west,(6.2-v)/7.6,0.72,0.75,2.75)  # tall narrow west windows
    s.win(west,0.5,2.05,4.15,6.2,"disc")                 # circular stained-glass window, gable apex
    s.win(west,0.5,0.42,6.55,7.15)                       # louver above
    s.win(((-8.3,3.65),(-8.3,1.15)),0.5,0.95,0.95,2.25) # baptistery window
    north=((-6.6,6.2),(6.8,6.2))
    for u in (-4.2,-0.6,3.0,5.9): s.win(north,(u+6.6)/13.4,0.78,0.8,2.75,"gothic")
    south=((6.8,-1.4),(-6.6,-1.4))
    for u in (-2.6,0.4): s.win(south,(6.8-u)/13.4,0.78,0.8,2.75,"gothic")
    s.win(south,(6.8+4.75)/13.4,1.35,0.3,2.6,"gothic")   # SW side double door, pointed-arch trim
    east=((6.8,-1.4),(6.8,6.2))
    for v in (1.55,2.4,3.25): s.win(east,(v+1.4)/7.6,0.62,1.05,2.8,"gothic")  # three-part arched east window
    lean=((6.9,-4.2),(1.0,-4.2))
    s.win(lean,0.28,0.95,0.3,2.3,"door"); s.win(lean,0.68,0.7,1.0,2.2)
def _diag(s,p,q,w=0.13):
    # thin diagonal brace strip on a vertical face, p/q are (u,v,h)
    du,dv=p[0]-q[0],p[1]-q[1]; L=math.hypot(du,dv) or 1
    ou,ov=(-dv/L*w,du/L*w) if L>0.01 else (w,0)
    a=(p[0]+ou,p[1]+ov,p[2]); b=(p[0]-ou,p[1]-ov,p[2]); c=(q[0]-ou,q[1]-ov,q[2]); e=(q[0]+ou,q[1]+ov,q[2])
    for x,y,z in ((a,b,c),(a,c,e)):
        s.B.g.triangle('trim',P(T(x[0],x[1]),x[2]),P(T(y[0],y[1]),y[2]),P(T(z[0],z[1]),z[2]))
def refine(s):
    s.band(-6.6,6.8,-1.4,6.2,2.78,3.05,mat='trim',off=0.13)  # white eave trim
    for u,v in ((-6.6,-1.4),(-6.6,6.2),(6.8,-1.4),(6.8,6.2)):
        s.box(u-0.11,u+0.11,v-0.11,v+0.11,0.25,3.0,mat='trim')  # corner boards
    # X-braced belfry stage, open posts, bell, steep saddle cap (Photos 5-7)
    s.box(-7.72,-5.78,-3.12,-1.13,4.42,4.72,mat='trim')
    _diag(s,(-7.55,-3.06,3.35),(-5.95,-3.06,4.42)); _diag(s,(-7.55,-3.06,4.42),(-5.95,-3.06,3.35))
    _diag(s,(-7.66,-2.9,3.35),(-7.66,-1.4,4.42)); _diag(s,(-7.66,-2.9,4.42),(-7.66,-1.4,3.35))
    for u,v in ((-7.45,-2.85),(-6.05,-2.85),(-7.45,-1.45),(-6.05,-1.45)):
        s.column(u,v,4.72,6.55,0.1)
    s.cone(-6.75,-2.15,0.34,5.45,6.05,mat='accent',seg=12)   # bell
    s.roof_gable(-7.7,-5.8,-3.1,-1.2,6.55,8.6,axis="u",over=0.22)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Nave eave 3.0 m, A-frame ridge 7.6 m, tower cap 8.6 m from Photos 1-7 proportions and 40 ft interior length; Overture height 3.68 m is eave scale.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
