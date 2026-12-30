#!/usr/bin/env python3
"""MANUAL bespoke model: Fisher House, Kalispell (94000884), Stick/Eastlake.
Read Section 7 + Photos PDF pp.1,3,5,7,9,11,13 (captions 2,4,6,8,10,12,14).
Evidence: two-story irregular plan, cross-gabled roof, overhanging eaves,
cornerboards, wood siding interrupted by bands of vertical boards, sunburst
patterns, two-story two-sided bay on SOUTH elevation w/ stained glass upper
lights, 1/1 (some 9/1) double-hung, central corbeled brick chimney, random
native rock foundation, one-story gabled rear (kitchen) wing w/ shed porch,
1959 small shed-roofed front porch w/ squared supports + metal handrail
(original wrap-around porch gone - NOT modeled), transom over front door.
Photos: p.9 SW (south bay gable + east entry porch), p.1 SE, p.3 NE (rear
kitchen wing + shed porch), p.13 S close bay/sunburst, p.11 E.
FOOTPRINT MISMATCH (major): manifest/Overture GERS aa28236c... polygon is
40.5x29.3m / 617m2 - not this house. Model is photo-proportioned
(~9.5m wide x 13m deep incl. rear wing) centered at origin, south front;
must NOT be map-placed on that footprint until coordinator rematches.
No generic generator, no photo textures."""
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
from manual_lib import Builder, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'aa28236c-51a9-4b50-aaff-284b22f8e96d','version':2,
  'outline':[[-114.3185158,48.1962337],[-114.318992,48.1961686],[-114.3189688,48.1960928],[-114.3187337,48.1961259],[-114.318716,48.1960671],[-114.3189551,48.196034],[-114.3189342,48.1959683],[-114.3184461,48.1960355],[-114.3184702,48.1961112],[-114.3186545,48.1960859],[-114.3186712,48.1961427],[-114.3184949,48.1961669],[-114.3185158,48.1962337]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "94000884", "aa28236c-51a9-4b50-aaff-284b22f8e96d"
EAVE, RIDGE = 6.15, 9.55

def build():
    # plan: x east, y north; south front y<0
    pts = [[-4.8,-4.3],[4.6,-4.3],[4.6,7.6],[-4.8,7.6]]
    B = Builder(pts); g = B.g
    def block(x0,x1,y0,y1,h,mat="wall"):
        B.c = ((x0+x1)/2,(y0+y1)/2)
        c = [[x0,y0],[x1,y0],[x1,y1],[x0,y1]]
        for i in range(4): B.wall(c[i],c[(i+1)%4],h,mat)
        return c
    def bands(x0,x1,y0,y1,hs):
        B.c = ((x0+x1)/2,(y0+y1)/2)
        c = [[x0,y0],[x1,y0],[x1,y1],[x0,y1]]
        for i in range(4):
            for h in hs: B.strip(c[i],c[(i+1)%4],h-0.11,h+0.11,"accent",0.06)
            # cornerboards
            for t in (0.015,0.985): B.rect(c[i],c[(i+1)%4],t,0.24,0.35,hs[-1]+0.5,mat="accent",trim=False,mullions=0)
    # main 2-story block + south gable wing (bay front) + rear kitchen wing
    main = block(-4.8,3.6,-3.0,3.8,EAVE)
    wing = block(-4.8,0.4,-4.3,-2.9,EAVE)          # south-projecting gable wing
    rear = block(-0.6,3.6,3.8,7.6,3.15)            # 1-story kitchen wing
    for (x0,x1,y0,y1) in [(-4.8,3.6,-3.0,3.8),(-4.8,0.4,-4.3,-2.9)]:
        bands(x0,x1,y0,y1,[0.45,3.25,5.95])
        # stone foundation band
        B.c=((x0+x1)/2,(y0+y1)/2); c=[[x0,y0],[x1,y0],[x1,y1],[x0,y1]]
        for i in range(4): B.strip(c[i],c[(i+1)%4],0,0.45,"roof",0.05)
    bands(-0.6,3.6,3.8,7.6,[0.45,2.95])
    # roofs: cross gables - main ridge E-W, south wing ridge N-S (steeper front)
    B.gable(-4.8,3.6,-3.0,3.8,EAVE,RIDGE,axis="x",over=0.45)
    B.gable(-4.8,0.4,-4.3,0.6,EAVE,RIDGE,axis="y",over=0.45)
    B.gable(-0.6,3.6,3.7,7.6,3.15,5.0,axis="y",over=0.35)   # rear kitchen gable
    # curving vergeboard suggestion: dark strips under south gable slopes
    for s in (-1,1):
        g.quad("accent",P([-2.2+s*2.95,-4.78],EAVE-0.05),P([-2.2,-4.78],RIDGE+0.05),
               P([-2.2,-4.62],RIDGE+0.05),P([-2.2+s*2.95,-4.62],EAVE-0.05))
    # sunburst in south gable: disc + rays
    B.c=(-2.2,0); sf=[[-4.8,-4.3],[0.4,-4.3]]
    B.disc(sf[0],sf[1],0.5,1.25,7.45,mat="accent",off=0.09,ring=True)
    B.disc(sf[0],sf[1],0.5,0.5,7.55,mat="trim",off=0.11)
    for dx,dy in [(-1.3,0.9),(-0.65,1.25),(0,1.4),(0.65,1.25),(1.3,0.9)]:
        B.poly(sf[0],sf[1],0.5+dx/5.2,0.2,[(-.5,7.55+dy-0.55),(.5,7.55+dy-0.55),(.5,7.55+dy),(-.5,7.55+dy)],"accent",0.13)
    # two-sided (angled) 2-story bay on south face, stained-glass upper lights
    bay = [[-3.85,-4.3],[-3.15,-5.35],[-1.25,-5.35],[-0.55,-4.3]]
    B.c=(-2.2,-3.0)
    for i in range(3):
        B.wall(bay[i],bay[i+1],EAVE-0.25)
        for h in (0.45,3.25,5.7): B.strip(bay[i],bay[i+1],h-0.11,h+0.11,"accent",0.06)
        B.rect(bay[i],bay[i+1],0.5,0.78,1.05,2.75,mullions=1)          # 1/1 lower
        B.rect(bay[i],bay[i+1],0.5,0.78,3.85,5.45,mullions=1)          # stained upper
        B.rect(bay[i],bay[i+1],0.5,0.78,5.02,5.45,mat="trim",trim=False,mullions=0)
    # bay cap: shallow hip-ish slab under gable
    g.box("roof",[-2.2,EAVE-0.12,4.85],[3.5,0.22,1.45])
    # entry porch (1959 shed roof, squared supports) east of bay, south face of main
    B.c=(2.0,0.4); mf=[[0.4,-3.0],[3.6,-3.0]]
    B.door(mf[0],mf[1],0.34,w=1.0,h0=0.55,h1=2.65,transom=True)
    B.rect(mf[0],mf[1],0.78,0.95,1.0,2.7,mullions=1)
    B.rect(mf[0],mf[1],0.55,0.9,3.9,5.5,mullions=1)                   # upper over porch
    B.roof_quad("roof",([0.2,-4.75],3.35),([3.85,-4.75],3.35),([3.85,-2.85],3.85),([0.2,-2.85],3.85))
    for x in (0.45,2.0,3.55): B.column(x,-4.55,0.45,3.35,r=0.14,square=True)
    B.box("accent",0.2,3.85,-4.85,-4.68,2.95,3.35)  # porch fascia band
    B.box("trim",0.2,3.85,-4.85,-2.9,0.32,0.5)                        # porch deck
    B.steps(mf[0],mf[1],0.34,w=1.5,top=0.5,n=3)
    # east elevation (p.1): tall 1/1 pairs both floors + 9/1 upper
    B.c=(0,0.4); ef=[[3.6,-3.0],[3.6,3.8]]
    for t in (0.28,0.72):
        B.rect(ef[0],ef[1],t,0.92,1.0,2.8,mullions=1)
        B.rect(ef[0],ef[1],t,0.92,3.9,5.6,mullions=2)
    # west elevation
    wf=[[-4.8,3.8],[-4.8,-4.3]]
    for t in (0.25,0.55,0.85):
        B.rect(wf[0],wf[1],t,0.92,1.0,2.8,mullions=1)
        B.rect(wf[0],wf[1],t,0.92,3.9,5.6,mullions=1)
    # north main + rear wing windows/door, shed porch on rear (p.3)
    B.c=(1.5,5.7); nf=[[3.6,7.6],[-0.6,7.6]]
    B.door(nf[0],nf[1],0.5,w=0.95,h0=0.4,h1=2.45,transom=False)
    B.rect(nf[0],nf[1],0.18,0.9,1.0,2.3,mullions=1)
    B.rect(nf[0],nf[1],0.82,0.9,1.0,2.3,mullions=1)
    B.roof_quad("roof",([3.85,8.85],2.85),([-0.85,8.85],2.85),([-0.85,7.45],3.3),([3.85,7.45],3.3))
    for x in (-0.4,3.4): B.column(x,8.6,0.35,2.85,r=0.09,square=True)
    B.steps(nf[0],nf[1],0.5,w=1.4,top=0.4,n=3)
    rf=[[3.6,3.8],[3.6,7.6]]
    B.rect(rf[0],rf[1],0.5,0.9,1.0,2.3,mullions=1)
    # central corbeled brick chimney
    B.chimney(-0.4,0.6,7.6,10.35,w=0.85,mat="accent")
    B.box("accent",-0.95,0.15,0.05,1.15,9.55,9.8)                     # corbel flare
    return B

if __name__ == "__main__":
    write_model(REF,"Fisher House",GERS,build(),
        wall=[0.86,0.83,0.76,1],roof=[0.30,0.28,0.26,1],accent=[0.23,0.19,0.16,1],
        eave=EAVE,total=10.35,texture="clapboard",
        note="Manual bespoke from Section 7 + Photos pp.1,3,5,7,9,11,13 viewed; render-vs-photo review. Stick cross-gable, south 2-sided bay, dark stick bands/sunburst, 1959 shed entry porch, rear kitchen wing. WARNING footprint mismatch: Overture polygon 40.5x29.3m/617m2 is not this house; photo-proportioned model centered at origin, rematch required. No generic generator, no photo textures.")
