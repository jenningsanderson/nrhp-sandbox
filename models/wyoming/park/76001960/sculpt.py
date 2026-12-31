#!/usr/bin/env python3
"""Stock Center, 836 Sheridan Ave., Cody (76001960).
Evidence read/seen: NPS nomination Section 7 + Photos (single photo, view
looking SW: one-story rambling lodgepole-pine log ranch-house, gabled log
east end with small windows, lower porch/log wing to the west, stone porch
piers, totem/flagpole in lawn), fetched cache-first to shared Wyoming NPS
cache 2026-12-30. Built 1927 as original Buffalo Bill Museum, patterned on
TE Ranch house; overall about 50 x 70 ft leaving out irregular angles;
entrance/lobby + six exhibit rooms; later rear log barn/wagon shed/
bunkhouse + board-fence courtyard are non-historic additions. Now Cody
Visitor Center / Chamber / Cody Country Art League at 836 Sheridan.
Match: top candidate a2a54d5f 'Visitor Center Cody' v3, score 51, 5.2 m,
744.9 m2 L-outline = north main rectangle (also duplicated as bd4bb5e8
'Cody Arts', 344 m2, ~17x20 m, close to documented 50x70 ft) plus south
rear wing/additions. Identity firm by occupant names + address; outline
merged with rear additions, footprintProblem: too-big (single value).
Model subdivides: tall main log block north (Sheridan front), lower south
rear wing. Anchor = footprint ring vertex-mean, never NRHP point.
No arguments; writes candidate.gltf (=stage 3) + rounds/stage-1..3.gltf.
No generic generator, no photo textures, no Mapillary. PENDING-JUDGE (stage 3); stage 5 fix below, pending-rejudge."""
FOOTPRINTS=[
 {'gersId': 'a2a54d5f-62e5-4211-a3c7-f473a4192977', 'version': 3, 'outline': [[-109.070525, 44.5256219], [-109.0707407, 44.5256204], [-109.0707383, 44.5254402], [-109.0705225, 44.5254417], [-109.0705207, 44.5253086], [-109.0703728, 44.5253108], [-109.0703821, 44.5256206], [-109.070525, 44.5256219]]},
]
import math, sys
from pathlib import Path
REF="76001960"; NAME="Stock Center"
GERS="a2a54d5f-62e5-4211-a3c7-f473a4192977"
ANG=0; EAVE=3.6; TOTAL=5.6
WALL=[0.38,0.27,0.18,1]; ROOF=[0.30,0.26,0.22,1]; ACCENT=[0.16,0.18,0.20,1]; TEXTURE="clapboard"
ANCHOR=(-109.0705432,44.5254806)
WKB="010300000001000000080000003a234a7b83445bc0db47139447434640c13f000487445bc0230e7e8747434640c744eff986445bc07980dd9f4143464075c8cd7083445bc032ba72ac414346403a0c416983445bc05ea7ec4f3d434640caa1eafc80445bc0281e61623d434640536eec2381445bc04d8d2b89474346403a234a7b83445bc0db47139447434640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Local u east / v north. Main block = north rectangle of L; rear wing south.
MX0,MX1,MY0,MY1=-15.6,12.9,-4.4,15.5
WX0,WX1,WY0,WY1=1.7,13.4,-18.9,-4.4
def build_legacy(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Stage 1 massing: main one-story log block, gable ridge E-W; rear wing
    s.walls(MX0,MX1,MY0,MY1,0,EAVE)
    s.roof_gable(MX0,MX1,MY0,MY1,EAVE,TOTAL,axis="u",over=0.55)
    s.walls(WX0,WX1,WY0,WY1,0,3.1)
    s.roof_gable(WX0,WX1,WY0,WY1,3.1,4.7,axis="v",over=0.45)
    s.chimney(-6,5.5,4.6,6.3,w=0.8,mat="accent")
    s.chimney(7.5,-11,3.9,5.3,w=0.7,mat="accent")
    if stage<2: return s
    # Stage 2 openings: north Sheridan front entry + regular log windows
    north=((MX0,MY1),(MX1,MY1)); south=((MX1,MY0),(MX0,MY0))
    east=((MX1,MY0),(MX1,MY1)); west=((MX0,MY1),(MX0,MY0))
    s.win(north,0.5,1.5,0.2,2.6,"door")
    for t in (0.12,0.28,0.38,0.62,0.72,0.88):
        s.win(north,t,1.15,1.05,2.55)
    for t in (0.18,0.42,0.66,0.88):
        s.win(south,t,1.1,1.05,2.5)
    # Gable ends: small paired windows (photo east end)
    for seg in (east,west):
        for t in (0.32,0.55,0.78): s.win(seg,t,1.0,1.05,2.5)
        s.win(seg,0.55,0.8,3.9,4.9)
    # Rear wing windows/door
    we=((WX1,WY0),(WX1,WY1)); ww=((WX0,WY1),(WX0,WY0)); ws=((WX0,WY0),(WX1,WY0))
    for t in (0.25,0.55,0.85): s.win(we,t,1.0,1.0,2.4)
    for t in (0.3,0.7): s.win(ww,t,1.0,1.0,2.4)
    s.win(ws,0.5,1.1,0.15,2.45,"door")
    # North porch: slab roof on log posts + stone piers (photo)
    s.box(-5.5,2.5,MY1,MY1+2.4,2.95,3.2,"roof")
    for u in (-5.2,-1.5,2.2):
        s.column(u,MY1+2.15,0.55,2.95,r=0.14,mat="wall")
        s.box(u-0.32,u+0.32,MY1+1.83,MY1+2.47,0,0.55,"trim")
    s.steps(((MX0,MY1+2.55),(MX1,MY1+2.55)),0.45,w=2.4,top=0.3,n=2)
    if stage<3: return s
    # Stage 3 materials: horizontal log courses (dark bands), stone foundation,
    # exposed log ends at corners, eave shadow band
    for z in (0.55,1.05,1.55,2.05,2.55,3.05):
        s.band(MX0,MX1,MY0,MY1,z,z+0.09,mat="accent",off=0.05)
    for z in (0.55,1.05,1.55,2.05,2.55):
        s.band(WX0,WX1,WY0,WY1,z,z+0.09,mat="accent",off=0.05)
    s.band(MX0,MX1,MY0,MY1,0,0.45,mat="trim",off=0.09)
    s.band(WX0,WX1,WY0,WY1,0,0.45,mat="trim",off=0.09)
    s.band(MX0,MX1,MY0,MY1,3.38,3.6,mat="accent",off=0.16)
    for x in (MX0,MX1):
        for y in (MY0,MY1):
            for z in (0.7,1.45,2.2,2.95):
                s.cyl(x,y,0.17,z,z+0.34,mat="wall")
    return s
# ---- Stage 5 fix round (2026-12-30, pending-rejudge) ----
# Judge stage 3: 2.80 HELD, footprintProblem too-big. Historic block
# rebuilt at documented 70x50 ft (21.3 x 15.2 m) as offset narrow
# gabled log wings (rambling irregular angles; gabled east end with
# E-W ridge, lower west wing, south central wing, recessed north
# entrance notch with legible stone-pier porch), inset inside the
# merged L outline (envelope u -12.1..9.2, v 0.3..15.5; north front
# aligned with outline, E/W/S inset). Roofs steepened (7.2-8 m spans,
# ridges 4.9-6.0 m). South rear additions demoted: low (2.0 m, inset),
# flat-capped, plain roof-material walls, no log courses, explicitly
# non-historic and visually subordinate. Window rhythm varied by
# wing, not a generic grid. footprintProblem stays too-big.
WALL5=[0.40,0.29,0.19,1]; ROOF5=[0.32,0.28,0.24,1]; ACCENT5=[0.22,0.20,0.18,1]
EAVE5=3.4; TOTAL5=6.5
def build5():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # (u0,u1,v0,v1,eave,ridge): east gabled / west lower / south central
    wings=[(1.0,9.2,8.3,15.5,3.4,6.0),(-12.1,-3.5,8.3,15.5,2.9,4.9),
           (-7.5,3.5,0.3,8.3,3.1,5.5)]
    for u0,u1,v0,v1,eave,ridge in wings:
        s.walls(u0,u1,v0,v1,0,eave)
        s.roof_gable(u0,u1,v0,v1,eave,ridge,axis="u",over=0.45)
    # Demoted non-historic south additions: low, flat, plain.
    s.walls(4.5,11.5,-16.5,-6.0,0,2.0,mat="roof")
    s.box(4.3,11.7,-16.7,-5.8,2.0,2.14,"accent")
    # Stone chimney on east wing; small stack on central wing.
    s.box(4.6,5.5,11.4,12.3,5.2,6.35,"trim"); s.box(4.45,5.65,11.25,12.45,6.35,6.5,"accent")
    s.box(-2.4,-1.7,4.0,4.7,4.9,5.8,"accent")
    # Openings, varied by wing. B.c set per wing so outward is correct
    # for south faces of the north-side wings.
    s.B.c=(5.1,11.9)   # east wing: gabled east end small windows (photo)
    east=((9.2,8.3),(9.2,15.5))
    s.win(east,0.30,0.95,1.05,2.45); s.win(east,0.62,0.80,1.15,2.35)
    s.win(east,0.46,0.70,3.9,4.85)
    north_e=((9.2,15.5),(1.0,15.5))
    s.win(north_e,0.25,1.15,1.05,2.5); s.win(north_e,0.62,0.9,1.15,2.4)
    s.B.c=(-7.8,11.9)  # west lower wing: fewer, smaller windows
    north_w=((-3.5,15.5),(-12.1,15.5)); west=((-12.1,15.5),(-12.1,8.3))
    s.win(north_w,0.35,1.0,1.0,2.35); s.win(north_w,0.75,0.8,1.1,2.3)
    s.win(west,0.38,0.9,1.0,2.35); s.win(west,0.46,0.65,3.3,4.05)
    s.B.c=(-2.0,4.3)   # central wing: entrance north into notch, south windows
    north_c=((3.5,8.3),(-7.5,8.3)); south_c=((-7.5,0.3),(3.5,0.3))
    s.win(north_c,0.52,1.4,0.15,2.55,"door")
    s.win(north_c,0.18,0.95,1.1,2.4); s.win(north_c,0.86,0.95,1.1,2.4)
    s.win(south_c,0.25,1.0,1.05,2.45); s.win(south_c,0.55,0.85,1.15,2.35)
    s.win(south_c,0.85,1.05,1.0,2.45)
    s.B.c=s.T(0,0)     # additions: sparse small openings
    s.win(((11.5,-16.5),(11.5,-6.0)),0.35,0.85,0.85,1.8)
    s.win(((11.5,-16.5),(11.5,-6.0)),0.75,0.85,0.85,1.8)
    s.win(((4.5,-16.5),(11.5,-16.5)),0.5,1.0,0.15,1.9,"door")
    # Legible porch in the north notch: slab roof, log posts, big
    # stone piers, steps north.
    s.box(-3.3,0.8,8.3,11.1,2.7,2.93,"roof")
    for u in (-2.9,-1.25,0.4):
        s.box(u-0.34,u+0.34,10.35,11.03,0,0.95,"trim")       # stone pier
        s.column(u,10.69,0.95,2.7,r=0.15,mat="wall")         # log post
    s.steps(((-3.5,11.25),(1.0,11.25)),0.5,w=2.4,top=0.32,n=2)
    # Log courses + stone foundations + corner log ends, historic only.
    for u0,u1,v0,v1,eave,ridge in wings:
        z=0.62
        while z<eave-0.25:
            s.band(u0,u1,v0,v1,z,z+0.09,mat="accent",off=0.045); z+=0.5
        s.band(u0,u1,v0,v1,0,0.48,mat="trim",off=0.09)
        s.band(u0,u1,v0,v1,eave-0.22,eave,mat="accent",off=0.14)
        for x in (u0,u1):
            for y in (v0,v1):
                for zz in (0.75,1.5,2.25):
                    if zz<eave-0.4: s.cyl(x,y,0.17,zz,zz+0.32,mat="wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "One-story log, documented ~50x70 ft main block; eave 3.6 m / ridge 5.6 m photo-estimated (Overture height 4.42 m between); merged L footprint incl. rear additions, too-big.")
SPEC5=ModelSpec(REF,NAME,GERS,WALL5,ROOF5,ACCENT5,TEXTURE,EAVE5,TOTAL5,"Stage 5: historic block documented ~50x70 ft inset in merged L outline; wing eaves 2.9-3.4 m, ridges 5.0-6.0 m, chimney 6.5 m; south additions demoted non-historic (see README).")
def build(stage=5):
    """Stage-parameterized: stages 1-3 legacy (unchanged), stage 5 fix."""
    return build5() if stage>=5 else build_legacy(stage)
if __name__=="__main__":
    # No-arg: writes rounds/stage-5.gltf + candidate.gltf == stage 5.
    # Stages 1-3 files are NOT rewritten (unchanged).
    import hashlib, shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC5,build(5).B.g,HERE/"rounds","stage-5",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"too-big",
                "status":"pending-rejudge","heldReason":"pending-rejudge after stage-5 fix; historic 70x50ft block inset in merged L outline, south additions demoted non-historic subordinate"}))
    shutil.copyfile(HERE/"rounds"/"stage-5.gltf",HERE/"candidate.gltf")
    print("candidate==stage5",
          hashlib.sha256((HERE/"candidate.gltf").read_bytes()).hexdigest() ==
          hashlib.sha256((HERE/"rounds"/"stage-5.gltf").read_bytes()).hexdigest())
