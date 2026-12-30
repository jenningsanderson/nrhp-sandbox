#!/usr/bin/env python3
"""MANUAL bespoke: Howe, John G., House (91000746), Stevensville, 1909.
Read S7 + Photos p.1 (E elevation, looking W: porch front, N side right).
Evidence: 1.5-story decorative cast concrete block hip-roofed foursquare;
open porch across principal EAST facade facing Park Ave, concrete-block
corner posts + solid balustrade, opening/door slightly south of center,
cottage window each side of door, projecting concrete lintels/sills,
smooth-faced block foundation, rock-faced block unpainted. South: cottage
window east, bay covered by concrete-block fireplace west, small fixed
far west. North: large 1/1 east, smaller center, pair west of center,
small fixed extreme west, flower box. Wood-shingle hip roof, hip dormers
each side w/ double 1/1 + corner pilasters, brick chimney metal cap at
west end of ridge. Low-gabled west addition (2 sections, pier foundation,
lattice, rolled asphalt), deck on south of addition roof via large hip
dormer w/ double glass doors. Contributing gabled garage NW is separate
building, NOT in footprint, not modeled (flagged).
Footprint: main rect 13.7(E-W)x9.46 + west addition 2.95x7.83 - fits text.
Porch taken as east 1.93m of main rect (photo proportion). Eave 3.55m,
ridge 7.65m by photo proportion (Overture ML 4.97 = mean roof ht, not eave;
manifest total 7.2 close)."""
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
 {'gersId':'4f7d4ff9-4f06-4115-9dc8-4904ba612cb7','version':2,
  'outline':[[-114.0857582,46.5074749],[-114.0857954,46.5074749],[-114.0857953,46.5074041],[-114.0857568,46.5074041],[-114.0857568,46.5073964],[-114.0855777,46.5073965],[-114.0855779,46.5074821],[-114.0857582,46.507482],[-114.0857582,46.5074749]]},
]
footprints.use(FOOTPRINTS)
REF,GERS="91000746","4f7d4ff9-4f06-4115-9dc8-4904ba612cb7"
EAVE,TOP=3.55,7.65
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    # core walls x -5.6..6.2, y +-4.73 ; porch x 6.2..8.13
    faces={"east":([6.2,-4.73],[6.2,4.73]),"north":([6.2,4.73],[-5.6,4.73]),
           "south":([-5.6,-4.73],[6.2,-4.73]),"westcore":([-5.6,4.73],[-5.6,-4.73])}
    for seg in faces.values():
        B.wall(seg[0],seg[1],EAVE,"wall"); B.strip(seg[0],seg[1],0,0.55,"trim",0.05)
        B.strip(seg[0],seg[1],EAVE-0.22,EAVE,"trim",0.09)  # eave frieze
    B.hip(-5.6,8.13,-4.73,4.73,EAVE,TOP,inset=4.6,over=0.35)
    # dormers: east (front), north, south hip dormers; west large w/ glass doors
    def dormer(cx,cy,axis,doors=False):
        # small hip-roofed box protruding from roof slope
        if axis=="east": B.box("wall",cx-0.9,cx+0.9,cy-1.05,cy+1.05,4.15,5.75); B.hip(cx-0.9,cx+0.9,cy-1.05,cy+1.05,5.75,6.45,inset=0.85,over=0.18)
        elif axis=="west": B.box("wall",cx-0.9,cx+0.9,cy-1.25,cy+1.25,4.0,5.8); B.hip(cx-0.9,cx+0.9,cy-1.25,cy+1.25,5.8,6.55,inset=0.85,over=0.18)
        else: B.box("wall",cx-1.05,cx+1.05,cy-0.9,cy+0.9,4.15,5.75); B.hip(cx-1.05,cx+1.05,cy-0.9,cy+0.9,5.75,6.45,inset=0.85,over=0.18)
        # corner pilasters
        for dx,dy in [(-1,-1),(1,-1),(-1,1),(1,1)]:
            px=cx+dx*(1.0 if axis in("north","south") else 0.85); py=cy+dy*(0.85 if axis in("north","south") else 1.0)
            B.column(px,py,4.15,5.75,r=0.09,square=True)
    dormer(6.55,0,"east"); dormer(0.6,3.95,"north"); dormer(0.6,-3.95,"south"); dormer(-5.15,0,"west",True)
    # dormer windows on outer faces
    B.rect([7.45,-1.05],[7.45,1.05],0.5,1.35,4.55,5.55,mullions=1)
    B.rect([1.65,4.85],[-0.45,4.85],0.5,1.35,4.55,5.55,mullions=1)
    B.rect([-0.45,-4.85],[1.65,-4.85],0.5,1.35,4.55,5.55,mullions=1)
    B.rect([-6.05,1.25],[-6.05,-1.25],0.5,1.7,4.25,5.65,mullions=1)  # glass doors to deck
    # porch: floor, posts, solid balustrade w/ opening south of center (y=-0.85)
    B.box("trim",6.2,8.2,-4.8,4.8,0,0.48)
    for y in (-4.45,-2.2,0.35,2.4,4.45): B.column(7.92,y,0.48,EAVE,r=0.23,square=True)
    for y0,y1 in [(-4.73,-1.55),(-0.15,4.73)]:
        B.box("wall",7.78,8.06,y0,y1,0.48,1.32); B.box("trim",7.72,8.12,y0,y1,1.32,1.44)
    for y0,y1 in [(-4.73,-4.73),(4.73,4.73)]: pass
    B.box("wall",6.2,7.92,-4.73,-4.45,0.48,1.32); B.box("wall",6.2,7.92,4.45,4.73,0.48,1.32)
    B.steps([8.2,-0.85],[8.2,-0.85],0.5,w=1.4,top=0.48,n=2) if False else None
    for i in range(2): B.box("trim",8.2+i*0.34,8.54+i*0.34,-1.55,-0.15,0,0.48-i*0.22)
    # east facade: door slightly south of center, cottage windows each side
    e=faces["east"]; t=lambda y:(y+4.73)/9.46
    B.door(e[0],e[1],t(-0.85),w=1.05,h0=0.48,h1=2.75,transom=False)
    for y in (-3.15,1.75): B.rect(e[0],e[1],t(y),1.65,0.95,2.75,mullions=2)
    B.rect(e[0],e[1],t(3.85),0.95,1.05,2.65,mullions=0)
    # north elevation per text (segment runs east->west)
    n=faces["north"]; tn=lambda x:(6.2-x)/11.8
    B.rect(n[0],n[1],tn(4.6),1.15,1.0,2.8,mullions=0)
    B.rect(n[0],n[1],tn(1.4),0.95,1.15,2.7,mullions=0)
    for x in (-1.3,-2.45): B.rect(n[0],n[1],tn(x),0.9,1.05,2.75,mullions=0)
    B.box("accent",-3.05,-0.75,4.73,5.02,0.78,1.02)  # flower box under pair
    B.rect(n[0],n[1],tn(-4.95),0.62,1.5,2.35,mullions=0)
    # south elevation: cottage east, fireplace over bay west, small fixed far west
    s=faces["south"]; ts=lambda x:(x+5.6)/11.8
    B.rect(s[0],s[1],ts(4.5),1.65,0.95,2.75,mullions=2)
    B.rect(s[0],s[1],ts(1.2),1.0,1.05,2.75,mullions=0)
    B.box("wall",-4.15,-2.75,-5.25,-4.7,0,5.6)      # concrete-block fireplace/chimney
    B.box("trim",-4.3,-2.6,-5.38,-4.62,5.6,5.78)
    for x in (-4.55,-2.35): B.rect(s[0],s[1],ts(x),0.7,1.1,2.6,mullions=0)  # bay side windows
    B.rect(s[0],s[1],ts(-5.15),0.6,1.5,2.35,mullions=0)
    # west addition: low gable, pier/lattice base, deck south on roof
    aw={"west":([-8.55,3.93],[-8.55,-3.89]),"north":([-5.6,3.93],[-8.55,3.93]),"south":([-8.55,-3.89],[-5.6,-3.89])}
    for seg in aw.values():
        B.wall(seg[0],seg[1],2.62,"wall",h0=0.42); B.strip(seg[0],seg[1],0,0.42,"accent",0.03)
    B.gable(-8.55,-5.6,-3.93,3.93,2.62,3.55,axis="x",over=0.22)
    w=aw["west"]; tw=lambda y:(3.93-y)/7.82
    B.door(w[0],w[1],tw(-0.7),w=0.98,h0=0.42,h1=2.45,transom=False)
    for y in (-2.45,1.15,2.85): B.rect(w[0],w[1],tw(y),0.95,1.15,2.3,mullions=1)
    for seg,sgn in [(aw["north"],1),(aw["south"],-1)]:
        for tt in (0.32,0.68): B.rect(seg[0],seg[1],tt,0.95,1.15,2.3,mullions=1)
    B.box("trim",-8.4,-5.75,-3.85,-1.15,3.18,3.3)   # deck on south addition roof
    for x in (-8.3,-7.1,-5.9): B.column(x,-3.78,3.3,4.15,r=0.045,square=True)
    B.box("trim",-8.4,-5.75,-3.86,-3.7,4.08,4.18)
    B.chimney(-4.55,0,6.7,8.15,w=0.72)               # brick chimney, west end of ridge
    return B
if __name__=="__main__":
    B=build(); write_model(REF,"Howe, John G., House",GERS,B,
      [0.74,0.70,0.62,1],[0.36,0.31,0.27,1],[0.20,0.23,0.26,1],EAVE,TOP,
      "Manual bespoke from S7+Photos p.1 viewed. 1.5-story rock-faced cast concrete block foursquare, hip wood-shingle roof, open east porch w/ block posts+solid balustrade, door south of center, cottage windows, hip dormers each side, brick chimney west ridge, low-gabled west addition+deck. Eave 3.55/ridge 7.65 by photo proportion (Overture ML 4.97 mean roof). Contributing garage NW separate, not modeled. No generator, no photo textures.",texture="ashlar")
