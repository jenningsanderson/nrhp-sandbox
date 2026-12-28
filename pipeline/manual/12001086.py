#!/usr/bin/env python3
"""MANUAL bespoke: John H. Huseby House (12001086), Helena. TEXT-ONLY:
Photos PDF fetch returned 'Not Authorized' placeholder PNG (1924 B), so no
photo viewpoint/colors; sculpted from nomination Section 7 alone, labeled.
Evidence: 1891 Second Empire, two-story brick (stretcher bond), stone
basement, north primary facade; entry offset NW under porch supporting
second-story balcony, 13-light fixed window west of entry, upper multi-light
door to balcony + double-hung west of it; east half three-sided bay basement
to top of 2nd story under small gable (leaded stained-glass transom center
1st, paired 1/1 center 2nd, single 1/1 laterals); modified saltbox roof,
long shallow pitch rear (south), short steep front (north) giving Mansard
appearance, copper shingles front, wood brackets/cornices, granite sills,
rowlock segmental arches; west 2 small 1/1 stair windows only, east 1 small
1/1 mid-2nd-story, flush interior chimneys E/W protruding 2 ft, E/W parapets
hiding slope, 30-ft roof; south sunroom (2002) across back.
Footprint OSM L 14.15x12.82m: main block taken x[-4.45,6.79] y[-3.67,6.16]
(11.24x9.83m, depth ~= 30-ft roof), south strip = sunroom; NW sliver
x[-7.36,-4.45] treated as merged neighbour (12 ft away per text) and left
empty; 2001 east garage excluded. ML height 3.72m rejected for 2 stories.
Plan x=east y=north; glTF [x,h,-y]. No photo textures, no generator."""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_nrhp_models as bm
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = Path(__file__).resolve().parents[2]
REF, GERS = "12001086", "38493b23-4cbe-466b-b57f-6ff81ed6bbc6"
EAVE, RIDGE = 6.1, 8.4

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    X0, X1, Y0, Y1 = -4.45, 6.79, -3.67, 6.16
    ref = [(X0+X1)/2, (Y0+Y1)/2]
    def walls(x0,x1,y0,y1,h0,h1,mat="wall"):
        r=[(x0+x1)/2,(y0+y1)/2]
        for a,b in [([x0,y0],[x1,y0]),([x1,y0],[x1,y1]),([x1,y1],[x0,y1]),([x0,y1],[x0,y0])]:
            B.wall(a,b,h1,mat,h0,0.0,r)
        return r
    def lintel(a,b,t,w,h,r):
        # segmental rowlock arch band above a rectangular sash
        o=[(-.5,h),(.5,h),(.5,h+.10)]
        for i in range(1,7):
            ang=math.pi*i/6; o.append((0.5*math.cos(ang),h+.10+0.16*math.sin(ang)))
        o.append((-.5,h+.10))
        B.poly_on_face(a,b,t,w+0.24,o,"trim",0.06,r)
    def win(a,b,t,w,h0,h1,r,mull=0):
        B.window(a,b,t,w,h0,h1,mullions=mull,ref=r); lintel(a,b,t,w,h1+0.05,r)

    walls(X0,X1,Y0,Y1,0,0.75,"roof")            # stone basement
    walls(X0,X1,Y0,Y1,0.75,EAVE)                # brick block
    north=([X0,Y1],[X1,Y1]); south=([X1,Y0],[X0,Y0])
    west=([X0,Y1],[X0,Y0]); east=([X1,Y0],[X1,Y1])
    # infilled basement windows/door, north (post-1935)
    for t in (0.18,0.55,0.85):
        B.rect(north[0],north[1],t,0.95,0.08,0.68,"trim",0.03,ref)
    # cornice + wood brackets, north eave
    B.strip(north[0],north[1],EAVE-0.30,EAVE,"trim",0.16,ref)
    for i in range(13):
        x=X0+0.5+i*0.88
        g.box("trim",[x,EAVE-0.42,-(Y1+0.14)],[0.16,0.34,0.30])
    # saltbox roof: steep copper front slope, long shallow rear slope
    g.quad("roof",P([X0-0.15,Y1+0.18],EAVE),P([X1+0.15,Y1+0.18],EAVE),
           P([X1+0.15,3.4],RIDGE),P([X0-0.15,3.4],RIDGE),u=5,v=2)
    g.quad("roof",P([X1+0.15,Y0-0.18],6.7),P([X0-0.15,Y0-0.18],6.7),
           P([X0-0.15,3.4],RIDGE),P([X1+0.15,3.4],RIDGE),u=5,v=3)
    # E/W parapets following roof profile, hiding slope
    for x in (X0,X1):
        prof=[([x,Y1],6.35),([x,3.4],8.55),([x,Y0],6.9),([x,Y0],EAVE),([x,Y1],EAVE)]
        for i in range(1,len(prof)-1):
            g.triangle("wall",P(prof[0][0],prof[0][1]),P(prof[i][0],prof[i][1]),
                       P(prof[i+1][0],prof[i+1][1]))
    # flush chimneys E/W protruding ~2 ft above parapet line
    for x in (X0-0.05,X1+0.05):
        for y,top in ((4.6,8.55),(-1.6,7.55)):
            g.box("wall",[x,top-0.7,-y],[0.5,1.4,0.85])
            g.box("trim",[x,top+0.05,-y],[0.7,0.16,1.1])

    # --- three-sided bay, east half of north front, to top of 2nd story
    bay=[([1.7,Y1],[2.6,7.05]),([2.6,7.05],[5.6,7.05]),([5.6,7.05],[6.5,Y1])]
    bref=[4.1,5.2]
    for a,b in bay:
        B.wall(a,b,0.75,"roof",0,0.0,bref); B.wall(a,b,EAVE,"wall",0.75,0.0,bref)
        B.strip(a,b,EAVE-0.28,EAVE,"trim",0.13,bref)
    win(bay[1][0],bay[1][1],0.5,1.7,1.15,2.75,bref,mull=1)      # centre 1st
    B.rect(bay[1][0],bay[1][1],0.5,1.7,2.82,3.22,"accent",0.09,bref)  # leaded transom
    for t in (0.32,0.68):
        win(bay[1][0],bay[1][1],t,0.85,3.95,5.65,bref)          # paired centre 2nd
    for a,b in (bay[0],bay[2]):
        win(a,b,0.5,0.72,1.2,2.85,bref); win(a,b,0.5,0.72,3.95,5.65,bref)
    # small gable over bay interrupting steep front slope
    g.triangle("wall",P([2.45,7.18],EAVE),P([5.75,7.18],EAVE),P([4.1,7.18],7.35))
    g.quad("roof",P([2.45,7.18],EAVE),P([4.1,7.18],7.35),P([4.1,4.6],7.9),P([2.2,4.6],6.6),u=2,v=2)
    g.quad("roof",P([4.1,7.18],7.35),P([5.75,7.18],EAVE),P([6.0,4.6],6.6),P([4.1,4.6],7.9),u=2,v=2)

    # --- two-story porch + balcony over entry (west-of-centre)
    PX0,PX1,PY = -1.9,1.3,7.95
    g.box("trim",[(PX0+PX1)/2,0.45,-(Y1+PY)/2],[PX1-PX0,0.9,PY-Y1])       # porch floor
    g.box("trim",[(PX0+PX1)/2,3.18,-(Y1+PY)/2],[PX1-PX0+0.2,0.18,PY-Y1+0.2])  # balcony slab
    for x in (PX0+0.18,PX1-0.18):
        B.column([x,PY-0.18],0.11,0.9,3.1,"trim")
        B.column([x,PY-0.18],0.10,3.27,5.95,"trim")
    for i in range(15):  # balcony balusters + rails
        x=PX0+0.25+i*(PX1-PX0-0.5)/14
        g.box("trim",[x,3.72,-(PY-0.05)],[0.06,0.9,0.06])
    g.box("trim",[(PX0+PX1)/2,4.2,-(PY-0.05)],[PX1-PX0,0.09,0.09])
    g.box("trim",[(PX0+PX1)/2,3.32,-(PY-0.05)],[PX1-PX0,0.09,0.09])
    # porch roof (hipped slab) above balcony
    g.quad("roof",P([PX0-0.25,PY+0.2],5.95),P([PX1+0.25,PY+0.2],5.95),
           P([PX1-0.3,Y1-0.1],6.55),P([PX0+0.3,Y1-0.1],6.55),u=3,v=1)
    g.triangle("roof",P([PX1+0.25,PY+0.2],5.95),P([PX1+0.25,Y1],5.95),P([PX1-0.3,Y1-0.1],6.55))
    g.triangle("roof",P([PX0-0.25,Y1],5.95),P([PX0-0.25,PY+0.2],5.95),P([PX0+0.3,Y1-0.1],6.55))
    B.steps(north[0],north[1],0.37,w=1.6,top=0.9,nsteps=4,ref=ref)

    # north fenestration: entry + transom, 13-light fixed west, upper door+window
    B.door(north[0],north[1],0.37,w=1.05,h0=0.9,h1=3.0,ref=ref,transom_h=0.45)
    win(north[0],north[1],0.105,1.25,1.15,2.95,ref,mull=3)     # 13-light fixed
    B.door(north[0],north[1],0.37,w=1.0,h0=3.27,h1=5.45,ref=ref,transom_h=0.4)
    win(north[0],north[1],0.16,0.9,3.95,5.65,ref)               # west of upper door
    # sparse side elevations per text
    win(west[0],west[1],0.62,0.75,1.0,2.15,ref)                 # basement-stair
    win(west[0],west[1],0.40,0.75,3.5,4.7,ref)                  # 2nd-floor stair
    win(east[0],east[1],0.52,0.75,4.0,5.2,ref)                  # sole east window
    # south main windows above sunroom
    for t in (0.25,0.72):
        win(south[0],south[1],t,0.95,3.95,5.65,ref)

    # --- 2002 sunroom across south back (footprint south strip)
    rS=walls(X0,X1,-6.66,Y0,0,2.85)
    g.quad("roof",P([X1+0.15,-6.85],2.85),P([X0-0.15,-6.85],2.85),
           P([X0-0.15,Y0+0.1],3.35),P([X1+0.15,Y0+0.1],3.35),u=4,v=1)
    for t in (0.14,0.32,0.50,0.68,0.86):
        B.window([X0,-6.66],[X1,-6.66],t,1.6,0.75,2.5,mullions=1,ref=rS)
    B.window([X1,-6.66],[X1,Y0],0.5,1.7,0.75,2.5,mullions=1,ref=rS)
    B.door([X0,-6.66],[X0,Y0],0.5,w=0.95,h0=0.15,h1=2.35,ref=rS)
    return B

def main():
    B=build()
    bm.facade_texture=plain_texture("brick"); bm.OUT=ROOT/"public/models/montana"
    model={"slug":REF,"name":"Huseby, John H,. House","nrhpRef":REF,"buildingId":GERS,
      "photoTitle":"","photoCredit":"NRHP nomination text only (Photos PDF not authorized)",
      "photoPage":"","photoPdfPage":1,
      "wallColor":[0.55,0.30,0.22,1],"roofColor":[0.36,0.44,0.38,1],
      "accentColor":[0.16,0.20,0.24,1],"eaveHeightM":EAVE,"totalHeightM":8.62,
      "heightNote":"Manual TEXT-ONLY model (Photos PDF 'Not Authorized' placeholder); 2-story eave 6.1m/saltbox ridge 8.4m inferred, ML 3.72m rejected; NW footprint sliver = merged neighbour excluded."}
    print(bm.write_gltf(model,B.g,b""))

if __name__=="__main__":
    main()
