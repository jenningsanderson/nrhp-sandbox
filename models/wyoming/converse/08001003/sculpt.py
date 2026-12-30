#!/usr/bin/env python3
"""1913-14 3-storey red face-brick neo-Renaissance hotel, NE corner N Second/Walnut, U-shaped E/W wings flanking recessed central wing around courtyard (now 1-storey dance hall), flat roof, terra-cotta cornices, stepped central pediment, brick piers/recessed bays, spandrels, storefronts W wing, round-arched E wing ground openings, common-brick E/N segmental-arch windows, HOTEL LABONTE signs. Photos in Text PDF viewed. REASSIGNED to named U footprint.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage 5 fix (HELD stage-3 mean 2.8, reassigned/unsure-match): piers/spandrels, segmental-arch E/N, angled N stair bay, N fire escapes, stepped pediment, storefront transoms/glass-block, keystones, dance-hall battens. Anchor unverified."""
FOOTPRINTS=[{'gersId': '65e85b76-122d-4b77-b889-b125090ce53c', 'version': 3, 'outline': [[-105.3847712, 42.7610257], [-105.3847682, 42.7612353], [-105.3852162, 42.7612383], [-105.3852182, 42.761125], [-105.3852192, 42.7610296], [-105.3850662, 42.7610286], [-105.3850652, 42.761124], [-105.3849052, 42.7611229], [-105.3849062, 42.7610266], [-105.3847712, 42.7610257]]}]
import math, sys
from pathlib import Path
REF = '08001003'; NAME = 'Hotel LaBonte'
GERS = '65e85b76-122d-4b77-b889-b125090ce53c'
ANG = 0; EAVE = 11.4; TOTAL = 12.4
WALL = [0.48, 0.24, 0.19, 1]; ROOF = [0.34, 0.32, 0.3, 1]
ACCENT = [0.82, 0.76, 0.64, 1]; TEXTURE = 'brick'
ANCHOR = (-105.3850151, 42.7611062)
WKB = '0103000000010000000a000000551c6217a0585ac02f75464a696145409ce2cc0aa0585ac0c707872870614540ec38d961a7585ac0387bb14170614540bcb43c6aa7585ac08195438b6c614540a4726e6ea7585ac0dca4fd6a69614540e1f2b3eca4585ac00c299a6269614540f93482e8a4585ac0b119e0826c614540dd836b49a2585ac04bdea5796c614540c5419d4da2585ac06b31d35169614540551c6217a0585ac02f75464a69614540'
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
def new_sculptor():
    return UVSculptor(PTS, T, _th, gable_panel_step=2.4)
def massing(s):
    s.walls(-16.65,-4.15,-8.55,14.55,0,EAVE); s.box(-16.65,-4.15,-8.55,14.55,EAVE,EAVE+0.18,"roof")
    s.walls(8.95,20.15,-8.85,14.45,0,EAVE); s.box(8.95,20.15,-8.85,14.45,EAVE,EAVE+0.18,"roof")
    s.walls(-4.15,8.95,1.9,14.55,0,EAVE); s.box(-4.15,8.95,1.9,14.55,EAVE,EAVE+0.18,"roof")
    s.walls(-4.15,8.95,-8.6,1.9,0,3.6,mat="trim"); s.box(-4.15,8.95,-8.6,1.9,3.6,3.78,"roof")

def openings(s):
    def upper(seg,ts,kind="rect"):
        for t in ts:
            s.win(seg,t,1.0,4.7,7.2,kind); s.win(seg,t,1.0,8.3,10.7,kind)
    upper(((-16.65,-8.55),(-4.15,-8.55)),(0.18,0.5,0.82))
    upper(((8.95,-8.85),(20.15,-8.85)),(0.18,0.5,0.82))
    upper(((-4.15,1.9),(8.95,1.9)),(0.14,0.32,0.5,0.68,0.86))
    upper(((-16.65,14.55),(-16.65,-8.55)),(0.12,0.30,0.48,0.66,0.84))
    upper(((20.15,-8.85),(20.15,14.45)),(0.15,0.38,0.62,0.85),"arch")
    upper(((20.15,14.45),(-16.65,14.45)),(0.08,0.20,0.32,0.68,0.80,0.92),"arch")
    upper(((-4.15,-8.55),(-4.15,1.9)),(0.3,0.7))
    upper(((8.95,1.9),(8.95,-8.85)),(0.3,0.7))
    s.win(((-16.65,-8.55),(-4.15,-8.55)),0.5,4.6,0.4,3.5)
    s.win(((-16.65,14.55),(-16.65,-8.55)),0.14,4.2,0.4,3.5)
    for t in (0.2,0.5,0.8): s.win(((8.95,-8.85),(20.15,-8.85)),t,1.5,0.4,3.4,"arch")
    s.win(((8.95,1.9),(8.95,-8.85)),0.5,1.5,0.4,3.4,"arch")
    s.win(((-4.15,-8.6),(8.95,-8.6)),0.18,1.4,0.15,2.9,"door")
    s.win(((-4.15,-8.6),(8.95,-8.6)),0.62,3.6,0.7,3.0)
    s.win(((20.15,14.45),(-16.65,14.45)),0.5,1.2,0.15,2.8,"door")
    s.win(((-16.65,-8.55),(-4.15,-8.55)),0.5,1.6,0.15,2.9,"door")
    s.win(((-16.65,-8.55),(-4.15,-8.55)),0.5,4.6,3.0,3.55)
    s.win(((-16.65,14.55),(-16.65,-8.55)),0.14,1.5,0.15,2.9,"door")
    s.win(((-16.65,14.55),(-16.65,-8.55)),0.14,4.2,3.0,3.55)
    s.win(((0.8,15.6),(3.2,15.6)),0.5,1.0,4.7,7.2,"arch")
    s.win(((0.8,15.6),(3.2,15.6)),0.5,1.0,8.3,10.7,"arch")
    s.win(((0.0,14.5),(0.8,15.6)),0.5,0.7,4.7,7.2,"arch")
    s.win(((3.2,15.6),(4.0,14.5)),0.5,0.7,8.3,10.7,"arch")

