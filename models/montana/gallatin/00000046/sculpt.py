#!/usr/bin/env python3
"""MANUAL bespoke: Jack Bartlett House (00000046), Bozeman, 1939-40, Tudor Revival.
Read S7 pp.1-5 + Photos pp.1,3,5,7,9,11 (captions 2,4,6,8,10,12).
Evidence: 2-story asymmetrical HIPPED roof, overhanging 2nd story, dominant
off-center projecting steep gabled entrance (N front, asbestos shingles,
carved quoins/bargeboards, paneled door + tall casement, triple upper window),
east front+east side red/black brick main floor w/ soldier coursing, 8/8
windows w/ carved shutters straddling massive chimney, board-and-batten band
between floors, vertical scalloped siding upper west, asbestos lower west,
2 tall casements lower west, east 1-story bay (plate glass + casements),
south mixed siding/kitchen bay/sliding doors (photo), west 2-car garage doors
+ blank scalloped upper. Footprint 20.3x11.6m L-plan (SW notch) fits text:
garage NW, main body east/south. Overture height 7.9m = main ridge.
Palette limit (4 mats): wall=red brick texture, trim=light siding, roof=dark
asphalt, accent=dark glass/shutters.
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
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'68a0639d-85b1-431d-8e8f-14e728fd6f3e','version':1,
  'outline':[[-111.0376312,45.6699204],[-111.0376327,45.6700243],[-111.0378927,45.6700225],[-111.0378917,45.669952],[-111.0378239,45.6699524],[-111.0378234,45.6699191],[-111.0376312,45.6699204]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "00000046", "68a0639d-85b1-431d-8e8f-14e728fd6f3e"
EAVE, RIDGE = 6.15, 7.9
def S(x0,y0,x1,y1): return [x0,y0],[x1,y1]
def build():
    pts,b = footprint(GERS); B=Builder(pts); g=B.g
    # walls on footprint polygon: foundation, brick main floor, light upper (overhang)
    for i in range(len(pts)):
        a,bb = pts[i], pts[(i+1)%len(pts)]
        B.wall(a,bb,0.45,"trim",0,0.04)              # concrete foundation
        B.wall(a,bb,3.15,"wall",0.45,0)              # brick (overlaid light where siding)
        B.strip(a,bb,3.15,3.55,"trim",0.10)          # board-and-batten band
        B.wall(a,bb,EAVE,"trim",3.55,0.16)           # overhanging light upper story
        B.strip(a,bb,EAVE-0.18,EAVE,"trim",0.34)     # eave band
    # light siding overlays on lower south + west-garage-south + north-west
    for seg in [S(-5.46,-6.15,9.49,-6.01), S(-10.77,-2.51,-5.5,-2.47),
                S(-10.85,5.28,-0.6,5.36), S(-10.77,-2.51,-10.85,5.28), S(-5.5,-6.15,-5.46,-2.47)]:
        B.wall(seg[0],seg[1],3.15,"trim",0.45,0.05)
    # scalloped bottom edge of upper west/north-west siding: thin dark shadow strip
    B.strip(*S(-10.85,5.28,-0.6,5.36),3.55,3.72,"roof",0.22)
    B.strip(*S(-10.77,-2.51,-10.85,5.28),3.55,3.72,"roof",0.22)
    # roofs: hip over main east body + hip over NW garage wing (intersecting)
    B.hip(-5.5,9.49,-6.15,5.48,EAVE,RIDGE,3.4,over=0.45)
    B.hip(-10.85,-4.6,-2.51,5.28,EAVE,7.45,2.6,over=0.45)
    # projecting gabled entrance bay, north, off-center east of middle
    B.box("trim",-0.55,3.05,5.2,6.45,0.45,6.35)
    B.box("trim",-0.75,3.25,5.2,6.6,0.0,0.45)
    B.gable(-0.55,3.05,5.0,6.45,6.35,8.95,axis="y",over=0.32,gable_mat="trim")
    nfront=S(-0.55,6.45,3.05,6.45)
    B.door(nfront[0],nfront[1],0.63,w=1.05,h0=0.55,h1=2.75,transom=False)
    # quoins flanking door
    for t in (0.42,0.84):
        for k in range(5): B.rect(nfront[0],nfront[1],t,0.30,0.6+k*0.45,0.92+k*0.45,mat="trim",trim=False,mullions=0)
    B.rect(nfront[0],nfront[1],0.20,0.62,1.15,2.85,mullions=1)      # tall casement right of door
    for t,w in [(0.24,0.62),(0.5,1.15),(0.76,0.62)]:                  # triple upper window
        B.rect(nfront[0],nfront[1],t,w,4.15,5.85,mullions=1)
    B.rect(nfront[0],nfront[1],0.5,0.55,7.35,7.75,mullions=2)        # gable vent (photo)
    B.steps(nfront[0],nfront[1],0.63,w=1.7,top=0.55,n=3)
    # window+shutters helper
    def win(seg,t,w=1.15,h0=1.15,h1=2.75,shut=True):
        B.rect(seg[0],seg[1],t,w,h0,h1,mullions=1)
        if shut:
            import math
            L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
            for s in (-1,1):
                B.rect(seg[0],seg[1],t+s*(w/2+0.20)/L,0.34,h0,h1,mat="roof",trim=False,mullions=0)
    north=S(-10.85,5.35,9.37,5.48); east=S(9.49,-6.01,9.37,5.48)
    northU=S(-10.85,5.62,9.37,5.75); eastU=S(9.76,-6.01,9.64,5.48)
    southU=S(-5.46,-6.42,9.49,-6.28); gwsouthU=S(-10.77,-2.78,-5.5,-2.74)
    south=S(-5.46,-6.15,9.49,-6.01); west=S(-10.77,-2.51,-10.85,5.28)
    gwsouth=S(-10.77,-2.51,-5.5,-2.47)
    # north east brick section: paired 8/8 lower+upper (x~5.2,8.1)
    for x in (5.2,8.1):
        t=(x+10.85)/20.22; win(north,t); win(northU,t,h0=4.15,h1=5.75)
    # north west: lower 2 casements, upper paired 6/6 + narrow casement
    for x in (-8.3,-6.5): win(north,(x+10.85)/20.22,w=0.75,h0=1.2,h1=2.8)
    for x in (-8.6,-7.1): win(northU,(x+10.85)/20.22,w=1.0,h0=4.15,h1=5.65)
    win(northU,(-4.4+10.85)/20.22,w=0.6,h0=4.15,h1=5.8)
    # east: upper 2, lower 8/8 flanked by casements (north part), bay window south
    for y in (3.6,0.6):
        t=(y+6.01)/11.49; win(eastU,t,h0=4.15,h1=5.75)
    win(east,(3.6+6.01)/11.49)
    for y in (4.9,2.3): win(east,(y+6.01)/11.49,w=0.6,h0=1.2,h1=2.8,shut=False)
    B.box("trim",9.35,10.05,-4.6,-1.4,0.45,3.0)                      # bay window body
    B.hip(9.3,10.1,-4.7,-1.3,3.0,3.55,0.7,over=0.12)
    bayf=S(10.05,-4.6,10.05,-1.4); B.rect(bayf[0],bayf[1],0.5,1.9,1.05,2.75,mullions=1)
    for seg in [S(9.35,-4.6,10.05,-4.6),S(10.05,-1.4,9.35,-1.4)]:
        B.rect(seg[0],seg[1],0.5,0.5,1.15,2.7,mullions=0)
    # south main: door+casements east, 6/6+casements, kitchen bay west; upper groups
    def swin(x,**kw): win(southU if kw.get("h0",0)>3.5 else south,(x+5.46)/14.95,**kw)
    B.door(south[0],south[1],(7.6+5.46)/14.95,w=1.0,h0=0.45,h1=2.6,transom=False)
    for x in (6.2,8.9): swin(x,w=0.6,h0=1.2,h1=2.8,shut=False)
    swin(3.4); 
    for x in (2.0,4.8): swin(x,w=0.6,h0=1.2,h1=2.8,shut=False)
    B.box("trim",-3.6,-0.6,-6.75,-6.05,0.45,2.95)                    # kitchen bay (1960s)
    kb=S(-3.6,-6.75,-0.6,-6.75); B.rect(kb[0],kb[1],0.5,2.4,1.0,2.7,mullions=2)
    for x in (7.8,5.6,1.2,-1.6): swin(x,w=1.5,h0=4.2,h1=5.7,shut=False)
    swin(-4.3,w=0.6,h0=4.2,h1=5.7,shut=False)
    # west garage doors (blank upper above)
    for t in (0.27,0.73):
        B.rect(west[0],west[1],t,2.7,0.15,2.75,mat="trim",mullions=1)
        B.rect(west[0],west[1],t,2.3,2.05,2.45,mat="accent",trim=False,mullions=2)
    # garage-wing south face: sliding doors + window lower, 3 casements upper (photo p.7)
    B.rect(gwsouth[0],gwsouth[1],0.42,2.6,0.35,2.8,mullions=2)
    win(gwsouth,0.82,w=1.1,shut=False)
    for t in (0.25,0.5,0.75): win(gwsouthU,t,w=0.62,h0=4.15,h1=5.8,shut=False)
    # massive brick chimney, east body behind north slope (not visible p.1: flagged)
    B.chimney(6.6,0.4,5.2,9.05,w=1.35,mat="wall")
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Bartlett, Jack, House",GERS,B,
      [0.52,0.30,0.24,1],[0.30,0.28,0.26,1],[0.24,0.34,0.42,1],EAVE,9.05,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. Hipped roof ridge 7.9m (Overture), eave 6.15m, entrance gable 8.95m, chimney 9.05m by photo proportion; brick main floor E, light siding upper/W, projecting gabled entrance. No generator, no photo textures.",
      texture="brick")
