#!/usr/bin/env python3
"""Lehman-Tunnell Mansion, 618 Grand Ave., Laramie (82001829). Evidence
read/seen: NPS nomination Section 7 + addendum + Photos fetched to shared
Wyoming NPS cache 2026-12-30 (front elevation facing Grand Ave. with
round-head window, arched two-story porch and geometric gable detail; 7th
Street side with bowed bay, half-cone roof and braceleted chimney; rear
gable with shingle siding and open railed stoop; interior stair). 1891
Queen Anne, 2.5 stories, 43x27 ft rectangular plan, gable roof, rock-faced
stone foundation, brick with fish-scale shingle in gable ends and upper
porch, front half-porch 8.5x12 ft with balcony porch above, two-story bowed
wall on 7th Street side ending in half-cone roof, west dormer with half-cone
and art-glass window, regular double-hung windows with stone sills/lintels,
three tall thin chimneys with iron brace rods (two west ones cut down).
Match: named 'Lehman-Tunnell House' footprint 2726cc87 v2 (OpenStreetMap +
Microsoft ML, height 5.78 m) at 618 Grand Ave., 1.8 m from NRHP point; its
plain skewed rectangle (10.8x15.2 m envelope) fills the porch/bay notches
and exceeds the documented 43x27 ft (13.1x8.2 m) plan, i.e. wrong-shape.
The unnamed footprint west is the neighbouring house. Local frame u east /
v north; origin = footprint ring vertex-mean, never the NRHP point. No
arguments; writes rounds/stage-1..3.gltf and candidate.gltf (= stage 3,
byte-identical copy). No generic generator, no photo textures, no
Mapillary. Pending-judge, publishable false."""
FOOTPRINTS=[
 {'gersId': '2726cc87-f93a-452a-a525-d2019e1dcaad', 'version': 2, 'outline': [[-105.5886348, 41.3105101], [-105.5887455, 41.3105191], [-105.588764, 41.3103904], [-105.5886533, 41.3103815], [-105.5886348, 41.3105101]]},
]
import math, sys
from pathlib import Path
REF="82001829"; NAME="Lehman-Tunnell Mansion"
GERS="2726cc87-f93a-452a-a525-d2019e1dcaad"
ANG=0; EAVE=7.2; TOTAL=11.4
WALL=[0.42,0.20,0.15,1]; ROOF=[0.30,0.28,0.27,1]; ACCENT=[0.16,0.17,0.19,1]; TEXTURE="brick"
ANCHOR=(-105.5886994,41.310450275)
WKB="0103000000010000000500000066d24b31ac655ac0f24982cbbea74440b30a9b01ae655ac045a40117bfa74440fa43334fae655ac0067f64dfbaa74440ae0be47eac655ac047e4bb94baa7444066d24b31ac655ac0f24982cbbea74440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Documented 43x27 ft plan inside the footprint envelope: main block
# x -4.4..3.8 (8.2 m), y -6.2..7.0 (13.2 m); front (Grand Ave.) south,
# two-story porch on east half of front, bowed bay on east (7th St) side.
X0,X1,Y0,Y1=-4.4,3.8,-6.2,7.0

