#!/usr/bin/env python3
"""Norris Museum / Norris Comfort Station, Yellowstone NP (83003362).
Evidence read/seen: NPS nomination Section 7 + Photos (5 photos, 1981:
museum south/breezeway entrance with stone buttresses and log outlookers,
west end casement + curved-hinge door on rubblestone, back breezeway log
truss, log comfort station), fetched cache-first to shared Wyoming NPS
cache 2026-12-30. Museum 1929 Herbert Maier: ~94 x 20 ft E-W rectangular,
22 ft wide x 20 ft tall central foyer/breezeway framing geyser-basin view,
jerkinhead foyer roof, hip wing roofs, exposed log rafters, buttressed
rubblestone foundation 1/3 up wall, sill logs, frame walls wood-shingle
siding, wood casement/plate glass, north masonry view platform/terrace.
Comfort station c.1930s: 382 sq ft one-story two-room horizontal-log,
rubblestone foundation, gable cedar-shingle roof, extended log rafters.
Match: all candidates score 0 (NRHP point ~225-262 m off), but extract
search gives exact-name 'Norris Geyser Basin Museum' 473b17cc v1,
29.8 m E-W (=94 ft) at south edge of Norris Geyser Basin / Grand Loop Rd,
plus small rotated log-size footprint 204ca731 v1 (51 m2) ~38 m SE,
consistent with comfort-station position in verbal boundary (SE of museum)
and 382 sq ft allowing roof overhang. Both modelled; comfort identity
inferred by position/size, not name (HABS lists the restrooms southeast
of the museum, corroborating position, but the footprint is unnamed):
footprintProblem: unsure-match (single value; museum exact-name firm,
comfort station provisional). Stage 5 fix round (judge mean 3.20 HELD):
true jerkinhead foyer roof, breezeway log truss (tie/king post/braces/
top chords, per nomination + back-entrance photo), extended log rafters
on foyer/wing/comfort eaves, comfort walls shrunk to documented 382 sq ft
inside its 51 m2 outline (roof keeps outline = overhang), west-end
curved-strap hinge detail. Anchor = museum footprint ring vertex-mean,
never NRHP point. No arguments; writes candidate.gltf (=stage 5) +
rounds/stage-5.gltf; rounds/stage-1..3.gltf preserved unchanged.
No generic generator, no photo textures, no Mapillary.
PENDING-REJUDGE, publishable false."""
FOOTPRINTS=[
 {'gersId': '473b17cc-ab38-4231-869c-d6055b9737a9', 'version': 1, 'outline': [[-110.7037582, 44.7265772], [-110.7037582, 44.7265693], [-110.7037602, 44.7264983], [-110.7036962, 44.7264974], [-110.7036972, 44.7264757], [-110.7035592, 44.7264737], [-110.7035582, 44.7264946], [-110.7033842, 44.7264921], [-110.7033822, 44.7265451], [-110.7035622, 44.7265477], [-110.7035612, 44.7265744], [-110.7037582, 44.7265772]]},
 {'gersId': '204ca731-0dec-4748-baa9-179c3e3ca43a', 'version': 1, 'outline': [[-110.7032052, 44.7262526], [-110.7032452, 44.7262069], [-110.7031542, 44.7261668], [-110.7031142, 44.7262126], [-110.7032052, 44.7262526]]},
]
import math, sys
from pathlib import Path
REF="83003362"; NAME="Norris Museum/Norris Comfort Station"
GERS="473b17cc-ab38-4231-869c-d6055b9737a9"
ANG=0; EAVE=3.4; TOTAL=6.1
WALL=[0.42,0.33,0.24,1]; ROOF=[0.34,0.29,0.24,1]; ACCENT=[0.18,0.20,0.22,1]; TEXTURE="clapboard"
ANCHOR=(-110.703607,44.7265223)
WKB="0103000000010000000c000000ad52d55f0aad5bc07702507b005d4640ad52d55f0aad5bc089e30a39005d46407ece38680aad5bc0c08c73e5fd5c46407254c95b09ad5bc084d0e6ddfd5c46405a12fb5f09ad5bc05b6bde27fd5c464032b32a1d07ad5bc0ba731717fd5c46404af5f81807ad5bc03ddc69c6fd5c46407be1293f04ad5bc0b42671b1fd5c4640aa65c63604ad5bc0d7c8096eff5c4640eaecbf2907ad5bc0f43dd983ff5c4640022f8e2507ad5bc02f0ed363005d4640ad52d55f0aad5bc07702507b005d4640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Museum local: wings x -12..17.8, y -3.3..2.8; foyer x -3.4..3.4 through
# N-S to y -5.2..5.9 (footprint north bump / south step), 20 ft tall.
# Comfort station centre ~38 m SE, rotated rectangle from its outline.
COMFORT=[(31.7,-29.8),(28.5,-34.8),(35.7,-39.3),(38.9,-34.3)]
_cc=(sum(q[0] for q in COMFORT)/4,sum(q[1] for q in COMFORT)/4)
# Stage 5: comfort walls at documented 382 sq ft (35.5 m2) inside the
# 51.0 m2 outline: linear scale sqrt(35.5/50.4)=0.84 about its centroid.
COMFORT5=[(_cc[0]+(q[0]-_cc[0])*0.84,_cc[1]+(q[1]-_cc[1])*0.84) for q in COMFORT]
def _beam(s,x1,z1,x2,z2,y,w=0.30,thick=0.30,mat="wall"):
    # Hand-specified log beam in a constant-y plane (breezeway truss).
    dx,dz=x2-x1,z2-z1; L=math.hypot(dx,dz) or 1; px,pz=-dz/L*w/2,dx/L*w/2
    c=[(x1+px,z1+pz),(x2+px,z2+pz),(x2-px,z2-pz),(x1-px,z1-pz)]
    for yy in (y-thick/2,y+thick/2):
        pts=[P(s.T(x,yy),z) for x,z in c]
        s.B.g.quad(mat,pts[0],pts[1],pts[2],pts[3])
    for i in range(4):
        a,b=c[i],c[(i+1)%4]
        s.B.g.quad(mat,P(s.T(a[0],y-thick/2),a[1]),P(s.T(b[0],y-thick/2),b[1]),
                   P(s.T(b[0],y+thick/2),b[1]),P(s.T(a[0],y+thick/2),a[1]))
