#!/usr/bin/env python3
"""MANUAL bespoke TEXT-ONLY: Graf, Arnold, House (15000160), 633 Highland Park
Dr, Billings, 1939-40 Tudor Revival English Cottage. Photos PDF is NPS
not-yet-digitized placeholder (viewed p.1) - sculpted from detailed S7 only.
Evidence: one-story asymmetrical multi-colored face brick running bond, steep
side-gabled roof at facade (south block ridge E-W, half-timbered gable ends
white timbers/pink stucco, metal finials, enclosed eaves curved returns, red
asphalt shingles), intersecting broad gable spanning north part (ridge N-S),
small projecting gable NE rear, shed dormer east slope w/ half-timbering +
2 casements flanking fixed, interior chimney east slope, exterior end-wall
chimney centred west front gable w/ corbelled stack + coal door + glass-block
basement windows, steep-gabled entry vestibule dominating south facade w/
exaggerated west catslide slope below eaves, fir door marble ashlar quoins
stepped arch keystone, narrow 8-glass-block window west of door marble surround,
east double casement, west ribbon of 4 casements wrapping west wall, stone
sills/soldier lintels, SE corner terrace stepped back under gable+shallow hip,
square brick column, French doors flanked floor-ceiling curved glass blocks,
kitchen wrap corner ribbon + glass blocks east, side entry east, north gable
double casement, west bathroom 1/1+glass block, bedroom double casement.
Footprint OSM rect 9.5x13.3m used; detached NE garage NOT modeled.
Eave 3.3m one-story, ridge 6.9m steep (manifest total 6.94; Overture ML
height 4.91 is neither eave nor ridge, flagged). x=east y=north south=front."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from manual_lib import Builder,footprint,write_model,P
import footprints
FOOTPRINTS=[
 {'gersId':'ed8c5e30-0f4e-4892-be61-8751d17c960e','version':2,
  'outline':[[-108.532624,45.797192],[-108.532624,45.797072],[-108.532501,45.797072],[-108.532501,45.797192],[-108.532624,45.797192]]},
]
footprints.use(FOOTPRINTS)
REF,GERS="15000160","ed8c5e30-0f4e-4892-be61-8751d17c960e"
EAVE,RIDGE=3.3,6.9
def build():
    pts,_=footprint(GERS); B=Builder(pts); g=B.g
    def walls(x0,x1,y0,y1,h,mat="wall",h0=0.0):
        B.c=((x0+x1)/2,(y0+y1)/2)
        for a,b in [([x0,y0],[x1,y0]),([x1,y0],[x1,y1]),([x1,y1],[x0,y1]),([x0,y1],[x0,y0])]:
            B.wall(a,b,h,mat,h0,0.0)
        return B.c
    def halftimber_gable_eastwest(x,y0,y1,eave,top):
        # trim (pink stucco approx) triangle + accent timber strips on gable face
        ym=(y0+y1)/2
        g.triangle("trim",P([x,y0],eave),P([x,y1],eave),P([x,ym],top))
        B.c=(0,ym)
        a,b=[x,y0],[x,y1]
        B.rect(a,b,0.5,0.14,eave,top-0.25,mat="accent",trim=False,mullions=0)
        for t in (0.25,0.75):
            B.rect(a,b,t,0.12,eave,eave+(top-eave)*0.55,mat="accent",trim=False,mullions=0)
        B.rect(a,b,0.5,y1-y0-0.6,eave+0.55,eave+0.69,mat="accent",trim=False,mullions=0)
    def finial(x,y,h):
        g.box("accent",[x,h+0.22,-y],[0.07,0.5,0.07])
        g.box("accent",[x,h+0.42,-y],[0.3,0.07,0.07])
    # south block (front side-gable, ridge E-W) - SE terrace corner stepped back:
    # main south wall to x=2.6, terrace recess east of it
    walls(-4.75,2.6,-6.65,-0.4,0.5,"trim")
    cS=walls(-4.75,4.75,-6.65,-0.4,EAVE,"wall",0.5)  # east wall full (terrace back wall below)
    # cover SE recess front with terrace: column + hip roof + glass-block/French wall east
    B.box("wall",4.25,4.75,-6.65,-6.15,0.0,EAVE)
    B.box("trim",2.6,4.75,-6.65,-3.2,0.0,0.28)  # terrace floor     # square brick column SE
    g.quad("roof",P([2.6,-6.95],3.55),P([5.05,-6.95],3.55),P([5.05,-3.4],4.15),P([2.6,-3.4],4.15),u=2,v=1)
    B.c=cS
    # south roof slopes over full width (terrace protected by gable roof)
    ym=-3.52
    g.quad("roof",P([-5.05,-6.95],EAVE),P([5.05,-6.95],EAVE),P([5.05,ym],RIDGE),P([-5.05,ym],RIDGE),u=4,v=2)
    g.quad("roof",P([5.05,-0.1],EAVE),P([-5.05,-0.1],EAVE),P([-5.05,ym],RIDGE),P([5.05,ym],RIDGE),u=4,v=2)
    halftimber_gable_eastwest(-4.75,-6.65,-0.4,EAVE,RIDGE)
    halftimber_gable_eastwest(4.75,-6.65,-0.4,EAVE,RIDGE)
    finial(-5.0,ym,RIDGE); finial(5.0,ym,RIDGE)
    # east gable 4/4 window centred
    B.c=(0,ym); B.rect([4.75,-6.65],[4.75,-0.4],0.5,0.85,4.15,5.45,mullions=1)
    # north intersecting block ridge N-S
    walls(-4.75,3.4,-0.4,6.65,0.5,"trim")
    cN=walls(-4.75,3.4,-0.4,6.65,EAVE,"wall",0.5)
    xm=-0.68
    g.quad("roof",P([3.7,-0.7],EAVE),P([3.7,6.95],EAVE),P([xm,6.95],RIDGE),P([xm,-0.7],RIDGE),u=3,v=2)
    g.quad("roof",P([-5.05,6.95],EAVE),P([-5.05,-0.7],EAVE),P([xm,-0.7],RIDGE),P([xm,6.95],RIDGE),u=3,v=2)
    # north half-timber gable
    g.triangle("trim",P([-4.75,6.65],EAVE),P([3.4,6.65],EAVE),P([xm,6.65],RIDGE))
    B.c=(xm,0)
    B.rect([-4.75,6.65],[3.4,6.65],0.5,0.14,EAVE,RIDGE-0.3,mat="accent",trim=False,mullions=0)
    B.rect([-4.75,6.65],[3.4,6.65],0.52,1.35,1.25,2.6,mullions=1)  # north double casement
    finial(xm,6.9,RIDGE)
    # small projecting gable NE rear
    walls(3.4,4.75,4.2,6.65,EAVE)
    B.gable(3.4,4.75,4.2,6.65,EAVE,5.1,axis="y",over=0.25,gable_mat="trim")
    B.c=(4.07,5.4)
    B.rect([3.4,6.65],[4.75,6.65],0.42,1.0,1.25,2.55,mullions=1)
    B.rect([3.4,6.65],[4.75,6.65],0.85,0.42,1.05,2.65,mat="trim",mullions=0)  # glass blocks
    # shed dormer east slope north block
    walls(2.35,3.55,1.2,4.6,4.85)
    B.c=(2.95,2.9)
    g.quad("roof",P([3.8,0.95],4.85),P([3.8,4.85],4.85),P([2.1,4.85],5.75),P([2.1,0.95],5.75),u=2,v=1)
    for t in (0.22,0.5,0.78):
        B.rect([3.55,1.2],[3.55,4.6],t,0.85,3.75,4.7,mullions=1)
    # vestibule south centre, asymmetric catslide west slope
    walls(-1.25,1.45,-7.15,-6.4,2.95)
    # roof: ridge x=0.55, east slope steep to x=1.7 eave2.95, west catslide to x=-2.3 low2.35
    g.quad("roof",P([1.75,-7.4],2.95),P([1.75,-6.2],2.95),P([0.55,-6.2],4.85),P([0.55,-7.4],4.85),u=1,v=1)
    g.quad("roof",P([-2.35,-7.4],2.3),P([-2.35,-6.2],2.3),P([0.55,-6.2],4.85),P([0.55,-7.4],4.85),u=2,v=1)
    g.triangle("trim",P([-1.25,-7.15],2.95),P([1.45,-7.15],2.95),P([0.55,-7.15],4.85))
    finial(0.55,-7.35,4.85)
    B.c=(0.1,-6.8)
    # marble quoins: trim surround + stepped arch/keystone over door
    B.rect([-1.25,-7.15],[1.45,-7.15],0.36,0.34,0.1,2.75,mat="trim",trim=False,mullions=0)
    B.rect([-1.25,-7.15],[1.45,-7.15],0.88,0.34,0.1,2.75,mat="trim",trim=False,mullions=0)
    B.door([-1.25,-7.15],[1.45,-7.15],0.62,w=1.02,h0=0.18,h1=2.42,transom=False)
    B.rect([-1.25,-7.15],[1.45,-7.15],0.62,0.3,2.72,3.05,mat="trim",trim=False,mullions=0)
    B.rect([-1.25,-7.15],[1.45,-7.15],0.16,0.48,0.85,2.45,mat="trim",mullions=0)  # glass-block slit
    B.steps([-1.25,-7.15],[1.45,-7.15],0.62,w=1.7,top=0.22,n=2)
    # south facade: east double casement, west ribbon of 4 (3 south + wrap west)
    B.c=cS
    B.rect([-4.75,-6.65],[2.6,-6.65],0.88,1.45,1.2,2.65,mullions=1)
    for t in (0.10,0.24,0.38):
        B.rect([-4.75,-6.65],[2.6,-6.65],t,0.82,1.2,2.65,mullions=1)
    B.rect([-4.75,-0.4],[-4.75,-6.65],0.93,0.82,1.2,2.65,mullions=1)  # wrap west
    # west exterior chimney centred front gable + coal door + glass-block basement
    B.box("wall",-5.45,-4.75,-4.25,-2.8,0.0,5.6)
    B.box("wall",-5.3,-4.75,-4.05,-3.0,5.6,7.25)
    B.box("trim",-5.42,-4.68,-4.17,-2.88,7.12,7.3)
    B.c=(-5.1,-3.52)
    B.rect([-5.45,-4.25],[-5.45,-2.8],0.5,0.62,0.15,1.05,mat="accent",trim=False,mullions=0)
    for t in (0.16,0.84):
        B.rect([-4.75,-6.65],[-4.75,-0.4],t,0.85,0.18,0.95,mat="trim",mullions=0)
    # west north-block: bathroom 1/1+glass, bedroom double casement
    B.c=cN
    B.rect([-4.75,6.65],[-4.75,-0.4],0.42,0.8,1.35,2.55,mullions=0)
    B.rect([-4.75,6.65],[-4.75,-0.4],0.16,1.4,1.2,2.65,mullions=1)
    # east wall: terrace French doors + curved glass blocks (south part),
    # kitchen corner ribbon, side entry + double casement north
    B.c=(0,0)
    B.door([4.75,-6.25],[4.75,-3.2],0.5,w=1.35,h0=0.2,h1=2.7,double=True,transom=False)
    for t in (0.13,0.87):
        B.rect([4.75,-6.25],[4.75,-3.2],t,0.95,0.25,2.85,mat="accent",mullions=2)
    B.rect([3.4,-0.4],[3.4,6.65],0.12,1.5,1.35,2.65,mullions=1)   # kitchen ribbon east
    B.rect([3.4,-0.4],[3.4,6.65],0.30,0.95,0.75,1.95,mat="trim",mullions=1)  # glass blocks
    B.door([3.4,-0.4],[3.4,6.65],0.62,w=0.98,h0=0.2,h1=2.4,transom=False)
    B.rect([3.4,-0.4],[3.4,6.65],0.86,1.35,1.2,2.65,mullions=1)
    # interior chimney east slope north gable
    B.chimney(1.9,3.2,5.2,7.55,w=0.62,mat="wall")
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Graf, Arnold, House",GERS,B,[0.60,0.44,0.36,1],[0.46,0.31,0.25,1],
      [0.18,0.20,0.22,1],EAVE,7.55,
      "Manual bespoke TEXT-ONLY (Photos PDF not digitized placeholder) from S7. One-story multi-color brick Tudor cottage, steep intersecting gables half-timbered ends+finials, catslide vestibule marble quoins, casement ribbons, glass blocks, west exterior + east-slope chimneys, SE terrace column/French doors, shed dormer. Eave 3.3 ridge 6.9 (Overture ML 4.91 flagged), chimney 7.55. Detached garage not modeled. No generator, no photo textures.",
      texture="brick")
