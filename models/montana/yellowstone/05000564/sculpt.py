#!/usr/bin/env python3
"""MANUAL bespoke: Erb, Abraham and Carrie, House (05000564), 110 4th Ave, Laurel, 1905.
Read S7 (narrative + continuation pp.1-2) + Photos pp.1,3,5,7,9 (captions
pp.2,4...). Evidence: Folk Queen Anne gable-front-and-wing L plan, faces east
onto Fourth Ave, side-gable bay south, front-gable portion north, intersecting
gable main roof + saltbox rear, boxed overhanging eaves, asphalt shingles,
stucco interior brick chimney south ridgeline, wide metal horizontal siding
1977 over original clapboard, 1-over-1 wood double-hung windows. Raised
shed-roofed open porch fills ell: turned posts/brackets, suspended spindlework
frieze, gabled pediment over entry, cast concrete block foundation, 3 angled
steps at inside corner, entry door at 45deg in ell corner w/ lattice transom,
simulated masonry beside entry. South front: two evenly spaced windows.
Beneath front gable east: large bay, hipped mansard roofline, 4 openings
(pair front, one each side). South elevation 3 zones (saltbox west, gable
centre pair, porch east single). North: single west + small centre window.
West rear: enclosed hip-roof porch off-centre south, ribbons of 3 six-light
casements N+S, pair at NW corner, rear door + 2-step stoop. Contributing
carriage house/garage (SE, photo p.5 left) + hired man's house (1917, p.9)
and noncontributing carport are separate buildings NOT in footprint, not
modeled. Footprint 18.9x13.6m L: north block protrudes east, south block
recessed (porch in ell east of it, porch itself outside polygon), west
extent = saltbox rear + enclosed porch. Heights: eave 3.9m ridge 6.74m
(manifest total from Overture ML height 4.16m retained as ridge; eave by
photo proportion)."""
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
 {'gersId':'995d04fd-08fc-4c3a-bb91-45fadce80ae1','version':2,
  'outline':[[-108.776313,45.6698522],[-108.7763138,45.6699122],[-108.776444,45.6699114],[-108.7764437,45.6698832],[-108.7765563,45.6698825],[-108.7765551,45.6697888],[-108.7763513,45.6697901],[-108.7763521,45.669852],[-108.776313,45.6698522]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "05000564", "995d04fd-08fc-4c3a-bb91-45fadce80ae1"
EAVE, RIDGE = 3.9, 6.74
def block(B,x0,x1,y0,y1,eave):
    B.c=((x0+x1)/2,(y0+y1)/2)
    B.box("wall",x0,x1,y0,y1,0.55,eave)
    B.box("trim",x0-0.08,x1+0.08,y0-0.08,y1+0.08,0,0.6)  # cast concrete block foundation
    return {"E":([x1,y0],[x1,y1]),"W":([x0,y1],[x0,y0]),"N":([x1,y1],[x0,y1]),"S":([x0,y0],[x1,y0]),
            "x0":x0,"x1":x1,"y0":y0,"y1":y1}
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    # North front-gable block: x -0.6..8.65 (bay to 9.57), y 0.55..7.1, ridge E-W
    NB=block(B,-0.6,8.65,0.55,7.1,EAVE)
    B.gable(-0.6,8.65,0.55,7.1,EAVE,RIDGE,axis="x",over=0.42)
    # South side-gable block: x -5.6..6.55, y -6.4..1.6
    SB=block(B,-5.6,6.55,-6.4,1.6,EAVE)
    # saltbox rear (west) extension lower wall: x -9.3..-5.6, y -6.4..1.6, eave 2.7
    RB=block(B,-9.3,-5.6,-6.4,1.6,2.7)
    # South roof: ridge N-S at x=0.45; east slope to eave x6.97; west slope long saltbox to x-9.7
    for (a,bb,c,d) in [(([6.97,-6.82],EAVE),([6.97,2.0],EAVE),([0.45,2.0],RIDGE),([0.45,-6.82],RIDGE)),
                       (([0.45,-6.82],RIDGE),([0.45,2.0],RIDGE),([-9.72,2.0],2.55),([-9.72,-6.82],2.55))]:
        B.roof_quad("roof",a,bb,c,d)
    # south gable triangle (shingle gable, wall mat) + north infill triangle
    for y in (-6.4,1.6):
        g.triangle("wall",P([-5.6,y],EAVE),P([6.55,y],EAVE),P([0.45,y],RIDGE))
        g.triangle("wall",P([-9.3,y],2.7),P([-5.6,y],EAVE),P([-5.6,y],2.7))
    # boxed eaves strips
    for blk in (NB,SB):
        B.c=((blk["x0"]+blk["x1"])/2,(blk["y0"]+blk["y1"])/2)
        for k in "EWNS": B.strip(blk[k][0],blk[k][1],EAVE-0.3,EAVE,"trim",0.08)
    # --- Bay window east under front gable: polygonal, pair front + side lights, mansard hip cap
    B.c=(4.0,3.8)
    bay=[(8.65,2.1),(9.35,2.75),(9.57,3.15),(9.57,4.5),(9.35,4.9),(8.65,5.55)]
    for i in range(len(bay)-1):
        a,bb=list(bay[i]),list(bay[i+1]); B.wall(a,bb,3.05,"wall",0.55,0)
    B.box("trim",8.6,9.62,2.05,5.6,0,0.6)
    # bay windows: front pair on x=9.57 face, singles on angled sides
    BF=([9.57,3.15],[9.57,4.5]); B.c=(4.0,3.8)
    for t in (0.27,0.73): B.rect(BF[0],BF[1],t,0.52,1.05,2.85,mullions=0)
    for seg in [([9.35,2.75],[9.57,3.15]),([9.57,4.5],[9.35,4.9])]:
        B.rect(seg[0],seg[1],0.5,0.34,1.05,2.85,mullions=0)
    B.mansard_rect(8.5,9.72,1.95,5.7,3.05,3.95,inset=0.55,mat="roof",bell=True)
    # front gable shingle triangle detail: small attic window
    B.c=(4.0,3.8); B.rect(NB["E"][0],NB["E"][1],0.5,0.55,4.55,5.5,mullions=0)
    # north elevation: single west + small centre (text; photo p.3)
    B.c=(4.0,3.8)
    B.rect(NB["N"][0],NB["N"][1],0.82,0.95,1.25,2.95,mullions=0)
    B.rect(NB["N"][0],NB["N"][1],0.45,0.6,1.9,2.7,mullions=0)
    # --- Porch in ell east of south block: x6.55..9.35, y-6.2..0.55, shed roof, stone base
    B.box("trim",6.55,9.4,-6.25,0.6,0,0.62)                       # cast-block porch foundation/deck
    # shed roof slab sloping east down
    B.roof_quad("roof",([9.62,-6.5],3.02),([9.62,0.85],3.02),([6.35,0.85],3.62),([6.35,-6.5],3.62))
    B.box("trim",9.3,9.62,-6.5,0.85,2.82,3.04)                    # porch beam/frieze band
    posts=[(9.22,-6.0),(9.22,-4.05),(9.22,-2.1),(9.22,-0.15),(9.22,0.42)]
    for (x,y) in posts:
        B.column(x,y,0.62,2.95,r=0.085)
        B.box("trim",x-0.2,x+0.2,y-0.2,y+0.2,2.55,2.92)           # bracket block
    # suspended spindlework frieze between posts
    for i in range(30):
        y=-6.05+i*0.22; B.box("trim",9.34,9.42,y,y+0.055,2.42,2.82)
    # gabled pediment over entry (north end of porch, y~-0.1) with spindle sunburst suggestion
    g.triangle("trim",P([9.55,-1.45],3.04),P([9.55,1.25],3.04),P([9.55,-0.1],4.15))
    B.roof_quad("roof",([9.72,-1.3],3.06),([6.6,-1.3],3.55),([6.6,-0.1],4.15),([9.72,-0.1],3.97))
    B.roof_quad("roof",([9.72,-0.1],3.97),([6.6,-0.1],4.15),([6.6,1.1],3.55),([9.72,1.1],3.06))
    for i in range(7):
        y=-0.85+i*0.25; B.box("trim",9.56,9.63,y,y+0.05,3.08,3.45)
    B.steps([9.4,-6.25],[9.4,0.6],0.52,w=1.7,top=0.62,n=3)   # porch front steps
    # south front windows behind porch: two evenly spaced (text)
    B.c=(0.45,-2.4)
    for t in (0.3,0.62): B.rect(SB["E"][0],SB["E"][1],t,0.95,1.2,2.95,mullions=0)
    # entry door at 45deg in ell inside corner + lattice transom + simulated masonry panels
    diag=([6.55,0.55],[7.45,1.45]); B.c=(0.0,-1.0)
    B.door(diag[0],diag[1],0.5,w=1.0,h0=0.62,h1=2.72,transom=True)
    for seg in [([6.55,-0.9],[6.55,0.55]),([7.45,1.45],[8.65,1.45])]:
        pass
    B.rect(SB["E"][0],SB["E"][1],0.94,0.7,0.7,2.9,mat="trim",trim=False,mullions=0)  # simulated masonry
    # angled steps at inside corner
    B.steps([6.9,0.9],[7.8,1.8],0.5,w=1.5,top=0.62,n=3)
    # --- South elevation 3 zones: saltbox west single, gable centre pair, porch-east single
    B.c=(-1.4,-2.4)
    B.rect(RB["S"][0],RB["S"][1],0.5,0.9,1.15,2.45,mullions=0)
    for t in (0.42,0.58): B.rect(SB["S"][0],SB["S"][1],t,0.85,1.2,2.95,mullions=0)
    B.rect(SB["S"][0],SB["S"][1],0.86,0.9,1.2,2.95,mullions=0)
    B.disc(SB["S"][0],SB["S"][1],0.5,0.4,4.7,"trim",0.09,seg=10)
    # --- West rear enclosed porch: hip roof, casement ribbons, rear door (photo p.7)
    # overlay porch volume on west face of rear block, off-centre south
    B.box("wall",-9.95,-9.3,-4.6,-0.4,0.5,2.55)
    B.box("trim",-10.02,-9.25,-4.68,-0.32,0,0.55)
    B.hip(-10.15,-9.1,-4.85,-0.15,2.55,3.25,inset=0.5,mat="roof",over=0.05)
    WP=([-9.95,-4.6],[-9.95,-0.4]); B.c=(-7.0,-2.5)
    for t in (0.22,0.5): B.rect(WP[0],WP[1],t,0.85,1.15,2.35,mullions=2)   # casement pair/ribbon west
    B.door(WP[0],WP[1],0.8,w=0.95,h0=0.5,h1=2.45,transom=False)
    for seg in [([-9.95,-4.6],[-9.3,-4.6]),([-9.3,-0.4],[-9.95,-0.4])]:
        B.rect(seg[0],seg[1],0.5,0.5,1.15,2.35,mullions=1)
    B.steps(WP[0],WP[1],0.8,w=1.4,top=0.5,n=2)
    # west wall remaining windows north portion
    B.c=(-7.45,-2.4); B.rect(RB["W"][0],RB["W"][1],0.88,0.9,1.2,2.5,mullions=0)
    # stucco chimney on south ridgeline
    B.chimney(0.45,-3.4,5.9,7.35,w=0.7,mat="trim")
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Erb, Abraham and Carrie, House",GERS,B,
      [0.91,0.89,0.84,1],[0.38,0.35,0.33,1],[0.17,0.21,0.26,1],EAVE,RIDGE,
      "Manual bespoke from S7 + Photos pp.1,3,5,7,9 viewed. Folk Queen Anne L-plan, front gable north with mansard-capped bay, side-gable south + saltbox rear, shed porch in ell with turned posts/spindle frieze/gabled pediment/angled entry, enclosed hip rear porch, eave 3.9m ridge 6.74m (manifest total retained). Footprint L fits house; open porch sits east of polygon in ell; contributing carriage house + hired man's house and carport are separate, not modeled. No generator, no photo textures.",
      texture="clapboard")
