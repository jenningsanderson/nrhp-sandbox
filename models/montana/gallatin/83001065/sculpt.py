#!/usr/bin/env python3
"""MANUAL bespoke: Kennedy Building (83001065), West Yellowstone, 1911.
Read inventory/nomination text + Photos p.1 south, p.3 N/rear (captions 2,4).
Evidence: log building, structural log columns 2ft diameter support extended
gable-roofed projection over entry+sidewalk, aluminium/plate storefront glass,
sawn half-log vertical siding decoratively on front facade, heavy exaggerated
rustic facade, dance hall/curio shop, interior access to adjacent E/W buildings
(function as one, read separate outside), setbacks/sidewalk overhangs consistent.
Photo p.1: steep front gable, deep overhang, central vertical log/chimney strip
to peak, sign band across facade under eave, 2 massive log columns, dark
recessed storefront, lower flat adjacent buildings both sides (not modelled).
Photo p.3 rear: light 1-story rear wing, large windows, brick chimney rising
behind/through gable, steep dark roof behind.
Footprint: L, south block x-8.35..6.15 y-10.7..2.5, NE rear block
x-2.55..6.38 y2.5..13.9. PROVISIONAL match; footprint likely merges adjacent
commercial fabric/rear additions (flagged) - model uses footprint massing as
main hall + rear wing, facade south to Yellowstone Ave (caption: south elev).
Heights: eave 4.3, peak 8.0 (manifest area-default total 8.05 retained).
"""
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
 {'gersId':'1358fb16-8fef-43ee-a4df-262348017ef5','version':1,
  'outline':[[-111.101181,44.6588699],[-111.1009979,44.6588683],[-111.1009949,44.6590291],[-111.1010055,44.6590899],[-111.1011037,44.6590933],[-111.1011077,44.6589868],[-111.1011762,44.658989],[-111.101181,44.6588699]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "83001065", "1358fb16-8fef-43ee-a4df-262348017ef5"
EAVE, TOP = 4.0, 8.4
def build():
    pts,b = footprint(GERS); B = Builder(pts); g = B.g
    def C(x,y): B.c=[x,y]
    def wall(x0,y0,x1,y1,h,mat="wall",h0=0.0,off=0.0): B.wall([x0,y0],[x1,y1],h,mat,h0,off)
    def win(x0,y0,x1,y1,along,w,h0,h1,**kw):
        B.rect([x0,y0],[x1,y1],along/math.hypot(x1-x0,y1-y0),w,h0,h1,**kw)
    def box(x0,x1,y0,y1,h0,h1,mat="wall"):
        g.box(mat,[(x0+x1)/2,(h0+h1)/2,-(y0+y1)/2],[abs(x1-x0),h1-h0,abs(y1-y0)])
    # main hall south block
    X0,X1,Y0,Y1 = -8.35,6.15,-10.7,2.5; C((X0+X1)/2,(Y0+Y1)/2)
    for s in [(X0,Y0,X1,Y0),(X1,Y0,X1,Y1),(X1,Y1,X0,Y1),(X0,Y1,X0,Y0)]:
        wall(*s,EAVE)
    # steep front gable, ridge N-S at x=-1.1, deep overhangs (extended projection)
    xc=(X0+X1)/2
    B.roof_quad("roof",([X0-0.75,Y0-0.95],EAVE-0.15),([X0-0.75,Y1+0.4],EAVE-0.15),([xc,Y1+0.4],TOP),([xc,Y0-0.95],TOP))
    B.roof_quad("roof",([X1+0.75,Y1+0.4],EAVE-0.15),([X1+0.75,Y0-0.95],EAVE-0.15),([xc,Y0-0.95],TOP),([xc,Y1+0.4],TOP))
    g.triangle("wall",P([X0,Y0],EAVE),P([X1,Y0],EAVE),P([xc,Y0],TOP))
    g.triangle("wall",P([X1,Y1],EAVE),P([X0,Y1],EAVE),P([xc,Y1],TOP))
    # exposed rafter/log purlin ends under front gable overhang
    for i in range(9):
        x=X0+0.7+i*1.65; h=TOP-(TOP-EAVE)*abs(x-xc)/((X1-X0)/2)-0.22
        box(x-0.09,x+0.09,Y0-0.95,Y0-0.1,h-0.09,h+0.09,"accent")
    # half-log vertical siding strips on front gable (decorative, text)
    for i in range(15):
        x=X0+0.55+i*0.95; htop=TOP-(TOP-EAVE)*abs(x-xc)/((X1-X0)/2)-0.12
        if htop>EAVE+0.35: box(x-0.10,x+0.10,Y0-0.14,Y0-0.02,EAVE,htop,"accent")
    # central vertical log/chimney strip to peak + cap (photo p.1)
    box(xc-0.34,xc+0.34,Y0-0.42,Y0-0.02,EAVE-0.4,TOP+0.55,"accent")
    box(xc-0.48,xc+0.48,Y0-0.5,Y0+0.05,TOP+0.35,TOP+0.58,"trim")
    win(X0,Y0,X1,Y0,xc-1.55-X0,1.5,4.95,6.25,mat="accent",trim=False,mullions=1)
    win(X0,Y0,X1,Y0,xc+1.55-X0,1.5,4.95,6.25,mat="accent",trim=False,mullions=1)
    # sign band across facade under eave (lettering not modelled)
    box(X0+0.45,X1-0.45,Y0-0.30,Y0-0.04,3.30,3.95,"accent")
    box(X0+0.45,X1-0.45,Y0-0.34,Y0-0.28,3.22,3.34,"trim")
    # recessed plate-glass storefront + centre entry
    B.strip([X0+0.5,Y0],[X1-0.5,Y0],0.35,3.22,"accent",0.04)
    for i in range(8): win(X0,Y0,X1,Y0,0.65+i*1.85,0.16,0.35,3.22,mat="trim",trim=False,mullions=0)
    B.door([X0,Y0],[X1,Y0],(xc-X0)/(X1-X0),w=1.7,h0=0.12,h1=3.05,double=True,transom=False)
    box(X0+0.3,X1-0.3,Y0-1.15,Y0,0,0.14,"trim")  # sidewalk/entry slab
    # two massive structural log columns (2 ft diameter) under projection
    for x in (-5.75,3.55):
        B.column(x,Y0-0.85,0.14,3.72,r=0.34,mat="accent")
        box(x-0.42,x+0.42,Y0-1.27,Y0-0.43,3.60,3.86,"accent")  # log capital beam block
    box(X0+0.4,X1-0.4,Y0-1.02,Y0-0.68,3.68,3.94,"accent")  # front log beam
    # side windows main hall (party walls to neighbours; sparse, inferred)
    for y in (-7.5,-3.5):
        win(X0,Y0,X0,Y1,y-Y0,1.0,1.2,2.9,mullions=0); win(X1,Y0,X1,Y1,y-Y0,1.0,1.2,2.9,mullions=0)
    # rear NE wing: light stucco 1-story, flat roof (photo p.3)
    RX0,RX1,RY0,RY1 = -2.55,6.38,2.5,13.85; C((RX0+RX1)/2,(RY0+RY1)/2)
    for s in [(RX0,RY0,RX1,RY0),(RX1,RY0,RX1,RY1),(RX1,RY1,RX0,RY1),(RX0,RY1,RX0,RY0)]:
        wall(*s,3.65,"trim"); wall(*s,3.85,"trim",3.65,0.14)
    box(RX0+0.1,RX1-0.1,RY0+0.1,RY1-0.1,3.62,3.78,"roof")
    # rear windows: large single + pair (photo p.3), rear door west
    win(RX1,RY1,RX0,RY1,RX1-0.6,2.0,1.05,2.75,mullions=1)
    win(RX1,RY1,RX0,RY1,RX1-4.3,1.9,1.25,2.65,mullions=1)
    B.door([RX1,RY1],[RX0,RY1],(RX1-(RX0+0.85))/(RX1-RX0),w=1.0,h0=0.1,h1=2.5,transom=False)
    for y in (6.0,10.0): win(RX1,RY0,RX1,RY1,y-RY0,1.15,1.25,2.65,mullions=0)
    win(RX0,RY1,RX0,RY0,RY1-8.0,1.15,1.25,2.65,mullions=0)
    # brick chimney at hall/rear junction rising through ridge (photo p.3)
    box(xc-0.42,xc+0.42,2.55,3.45,0,9.05,"roof"); box(xc-0.55,xc+0.55,2.45,3.55,8.82,9.08,"trim")
    # west rear low link wall visible p.3 left (footprint notch edge)
    C(-5.2,2.5); wall(X0,Y1,RX0,Y1,3.3,"wall")
    win(X0,Y1,RX0,Y1,2.9,1.0,1.25,2.6,mullions=0)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Kennedy Building",GERS,B,
      [0.48,0.35,0.22,1],[0.34,0.29,0.24,1],[0.20,0.16,0.12,1],EAVE,TOP,
      "Manual bespoke from text+Photos p.1 south/p.3 rear. Steep front gable extended over sidewalk on 2ft log columns, half-log vertical gable siding, central log/chimney strip, sign band (no lettering), plate storefront, light 1-story rear wing + brick chimney. Eave 4.0/peak 8.4 by photo proportion. Footprint provisional, likely merged adjacent/rear fabric (flagged). No generator, no photo textures.",
      texture="clapboard")
