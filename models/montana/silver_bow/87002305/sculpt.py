#!/usr/bin/env python3
"""MANUAL bespoke: Longfellow Grade School (87002305), 1917, Butte.
Read S7 + Photos pp.1,3,5,7,9,11,13 (captions even).
Evidence: one-story U-shaped Collegiate Gothic, flat roof, concrete
foundation, polychromated brick veneer, sandstone + white terra cotta trim,
north facade main entrance recessed entry flanked by mock-crenelated towers,
west tower three 4/4 windows, two wooden doors separated by 6-light window,
Tudor arch carved sandstone + name panel (NO lettering modeled), above arch
four 4/4 windows, four sandstone quatrefoils topped by crenellation w/ two
openings, north facade symmetric bays by brick pilaster strips, bays nearest
entry two sets of three 6/6 windows sandstone trim + carved panels above,
white terra cotta/diamond brick/raised parapet at end bays, east/west facades
1917 portion two sets of six 6/6 windows, tall brick chimney w/ two white
terra cotta bands + diamond detailing + concrete cap, gym south of entry
(rebuilt 1937), additions east/west 1949/1957 wood-frame brick veneer flat
roofs, 9/6/3 and 12/6 light windows. Photos: p.1 SE front oblique + chimney,
p.9 S front entrance symmetric towers, p.11 entrance detail, p.5 east
addition long low, p.7 west addition, p.13 rear additions.
FOOTPRINT FLAG (MAJOR): Overture polygon 7.8x6.6m axis-aligned rectangle --
far too small for school (provisional, low confidence); sculpted at evidence
scale ~52m wide (front bays+additions) x ~30m deep U, centered on footprint
centroid, north facade to Roosevelt Ave. Scale from bay/window proportions
in photos + 40x60ft gym; flagged, not fabricated to fit polygon.
Heights: parapet 6.6, entry towers 9.4, chimney 13.0 (photo proportion;
manifest area-default 7.59 rejected for towers/chimney, flagged).
Local x=east, y=north; front y=+9."""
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
 {'gersId':'b0e84954-75e0-47fd-853e-aec49ac90623','version':1,
  'outline':[[-112.515747,45.97955],[-112.515747,45.97961],[-112.515849,45.97961],[-112.515849,45.97955],[-112.515747,45.97955]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87002305", "b0e84954-75e0-47fd-853e-aec49ac90623"
PARAPET, TOWER, CHIM = 6.6, 9.4, 13.0
def build():
    pts,b = footprint(GERS)
    # evidence-scale plan pts for Builder centroid (not the tiny polygon)
    B = Builder([[-26,-15],[26,-15],[26,9],[-26,9]]); g = B.g
    def box_walls(x0,x1,y0,y1,h,mat="wall"):
        for seg in [([x0,y1],[x1,y1]),([x1,y1],[x1,y0]),([x1,y0],[x0,y0]),([x0,y0],[x0,y1])]:
            B.wall(seg[0],seg[1],h,mat); B.strip(seg[0],seg[1],0,0.55,"trim",0.05)
            B.strip(seg[0],seg[1],h-0.35,h,"trim",0.16)  # parapet coping
        g.quad("roof",P([x0,y0],h-0.25),P([x1,y0],h-0.25),P([x1,y1],h-0.25),P([x0,y1],h-0.25),u=6,v=4,normal=[0,1,0])
    # 1917 U: front bar y 2..9 x -19..19; side wings south; gym center south
    box_walls(-19,19,2,9,PARAPET)
    box_walls(-19,-11,-13,2,PARAPET)   # west wing
    box_walls(11,19,-13,2,PARAPET)     # east wing
    box_walls(-7,7,-13,2,7.2)          # gym block (taller, behind entry)
    # 1949/1957 additions: lower plainer east/west extensions southward+outward
    box_walls(19,26,-15,5,5.4)
    box_walls(-26,-19,-15,5,5.4)
    front=([-19,9],[19,9])
    def at(x): return (x+19)/38
    # pilaster strips dividing north bays
    for x in (-19,-14.5,-9.5,-4.8,4.8,9.5,14.5,19):
        if abs(x)<18.9:
            B.rect(front[0],front[1],at(x),0.65,0.55,6.25,mat="wall",trim=False,mullions=0)
            B.rect(front[0],front[1],at(x),0.85,5.9,6.25,mat="trim",trim=False,mullions=0)
    # grouped windows: triple 6/6 in inner bays, panels above; end bays raised
    for cx in (-12,-7.2,7.2,12):
        for dx in (-1.05,0,1.05):
            B.rect(front[0],front[1],at(cx+dx),0.92,1.7,4.9,mullions=0)
        B.rect(front[0],front[1],at(cx),3.3,5.25,5.95,mat="trim",mullions=2)  # carved panel
    for cx in (-16.7,16.7):
        for dx in (-0.95,0.95):
            B.rect(front[0],front[1],at(cx+dx),0.92,1.7,4.9,mullions=0)
        B.disc(front[0],front[1],at(cx),0.85,5.65,mat="trim",off=0.1)  # diamond/quatrefoil hint
        seg=([cx-2.2,9],[cx+2.2,9]); B.strip(seg[0],seg[1],PARAPET,7.15,"wall",0.12)  # raised end parapet
        B.strip(seg[0],seg[1],7.15,7.35,"trim",0.2)
    # central entry block projecting north, towers flanking
    box_walls(-4.8,4.8,9,11.2,8.2)
    for tx in (-5.9,5.9):
        box_walls(tx-1.8,tx+1.8,8.6,11.6,TOWER)
        # crenellations on tower tops
        for dx in (-1.15,-0.4,0.4,1.15):
            seg=([tx+dx-0.28,11.6],[tx+dx+0.28,11.6]); B.strip(seg[0],seg[1],TOWER,TOWER+0.55,"wall",0.05)
            seg=([tx+dx-0.28,8.6],[tx+dx+0.28,8.6]); B.strip(seg[0],seg[1],TOWER,TOWER+0.55,"wall",0.05)
        # tower windows front + side (west tower 3 4/4 per text; symmetric both)
        tf=([tx-1.8,11.6],[tx+1.8,11.6])
        B.rect(tf[0],tf[1],0.5,0.95,5.6,8.3,mullions=0)
        B.rect(tf[0],tf[1],0.5,0.95,1.8,4.4,mullions=0)
        B.disc(tf[0],tf[1],0.5,0.7,8.85,mat="trim",off=0.1)
    # recessed entry: Tudor arch, double doors, name panel blank, 4 windows, quatrefoils
    ef=([-4.8,11.2],[4.8,11.2])
    B.arch(ef[0],ef[1],0.5,3.4,0.35,4.35)
    B.door(ef[0],ef[1],0.5,w=2.2,h0=0.35,h1=3.15,double=True,transom=False)
    B.rect(ef[0],ef[1],0.5,3.6,4.55,5.15,mat="trim",mullions=0)  # name panel, no lettering
    for dx in (-2.7,-0.9,0.9,2.7):
        B.rect(ef[0],ef[1],0.5+dx/9.6,0.95,5.55,7.35,mullions=0)
        B.disc(ef[0],ef[1],0.5+dx/9.6,0.62,7.85,mat="trim",off=0.1)  # quatrefoil
    B.strip(ef[0],ef[1],8.2,8.75,"wall",0.14)  # crenellated cap over entry
    for i in range(7):
        B.rect(ef[0],ef[1],(i+0.5)/7,0.55,8.75,9.25,mat="wall",trim=False,mullions=0)
    B.steps(ef[0],ef[1],0.5,w=3.6,top=0.35,n=2)
    # east/west 1917 facades: two sets of six windows (grouped triples x2 rows of 3 shown)
    for x,sgn in [(-19,-1),(19,1)]:
        seg=([x,2],[x,-13]) if sgn<0 else ([x,-13],[x,2])
        for cy in (-3.5,-9.5):
            for dy in (-1.6,0,1.6):
                t=(cy+dy+13)/15 if sgn>0 else (2-(cy+dy))/15
                B.rect(seg[0],seg[1],t,0.92,1.7,4.9,mullions=0)
    # addition windows: grouped, plainer, lower
    for x in (-26,26):
        seg=([x,5],[x,-15]) if x<0 else ([x,-15],[x,5])
        for i in range(6):
            B.rect(seg[0],seg[1],(i+0.5)/6,1.5,1.6,4.2,mullions=1)
    for seg in [([-26,5],[-19,5]),([19,5],[26,5])]:
        for t in (0.3,0.7): B.rect(seg[0],seg[1],t,1.5,1.6,4.2,mullions=1)
    # rear windows wings/gym/additions
    rear=([26,-15],[-26,-15])
    for i in range(12):
        B.rect(rear[0],rear[1],(i+0.5)/12,1.3,1.7,4.5,mullions=1)
    # tall brick chimney east of gym, terra cotta bands, concrete cap
    g.box("wall",[9.5,(PARAPET+CHIM)/2,4.5],[1.7,CHIM-PARAPET+2,1.7])  # plan y=-4.5 -> z=+4.5
    for h in (10.6,12.1):
        g.box("trim",[9.5,h,4.5],[1.95,0.42,1.95])
    g.box("trim",[9.5,CHIM+0.12,4.5],[2.05,0.28,2.05])
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Longfellow Grade School",GERS,B,[0.48,0.30,0.24,1],[0.32,0.31,0.30,1],[0.16,0.20,0.24,1],PARAPET,CHIM,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9,11,13 viewed. Collegiate Gothic U-plan, north entry towers crenelated, Tudor arch, quatrefoils, grouped 6/6 windows, raised end parapets, gym, 1949/57 additions, tall chimney w/ terra-cotta bands. FOOTPRINT MAJOR MISMATCH: Overture 7.8x6.6m vs evidence ~52x30m; sculpted evidence scale centered on centroid. No generator, no photo textures.",texture="brick")
