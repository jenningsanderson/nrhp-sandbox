#!/usr/bin/env python3
"""Van Vleck House and Barn, 135 E. Broadway, Jackson (95001075).
Evidence read/seen: NPS nomination Section 7 continuation sheets and
photos (house north/NW/NE/SE/SW/south, barn NE/NW/west) in the shared
Wyoming NPS cache. House: small one-storey L-shaped log cabin, 36x60 ft
overall, peeled horizontal logs, brown stain, cement daubing between
logs, square-notched corners with cornerboards, asymmetrical facade
(two windows left of the four-panel wood front door with a window, one
right), 1/1 double-hung windows with plain moulding and lugsills,
covered front porch/deck across the entire front with 4-inch log
balusters, west deck, medium-pitch hip roof in brown asphalt shingles
(front hip intersected by rear hip), crown-moulded soffit, two scroll
metal ridge ornaments, two brick chimneys straddling the ridges. Barn:
42 yd behind the house at 130 E. Deloney, 29'9"x27'8", two-storey
wood-frame, narrow novelty siding painted barn red, steep gable roof
(wood shingles south, rolled asphalt north), rolling doors east/west,
man doors, 6/6 windows east/south, hinged hay-loft doors on all sides
except west, east hay window with pulley, small later windows south
and north, central brick ridge chimney.
Match: two footprints -- 9f5633d2 v1 named "Cafe Genevieve" (west log
house) and e4a5972f v3 unnamed (east log wing). No candidate is the
barn, so the barn is modelled at the nomination's relative position
(42 yd south) with NO GERS claimed, placement inferred/unverified --
that flag is kept. Stage-5 fix (independent stage-3 judge, mean 2.50):
the two parallel bars are joined into ONE documented L-shaped cabin
(front leg across the north, rear leg at the west, ~36x60 ft bounding
box inside the combined outlines) with a legible full-width covered
porch and asymmetrical facade, medium-pitch intersecting hips, smaller
chimneys, barn south 6/6 window + hay door on the wall (roof-slope
window glyph removed), stronger daubing/cornerboard/siding contrast.
Local frame u east / v north; origin = house footprint ring
vertex-mean, never NRHP point.
No arguments; writes candidate.gltf beside itself. No generic
generator, no photo textures, no Mapillary. Held, pending re-judge."""
FOOTPRINTS=[{'gersId': '9f5633d2-7a19-413b-ae1f-02b89bb69b87', 'version': 1, 'outline': [[-110.7601351, 43.4798209], [-110.7602445, 43.4798185], [-110.7602438, 43.4796989], [-110.7601358, 43.4796983], [-110.7601351, 43.4798209]]}, {'gersId': 'e4a5972f-b94d-4733-b259-f06cb75ca3a8', 'version': 3, 'outline': [[-110.7600741, 43.4798655], [-110.7600783, 43.4797195], [-110.7599952, 43.4797183], [-110.759991, 43.4798642], [-110.7600741, 43.4798655]]}]
import math, sys
from pathlib import Path
REF="95001075"; NAME="Van Vleck House and Barn"
GERS="9f5633d2-7a19-413b-ae1f-02b89bb69b87"
ANG=0; EAVE=3.3; TOTAL=9.0
WALL=[0.49,0.35,0.21,1]; ROOF=[0.31,0.24,0.18,1]; ACCENT=[0.63,0.23,0.15,1]; TEXTURE="clapboard"
ANCHOR=(-110.7601898, 43.4797591)
WKB="01030000000100000005000000abc2b00da6b05bc0f9b770c56abd4540b01d8cd8a7b05bc005c24eb16abd4540277f9cd5a7b05bc0aeb607c666bd45403461a010a6b05bc03139ffc066bd4540abc2b00da6b05bc0f9b770c56abd4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
BX,BY=2.0,-38.0  # barn centre: 42 yd behind (south of) the house,
# nomination relative position; NO Overture footprint/GERS (inferred)