def details(s):
    for (u0,u1,v0,v1) in [(-16.65,-4.15,-8.55,14.55),(8.95,20.15,-8.85,14.45),(-4.15,8.95,1.9,14.55)]:
        s.band(u0,u1,v0,v1,10.95,11.4,"trim",0.10)
        s.band(u0,u1,v0,v1,7.55,7.85,"trim",0.06)
        s.band(u0,u1,v0,v1,3.75,4.05,"trim",0.07)
        s.band(u0,u1,v0,v1,0,0.45,"trim",0.05)
    s.box(-0.6,5.4,1.75,2.05,EAVE+0.18,11.85,"wall")
    s.box(0.4,4.4,1.75,2.05,11.85,12.12,"wall")
    s.box(1.3,3.5,1.75,2.05,12.12,TOTAL,"trim")
    s.box(-16.9,-13.4,-9.05,-8.5,11.5,12.5,"accent")
    s.box(-17.35,-16.6,-8.6,-7.4,4.3,6.1,"accent")
    s.box(-4.4,9.2,-9.5,-8.55,3.25,3.5,"roof")
    for u in (-3.6,-0.9,1.8,4.5,7.2,8.6): s.box(u-0.28,u+0.28,1.62,1.92,3.8,EAVE,"wall")
    for v in (-5.2,0.4,6.0,11.6): s.box(-16.92,-16.62,v-0.32,v+0.32,3.8,EAVE,"wall")
    for u in (-14.4,-10.4,-6.4,11.2,14.6,18.0): s.box(u-0.32,u+0.32,-9.12,-8.82,3.8,EAVE,"wall")
    for u in (-12.4,-10.4,-8.4,11.0,14.6,18.1): s.box(u-0.55,u+0.55,-8.72,-8.52,7.25,8.25,"trim")
    for v in (-2.4,3.2,8.8): s.box(-16.82,-16.62,v-0.55,v+0.55,7.25,8.25,"trim")
    for u in (-1.6,0.9,3.4,5.9,8.0): s.box(u-0.55,u+0.55,1.72,1.92,7.25,8.25,"trim")
    for u in (11.2,14.6,18.0): s.box(u-0.18,u+0.18,-9.05,-8.8,3.35,3.85,"trim")
    s.box(-15.6,-13.2,-8.75,-8.5,0.15,1.0,"accent"); s.box(-7.6,-5.2,-8.75,-8.5,0.15,1.0,"accent")
    s.prism([(0.0,14.5),(4.0,14.5),(3.2,15.6),(0.8,15.6)],0,EAVE,"wall",cap="roof")
    for cu in (-13.0,16.5):
        for h in (4.05,7.65):
            s.box(cu-1.6,cu+1.6,14.55,15.45,h,h+0.12,"roof")
            s.box(cu-1.6,cu+1.6,15.38,15.45,h+0.55,h+0.65,"trim")
            s.box(cu-1.6,cu-1.53,14.55,15.45,h+0.55,h+0.65,"trim")
            s.box(cu+1.53,cu+1.6,14.55,15.45,h+0.55,h+0.65,"trim")
        s.cyl(cu-1.3,15.3,0.05,0.2,7.7,mat="trim"); s.cyl(cu+1.3,15.3,0.05,4.1,11.2,mat="trim")
    for u in (-3.4,-1.4,0.6,2.6,4.6,6.6,8.4): s.box(u-0.07,u+0.07,-8.72,-8.58,0.1,3.55,"wall")
    s.box(1.2,5.6,-9.45,-9.35,3.55,4.15,"accent")

def build():
    s = new_sculptor(); massing(s); openings(s); details(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, '3-storey hotel, parapet eave 11.4 m, stepped central pediment 12.4 m from photos (Overture ML height 6.77 m far below, not used). Photos appended to Text PDF; Photos PDF not digitized.')
EXTRAS = {"stage": 5, "status": "held-pending-rejudge", "heldReason": "HELD stage3 mean 2.8 unsure-match reassigned; stage5 fixes in README; match decision + footprintProblem + gaps in README; anchor unverified"}
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3, extras=EXTRAS))