def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Stage 1 massing: west/east hip-roof wings + tall central foyer
    s.walls(-12,-3.4,-3.3,2.8,0,EAVE); s.roof_hip(-12,-3.4,-3.3,2.8,EAVE,5.0,inset=2.6,over=0.7)
    s.walls(3.4,17.8,-3.3,2.8,0,EAVE); s.roof_hip(3.4,17.8,-3.3,2.8,EAVE,5.0,inset=2.6,over=0.7)
    s.walls(-3.4,3.4,-5.2,5.9,0,4.4)
    if stage>=5:
        # True jerkinhead: E/W slopes to a shortened N-S ridge, truncated
        # vertical gablets S/N, small clip plane + filler triangles.
        for sgn,ye,yr in ((-1,-6.0,-4.4),(1,6.7,5.1)):
            s.B.g.quad("wall",P(s.T(-4.2,ye),4.4),P(s.T(4.2,ye),4.4),
                       P(s.T(1.4,ye),5.6),P(s.T(-1.4,ye),5.6))       # gablet
            s.B.g.triangle("roof",P(s.T(-1.4,ye),5.6),P(s.T(1.4,ye),5.6),
                           P(s.T(0,yr),TOTAL))                        # clip
            for sx in (-1,1):
                s.B.g.triangle("roof",P(s.T(sx*4.2,ye),4.4),
                               P(s.T(sx*1.4,ye),5.6),P(s.T(0,yr),TOTAL))
        s.B.roof_quad("roof",(s.T(4.2,-6.0),4.4),(s.T(4.2,6.7),4.4),
                      (s.T(0,5.1),TOTAL),(s.T(0,-4.4),TOTAL))         # E slope
        s.B.roof_quad("roof",(s.T(-4.2,6.7),4.4),(s.T(-4.2,-6.0),4.4),
                      (s.T(0,-4.4),TOTAL),(s.T(0,5.1),TOTAL))         # W slope
        s.box(-0.22,0.22,-4.5,5.2,TOTAL-0.12,TOTAL+0.10,"wall")       # ridge log
    else:
        s.roof_hip(-3.4,3.4,-5.2,5.9,4.4,TOTAL,inset=3.2,over=0.8)  # jerkinhead-like
    # Comfort station: rotated log prism + gable roof along long diagonal.
    # Stage 5 walls shrunk to 382 sq ft; roof keeps the outline (overhang).
    CW=COMFORT5 if stage>=5 else COMFORT
    s.prism(CW,0,2.7,mat="wall")
    a,b,c,d=COMFORT
    r1=((a[0]+d[0])/2,(a[1]+d[1])/2); r2=((b[0]+c[0])/2,(b[1]+c[1])/2)
    s.B.roof_quad("roof",(s.T(*a),2.7),(s.T(*b),2.7),(s.T(*r2),4.1),(s.T(*r1),4.1))
    s.B.roof_quad("roof",(s.T(*c),2.7),(s.T(*d),2.7),(s.T(*r1),4.1),(s.T(*r2),4.1))
    ga,gb,gc,gd=CW
    s.B.g.triangle("wall",P(s.T(*ga),2.7),P(s.T(*gd),2.7),P(s.T(*r1),4.1))
    s.B.g.triangle("wall",P(s.T(*gc),2.7),P(s.T(*gb),2.7),P(s.T(*r2),4.1))
    if stage<2: return s
    # Stage 2 openings/features: breezeway dark openings N+S, stone buttresses
    s.win(((-3.4,-5.2),(3.4,-5.2)),0.5,4.6,0.1,4.1,"rect")
    s.win(((3.4,5.9),(-3.4,5.9)),0.5,4.6,0.1,4.1,"rect")
    for x in (-3.9,3.9):
        for y in (-5.2,5.9):
            s.box(x-0.55,x+0.55,y-0.55,y+0.55,0,2.6,"trim")       # rubblestone buttress
            s.box(x-0.4,x+0.4,y-0.4,y+0.4,2.6,3.6,"trim")
            s.cyl(x,y,0.22,3.9,4.5,mat="wall")                     # log outlooker ends
    # Wing casements south + north, west-end door/window (photo 3)
    south_w=((-12,-3.3),(-3.4,-3.3)); south_e=((3.4,-3.3),(17.8,-3.3))
    north_w=((-3.4,2.8),(-12,2.8)); north_e=((17.8,2.8),(3.4,2.8))
    for seg in (south_w,north_w):
        for t in (0.3,0.7): s.win(seg,t,1.5,1.25,2.75)
    for seg in (south_e,north_e):
        for t in (0.2,0.5,0.8): s.win(seg,t,1.5,1.25,2.75)
    west=((-12,2.8),(-12,-3.3)); east=((17.8,-3.3),(17.8,2.8))
    s.win(west,0.62,1.1,0.35,2.55,"door"); s.win(west,0.25,1.4,1.25,2.75)
    s.win(east,0.5,1.4,1.25,2.75)
    # North view terrace/platform + south entrance slab
    s.box(-3.2,3.2,5.9,8.2,0,0.55,"trim")
    s.box(-3.2,3.2,-7.4,-5.2,0,0.3,"trim")
    # Comfort station doors/windows on long sides
    s.win((CW[0],CW[1]),0.3,0.95,0.2,2.3,"door")
    s.win((CW[0],CW[1]),0.72,0.85,1.15,2.15)
    s.win((CW[2],CW[3]),0.3,0.95,0.2,2.3,"door")
    s.win((CW[2],CW[3]),0.72,0.85,1.15,2.15)
    if stage>=5:
        # Breezeway log trusses S + N (nomination: large logs as rafters,
        # purlins, king posts; photo 4 back-entrance truss): tie beam,
        # top chords, king + queen posts, diagonal braces, log posts
        # framing the open view slot (not glazed shut).
        for y in (-6.18,6.88):  # outboard of gablets, reads in render
            _beam(s,-3.5,4.28,3.5,4.28,y,w=0.34)
            _beam(s,-3.5,4.42,0,5.88,y,w=0.30); _beam(s,3.5,4.42,0,5.88,y,w=0.30)
            _beam(s,0,4.42,0,5.80,y,w=0.30)
            for x in (-1.75,1.75): _beam(s,x,4.42,x,5.08,y,w=0.22)
            _beam(s,-2.6,4.42,-0.25,5.25,y,w=0.20); _beam(s,2.6,4.42,0.25,5.25,y,w=0.20)
            for x in (-3.25,3.25): s.cyl(x,y,0.24,0.3,4.28,mat="wall")
        # Purlin log ends through both gablets + foyer eave rafter tails.
        for y0,y1 in ((-6.45,-5.75),(6.45,7.15)):
            for x,z in ((-2.6,4.95),(0,5.75),(2.6,4.95)):
                s.box(x-0.16,x+0.16,y0,y1,z-0.16,z+0.16,"wall")
        for yy in range(-5,7,2):
            s.box(4.0,4.85,yy-0.11,yy+0.11,4.12,4.38,"wall")
            s.box(-4.85,-4.0,yy-0.11,yy+0.11,4.12,4.38,"wall")
        # West-end door curved wrought-iron strap hinges (photo 3).
        for z in (0.65,1.45,2.25):
            s.box(-12.20,-12.03,-1.62,-0.62,z,z+0.13,"accent")
            s.box(-12.20,-12.03,-0.72,-0.58,z-0.28,z+0.13,"accent")  # curved drop
        # Comfort station extended log rafters: tails past both long
        # eaves + purlin ends at both gables (nomination).
        for p,q in ((COMFORT[0],COMFORT[1]),(COMFORT[3],COMFORT[2])):
            mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2
            nx,ny=mx-_cc[0],my-_cc[1]; nl=math.hypot(nx,ny); nx,ny=nx/nl,ny/nl
            for i in range(7):
                tt=0.08+0.84*i/6
                x,y=p[0]+(q[0]-p[0])*tt+nx*0.14,p[1]+(q[1]-p[1])*tt+ny*0.14
                s.box(x-0.13,x+0.13,y-0.13,y+0.13,2.48,2.76,"wall")
        for rx,ry in (r1,r2):
            dx,dy=rx-_cc[0],ry-_cc[1]; dl=math.hypot(dx,dy)
            x,y=rx+dx/dl*0.18,ry+dy/dl*0.18
            s.box(x-0.15,x+0.15,y-0.15,y+0.15,3.92,4.22,"wall")      # ridge purlin end
    if stage<3: return s
    # Stage 3 materials: rubblestone foundation 1/3 wall, sill-log band,
    # shingle-course bands, exposed rafter tails, log courses on comfort
    for rect in ((-12,-3.4,-3.3,2.8),(3.4,17.8,-3.3,2.8),(-3.4,3.4,-5.2,5.9)):
        s.band(rect[0],rect[1],rect[2],rect[3],0,1.15,mat="trim",off=0.14)
        s.band(rect[0],rect[1],rect[2],rect[3],1.15,1.38,mat="accent",off=0.1)
        s.band(rect[0],rect[1],rect[2],rect[3],3.15,3.4,mat="accent",off=0.18)
    for x in range(-11,18,2):
        if -4 < x < 4: continue
        s.box(x-0.09,x+0.09,-4.05,-3.3,3.05,3.3,"wall")  # rafter tails S
        s.box(x-0.09,x+0.09,2.8,3.55,3.05,3.3,"wall")    # rafter tails N
    for z in (0.5,1.0,1.5,2.0,2.45):
        s.prism(CW,z,z+0.09,mat="accent")
    s.prism(CW,0,0.4,mat="trim")
    if stage>=5:
        # Proud horizontal log courses + corner log-end stacks, comfort.
        for z in (0.28,0.72,1.16,1.60,2.04,2.42):
            band=[(_cc[0]+(q[0]-_cc[0])*1.025,_cc[1]+(q[1]-_cc[1])*1.025) for q in CW]
            s.prism(band,z,z+0.10,mat="accent")
        for q in CW:
            for z in (0.45,1.25,2.05):
                s.box(q[0]-0.15,q[0]+0.15,q[1]-0.15,q[1]+0.15,z,z+0.30,"wall")
        # Denser, larger wing rafter tails (exposed large log rafters).
        for x in range(-11,18):
            if -4 < x < 4: continue
            s.box(x-0.12,x+0.12,-4.18,-3.3,3.02,3.32,"wall")
            s.box(x-0.12,x+0.12,2.8,3.68,3.02,3.32,"wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Museum documented 94x20 ft, foyer 22 ft wide x 20 ft (6.1 m) tall, jerkinhead roof + log truss (stage 5); wing eave 3.4 m photo-estimated; comfort station walls at documented 382 sq ft inside provisional SE footprint, roof to outline.")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"unsure-match","status":"pending-rejudge",
                "heldReason":"stage-5 fix pending independent re-judge; judge stage3 mean 3.20 HELD; museum exact-name firm, comfort-station footprint provisional/positional (HABS: restrooms SE of museum) so footprintProblem unsure-match; comfort walls shrunk to documented 382 sq ft inside 51 m2 outline; NRHP point 225m+ off; anchor unverified"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
