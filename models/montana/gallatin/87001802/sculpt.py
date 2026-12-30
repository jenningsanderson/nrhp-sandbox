#!/usr/bin/env python3
"""MANUAL bespoke: Gifford House (87001802), Bozeman, 112 S Grand.
Read S7 + Photos p.1. 1894 vernacular Queen Anne frame: 2-story, irregular
plan, front gable (roof axis perpendicular to street), beveled siding 1st /
shingles 2nd flared at floor line, vertical wainscot+lattice gable ends,
wrap-around hip-roofed porch (front + north side in photo) with spindle
railing, turned posts, bevel-siding skirting, asymmetrical facade 1/1
windows + central cottage window w/ stained-glass transom, gable dormers,
central brick chimney, cut stone/concrete foundation.
FOOTPRINT MISMATCH (major): GERS polygon 25.5x29.3m subtype 'religious'
merges house with adjacent Grand Avenue Christian Church (photo left).
House sculpted at evidence size ~8.4m wide x 10m deep + porch, placed in
SE portion of polygon fronting east; church NOT modeled.
Overture eave 7.05/total 11.85 is merged-church height; photo eave 6.1/
ridge 9.2 used. Local x east (front), y north; translated (8,-8).
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'8039bd39-e079-47f9-8552-f9b5a227238f','version':2,
  'outline':[[-111.0399301,45.6781675],[-111.0399285,45.6779029],[-111.0396024,45.6779038],[-111.0396032,45.6780357],[-111.0396761,45.6780355],[-111.0396769,45.6781682],[-111.0399301,45.6781675]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = _REPO
REF, GERS = "87001802", "8039bd39-e079-47f9-8552-f9b5a227238f"
EAVE, RIDGE = 6.1, 9.2

def build():
    pts,_=footprint(GERS); B=Builder(pts); g=B.g
    def walls(x0,x1,y0,y1,h0,h1,mat="wall"):
        ref=[(x0+x1)/2,(y0+y1)/2]
        for a,b in [([x0,y0],[x1,y0]),([x1,y0],[x1,y1]),([x1,y1],[x0,y1]),([x0,y1],[x0,y0])]:
            B.wall(a,b,h1,mat,h0,0.0,ref)
        return ref
    # main block x[-5,3] y[-4.2,4.2]; foundation, siding, shingle upper
    walls(-5,3,-4.2,4.2,0,0.65,"roof")
    refM=walls(-5,3,-4.2,4.2,0.65,3.35)
    walls(-5.06,3.06,-4.26,4.26,3.35,EAVE)  # shingled 2nd, flared proud
    for a,b in [([-5.1,-4.3],[3.1,-4.3]),([3.1,-4.3],[3.1,4.3]),([3.1,4.3],[-5.1,4.3]),([-5.1,4.3],[-5.1,-4.3])]:
        B.strip(a,b,3.28,3.48,"trim",0.06,refM)  # flare board at floor line
    # front-gable roof, ridge along x at y=0
    g.quad("roof",P([-5.45,-4.75],EAVE),P([3.55,-4.75],EAVE),P([3.55,0],RIDGE),P([-5.45,0],RIDGE),u=4,v=2)
    g.quad("roof",P([3.55,4.75],EAVE),P([-5.45,4.75],EAVE),P([-5.45,0],RIDGE),P([3.55,0],RIDGE),u=4,v=2)
    for x in (3.06,-5.06):  # gable ends: vertical wainscot/lattice (trim tone)
        g.triangle("trim",P([x,-4.26],EAVE),P([x,4.26],EAVE),P([x,0],RIDGE-0.12))
        for i in range(7):  # lattice verticals on front gable
            yy=-3.3+i*1.1; hh=RIDGE-0.12-(RIDGE-EAVE)*abs(yy)/4.26
            if x>0: B.box_at([x+0.05,yy],(0.07,hh-EAVE,0.09),(EAVE+hh)/2,"wall")
    # front (east) facade: pair upper, cottage window center, door south
    east=([3.06,-4.26],[3.06,4.26])
    for t in (0.36,0.64):
        B.window(east[0],east[1],t,0.95,4.05,5.85,ref=refM)
    B.window(east[0],east[1],0.5,2.05,1.0,3.05,mullions=1,transom=True,ref=refM)  # cottage+stained transom
    B.door(east[0],east[1],0.16,w=1.0,h0=0.65,h1=2.9,ref=refM,transom_h=0.35)
    B.window(east[0],east[1],0.86,0.9,1.15,2.9,ref=refM)
    # side windows (inferred rhythm, 1/1)
    for sgn in (-1,1):
        side=([-5,4.26*sgn],[3,4.26*sgn])
        for t in (0.22,0.55,0.85):
            B.window(side[0],side[1],t,0.9,4.05,5.8,ref=refM)
        for t in (0.3,0.68):
            if sgn<0: B.window(side[0],side[1],t,0.9,1.15,2.9,ref=refM)
    for t in (0.3,0.7):  # rear
        B.window([-5.06,4.26],[-5.06,-4.26],t,0.9,4.05,5.8,ref=refM)
        B.window([-5,-4.2],[-5,4.2],t,0.9,1.15,2.9,ref=refM)
    # gable dormers N/S slopes
    for sgn in (-1,1):
        yf=4.35*sgn; yb=2.2*sgn
        walls(-1.9,-0.3,min(yf,yb),max(yf,yb),5.2,7.15)
        g.triangle("trim",P([-1.9,yf],7.15),P([-0.3,yf],7.15),P([-1.1,yf],7.95))
        g.quad("roof",P([-2.15,yf+0.25*sgn],7.05),P([-1.1,yf+0.25*sgn],8.05),P([-1.1,yb-0.6*sgn],8.05),P([-2.15,yb-0.6*sgn],7.05),u=2,v=1)
        g.quad("roof",P([-1.1,yf+0.25*sgn],8.05),P([-0.05,yf+0.25*sgn],7.05),P([-0.05,yb-0.6*sgn],7.05),P([-1.1,yb-0.6*sgn],8.05),u=2,v=1)
        B.window([-1.9,yf],[-0.3,yf],0.5,0.8,5.55,6.95,ref=[-1.1,3.2*sgn])
    # central brick chimney
    B.box_at([-1.0,0],(0.8,2.4,0.8),8.9,"roof")
    B.box_at([-1.0,0],(1.0,0.2,1.0),10.05,"trim")
    # --- wrap-around porch: front (east) + north side, hip roof
    # deck + bevel skirting
    B.box_at([4.05,0],(2.1,0.65,9.6),0.32,"roof")
    B.box_at([1.0,5.25],(8.2,0.65,2.1),0.32,"roof")
    # hip-ish porch roofs (sloped slabs with hip ends)
    g.quad("roof",P([5.35,-5.05],3.05),P([5.35,6.55],3.05),P([3.0,4.6],3.75),P([3.0,-4.35],3.75),u=4,v=1)
    g.quad("roof",P([5.35,6.55],3.05),P([-3.2,6.55],3.05),P([-3.2,4.3],3.75),P([3.0,4.6],3.75),u=4,v=1)
    g.triangle("roof",P([5.35,-5.05],3.05),P([3.0,-4.35],3.75),P([3.0,-5.05],3.05))
    # turned posts + spindle railing + frieze spindles under eave (photo)
    posts=[(5.0,-4.7),(5.0,-2.35),(5.0,0),(5.0,2.35),(5.0,4.7),(5.0,6.2),
           (2.6,6.2),(0.2,6.2),(-2.2,6.2)]
    for x,y in posts:
        B.column([x,y],0.09,0.65,3.05,seg=10)
        B.box_at([x,y],(0.3,0.16,0.3),2.92,"trim")
    def rail(a,b):
        n,L=B.outward(a,b,[0,0]); steps=int(L/0.28)
        B.strip(a,b,1.42,1.54,"trim",0.0,[0,0])
        B.strip(a,b,2.62,2.78,"trim",0.0,[0,0])  # spindle frieze band
        for i in range(steps+1):
            t=i/steps; x=a[0]+(b[0]-a[0])*t; y=a[1]+(b[1]-a[1])*t
            if abs(y+2.9)<0.75 and x>4.9: continue  # entry gap at door bay
            B.box_at([x,y],(0.045,0.78,0.045),1.03,"trim")
            B.box_at([x,y],(0.04,0.34,0.04),2.45,"trim")
    rail([5.0,-4.7],[5.0,6.2]); rail([5.0,6.2],[-2.2,6.2])
    # steps at door (south bay of front porch)
    for i in range(3):
        B.box_at([5.45+i*0.34,-2.9],(0.36,0.65-i*0.2,1.7),(0.65-i*0.2)/2,"trim")
    # translate into SE portion of merged footprint
    for bucket in g.materials.values():
        v=bucket["positions"]
        for i in range(0,len(v),3):
            v[i]+=8.0; v[i+2]+=8.0  # plan y -=8  => glTF z +=8
    return B

def main():
    B=build()
    bm.facade_texture=plain_texture("clapboard"); bm.OUT=ROOT/"public/models/montana"
    model={"slug":REF,"name":"Gifford House","nrhpRef":REF,"buildingId":GERS,
      "photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,
      "wallColor":[0.88,0.85,0.76,1],"roofColor":[0.34,0.31,0.28,1],"accentColor":[0.16,0.19,0.22,1],
      "eaveHeightM":EAVE,"totalHeightM":10.15,
      "heightNote":"Manual from S7+photo p.1; eave 6.1/ridge 9.2 by photo. GERS footprint merges adjacent church; house sculpted at evidence size in SE portion."}
    print(bm.write_gltf(model,B.g,b""))
if __name__=="__main__": main()
