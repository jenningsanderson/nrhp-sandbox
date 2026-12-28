import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from _oregon_builder import B, record, render, ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish

REF="84002966"; AZ=215  # indep: N+W principal facades (text/photos)
# Text: 1909 5-storey buff brick (dark red mortar) + 1913 2-storey annex E of NE
# portion, 100x100ft block; 1st floor delicate brick, semicircular-arch dining
# windows W, Tudor-arch openings, belt course; floors2-4 corbelled masonry frames
# around wide double-hung bays; 5th narrower windows as dormers in fish-scale
# metal mansard N/W with corbelled gable pediments, standing-seam E/S; annex
# scaled cornice, corbelled window frames, belt course continued.
# Photos: light brick block, mansard dormer row, arched ground openings, annex lower.
b=B(REF, wall=(0.78,0.66,0.50), roof=(0.38,0.36,0.34), trim=(0.85,0.74,0.58), accent=(0.45,0.30,0.22))
b.colors["brick"]=(0.72,0.58,0.42)
# INDEP REVIEW FIX: text p3 annex is E of NE portion (render2 put it SE);
# south end windowless w/ chimneys; mansard is steep w/ flush gabled dormers
# (render2: low hip + cone-capped chimney dormers). Annex = NE quadrant 2st,
# main 5st = west strip + SE block.
b.walls(7.2,mat="wall")
band(b,4.1,4.45,"trim",0.12)   # belt course
b.box("wall",-3.0,-3.0,7.2,13.6,18.2,30.6)      # west main x -12..6
b.box("wall",12.1,-10.7,7.2,13.6,12.2,15.4)     # SE main x6..18 y-18..-3
b.box("trim",-12.15,-3.0,12.9,13.6,0.3,30.8); b.box("trim",-3.0,12.35,12.9,13.6,18.4,0.3)  # cornice W+N-main only, not over annex
def mansard(cx,cy,sx,sy):
    # steep frustum 13.6->16.4 inset 2.4, flat top (photo p9)
    x0,x1,y0,y1=cx-sx/2,cx+sx/2,cy-sy/2,cy+sy/2; i=2.4
    lo=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]; hi=[(x0+i,y0+i),(x1-i,y0+i),(x1-i,y1-i),(x0+i,y1-i)]
    for k in range(4):
        a,c=lo[k],lo[(k+1)%4]; d,e=hi[(k+1)%4],hi[k]
        b.quad("roof",b.P(a,13.6),b.P(c,13.6),b.P(d,16.4),b.P(e,16.4))
    b.box("roof",cx,cy,16.35,16.45,sx-2*i,sy-2*i)
mansard(-3.0,-3.0,18.4,30.8); mansard(12.1,-10.7,12.4,15.6)
# annex (NE) flat roof + scaled cornice
b.box("roof",12.1,4.6,7.2,7.55,12.4,15.6)
b.box("trim",12.1,4.6,6.75,7.2,12.6,15.8)
for x in (-8.0,2.0):  # south-end chimneys at mansard level (text p3)
    b.box("brick",x,-17.2,13.6,17.4,1.1,1.1)
# openings: ground arched W(edge0) N(edge3 reversed?) + annex E/S
panels(b,0,7,0.4,3.7,w=1.7,arch=True)
panels(b,3,7,0.4,3.7,w=1.7,arch=True)
panels(b,1,4,0.4,3.7,w=1.6,arch=True)  # east: annex(N)+main(S) ground
# upper floors wide bays W and N (edges 0,3), annex 2nd floor E/S
for fl in range(3):
    h0=5.0+fl*3.0
    panels(b,0,7,h0,h0+2.0,w=1.45)
    for k in range(4):  # north upper only over west main (NE annex is 2st)
        b.box("trim",-9.5+k*4.2,12.32,h0-0.09,h0+2.09,1.67,0.14)
        b.box("glass",-9.5+k*4.2,12.38,h0,h0+2.0,1.45,0.14)
panels(b,1,4,5.0,6.9,w=1.35)  # annex/main east 2nd floor; south end windowless
# east/south main upper smaller arcuated windows (on main masses, approx via boxes)
for fl in range(3):
    h0=5.0+fl*3.0
    for k in range(4):
        b.box("glass",18.25, -15+k*4.2, h0,h0+1.9,0.14,1.1)  # SE main east only
# dormers in mansard W + N with gable pediments
for k in range(7):  # flush dormers in steep mansard, gable pediment (photo p9)
    y=-15.5+k*4.2
    b.box("wall",-11.9,y,13.7,15.3,0.7,1.5); b.box("glass",-12.3,y,14.0,15.1,0.12,0.95)
    b.tri("trim",b.P((-12.35,y-0.85),15.3),b.P((-12.35,y+0.85),15.3),b.P((-12.35,y),16.0))
    x=-9.5+k*4.2
    if x<5:  # north dormers only over west main; NE is 2st annex
        b.box("wall",x,11.9,13.7,15.3,1.5,0.7); b.box("glass",x,12.3,14.0,15.1,0.95,0.12)
        b.tri("trim",b.P((x-0.85,12.35),15.3),b.P((x+0.85,12.35),15.3),b.P((x,12.35),16.0))
# entry canopy W centre
b.box("accent",-12.9,-3.0,3.9,4.15,1.8,4.2)
b.box("door",-12.15,-3.0,0,3.6,0.15,1.8)
finish(b,13.6,16.4,
 ["Text S7: 5st buff brick dark-red mortar +1913 2st annex east of NE portion, 100x100ft; arched/Tudor ground openings, belt course, corbelled frames floors2-4, 5th dormers in fish-scale mansard N/W w/ corbelled gable pediments, annex scaled cornice+belt continued",
  "Photos viewed: light-brick block, mansard dormer row, arched ground floor, lower annex, Hotel Chandler sign wall"],
 ["Main/annex split within square footprint inferred (annex NE quadrant, indep-review corrected) from text 'east of NE portion'; exact party line not in text; heights estimated 5st+mansard (floors=5, no heightM)",
  "First-floor stuccoing noted in text not modelled; original brick shown"],
 held=True,held_reason="Duplicate GERS: packet metadata nrhp is 92001307 Hub Department Store Building (125 Central Ave, abutting east per Chandler text); 100x100ft footprint matches Chandler text but publishing would overwrite Hub packet model - needs rematch/duplicate-GERS resolution",mismatch="duplicate-gers-hub-92001307",az=AZ,height_note="5 floors in queue/text; eave13.6 mansard top17 estimated")
