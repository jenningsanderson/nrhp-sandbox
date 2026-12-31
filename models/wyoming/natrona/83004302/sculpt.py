#!/usr/bin/env python3
"""Midwest Oil Company Hotel, 136 E. 6th St., Casper (83004302).
Evidence read/seen: NPS nomination Section 7 + Photos (digitized Text+Photos,
fetched to shared Wyoming NPS cache 2026-12-30; photos viewed as contact sheet:
front, southeast, northeast, entry detail). Early-1920s (Garbutt & Weidner),
2-story red-brick rectangular hotel/clubhouse on full/raised basement, hipped
tile roof, boxed cornice with heavy brackets, regular double-hung fenestration
(1st 1/16, 2nd 8/1), terra-cotta floral-rosette window trim, elegant entry with
terra-cotta pilasters/egg-and-dart/mock pediment, single wood door with beveled
glass, two small semicircular windows flanking door, three larger semicircular
windows with terra-cotta flower boxes above entry. Front modelled on north
face (6th St side); footprint 22.3 x 14.0 m.
Match: top candidate exact-name 'Midwest Oil Company Hotel', point-in-footprint,
score 115. No footprintProblem. Anchor = footprint ring vertex-mean, never the
NRHP point. No arguments; writes candidate.gltf beside itself (= stage 3).
No generic generator, no photo textures. PENDING-JUDGE."""
FOOTPRINTS=[
 {'gersId': '165b0c7c-ed26-4e23-95ae-49e041b118bc', 'version': 2, 'outline': [[-106.3240019, 42.8448428], [-106.3242754, 42.8448428], [-106.3242754, 42.8447169], [-106.3240019, 42.8447169], [-106.3240019, 42.8448428]]},
]
import math, sys
from pathlib import Path
REF="83004302"; NAME="Midwest Oil Company Hotel"
GERS="165b0c7c-ed26-4e23-95ae-49e041b118bc"
ANG=0; EAVE=7.7; TOTAL=10.3
WALL=[0.52, 0.28, 0.22, 1]; ROOF=[0.45, 0.25, 0.18, 1]; ACCENT=[0.16,0.20,0.26,1]; TEXTURE="brick"
ANCHOR=(-106.32413865000001, 42.84477985)
WKB="01030000000100000005000000e1157772bc945ac06b2112cf236c45406e799bedc0945ac06b2112cf236c45406e799bedc0945ac073f0f1ae1f6c4540e1157772bc945ac073f0f1ae1f6c4540e1157772bc945ac06b2112cf236c4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# Footprint bounds local u east / v north (m about anchor)
X0,X1,Y0,Y1=-11.15,11.15,-6.99,6.99
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Stage 1 massing: raised-basement 2-story brick block, low hipped tile roof
    s.walls(X0,X1,Y0,Y1,0,7.7)
    s.roof_hip(X0,X1,Y0,Y1,7.7,10.3,5.4,over=0.85)
    s.chimney(7.5,-3.5,9.2,10.8,w=0.8,mat="accent")
    if stage<2: return s
    # Stage 2 openings/features. Front (north, Y1): 3 rect + 3 arch + 3 rect
    # upper; 3 rect + small arch + door + small arch + 3 rect lower (photos).
    front=((X0,Y1),(X1,Y1)); L=22.3
    def ft(u): return (u-X0)/L
    for u in (-9.0,-6.2,-3.4,3.4,6.2,9.0):
        s.win(front,ft(u),1.25,1.7,4.25); s.win(front,ft(u),1.25,5.0,6.95)
    for u in (-1.7,0.0,1.7):
        s.win(front,ft(u),1.15,4.85,7.15,"arch")
    for u in (-1.85,1.85):
        s.win(front,ft(u),0.75,2.35,3.75,"arch")
    s.win(front,0.5,1.25,1.05,3.55,"door")
    s.steps(((X0,Y1+0.15),(X1,Y1+0.15)),0.5,w=2.6,top=1.05,n=4)
    # Sides: 3 bays, both floors (northeast/southeast photos)
    east=((X1,Y0),(X1,Y1)); west=((X0,Y1),(X0,Y0))
    for seg in (east,west):
        for t in (0.2,0.5,0.8):
            s.win(seg,t,1.25,1.7,4.25); s.win(seg,t,1.25,5.0,6.95)
    # Rear (south, undocumented): regular 5-bay windows + service door, generic
    rear=((X1,Y0),(X0,Y0))
    for u in (-8.0,-4.0,4.0,8.0):
        s.win(rear,ft(-u),1.2,1.7,4.25); s.win(rear,ft(-u),1.2,5.0,6.95)
    s.win(rear,0.5,1.1,0.4,2.8,"door")
    # Basement windows front/sides
    for u in (-8.5,-5.0,5.0,8.5): s.win(front,ft(u),1.1,0.3,0.95)
    for seg in (east,west):
        for t in (0.3,0.7): s.win(seg,t,1.1,0.3,0.95)
    if stage<3: return s
    # Stage 3 materials/refinement: terra-cotta trim, brackets, entry surround
    s.band(X0,X1,Y0,Y1,0,1.05,mat="trim",off=0.09)          # light basement
    s.band(X0,X1,Y0,Y1,1.05,1.28,mat="trim",off=0.14)       # water table
    s.band(X0,X1,Y0,Y1,7.28,7.72,mat="trim",off=0.18)       # boxed cornice
    for seg,n in ((front,18),(((X0,Y0),(X1,Y0)),18),(east,11),(west,11)):
        a,b=seg; s.brackets(((a[0],a[1]+(0.55 if a[1]==Y1 else -0.55 if a[1]==Y0 else 0)),
                             (b[0],b[1]+(0.55 if b[1]==Y1 else -0.55 if b[1]==Y0 else 0))),7.35,n=n) if a[1]==b[1] else None
    # Entry: terra-cotta pilasters, entablature/mock pediment, lanterns, planters
    for u in (-1.05,1.05):
        s.box(u-0.28,u+0.28,Y1-0.02,Y1+0.22,1.05,3.95,"trim")
        s.box(u-0.13,u+0.13,Y1+0.22,Y1+0.42,2.75,3.3,"accent")  # lantern
    s.box(-1.55,1.55,Y1-0.02,Y1+0.3,3.95,4.3,"trim")
    s.box(-1.75,1.75,Y1-0.05,Y1+0.45,4.3,4.52,"trim")           # mock pediment cap
    for u in (-2.6,2.6): s.cyl(u,Y1+0.75,0.42,0.55,1.15,mat="trim")
    # Flower boxes under the three arched windows; rosette ticks at window heads
    for u in (-1.7,0.0,1.7): s.box(u-0.65,u+0.65,Y1,Y1+0.28,4.55,4.85,"trim")
    for u in (-9.0,-6.2,-3.4,3.4,6.2,9.0):
        s.box(u-0.72,u+0.72,Y1,Y1+0.1,4.25,4.48,"trim")
        s.box(u-0.72,u+0.72,Y1,Y1+0.1,6.95,7.18,"trim")
    for u in (X0+0.25,X1-0.25):  # corner terra-cotta strips
        s.box(u-0.25,u+0.25,Y1-0.02,Y1+0.1,1.28,7.28,"trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "2 stories on raised basement; eave 7.7 m, hipped tile ridge 10.3 m (Overture height 8.21 m between); photo proportion.")
if __name__=="__main__":
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,
        extras={"stage":3,"status":"pending-judge","heldReason":"pending-judge; exact-name point-in-footprint match; anchor unverified"}))
