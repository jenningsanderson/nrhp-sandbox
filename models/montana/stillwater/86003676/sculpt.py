#!/usr/bin/env python3
"""MANUAL bespoke: Jacobs, Michael, House (86003676), Columbus.
From nomination Section 7 + Photos pp.1,3,5,7 viewed (captions even pp.:
front looking north, east, west, rear). Evidence: 1900-07 two-story
Renaissance Revival, locally-quarried sandstone, foundation 2.5 ft above
grade, hipped roof semicircular imported red tiles except slightly
projecting front gable/pavilion; south facade coursed quarry-faced
sandstone, west half two-story corbeled pavilion above roofline, Baroque
curvilinear parapet, dressed-stone cap, palmette cartouche at peak, vase
finials lower sides, floriated medallion, paired 1/1 semicircular arches
keystones 2nd, large picture window 1st; east half one-story porch two
stone Corinthian columns + engaged pilaster, carved balusters, balcony
above with stone balustrade, 2nd door flanked small 1/1, lion-head downspout
SE porch frieze, entrance SE corner + small square window; molded
stringcourse between floors all around; east wall 3 square fixed in row +
bay 3 tall fixed sashes, 2x 1/1 above bay; west random-coursed, 2 tall
fixed 1st, 1 tall 1/1 rear + 2 smaller centre 2nd, engaged chimney SW;
rear random-coursed, wood addition asbestos shed red-tile roof, NW entrance,
fixed 1st, coupled 1/1 2nd. Garage NW excluded (separate contributing).
Footprint ML 12.2x18.9m rotated -10deg: main block 10.07m wide (south edge)
x 12.8m deep in local s(east)/d(north) frame + rear addition; north remainder
of polygon (garage merged) left empty. Overture eave 5.72/total 8.01 kept
approx: eave 6.9, ridge 8.6, pavilion parapet 8.5 by photo proportion.
glTF [x,h,-y]; no photo textures."""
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
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'808eac3c-32a9-4705-8325-65494803105c','version':4,
  'outline':[[-109.2599373,45.6397441],[-109.25981,45.639728],[-109.2597804,45.6398425],[-109.2598168,45.6398471],[-109.2598065,45.639887],[-109.2598974,45.6398985],[-109.2599373,45.6397441]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = _REPO
REF, GERS = "86003676", "808eac3c-32a9-4705-8325-65494803105c"
EAVE, RIDGE = 6.9, 8.6
ORG=(-6.13,-7.19); U=(0.984,-0.177); V=(0.177,0.984); YAW=math.atan2(0.177,0.984)
def T(s,d): return [ORG[0]+U[0]*s+V[0]*d, ORG[1]+U[1]*s+V[1]*d]

def build():
    pts,_=footprint(GERS); B=Builder(pts); g=B.g
    W,D=10.07,12.8; ref=T(W/2,D/2)
    south=(T(0,0),T(W,0)); north=(T(W,D),T(0,D))
    east=(T(W,0),T(W,D)); west=(T(0,D),T(0,0))
    def box_sd(mat,s,d,hc,size,yaw=YAW):
        p=T(s,d); g.box(mat,[p[0],hc,-p[1]],size,yaw=yaw)
    def col(s,d,r,h0,h1):
        p=T(s,d); B.column(p,r,h0,h1,"trim",seg=14)
        box_sd("trim",s,d,h1-0.10,[r*3.0,0.22,r*3.0])   # Corinthian capital block
        box_sd("trim",s,d,h0+0.10,[r*2.7,0.22,r*2.7])

    for a,b in (east,north,west):
        B.wall(a,b,0.75,"roof",0,0.0,ref)       # sandstone foundation (dark tone)
        B.wall(a,b,EAVE,"wall",0.75,0.0,ref)
    # south wall only behind pavilion; east half is open porch/balcony
    B.wall(T(0,0),T(5.1,0),0.75,"roof",0,0.0,ref)
    B.wall(T(0,0),T(5.1,0),EAVE,"wall",0.75,0.0,ref)
    B.wall(T(5.1,2.2),T(5.1,0),EAVE,"wall",0.75,0.0,T(7.5,5))  # porch west cheek
    B.wall(T(W,0),T(W,2.2),EAVE,"wall",0.75,0.0,T(7.5,5))      # porch east cheek
    for a,b in (south,east,north,west):
        B.strip(a,b,3.38,3.62,"trim",0.13,ref)  # molded stringcourse
        B.strip(a,b,EAVE-0.24,EAVE,"trim",0.15,ref)  # eave frieze
    # hipped red-tile roof (ridge E-W in local frame), overhang
    c=[T(-0.45,-0.45),T(W+0.45,-0.45),T(W+0.45,D+0.45),T(-0.45,D+0.45)]
    r=[T(2.6,D/2),T(W-2.6,D/2)]
    g.quad("roof",P(c[0],EAVE),P(c[1],EAVE),P(r[1],RIDGE),P(r[0],RIDGE),u=5,v=3)
    g.quad("roof",P(c[2],EAVE),P(c[3],EAVE),P(r[0],RIDGE),P(r[1],RIDGE),u=5,v=3)
    g.triangle("roof",P(c[1],EAVE),P(c[2],EAVE),P(r[1],RIDGE))
    g.triangle("roof",P(c[3],EAVE),P(c[0],EAVE),P(r[0],RIDGE))
    for i in range(9):  # tile ridge caps suggested
        s=2.8+i*0.58; box_sd("roof",s,D/2,RIDGE+0.05,[0.34,0.14,0.4])

    # --- west pavilion: projecting, corbeled, curvilinear parapet
    PS0,PS1,PD=0.25,4.95,-0.38
    pav=(T(PS0,PD),T(PS1,PD)); pref=T(2.6,2.0)
    B.wall(pav[0],pav[1],7.55,"wall",0.75,0.0,pref)
    B.wall(T(PS0,0.6),T(PS0,PD),7.55,"wall",0.75,0.0,pref)
    B.wall(T(PS1,PD),T(PS1,0.6),7.55,"wall",0.75,0.0,pref)
    B.strip(pav[0],pav[1],3.38,3.62,"trim",0.10,pref)
    # shaped gable parapet profile (front plane), dressed cap band
    prof=[(PS0,7.55),(PS0+0.15,8.05),(1.15,8.12),(1.55,8.55),(2.6,8.78),
          (3.65,8.55),(4.05,8.12),(PS1-0.15,8.05),(PS1,7.55)]
    for i in range(1,len(prof)-1):
        g.triangle("wall",P(T(prof[0][0],PD),prof[0][1]),P(T(prof[i][0],PD),prof[i][1]),
                   P(T(prof[i+1][0],PD),prof[i+1][1]))
    for (s0,h0),(s1,h1) in zip(prof,prof[1:]):  # cap following curve
        g.quad("trim",P(T(s0,PD-0.09),h0),P(T(s1,PD-0.09),h1),
               P(T(s1,PD+0.28),h1),P(T(s0,PD+0.28),h0),u=1,v=1)
    # cartouche at peak, vase finials, floriated medallion panel
    B.disc(pav[0],pav[1],0.5,0.62,8.42,"trim",0.10,seg=14)
    for s in (0.55,4.65):
        p=T(s,PD); g.cylinder("trim",[p[0],8.05,-p[1]],0.14,0.55,segments=10)
        box_sd("trim",s,PD,8.68,[0.2,0.18,0.2])
    B.rect(pav[0],pav[1],0.5,1.9,6.62,7.32,"trim",0.08,pref)
    B.rect(pav[0],pav[1],0.5,1.6,6.74,7.20,"wall",0.11,pref)
    for ds in (-0.5,0,0.5):
        B.disc(pav[0],pav[1],0.5+ds/4.7,0.34,6.97,"trim",0.14,seg=10)
    for s in (1.85,3.35):  # paired arched windows, keystones
        B.arch(pav[0],pav[1],(s-PS0)/(PS1-PS0),0.92,4.55,6.35,ref=pref,mullion=True)
        box_sd("trim",s,PD-0.10,6.48,[0.24,0.42,0.14])
    B.window(pav[0],pav[1],0.5,2.85,1.30,3.18,mullions=2,ref=pref)  # picture window

    # --- east porch + balcony (recessed; columns at front plane)
    box_sd("trim",7.55,1.05,0.42,[4.9,0.84,2.3])          # porch floor
    box_sd("trim",7.55,1.05,3.52,[5.1,0.20,2.5])          # balcony slab/frieze
    col(5.45,0.25,0.23,0.84,3.42); col(9.65,0.25,0.23,0.84,3.42)
    B.pilaster(south[0],south[1],0.505,0.5,0.84,3.42,mat="trim",off=0.18,ref=ref)
    for i in range(17):  # stone balusters, balcony + porch rail ends
        box_sd("trim",5.35+i*0.275,0.12,4.02,[0.09,0.82,0.09])
    box_sd("trim",7.55,0.12,4.48,[4.9,0.13,0.16])
    box_sd("trim",7.55,0.12,3.66,[4.9,0.11,0.14])
    for i in range(7):
        box_sd("trim",5.45,0.35+i*0.28,1.28,[0.09,0.7,0.09])
    box_sd("trim",5.45,1.15,1.68,[0.14,0.11,1.9])
    # entrance SE + small square window; balcony door flanked small 1/1
    back=(T(5.1,2.2),T(W,2.2)); bref=T(7.5,5)
    B.wall(back[0],back[1],EAVE,"wall",0.75,0.0,bref)
    B.door(back[0],back[1],0.72,w=1.05,h0=0.84,h1=3.05,ref=bref,transom_h=0.35)
    B.window(back[0],back[1],0.93,0.62,1.7,2.35,ref=bref)
    B.door(back[0],back[1],0.52,w=1.0,h0=3.62,h1=5.95,ref=bref)
    for t in (0.26,0.78):
        B.window(back[0],back[1],t,0.72,4.35,5.85,ref=bref)
    B.disc(south[0],south[1],0.955,0.42,3.30,"trim",0.16,seg=12)  # lion-head downspout
    B.steps(south[0],south[1],0.82,w=1.7,top=0.84,nsteps=4,ref=ref)

    # --- east wall: 3 square fixed row + bay with tile shed roof
    for d in (3.4,5.1,6.8):
        B.window(east[0],east[1],d/D,1.25,1.85,2.75,mullions=2,ref=ref)
    bayf=(T(W+0.72,8.3),T(W+0.72,11.3)); bayref=T(W-1,9.8)
    B.wall(bayf[0],bayf[1],3.35,"wall",0.75,0.0,bayref)
    B.wall(T(W,8.3),T(W+0.72,8.3),3.35,"wall",0.75,0.0,bayref)
    B.wall(T(W+0.72,11.3),T(W,11.3),3.35,"wall",0.75,0.0,bayref)
    for t in (0.22,0.5,0.78):
        B.window(bayf[0],bayf[1],t,0.78,1.15,3.05,ref=bayref)
    g.quad("roof",P(T(W+0.95,8.05),3.35),P(T(W+0.95,11.55),3.35),
           P(T(W-0.15,11.55),3.95),P(T(W-0.15,8.05),3.95),u=3,v=1)
    for d in (9.15,10.45):
        B.window(east[0],east[1],d/D,0.85,4.5,6.05,ref=ref)
    # --- west wall + engaged chimney SW
    for d in (4.2,7.2):
        B.window(west[0],west[1],1-d/D,0.9,1.25,3.05,ref=ref)
    B.window(west[0],west[1],1-10.3/D,0.85,4.4,6.05,ref=ref)
    for d in (5.4,7.0):
        B.window(west[0],west[1],1-d/D,0.75,4.55,5.85,ref=ref)
    box_sd("wall",-0.28,1.6,4.4,[0.75,8.8,1.05])
    box_sd("trim",-0.28,1.6,8.88,[0.95,0.2,1.25])
    # --- rear + shed-roof addition (north)
    B.window(north[0],north[1],0.42,1.7,4.5,6.05,mullions=1,ref=ref)
    B.window(north[0],north[1],0.68,0.95,1.35,2.9,ref=ref)
    aref=T(3.5,14.3)
    for a,b in [(T(0.6,12.8),T(6.4,12.8)),(T(6.4,12.8),T(6.4,15.9)),
                (T(6.4,15.9),T(0.6,15.9)),(T(0.6,15.9),T(0.6,12.8))]:
        B.wall(a,b,2.85,"trim",0,0.0,aref)
    g.quad("roof",P(T(6.65,16.1),2.85),P(T(0.35,16.1),2.85),
           P(T(0.35,12.55),3.65),P(T(6.65,12.55),3.65),u=4,v=2)
    B.door(T(6.4,15.9),T(0.6,15.9),0.85,w=0.95,h0=0.15,h1=2.35,ref=aref)
    B.window(T(6.4,15.9),T(0.6,15.9),0.4,1.3,1.1,2.3,mullions=1,ref=aref)
    B.window(T(6.4,12.8),T(6.4,15.9),0.5,1.2,1.1,2.3,ref=aref)
    return B

def main():
    B=build()
    bm.facade_texture=plain_texture("ashlar"); bm.OUT=ROOT/"public/models/montana"
    model={"slug":REF,"name":"Jacobs, Michael, House","nrhpRef":REF,"buildingId":GERS,
      "photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"",
      "photoPdfPage":1,"wallColor":[0.76,0.66,0.52,1],"roofColor":[0.58,0.28,0.20,1],
      "accentColor":[0.16,0.20,0.24,1],"eaveHeightM":EAVE,"totalHeightM":8.98,
      "heightNote":"Manual model S7+photos pp.1,3,5,7; eave 6.9m/ridge 8.6m/pavilion 8.78m by photo (Overture 5.72/8.01 approx); ML polygon north remainder = merged garage excluded."}
    print(bm.write_gltf(model,B.g,b""))

if __name__=="__main__":
    main()
