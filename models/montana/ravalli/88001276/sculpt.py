#!/usr/bin/env python3
"""MANUAL bespoke: McGlauflin House (88001276), 518 S. 8th, Hamilton, ca.1910.
Read inventory text + Photo p.1 (caption p.2, view E/NE i.e. looking east/
northeast from SW: west front + south side).
Evidence: prominent two-story Craftsman gable-front home, rubble stone
foundation, broad wood water table, one-third open integral porch below
second story (part infilled, heavy porch-like sill below front picture
window), 3-inch exposure clapboard ground floor, vertical corner trim,
integral porch on large square wooden columns ~16x16in, three across front,
front door full beveled glass with wood storm, flanking small multi-paned
windows and small double-hungs; south side broad 5/1 double-hungs, south
entry with four-riser concrete step, thin iron railing, bracket-supported
low-pitch small gable roof above; second floor 5-inch wood shingles; 4x4
sculptured brackets support outside fascia of broad 6-8/12 pitched gable
roof, bead-board soffit, large barge board, exposed rafter tails with moulded
fascia; roof red asphalt shingles; second-floor uneven 4/1 double-hungs;
north broad pitched wall dormer with bracket motif and 1/1 window; 1x4 trim,
classic cornice moulding. One-story rear addition same gable pitch/exposed
rafter tails; later two-car wood-frame garage at rear, masonite siding.
Photo p.1: west gable front, paired upper windows, infilled picture-window
bay left (south), open porch centre/right on square columns, door with
sidelights, steps; south side right with windows, side door+canopy, garage
behind.
FOOTPRINT: OSM outline 9.14m west front, 21m south edge, north notch, SE
protrusion. It merges main house + rear addition + later garage into one
polygon (flagged); model separates them by massing/roof height.
Local u=west->east (depth), v=south->north (front width).
Heights: eave 5.3m, ridge 8.0m (7/12 pitch over 9.14m span per text;
Overture ML 4.61m / manifest total 7.06 underestimate, flagged)."""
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
 {'gersId':'03a7fc3f-ee9b-4ebb-9944-e327e904c3e9','version':2,
  'outline':[[-114.1652529,46.2414854],[-114.1652416,46.241403],[-114.1649695,46.2414209],[-114.1649642,46.2413825],[-114.1649195,46.2413854],[-114.1649308,46.241468],[-114.1650945,46.2414573],[-114.1650997,46.2414955],[-114.1652529,46.2414854]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "88001276", "03a7fc3f-ee9b-4ebb-9944-e327e904c3e9"
EU = (0.996, 0.094); EV = (-0.094, 0.996); ORIGIN = (-11.0, -4.38)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 5.3, 8.0
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def box_uv(u0,u1,v0,v1,h0,h1,mat="wall"):
        for seg in [S(u0,v0,u1,v0),S(u1,v0,u1,v1),S(u1,v1,u0,v1),S(u0,v1,u0,v0)]:
            B.wall(seg[0],seg[1],h1,mat,h0,0)
        a,bb,c,d=T(u0,v0),T(u1,v0),T(u1,v1),T(u0,v1)
        g.quad(mat,P(a,h1),P(bb,h1),P(c,h1),P(d,h1),u=2,v=2,normal=[0,1,0])
    def gable_uv(u0,u1,v0,v1,eave,top,over=0.55):
        rv=(v0+v1)/2  # ridge along u, gables west/east
        B.roof_quad("roof",(T(u0-over,v0-over),eave),(T(u1+over,v0-over),eave),(T(u1+over,rv),top),(T(u0-over,rv),top))
        B.roof_quad("roof",(T(u1+over,v1+over),eave),(T(u0-over,v1+over),eave),(T(u0-over,rv),top),(T(u1+over,rv),top))
        for u in (u0,u1): g.triangle("wall",P(T(u,v0),eave),P(T(u,v1),eave),P(T(u,rv),top))
    # main 2-story block; ground front recessed for integral porch (v>3.2)
    box_uv(2.0,11.8,0,9.14,0,EAVE)          # main body behind porch
    box_uv(0,2.0,5.94,9.14,0,2.95)          # infilled porch bay (north third, p.1 left)
    box_uv(0,11.8,0,9.14,2.95,EAVE)         # second story over porch
    gable_uv(0,11.8,0,9.14,EAVE,RIDGE,over=0.65)
    # porch deck, square 16in columns (3 across front), beam
    box_uv(-0.25,2.0,0,5.94,0,0.38,"trim")
    for v in (0.28,3.0,5.7):
        p=T(0.28,v); B.column(p[0],p[1],0.38,2.95,r=0.20,mat="trim",square=True)
        box_uv(0.0,0.56,v-0.34,v+0.34,2.62,2.95,"trim")   # column capital block
    beam=S(0,0,0,5.94); B.strip(beam[0],beam[1],2.72,2.95,"trim",0.10)
    # rear 1-story addition (north setback) + later garage (SE protrusion)
    box_uv(11.8,20.9,0,6.2,0,3.0); gable_uv(11.8,20.9,0,6.2,3.0,4.85,over=0.45)
    box_uv(20.9,24.6,-2.5,6.9,0,2.6,"trim"); gable_uv(20.9,24.6,-2.5,6.9,2.6,4.3,over=0.35)
    west_up=S(0,0,0,9.14); west_infill=S(0,5.94,0,9.14); porch_back=S(2.0,0,2.0,5.94)
    south=S(0,0,11.8,0); north=S(11.8,9.14,0,9.14)
    for seg in (west_infill,south,north):
        B.strip(seg[0],seg[1],0,0.55,"trim",0.07)       # rubble stone foundation
        B.strip(seg[0],seg[1],0.68,0.98,"trim",0.16)    # broad water table
    # second-floor shingle siding: horizontal shadow strips on upper walls
    for seg in (west_up,south,north):
        h=3.25
        while h<EAVE-0.15:
            B.strip(seg[0],seg[1],h,h+0.05,"trim",0.035); h+=0.36
    # west front: paired upper 4/1 windows, infilled picture window, porch door
    for t in (0.36,0.64):
        B.rect(west_up[0],west_up[1],t,1.05,3.65,5.0,mullions=1)
        B.rect(west_up[0],west_up[1],t,1.05,4.62,4.70,mat="trim",trim=False,mullions=0)
    B.rect(west_infill[0],west_infill[1],0.5,1.9,1.05,2.45,mullions=2)
    B.strip(west_infill[0],west_infill[1],0.82,1.02,"trim",0.14)  # heavy porch sill
    B.door(porch_back[0],porch_back[1],0.58,w=1.05,h0=0.38,h1=2.55,transom=False)
    for t in (0.30,0.86):  # flanking multi-pane / small double-hung
        B.rect(porch_back[0],porch_back[1],t,0.72,1.15,2.45,mullions=1)
    B.steps(porch_back[0],porch_back[1],0.58,w=2.2,top=0.38,n=3)
    # south side: broad 5/1 ground, 4/1 upper, south entry + bracket gable canopy
    for t in (0.32,0.62):
        B.rect(south[0],south[1],t,1.25,1.05,2.6,mullions=1)
        B.rect(south[0],south[1],t,1.05,3.65,5.0,mullions=1)
    B.door(south[0],south[1],0.86,w=0.98,h0=0.55,h1=2.6,transom=False)
    B.steps(south[0],south[1],0.86,w=1.5,top=0.55,n=4)
    # canopy: small low-pitch gable over south door (u~10.15)
    B.roof_quad("roof",(T(9.35,-0.85),2.95),(T(10.15,-0.85),3.35),(T(10.15,0.05),3.35),(T(9.35,0.05),2.95))
    B.roof_quad("roof",(T(10.95,-0.85),2.95),(T(10.15,-0.85),3.35),(T(10.15,0.05),3.35),(T(10.95,0.05),2.95))
    for u in (9.55,10.75): box_uv(u-0.07,u+0.07,-0.7,0.0,2.55,2.95,"trim")  # brackets
    # north side windows + broad wall dormer with bracket motif, 1/1 window
    for t in (0.25,0.82):
        B.rect(north[0],north[1],t,1.05,1.05,2.6,mullions=0)
        B.rect(north[0],north[1],t,1.0,3.65,5.0,mullions=0)
    box_uv(4.6,8.2,8.55,9.30,EAVE,6.75)   # wall dormer face proud of north wall
    B.roof_quad("roof",(T(4.35,9.55),6.75),(T(6.4,9.55),7.45),(T(6.4,7.6),7.45),(T(4.35,7.6),6.75))
    B.roof_quad("roof",(T(8.45,9.55),6.75),(T(6.4,9.55),7.45),(T(6.4,7.6),7.45),(T(8.45,7.6),6.75))
    dormer=S(4.6,9.30,8.2,9.30)
    B.rect(dormer[0],dormer[1],0.5,1.0,5.55,6.55,mullions=0)
    for t in (0.12,0.88): B.rect(dormer[0],dormer[1],t,0.22,5.3,6.0,mat="trim",trim=False,mullions=0)
    # sculptured brackets + exposed rafter tails under south/north eaves
    for seg in (south,north):
        for i in range(9):
            t=(i+0.5)/9
            B.rect(seg[0],seg[1],t,0.16,4.78,5.32,mat="trim",trim=False,mullions=0)
    # barge boards on west gable: sloped trim quads
    B.roof_quad("trim",(T(-0.68,-0.55),EAVE-0.28),(T(-0.68,4.57),RIDGE-0.28),(T(-0.55,4.57),RIDGE),(T(-0.55,-0.55),EAVE))
    B.roof_quad("trim",(T(-0.68,9.69),EAVE-0.28),(T(-0.68,4.57),RIDGE-0.28),(T(-0.55,4.57),RIDGE),(T(-0.55,9.69),EAVE))
    # rear addition south windows/door; garage doors east
    add_south=S(11.8,0,20.9,0)
    for t in (0.25,0.55): B.rect(add_south[0],add_south[1],t,1.05,1.05,2.5,mullions=0)
    B.door(add_south[0],add_south[1],0.85,w=0.95,h0=0.2,h1=2.4,transom=False)
    gar_east=S(24.6,-2.5,24.6,6.9)
    for t in (0.28,0.72):
        B.rect(gar_east[0],gar_east[1],t,2.6,0.15,2.35,mat="accent",trim=True,mullions=1)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"McGlauflin House",GERS,B,
        [0.84,0.80,0.72,1],[0.52,0.26,0.20,1],[0.16,0.20,0.24,1],EAVE,RIDGE,
        "Manual bespoke from inventory text + Photo p.1 viewed. 2-story Craftsman gable-front, "
        "clapboard ground/shingle upper, integral porch on 3 square columns with infilled bay, "
        "red asphalt roof 7/12, brackets/rafter tails/barge boards, north wall dormer, south "
        "entry canopy, rear 1-story addition + later garage separated by massing. Eave 5.3m "
        "ridge 8.0m by text pitch (ML 4.61m underestimate flagged). Footprint merges "
        "house+addition+garage, flagged. No generator, no photo textures.",
        texture="clapboard")