def window(s,p,q,h0=1.12,h1=2.52,w=None):
    """1/1 double-hung window, dark sash, white moulding + lugsill."""
    L=math.hypot(q[0]-p[0],q[1]-p[1])
    s.win((p,q),0.5,w or L,h0,h1,"rect",mat="roof")
    s.seg(p,q,h0-0.14,h0-0.02,mat="trim",off=0.13)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    s.B.c=(4,0)
    # ONE L-shaped cabin, bounding box 18.3 x 11.0 m (60 x 36 ft):
    # front leg across the north, rear leg down the west side.
    s.walls(-4.4,13.9,2.4,6.9,0,EAVE)          # front leg
    s.walls(-4.4,2.6,-4.1,6.9,0,EAVE)          # rear leg (west)
    # Medium-pitch hips, front hip intersected by the rear hip.
    s.roof_hip(-4.4,13.9,2.4,6.9,EAVE,5.65,3.2,over=0.5)
    s.roof_hip(-4.4,2.6,-4.1,6.9,EAVE,5.65,3.2,over=0.5)
    # Covered front porch/deck across the entire facade + west deck.
    s.box(-4.7,14.2,6.9,8.75,0,0.38,"trim")
    s.roof_shed_v(-4.7,14.2,6.9,8.85,3.28,2.78,over=0.15)
    s.box(-7.6,-4.4,-2.0,8.75,0,0.38,"trim")
    for u in (-4.35,0.5,4.75,9.0,13.85):
        s.column(u,8.45,0.38,2.80,r=0.13,mat="wall")
    s.rail(((-4.55,8.58),(14.05,8.58)),0.38,1.02,n=44)
    s.rail(((-7.45,8.58),(-7.45,-1.85)),0.38,1.02,n=24)
    # Asymmetrical facade: two windows left of the door (east, as seen
    # from the street), one right; four-panel wood door with a window.
    s.seg((2.42,6.9),(3.58,6.9),0.30,2.62,mat="trim",off=0.05)
    s.seg((2.52,6.9),(3.48,6.9),0.38,2.52,mat="wall",off=0.09)
    s.seg((2.72,6.9),(3.28,6.9),1.78,2.34,mat="roof",off=0.13)  # door window
    for h in (0.85,1.55):
        s.seg((2.60,6.9),(3.40,6.9),h,h+0.07,mat="roof",off=0.13)
    window(s,(5.05,6.9),(5.95,6.9)); window(s,(7.35,6.9),(8.25,6.9))
    window(s,(-0.15,6.9),(0.75,6.9))
    window(s,(11.0,6.9),(11.9,6.9))
    # Other house windows: front-leg east end and south (notch) face,
    # rear-leg east/south/west faces; west side door (former window).
    s.B.c=(4.75,4.65)
    window(s,(13.9,4.2),(13.9,5.1))
    for u in (5.5,8.5,11.5): window(s,(u-0.45,2.4),(u+0.45,2.4))
    s.B.c=(-0.9,1.4)
    for v in (-2.6,0.2): window(s,(2.6,v-0.45),(2.6,v+0.45))
    s.B.c=(4,0)
    for u in (-3.0,-0.4,1.4): window(s,(u-0.45,-4.1),(u+0.45,-4.1))
    window(s,(-4.4,-2.8),(-4.4,-1.9))
    s.seg((-4.4,0.6),(-4.4,1.6),0.30,2.52,mat="trim",off=0.05)
    s.seg((-4.4,0.7),(-4.4,1.5),0.38,2.42,mat="wall",off=0.09)
    # Smaller brick chimneys straddling front and rear ridges; scroll
    # ridge ornaments.
    s.chimney(6.5,4.65,4.7,6.15,w=0.52,mat="accent")
    s.chimney(-0.9,0.4,4.7,6.15,w=0.52,mat="accent")
    for u,v in ((1.2,4.65),(-0.9,3.4)):
        s.cone(u,v,0.15,5.65,6.18,mat="accent",seg=6)
    # Cement daubing: pale bands between log courses on both legs;
    # cornerboards and crown-moulded soffit in pale trim.
    for (u0,u1,v0,v1) in ((-4.4,13.9,2.4,6.9),(-4.4,2.6,-4.1,6.9)):
        s.B.c=((u0+u1)/2,(v0+v1)/2)
        for k in range(1,10):
            h=EAVE*k/10
            s.band(u0,u1,v0,v1,h-0.04,h+0.04,mat="trim",off=0.04)
        s.band(u0,u1,v0,v1,EAVE-0.30,EAVE-0.02,mat="trim",off=0.13)
    s.B.c=(4,0)
    for u,v in ((-4.4,6.9),(13.9,6.9),(13.9,2.4),(2.6,2.4),(2.6,-4.1),(-4.4,-4.1)):
        s.box(u-0.15,u+0.15,v-0.15,v+0.15,0,EAVE,"trim")
    # Barn (inferred placement, no GERS): red novelty siding, steep
    # gable, ridge east-west so gable ends face east/west.
    s.B.c=(BX,BY)
    s.walls(BX-4.55,BX+4.55,BY-4.2,BY+4.2,0,5.6,mat="accent")
    s.roof_gable(BX-4.55,BX+4.55,BY-4.2,BY+4.2,5.6,9.0,axis="u",over=0.45,
                 mat="roof",gable="accent")
    for k in range(1,15):  # novelty-siding shadow lines on the red
        h=0.38*k
        if h<5.45: s.band(BX-4.55,BX+4.55,BY-4.2,BY+4.2,h,h+0.07,mat="roof",off=0.045)
    s.band(BX-4.55,BX+4.55,BY-4.2,BY+4.2,3.55,3.82,mat="trim",off=0.08)
    for u in (BX-4.55,BX+4.55):
        for v in (BY-4.2,BY+4.2):
            s.box(u-0.14,u+0.14,v-0.14,v+0.14,0,5.6,"trim")
    # Rolling doors east/west gable ends, X-braced, white-framed.
    for sgn in (1,-1):
        u=BX+sgn*4.55
        s.seg((u,BY-1.65),(u,BY+1.65),0.05,3.45,mat="trim",off=0.05)
        s.seg((u,BY-1.5),(u,BY+1.5),0.12,3.32,mat="roof",off=0.09)
        s.seg((u,BY-1.5),(u,BY+1.5),1.62,1.80,mat="trim",off=0.13)
        xo=u+sgn*0.22
        for p,ha,q,hb in (((xo,BY-1.45),0.2,(xo,BY+1.45),1.6),
                          ((xo,BY+1.45),0.2,(xo,BY-1.45),1.6),
                          ((xo,BY-1.45),1.85,(xo,BY+1.45),3.25),
                          ((xo,BY+1.45),1.85,(xo,BY-1.45),3.25)):
            s.B.g.quad("trim",P(T(p[0],p[1]),ha),P(T(p[0],p[1]),ha+0.24),
                       P(T(q[0],q[1]),hb+0.24),P(T(q[0],q[1]),hb))
    # Man doors east/west; hay-loft doors east/north/south ON THE WALL
    # (south/north below the eave, east in the gable); none west.
    s.seg((BX+4.55,BY+2.2),(BX+4.55,BY+3.1),0.05,2.25,mat="trim",off=0.06)
    s.seg((BX-4.55,BY-3.1),(BX-4.55,BY-2.2),0.05,2.25,mat="trim",off=0.06)
    s.seg((BX+4.55,BY-0.62),(BX+4.55,BY+0.62),5.95,7.45,mat="trim",off=0.06)
    s.seg((BX+4.55,BY-0.5),(BX+4.55,BY+0.5),6.08,7.32,mat="roof",off=0.10)
    for v in (BY-4.2,BY+4.2):
        s.seg((BX-0.62,v),(BX+0.62,v),3.85,5.38,mat="trim",off=0.06)
        s.seg((BX-0.5,v),(BX+0.5,v),3.98,5.25,mat="roof",off=0.10)
        s.seg((BX-0.5,v),(BX+0.5,v),4.55,4.68,mat="trim",off=0.14)
    # South 6/6 window + small later window; north small windows;
    # east 6/6 window, small hay window with pulley arm.
    def six(s,p,q):
        s.win((p,q),0.5,0.95,1.55,2.95,"rect",mat="roof")
        for h in (1.98,2.42):
            s.seg(p,q,h,h+0.06,mat="trim",off=0.14)
    six(s,(BX-2.9,BY-4.2),(BX-1.95,BY-4.2))
    window(s,(BX+2.2,BY-4.2),(BX+2.85,BY-4.2),h0=2.0,h1=2.72)
    window(s,(BX-2.6,BY+4.2),(BX-1.95,BY+4.2),h0=2.0,h1=2.72)
    window(s,(BX+2.2,BY+4.2),(BX+2.85,BY+4.2),h0=2.0,h1=2.72)
    six(s,(BX+4.55,BY-3.35),(BX+4.55,BY-2.4))
    window(s,(BX+4.55,BY-0.35),(BX+4.55,BY+0.35),h0=4.55,h1=5.35)
    s.box(BX+4.55,BX+5.05,BY-0.09,BY+0.09,5.55,5.80,"trim")  # hay pulley arm
    s.chimney(BX,BY,8.35,9.65,w=0.55,mat="accent")
    s.B.c=(4,0)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "House one-storey L-shaped log cabin 36x60 ft, eave 3.3 m, hip ridges 5.65 m; barn two-storey 29'9\"x27'8\", eave 5.6 m, ridge 9.0 m, at the nomination offset 42 yd south with no footprint/GERS (placement inferred/unverified); heights estimated from photos; stage-5 fix, pending re-judge.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"status":"pending-rejudge",
                "heldReason":"pending-rejudge after stage-5 fix; footprintProblem one-of-several; barn-no-footprint, placement inferred/unverified, no GERS claimed for barn"}))
