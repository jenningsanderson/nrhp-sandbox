#!/usr/bin/env python3
"""MANUAL bespoke model: Glidden House, Bridger (87001236), 1906-07 Arts&Crafts.
Read inventory/Section 7 text + Photos PDF p.1 (caption p.2: looking north).
Evidence: 1-1/2 stories, basic cross-gable plan broken by shed-roof dormer
projections, hip roof composition shingles (inventory), front (east) porch
full length of east facade enclosed w/ T-111+ screens, original square porch
supports intact, uncoursed river-cobble foundation up to first-floor sills
around entire house + large exterior cobble chimney on SOUTH wall, aluminum
siding, front+rear entrances from south facade, cobble side walls flank
concrete steps supporting heavy square porch posts, double-hung windows
singly/pairs/triplets, upper sash many small lights (15-48), 1888sqft +
468 half-story + 468 enclosed porch. Flat-roof 3-bay garage NW noncontrib.
Photo p.1 looking north: south facade - west gable dormer paired windows,
triple window below, massive cobble chimney centre, shed dormer east of
chimney, steep main roof w/ east gable end (shingled), enclosed east porch
flat roof at right, cobble piers.
Footprint: Overture ML rectangle 17.43 E-W x 12.3m (214m2, incl. enclosed
porch); eave 4.64 / total 8.88 manifest adopted. No generator/photo texture."""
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
 {'gersId':'4e9566c7-d79d-4b53-b7f2-4d24e9cde438','version':4,
  'outline':[[-108.9071755,45.2963927],[-108.9071738,45.2962814],[-108.9069512,45.2962832],[-108.9069529,45.2963945],[-108.9071755,45.2963927]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "87001236", "4e9566c7-d79d-4b53-b7f2-4d24e9cde438"
EAVE, RIDGE = 4.64, 8.55

def build():
    pts,_ = footprint(GERS)  # approx rect x[-8.78,8.78] y[-6.25,6.25]
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    X0,X1,Y0,Y1 = min(xs),max(xs),min(ys),max(ys)
    MX1 = X1-2.55            # main block east wall; east strip = enclosed porch
    B = Builder(pts); g=B.g
    def block(x0,x1,y0,y1,h,mat="wall",h0=0):
        B.c=((x0+x1)/2,(y0+y1)/2); c=[[x0,y0],[x1,y0],[x1,y1],[x0,y1]]
        for i in range(4): B.wall(c[i],c[(i+1)%4],h,mat,h0)
        return c
    # main block: cobble base to sill level, aluminum siding above
    block(X0,MX1,Y0,Y1,1.55,mat="accent")              # river cobble (dark stone)
    block(X0,MX1,Y0,Y1,EAVE,mat="wall",h0=1.55)
    B.c=((X0+MX1)/2,0); c=[[X0,Y0],[MX1,Y0],[MX1,Y1],[X0,Y1]]
    for i in range(4): B.strip(c[i],c[(i+1)%4],1.45,1.68,"trim",0.09)
    # main steep roof: ridge E-W, east gable end, west hip slope (photo)
    ov=0.4; ry=0
    B.roof_quad("roof",([X0-ov,Y0-ov],EAVE),([MX1+ov,Y0-ov],EAVE),([MX1+ov,ry],RIDGE),([X0+2.6,ry],RIDGE))
    B.roof_quad("roof",([MX1+ov,Y1+ov],EAVE),([X0-ov,Y1+ov],EAVE),([X0+2.6,ry],RIDGE),([MX1+ov,ry],RIDGE))
    g.triangle("roof",P([X0-ov,Y1+ov],EAVE),P([X0-ov,Y0-ov],EAVE),P([X0+2.6,ry],RIDGE))  # west hip
    g.triangle("accent",P([MX1,Y0],EAVE),P([MX1,Y1],EAVE),P([MX1,ry],RIDGE))             # east shingled gable
    B.disc([MX1,Y0],[MX1,Y1],0.5,0.55,6.6,mat="trim",off=0.09)  # gable vent (inferred)
    # south gable dormer (west, photo): paired windows, own steep gable
    dx0,dx1 = X0+2.2, X0+5.6
    B.c=((dx0+dx1)/2,0)
    B.wall([dx0,Y0-0.05],[dx1,Y0-0.05],6.55,"wall",EAVE-0.6,0.03)
    B.wall([dx0,Y0-0.05],[dx0,-2.2],6.55,"wall",EAVE-0.6,0)
    B.wall([dx1,-2.2],[dx1,Y0-0.05],6.55,"wall",EAVE-0.6,0)
    B.gable(dx0,dx1,Y0-0.35,-1.9,6.55,7.85,axis="y",over=0.22)
    for t in (0.32,0.68):
        B.rect([dx0,Y0-0.05],[dx1,Y0-0.05],t,0.82,5.15,6.35,mullions=2)
    # south shed dormer east of chimney (photo) + north shed dormer (inferred)
    for (sx0,sx1,sy,sgn) in [(1.7,4.6,Y0+0.55,-1),(-3.4,-0.4,Y1-0.55,1)]:
        B.c=((sx0+sx1)/2,0)
        B.wall([sx0,sy],[sx1,sy],6.7,"wall",EAVE+0.4,0.03)
        B.roof_quad("roof",([sx0-0.25,sy+sgn*0.35],6.85),([sx1+0.25,sy+sgn*0.35],6.85),
                    ([sx1+0.25,sy-sgn*2.6],7.75),([sx0-0.25,sy-sgn*2.6],7.75))
        for t in (0.30,0.70):
            B.rect([sx0,sy],[sx1,sy],t,0.8,5.35,6.5,mullions=2)
    # massive exterior cobble chimney, south wall centre, tapered base
    B.box("accent",-0.35,0.75,Y0-0.9,Y0+0.15,0,8.95)
    B.box("accent",-0.75,1.15,Y0-1.15,Y0+0.15,0,2.2)          # battered base
    B.box("trim",-0.7,1.1,Y0-1.05,Y0+0.2,8.78,8.98)           # cap
    # south facade fenestration: triple west, pair/single east, south door+steps
    B.c=((X0+MX1)/2,0); sf=[[X0,Y0],[MX1,Y0]]
    for t in (0.13,0.205,0.28): B.rect(sf[0],sf[1],t,0.85,1.75,3.75,mullions=2)  # triplet, many-light upper
    B.rect(sf[0],sf[1],0.40,0.9,1.75,3.75,mullions=2)
    B.rect(sf[0],sf[1],0.72,0.9,1.75,3.75,mullions=2)
    B.door(sf[0],sf[1],0.885,w=0.98,h0=0.85,h1=3.15,transom=True)
    B.steps(sf[0],sf[1],0.885,w=1.7,top=0.85,n=4)
    for dx in (-1.05,1.05):  # cobble side walls flanking steps
        x = X0+(MX1-X0)*0.885+dx
        B.box("accent",x-0.22,x+0.22,Y0-1.7,Y0-0.1,0,1.15)
        B.column(x,Y0-1.45,1.15,3.35,r=0.14,square=True)      # heavy square porch post
    B.roof_quad("roof",([X0+(MX1-X0)*0.885-1.5,Y0-1.95],3.5),([X0+(MX1-X0)*0.885+1.5,Y0-1.95],3.5),
                ([X0+(MX1-X0)*0.885+1.5,Y0+0.1],3.95),([X0+(MX1-X0)*0.885-1.5,Y0+0.1],3.95))
    # north + west windows (pairs/singles, many-light upper sash)
    nf=[[MX1,Y1],[X0,Y1]]
    for t in (0.18,0.42,0.66,0.88): B.rect(nf[0],nf[1],t,0.92,1.75,3.75,mullions=2)
    wf=[[X0,Y1],[X0,Y0]]
    for t in (0.30,0.70): B.rect(wf[0],wf[1],t,0.92,1.75,3.75,mullions=2)
    B.door(sf[0],sf[1],0.035,w=0.9,h0=0.85,h1=3.05,transom=False)  # rear entrance also from south facade (text)
    # enclosed east front porch: T-111/screens, square supports, cobble piers, flat roof
    block(MX1,X1,Y0+0.3,Y1-0.3,3.45,mat="trim")
    B.box("roof",MX1-0.15,X1+0.3,Y0+0.05,Y1-0.05,3.45,3.72)   # flat porch roof
    B.c=((MX1+X1)/2,0); ef=[[X1,Y0+0.3],[X1,Y1-0.3]]
    for t in (0.14,0.32,0.50,0.68,0.86):                       # screen panels
        B.rect(ef[0],ef[1],t,1.55,1.15,2.85,mullions=1)
    for t in (0.05,0.23,0.41,0.59,0.77,0.95):                  # square supports + cobble piers
        y=(Y0+0.3)+(Y1-Y0-0.6)*t
        B.column(X1+0.05,y,0.85,3.45,r=0.15,square=True)
        B.box("accent",X1-0.28,X1+0.32,y-0.32,y+0.32,0,0.85)
    for sgn,yy in [(-1,Y0+0.3),(1,Y1-0.3)]:                    # porch side screens
        B.rect([MX1,yy],[X1,yy],0.5,1.6,1.15,2.85,mullions=1)
    B.steps(ef[0],ef[1],0.50,w=1.8,top=0.7,n=3)
    return B

if __name__ == "__main__":
    write_model(REF,"Glidden House",GERS,build(),
        wall=[0.83,0.81,0.75,1],roof=[0.36,0.34,0.32,1],accent=[0.42,0.38,0.34,1],
        eave=EAVE,total=8.98,texture="clapboard",
        note="Manual bespoke from inventory text + Photos p.1 viewed (looking north); render-vs-photo review. Overture footprint 17.43x12.3m, cobble base to sills + massive south cobble chimney, steep cross-gable/hip roof, south gable dormer + shed dormers, enclosed east porch w/ screens/square supports/cobble piers, many-light upper sash. No generic generator, no photo textures.")
