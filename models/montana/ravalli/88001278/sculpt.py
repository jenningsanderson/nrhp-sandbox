#!/usr/bin/env python3
"""MANUAL bespoke model: Charles Granke House, Hamilton (88001278), c.1906.
Read inventory/Section 7 text + Photos PDF p.1 (caption p.2: view east).
Evidence: 1-1/2 story wood frame, gable-front-and-wing, rubble stone
foundation coated concrete, wood water table, 4in clapboard w/ vertical
corner trim + quarter-round molding, two-thirds of gable front cut out for
front entry porch (3 wooden risers, tongue-and-groove deck), front fixed
picture window w/ transom, stair rectilinear colored-glass window facing
7th St, pair of 1/1 double-hung in gable w/ wood eyebrow motif + ornamental
3-board shutters, heavy dentilated bargeboard + wide dentilated frieze below
box soffit, molded fascia, eave returns all gable ends, 5in wood shingle
roof, square corbeled brick chimney centre midway in main gable, other
windows pairs/singles 1/1 w/ 1x4 trim + cornice molding, porch turned-spindle
motif below beam + chamfered 4x4 columns + Japanese balustrade, cross-gable
wing very short slightly lower roof same pitch, 1-story clipped-gable early
rear addition, carriage house rear alley contributing (not modeled).
Photo p.1 looking east: west gable front, cut-out porch centre/south,
picture window north, gable pair w/ shutters, south side 2 windows, cross
wing rear south w/ small gable window, picket fence (not modeled).
Footprint: Overture polygon 18.1x14.2m/170m2 extends NE - likely merges
rear addition/carriage house; main+wing+rear modeled on its west/south
extent, NE excess flagged. Eave 5.21/total 9.16 manifest; photo ratio used
eave 4.95 ridge 8.75. No generic generator, no photo textures."""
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
 {'gersId':'00577488-da5f-438c-8432-4fb571aef09e','version':2,
  'outline':[[-114.1637141,46.2431269],[-114.1638163,46.2431206],[-114.1638113,46.2430813],[-114.1639358,46.2430737],[-114.1639272,46.2430064],[-114.1638623,46.2430104],[-114.1638608,46.2429983],[-114.1637889,46.2430027],[-114.1637909,46.243018],[-114.1637008,46.2430235],[-114.1637141,46.2431269]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "88001278", "00577488-da5f-438c-8432-4fb571aef09e"
EAVE, RIDGE = 4.95, 8.75

def build():
    # x east (rear), y north; west gable front x=-9.5, aligned to footprint west/south
    pts=[[-9.5,-5.4],[8.3,-5.4],[8.3,2.6],[-9.5,2.6]]
    B=Builder(pts); g=B.g
    def block(x0,x1,y0,y1,h,mat="wall",h0=0):
        B.c=((x0+x1)/2,(y0+y1)/2); c=[[x0,y0],[x1,y0],[x1,y1],[x0,y1]]
        for i in range(4): B.wall(c[i],c[(i+1)%4],h,mat,h0)
        return c
    # main gable-front block, cross wing (south, lower), rear clipped-gable addition
    B.c=(-5.85,-1.75)
    B.wall([-9.5,-5.4],[-2.2,-5.4],EAVE); B.wall([-2.2,-5.4],[-2.2,1.9],EAVE)
    B.wall([-2.2,1.9],[-9.5,1.9],EAVE)
    B.wall([-9.5,1.9],[-9.5,-1.2],EAVE)                 # west wall north of cut-out porch
    B.wall([-9.5,-1.2],[-9.5,-5.4],EAVE,mat="wall",h0=4.42)  # west wall above porch only
    block(-2.2,2.6,-6.1,-0.9,4.55)                    # cross wing, slightly lower
    block(2.6,7.6,-4.3,1.6,3.3)                       # 1-story rear addition
    for (x0,x1,y0,y1) in [(-9.5,-2.2,-5.4,1.9),(-2.2,2.6,-6.1,-0.9),(2.6,7.6,-4.3,1.6)]:
        B.c=((x0+x1)/2,(y0+y1)/2); c=[[x0,y0],[x1,y0],[x1,y1],[x0,y1]]
        for i in range(4):
            B.strip(c[i],c[(i+1)%4],0,0.55,"roof",0.05)        # rubble/concrete foundation
            B.strip(c[i],c[(i+1)%4],0.55,0.78,"trim",0.10)     # wood water table
            for t in (0.02,0.98):                               # vertical corner trim
                B.rect(c[i],c[(i+1)%4],t,0.2,0.78,EAVE-0.4,mat="trim",trim=False,mullions=0)
    # roofs: main ridge E-W (gable west), wing ridge N-S (gable south), rear clipped gable
    B.gable(-9.5,-2.2,-5.4,1.9,EAVE,RIDGE,axis="x",over=0.42)
    B.gable(-2.2,2.6,-6.1,-0.9,4.55,7.9,axis="y",over=0.38)
    B.gable(2.6,7.6,-4.3,1.6,3.3,5.1,axis="x",over=0.3)
    B.box("roof",7.35,7.85,-2.6,-0.1,4.55,5.12)       # clipped (jerkinhead) east end suggestion
    # dentilated frieze below eaves (front + south) + bargeboard on west gable
    B.c=(-5.8,-1.75); wf=[[-9.5,1.9],[-9.5,-5.4]]     # west front, t north->south
    for i in range(22):
        B.rect(wf[0],wf[1],(i+0.5)/22,0.16,4.42,4.72,mat="trim",trim=False,mullions=0)
    sf=[[-9.5,-5.4],[-2.2,-5.4]]
    for i in range(22):
        B.rect(sf[0],sf[1],(i+0.5)/22,0.16,4.42,4.72,mat="trim",trim=False,mullions=0)
    for s in (-1,1):                                   # bargeboard strips
        g.quad("trim",P([-9.98,-1.75+s*4.05],EAVE-0.02),P([-9.98,-1.75],RIDGE+0.08),
               P([-9.82,-1.75],RIDGE+0.08),P([-9.82,-1.75+s*4.05],EAVE-0.02))
    # west front: gable pair 1/1 + shutters + eyebrow; picture window north;
    # cut-out porch centre/south (recessed back wall, columns, spindle frieze)
    for t in (0.42,0.58):
        B.rect(wf[0],wf[1],t,0.78,5.55,7.15,mullions=1)
        for dt in (-0.085,0.085):                      # 3-board shutters
            B.rect(wf[0],wf[1],t+dt,0.28,5.55,7.15,mat="accent",trim=True,mullions=0)
    B.rect(wf[0],wf[1],0.5,1.9,7.22,7.42,mat="trim",trim=False,mullions=0)  # eyebrow hood
    B.rect(wf[0],wf[1],0.16,1.05,1.55,3.35,mullions=0)          # fixed picture window
    B.rect(wf[0],wf[1],0.16,1.05,3.42,3.85,mullions=1)          # transom lite
    B.rect(wf[0],wf[1],0.30,0.62,2.2,3.7,mullions=1)            # colored-glass stair window
    # porch recess: back wall set east, deck, chamfered columns, spindle frieze, rail
    B.c=(-8.0,-3.6)
    pb=[[-8.15,-1.35],[-8.15,-5.4]]                   # recessed back wall (north->south)
    B.wall(pb[0],pb[1],4.42,"accent",0.55)  # shaded recess (render legibility)
    B.door(pb[0],pb[1],0.30,w=0.98,h0=0.85,h1=3.05,transom=True)
    B.rect(pb[0],pb[1],0.72,0.95,1.45,3.25,mullions=1)
    B.box("trim",-9.65,-8.0,-5.55,-1.2,0.62,0.85)     # porch deck
    for y in (-1.55,-3.45,-5.25):
        B.column(-9.45,y,0.85,4.05,r=0.14,square=True) # chamfered 4x4 columns
    B.box("accent",-9.62,-9.28,-5.55,-1.2,4.05,4.42)    # porch beam
    for i in range(26):                                # turned-spindle frieze
        y=-5.4+4.05*(i+0.5)/26
        B.column(-9.45,y,3.68,4.05,r=0.028)
    for (y0,y1) in [(-5.4,-4.15),(-2.75,-1.35)]:       # Japanese balustrade rails (gap at steps)
        B.box("trim",-9.55,-9.35,y0,y1,1.55,1.68)
        for i in range(7):
            B.column(-9.45,y0+(y1-y0)*(i+0.5)/7,0.85,1.55,r=0.03)
    B.steps(wf[0],wf[1],0.52,w=1.5,top=0.85,n=3)      # 3 wooden risers
    # south side main: pair + single 1/1 (photo 2 windows); wing south gable window
    B.c=(-5.8,-1.75)
    for t in (0.30,0.68): B.rect(sf[0],sf[1],t,0.92,1.55,3.55,mullions=1)
    B.c=(0.2,-3.5); wsf=[[-2.2,-6.1],[2.6,-6.1]]
    B.rect(wsf[0],wsf[1],0.5,0.85,1.55,3.45,mullions=1)
    B.rect(wsf[0],wsf[1],0.5,0.55,5.3,6.35,mullions=1)  # wing gable window (photo)
    B.rect(wsf[0],wsf[1],0.5,1.15,6.42,6.6,mat="trim",trim=False,mullions=0)
    # north side + rear addition windows/door
    B.c=(-5.8,-1.75); nf=[[-2.2,1.9],[-9.5,1.9]]
    for t in (0.30,0.70): B.rect(nf[0],nf[1],t,0.92,1.55,3.55,mullions=1)
    B.c=(5.1,-1.35); rsf=[[2.6,-4.3],[7.6,-4.3]]
    B.rect(rsf[0],rsf[1],0.35,0.9,1.4,2.9,mullions=1)
    B.door(rsf[0],rsf[1],0.75,w=0.92,h0=0.55,h1=2.65,transom=False)
    ref_=[[7.6,-4.3],[7.6,1.6]]
    B.rect(ref_[0],ref_[1],0.5,0.9,1.4,2.9,mullions=1)
    # square corbeled brick chimney centre of main gable
    B.chimney(-5.6,-1.75,7.4,9.45,w=0.72,mat="accent")
    B.box("accent",-6.08,-5.12,-2.23,-1.27,8.55,8.82)  # corbel flare
    return B

if __name__ == "__main__":
    write_model(REF,"Granke, Charles, House",GERS,build(),
        wall=[0.78,0.74,0.66,1],roof=[0.34,0.31,0.28,1],accent=[0.30,0.26,0.23,1],
        eave=EAVE,total=9.45,texture="clapboard",
        note="Manual bespoke from inventory text + Photos p.1 viewed (view east); render-vs-photo review. Gable-front-and-wing, cut-out porch w/ chamfered columns+spindle frieze, dentil frieze/bargeboard, gable pair+shutters+eyebrow, picture+colored-glass windows, corbeled chimney, rear clipped-gable addition. Footprint NE excess likely merged carriage/rear - flagged. No generic generator, no photo textures.")