def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(-0.3,0.4)
    # Stage 1 massing: 2.5-story brick block, steep gable ridge N-S,
    # two-story front porch (east half), bowed east bay with half-cone.
    s.walls(X0,X1,Y0,Y1,0,EAVE)
    s.roof_gable(X0,X1,Y0,Y1,EAVE,10.6,axis="v",over=0.45)
    PF=-7.35 if stage>=5 else -7.7                      # porch front
    s.box(0.2,3.9,PF,-6.1,0,0.55,"trim")                # porch deck
    s.box(0.2,3.9,PF,-6.1,3.55,3.8,"trim")              # balcony floor
    if stage>=5:
        # Open two-story porch (photo 1): brick piers below, slim posts
        # above, arched spandrel bands, no solid infill.
        for x0,x1 in ((0.2,0.68),(3.42,3.9)):            # front piers
            s.box(x0,x1,PF,PF+0.48,0.55,3.55,"wall")
            s.box(x0+0.06,x1-0.06,PF+0.03,PF+0.42,3.8,6.7,"wall")
        s.box(3.42,3.9,-6.55,-6.1,0.55,3.55,"wall")      # east rear pier
        s.box(3.48,3.84,-6.52,-6.13,3.8,6.7,"wall")
        def arch_band(cx,cy,r,spring,face):
            # voussoir boxes along a semicircular arch + spandrel above
            for i in range(13):
                a=math.pi*i/12; u=cx+r*math.cos(a); h=spring+r*math.sin(a)
                if face=="S":
                    s.box(u-0.17,u+0.17,PF-0.02,PF+0.30,h-0.17,h+0.17,"wall")
                    s.box(u-0.09,u+0.09,PF-0.10,PF-0.02,h-0.09,h+0.09,"trim")
                else: s.box(3.60,3.92,u-0.17,u+0.17,h-0.17,h+0.17,"wall")
        arch_band(2.05,PF,1.37,2.05,"S")                 # lower front arch
        s.box(0.2,3.9,PF-0.02,PF+0.30,3.25,3.55,"wall")
        arch_band(2.05,PF,1.37,5.30,"S")                 # upper front arch
        s.box(0.2,3.9,PF-0.02,PF+0.30,6.45,6.7,"roof")   # fish-scale spandrel
        arch_band(-6.72,3.9,0.55,2.65,"E")               # east arches
        arch_band(-6.72,3.9,0.55,5.90,"E")
        s.box(3.60,3.92,-7.35,-6.1,3.25,3.55,"wall")
        s.box(3.60,3.92,-7.35,-6.1,6.45,6.7,"roof")
    else:
        s.walls(0.2,3.9,-7.7,-6.1,0.55,3.55,sides="ES")
        s.walls(0.2,3.9,-7.7,-6.1,3.8,6.7,sides="ES")
    s.roof_gable(0.2,3.9,PF,-6.1,6.7,8.3,axis="v",over=0.3)
    if stage>=5:
        # Shallow bowed wall (photo 2), 0.95 m proud, steep half-cone.
        bow=[(X1,0.15)]+[(X1+0.95*math.sin(math.pi*i/8),0.15+3.5*i/8)
                         for i in range(1,8)]+[(X1,3.65)]
        s.prism(bow,0,6.5,mat="wall")
        s.cone(X1,1.9,1.22,6.5,8.95,mat="roof",seg=14)
    else:
        s.cyl(3.8,1.9,1.65,0,6.5,mat="wall",seg=14)     # bowed bay
        s.cone(3.8,1.9,1.95,6.5,8.4,mat="roof",seg=14)  # half-cone roof
    if stage<2: return s
    # Stage 2 openings/features. Front (south): large round-head window
    # west half, paired windows above, porch arches both levels.
    s.win(((-3.6,Y0),(-1.2,Y0)),0.5,1.9,1.0,3.3,"arch")
    for u in (-3.1,-1.7):
        s.win(((u-0.45,Y0),(u+0.45,Y0)),0.5,0.85,4.3,6.5,"rect")
    if stage>=5:
        # Open porch: door/window on the house wall behind it, balcony
        # rail both faces, lower geometric balustrade (entry gap west),
        # two shallow steps pulled back toward the envelope.
        s.win(((0.9,Y0),(2.0,Y0)),0.5,1.05,0.55,3.1,"door")
        s.win(((2.5,Y0),(3.5,Y0)),0.5,0.95,1.1,3.1,"rect")
        s.win(((1.2,Y0),(3.2,Y0)),0.5,1.7,4.2,6.4,"rect")
        s.rail(((0.35,-7.28),(3.75,-7.28)),3.8,4.68,n=12)
        s.rail(((3.83,-7.28),(3.83,-6.2)),3.8,4.68,n=5)
        s.rail(((1.55,-7.28),(3.75,-7.28)),0.55,1.42,n=9)
        s.box(0.75,2.15,-7.85,-7.35,0,0.28,"trim")
        s.box(0.75,2.15,-7.62,-7.35,0.28,0.55,"trim")
    else:
        s.win(((0.5,-7.7),(3.6,-7.7)),0.5,2.2,0.7,3.35,"arch")
        s.win(((0.5,-7.7),(3.6,-7.7)),0.5,2.2,4.0,6.5,"arch")
        s.win(((3.9,-7.4),(3.9,-6.4)),0.5,0.85,0.8,3.2,"arch")
        s.win(((3.9,-7.4),(3.9,-6.4)),0.5,0.85,4.1,6.4,"arch")
        s.rail(((0.35,-7.65),(3.75,-7.65)),3.8,4.65,n=10)
        s.steps(((0.6,-7.7),(3.4,-7.7)),0.5,w=1.7,top=0.55,n=3)
    # East (7th St): bay windows both floors, windows north/south of bay.
    for h0,h1 in ((1.1,3.2),(4.3,6.3)):
        if stage>=5:  # three narrow windows following the shallow bow
            s.win(((4.62,0.95),(4.74,1.55)),0.5,0.55,h0,h1,"rect")
            s.win(((4.76,1.62),(4.76,2.18)),0.5,0.55,h0,h1,"rect")
            s.win(((4.74,2.25),(4.62,2.85)),0.5,0.55,h0,h1,"rect")
        else:
            s.win(((5.45,1.2),(5.45,2.6)),0.5,1.15,h0,h1,"rect")
        s.win(((X1,-4.6),(X1,-3.6)),0.5,0.9,h0,h1,"rect")
        s.win(((X1,4.6),(X1,5.6)),0.5,0.9,h0,h1,"rect")
    # West: regular windows, half-cone dormer with art-glass window.
    for v in (-4.2,-0.6,3.2,5.6):
        s.win(((X0,v+0.45),(X0,v-0.45)),0.5,0.85,1.15,3.25,"rect")
        s.win(((X0,v+0.45),(X0,v-0.45)),0.5,0.85,4.35,6.45,"rect")
    s.dormer(X0+0.9,1.2,"W",7.9,w=1.15,h=1.35,depth=1.5)
    s.cone(X0+0.35,1.2,0.95,9.25,10.35,mat="roof",seg=10)
    # Rear (north): gable windows with continuous lintel, stoop + shed.
    for u in (-2.6,-0.3,2.0):
        s.win(((u+0.45,Y1),(u-0.45,Y1)),0.5,0.85,4.35,6.45,"rect")
    s.win(((-0.9,Y1),(0.3,Y1)),0.5,1.0,7.7,9.3,"rect")
    s.win(((-1.2,Y1),(0.0,Y1)),0.5,1.05,0.75,2.95,"door")
    for u in (-3.2,2.2):
        s.win(((u+0.45,Y1),(u-0.45,Y1)),0.5,0.85,1.15,3.1,"rect")
    SD=0.85 if stage>=5 else 1.25                       # stoop depth
    s.box(-2.2,1.0,Y1,Y1+SD,0,0.7,"trim")
    s.roof_shed_v(-2.2,1.0,Y1,Y1+SD,3.35,2.95 if stage>=5 else 2.85,over=0.12 if stage>=5 else 0.18)
    s.rail(((-2.15,Y1+SD-0.05),(0.95,Y1+SD-0.05)),0.7,1.55,n=8)
    # Chimneys: tall west stack, braceleted 7th-St stack, cut-down rear.
    s.chimney(-4.75,-2.6,0,11.4,w=0.85,mat="wall")
    s.chimney(4.15,4.9,0,10.9,w=0.8,mat="wall")
    s.chimney(-3.6,6.2,7.0,8.6,w=0.7,mat="wall")
    if stage<3: return s
    # Stage 3 materials/refinement: stone foundation, stone sills/lintels,
    # fish-scale gable bands with geometric squares, chimney bracelets.
    s.band(X0,X1,Y0,Y1,0,0.85,mat="trim",off=0.07)
    s.band(X0,X1,Y0,Y1,3.62,3.82,mat="trim",off=0.06)
    s.band(X0,X1,Y0,Y1,6.95,7.2,mat="trim",off=0.08)
    for i,u in enumerate((-3.2,-2.1,-1.0,0.1,1.2,2.3)):  # front gable squares
        s.box(u-0.17,u+0.17,Y0-0.10,Y0+0.02,8.15,8.5,"trim")
        s.box(u+0.35-0.17,u+0.35+0.17,Y0-0.10,Y0+0.02,8.85,9.18,"trim")
    if stage<5:
        s.seg((X0,Y0),(X1,Y0),7.75,8.05,mat="trim",off=0.06)  # shingle band
        s.seg((X1,Y1),(X0,Y1),7.75,8.05,mat="trim",off=0.06)
        for z in (8.6,9.3,10.0):                          # chimney bracelets
            s.box(4.15-0.52,4.15+0.52,4.9-0.52,4.9+0.52,z,z+0.22,"trim")
    else:
        # Fish-scale shingle differentiated from brick: dark gable
        # triangle front (geometric squares already proud of it), light
        # shingle gable rear (photo 3), dark porch-gable triangle.
        s.B.g.triangle("roof",P(s.T(X0,Y0-0.05),7.2),P(s.T(X1,Y0-0.05),7.2),
                       P(s.T(-0.3,Y0-0.05),10.55))
        s.B.g.triangle("trim",P(s.T(X1,Y1+0.05),7.2),P(s.T(X0,Y1+0.05),7.2),
                       P(s.T(-0.3,Y1+0.05),10.55))
        s.B.g.triangle("roof",P(s.T(0.2,-7.40),6.7),P(s.T(3.9,-7.40),6.7),
                       P(s.T(2.05,-7.40),8.25))
        for i,u in enumerate((1.1,1.65,2.2,2.75)):        # porch gable squares
            s.box(u-0.11,u+0.11,-7.48,-7.38,7.05,7.27,"trim")
        # Thin dark brace rods + five thin coursing bands on the 7th
        # Street stack (text: five-bracelet coursing, iron brace rods).
        for z in (8.35,8.85,9.35,9.85,10.35):
            s.box(4.15-0.44,4.15+0.44,4.9-0.44,4.9+0.44,z,z+0.07,"accent")
        for dx,dy in ((-0.44,0),(0.44,0),(0,-0.44),(0,0.44)):
            s.box(4.15+dx-0.035,4.15+dx+0.035,4.9+dy-0.035,4.9+dy+0.035,
                  7.6,10.75,"accent")
        s.box(-4.75-0.5,-4.75+0.5,-2.6-0.5,-2.6+0.5,11.22,11.4,"trim")
    for u in (-3.1,-1.7):                                 # front sills
        s.box(u-0.55,u+0.55,Y0-0.16,Y0,4.12,4.3,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: eave 7.2 m, ridge 10.6 m, west chimney 11.4 m (Overture height 5.78 m reads low for 2.5 stories); rectangle footprint wrong-shape vs documented 43x27 ft plan with porch/bay (see README).")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            extras={"held":True,"heldReason":"footprint rectangle wrong-shape vs 43x27ft plan/porch/bay; pending-judge"}))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"heldReason":"footprint rectangle wrong-shape vs 43x27ft plan/porch/bay; pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"footprint rectangle wrong-shape vs 43x27ft plan/porch/bay; stage-5 judge fixes, pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
