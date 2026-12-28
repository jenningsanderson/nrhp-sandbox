#!/usr/bin/env python3
"""Wassweiler Hotel and Bath Houses, Helena (1883). Bespoke manual model.
Evidence read/viewed: nomination Text continuation sheets 1-2; Photos pp.1,3,5
(bathhouse N/W, house N/W rear, house+bathhouse south fronts from Hwy 12).
Form: ONE-story red brick hotel on fieldstone foundation, steep gable roof,
L-shaped older part + lower gabled east/rear addition + shed-roof west addition,
wood porch across front (south), segmental-arched 2/2 & 6/6 double-hung windows
with carved wood caps, FOUR brick chimneys, north addition doors (porch gone),
no north windows except basement door. Matched footprint (216 m2, OSM) is the
hotel house; the separate rubble-stone bathhouse NE (contributing #2, Photos p.1)
is NOT in this footprint and is excluded, labeled in gaps.
Footprint edges: e1 = SE front (14.1m), e0 SW, e2 NE gable side, e5/e7 NW rear."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from _batch2_builder import B
from _batch2_finish import finish, panels

def openings(b, edge_idx, count, h0, h1, w=0.9, arch=False, door_at=None):
    """Bespoke openings with deeper offsets than builder default so trim/glass
    do not z-fight in painter renders (render1 bowtie artifact)."""
    a, c = b.edges()[edge_idx]; n, L = b.outward(a, c)
    d = [(c[0]-a[0])/L, (c[1]-a[1])/L]
    for k in range(count):
        t = (k+1)/(count+1); m = "door" if door_at is not None and k == door_at else "glass"
        hh0 = 0.05 if m == "door" else h0
        pts2 = [(-w/2, hh0), (w/2, hh0), (w/2, h1)]
        if arch:
            for i in range(1, 7):
                ang = math.pi*i/6; pts2.append((w/2*math.cos(ang), h1+w/2*math.sin(ang)*0.8))
            pts2.append((-w/2, h1))
        else:
            pts2.append((-w/2, h1))
        for scale, mm, off in [(1.28, "trim", 0.05), (1.0, m, 0.16)]:
            cx2 = a[0]+(c[0]-a[0])*t+n[0]*off; cy2 = a[1]+(c[1]-a[1])*t+n[1]*off
            poly = [[cx2+d[0]*u*scale, h, -(cy2+d[1]*u*scale)] for u, h in pts2]
            cen = [sum(p[i] for p in poly)/len(poly) for i in range(3)]
            for i in range(len(poly)):
                b.tri(mm, cen, poly[i], poly[(i+1) % len(poly)])

def prism_roof(b, eave, ridge, axis):
    """True gable prism over footprint rectangle: 2 slopes + gable triangles,
    replacing builder fan roof which read as hip/pyramid in render1."""
    ax = axis; perp = [-ax[1], ax[0]]
    proj = [(p[0]-b.cx)*ax[0]+(p[1]-b.cy)*ax[1] for p in b.pts]
    side = [(p[0]-b.cx)*perp[0]+(p[1]-b.cy)*perp[1] for p in b.pts]
    a0, a1, s0, s1 = min(proj)-0.35, max(proj)+0.35, min(side)-0.35, max(side)+0.35
    def pt(aa, ss): return [b.cx+ax[0]*aa+perp[0]*ss, b.cy+ax[1]*aa+perp[1]*ss]
    for ss in (s0, s1):
        b.quad("roof", b.P(pt(a0, ss), eave), b.P(pt(a1, ss), eave),
               b.P(pt(a1, (s0+s1)/2), ridge), b.P(pt(a0, (s0+s1)/2), ridge))
    for aa in (a0+0.35, a1-0.35):
        b.tri("wall", b.P(pt(aa, s0+0.35), eave), b.P(pt(aa, s1-0.35), eave),
              b.P(pt(aa, (s0+s1)/2), ridge))

b = B("78001688", wall=(0.55,0.30,0.22), roof=(0.30,0.26,0.23),
      trim=(0.88,0.82,0.70), accent=(0.35,0.22,0.16))
b.colors["stone"] = (0.52,0.48,0.42)
EAVE, RIDGE = 3.4, 6.0   # 1 story, steep gable (Photos p.3,5); no Overture height
b.walls(0.65, 0.0, "stone")          # native fieldstone foundation, exposed N basement
b.walls(EAVE, 0.65, "wall")
# Independent review: single prism over the L bbox covered both empty notches.
# Local axes u=NE (42deg), v=NW. Footprint = south main block u[-9,5.1] v[-10,1.3]
# + rear/east wing u[-0.6,9.1] v[1,7] (text: east gabled wing, roof slightly lower).
U=[math.cos(math.radians(42)),math.sin(math.radians(42))]; V=[-U[1],U[0]]
def XY(u,v): return [u*U[0]+v*V[0], u*U[1]+v*V[1]]
def block_roof(u0,u1,v0,v1,eave,ridge):
    vm=(v0+v1)/2
    for vv in (v0-0.35,v1+0.35):
        b.quad("roof",b.P(XY(u0-0.35,vv),eave),b.P(XY(u1+0.35,vv),eave),
               b.P(XY(u1+0.35,vm),ridge),b.P(XY(u0-0.35,vm),ridge))
    for uu in (u0,u1):
        b.tri("wall",b.P(XY(uu,v0),eave),b.P(XY(uu,v1),eave),b.P(XY(uu,vm),ridge))
block_roof(-9.0,5.1,-10.0,1.3,EAVE,RIDGE)          # main block, ridge NE-SW
block_roof(-0.6,9.1,1.0,7.0,3.2,5.4)               # rear/east wing, slightly lower
# cross-gable projecting SE over front porch (Photos p.5 gable triangle)
cu,cw=-3.0,2.6
b.tri("wall",b.P(XY(cu-cw,-10.0),EAVE),b.P(XY(cu+cw,-10.0),EAVE),b.P(XY(cu,-10.0),5.7))
for sgn in (-1,1):
    b.quad("roof",b.P(XY(cu+sgn*(cw+0.3),-10.35),EAVE),b.P(XY(cu,-10.35),5.85),
           b.P(XY(cu,-4.4),5.85),b.P(XY(cu+sgn*(cw+0.3),-4.4),EAVE+0.5))
# front (SE, e1) screened wood porch across front + arched openings behind it
b.porch(1, width_frac=0.88, h=2.75, depth=2.1)
panels(b, 1, 4, 1.0, 2.55, w=0.95, arch=True, door_at=1)
panels(b, 0, 2, 1.0, 2.55, w=0.95, arch=True)   # SW side, incl. shed-addition windows
panels(b, 2, 2, 1.0, 2.55, w=0.95, arch=True)   # NE gabled-wing side toward bathhouse
panels(b, 6, 1, 1.0, 2.55, w=0.95, arch=True)   # west wall single window (text)
# north rear: two doors, no windows (text) -> doors only via narrow door panels
for ei in (5, 7):
    a, c = b.edges()[ei]; n, L = b.outward(a, c)
    for t in (0.35, 0.7):
        cx, cy = a[0]+(c[0]-a[0])*t+n[0]*0.07, a[1]+(c[1]-a[1])*t+n[1]*0.07
        b.box("door", cx, cy, 0.65, 2.75, 0.95, 0.12,
              yaw=math.atan2(c[1]-a[1], c[0]-a[0]))
# basement door in north stone foundation
a, c = b.edges()[5]; n, L = b.outward(a, c)
b.box("door", (a[0]+c[0])/2+n[0]*0.07, (a[1]+c[1])/2+n[1]*0.07, 0.0, 0.65, 0.8, 0.12,
      yaw=math.atan2(c[1]-a[1], c[0]-a[0]))
# four brick chimneys along ridge (text: 'Four brick chimneys are visible')
for uu,vv,hh in [(-6.5,-4.35,RIDGE+0.75),(1.5,-4.35,RIDGE+0.75),
                 (2.0,4.0,6.15),(7.5,4.0,6.15)]:  # 2 per ridge (Photos p.3)
    p=XY(uu,vv); b.box("brick",p[0],p[1],hh-1.6,hh,0.7,0.7,yaw=math.radians(42))
finish(b, eave=EAVE, total=RIDGE+0.75,
  height_source="Estimated from 1-story form + steep gable in Photos pp.3,5; Overture height null",
  gaps=["Separate rubble-stone bathhouse (2nd contributing building, Photos p.1: 1-story, shed roof, 4 doorways + 4 windows on south facade) excluded - not in matched footprint",
        "East gabled wing / west shed addition roof-height steps described in text are merged into single footprint gable; footprint does not separate additions",
        "Porch formerly wrapped east side; modeled across SE front only per 1978 photo",
        "Brick/roof colours estimated (B/W photos; text says red brick)"],
  mismatch="Footprint 216 m2 irregular L (OSM w837741578), 1.2m from NRHP point; plausible for hotel+additions. Bathhouse is a separate building NE, not this polygon.",
  quotes=["The one story red brick structure has a steep gable roof and was built upon a native fieldstone foundation",
          "A wood porch extends across the front of the building. It once wrapped around the east side",
          "Four brick chimneys are visible above the roof lines",
          "windows are double-hung wooden sash units set in segmental arched brick openings",
          "To the northeast of the house stands a one story native rubble stone bathhouse that has a shed roof"],
  photo_pages=[1,3,5], iterations=4,
  review_notes="Render vs Photos p.5 south front (porch, steep gable) and p.3 rear.")
