#!/usr/bin/env python3
"""Hotel Honokaa Club (15000685). Evidence: c.1927 two-story wood-frame
plantation-style hotel; main floor under low-pitch side-facing
gable-on-hip corrugated-metal (totan) roof with wood-vented cross gables
and broad overhanging open eaves; covered open-air entrance lanai near
center of Mamane Street facade, second unused entrance on Waipio (west)
side, brick chimney between entrances, double ribbon of five louvered
windows on Waipio front, paired horizontal sliders on Hilo (east) front;
rear (makai/north) 1948 second-story addition of six guest rooms under
side-facing gable roof, picture windows flanked by 2/2 double-hung sash
on rear facade, basement level below at rear. Photos #1 (front) and #4
(rear) in nomination Text PDF viewed (Photos PDF is a placeholder);
cream walls, light metal roof.
Identity: queue top candidate cb69da4a (point-in-footprint, polygon
overlap 1.00) is the rear addition block; adjoining fc39ffe9, named
'Hotel Honokaa Club' in Overture, sharing its north edge exactly, is the
main-floor block. Both are one building, so both footprints are listed
(primary cb69da4a) and sculpted together; be5fa46f further north is the
non-contributing rear dwelling, excluded.
Local frame: u along front (ESE), v to rear (NNE); front v=-15, main
block v=-15..5.6, rear addition v=5.6..15. Sculpt origin = combined
footprint vertex-mean anchor. No arguments; writes candidate.gltf
beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "15000685"; NAME = "Hotel Honokaa Club"
GERS = "cb69da4a-c7c9-4f37-8975-3a908852dc35"
FOOTPRINTS=[
 {'gersId': 'cb69da4a-c7c9-4f37-8975-3a908852dc35', 'version': 1, 'outline': [[-155.4652379, 20.078501], [-155.4654731, 20.0785549], [-155.4654958, 20.0784677], [-155.4652616, 20.0784164], [-155.4652379, 20.078501]]},
 {'gersId': 'fc39ffe9-4cea-47f0-bc65-2a6631fcf3d9', 'version': 2, 'outline': [[-155.4652616, 20.0784164], [-155.4654958, 20.0784677], [-155.4655428, 20.0782867], [-155.4653076, 20.0782328], [-155.4652616, 20.0784164]]},
]
ANG = -14; EAVE = 4.1; TOTAL = 8.1
WALL = [0.88,0.84,0.74,1]; ROOF = [0.62,0.63,0.60,1]
ACCENT = [0.36,0.46,0.47,1]  # sage/blue-grey window trim+glass
TEXTURE = "vertical-board"
ANCHOR = (-155.46538646666667, 20.07840991666667)
WKB = "0103000000010000000500000083ab973ae36e63c00bb43ba4181434405eb5d727e56e63c0c870862c1c1434409dad7257e56e63c0d74a8d7516143440b5824b6ce36e63c05578e1181314344083ab973ae36e63c00bb43ba418143440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)

    # Massing / roof (stage 5: both pitches lowered per judge)
    # main block: front wall + side walls with recessed court bays near
    # the rear suggesting the U-plan/atrium (envelope/roof unchanged)
    s.walls(-12.6,12.6,-15.0,5.6,0,EAVE,sides="S")
    for sgn in (1,-1):
        u=12.6*sgn; uc=10.8*sgn
        s.seg((u,-15.0),(u,0.5),0,EAVE,"wall")
        s.seg((u,0.5),(uc,0.5),0,EAVE,"wall")       # court cheek
        s.seg((uc,0.5),(uc,5.6),0,EAVE,"wall")      # court back wall
        s.seg((uc,5.6),(12.4*sgn,5.6),0,EAVE,"wall")
    # low-pitch gable-on-hip totan roof, ridge 5.3 m, broad overhang
    s.roof_hip(-12.6,12.6,-15.0,5.6,EAVE,5.3,inset=7.5,over=0.85)
    # low street-facing vented cross gablets at each end: triangular
    # gable plane near facade, ridge running front-to-rear into roof
    for cu in (-9.8,9.8):
        s.box(cu-2.3,cu+2.3,-15.0,-11.2,EAVE,4.8,"wall")
        s.roof_gable(cu-2.3,cu+2.3,-15.0,-11.2,4.8,5.4,axis="v",over=0.25)
        # wood vent on gablet face: trim panel + accent slats
        s.box(cu-0.8,cu+0.8,-15.14,-15.02,4.25,4.95,"trim")
        for h in (4.38,4.55,4.72):
            s.box(cu-0.8,cu+0.8,-15.18,-15.13,h,h+0.05,"accent")
    # rear 1948 addition: walls to 7.0, low-pitch gable ridge 8.1 m so
    # eave sits just above upper window heads (photo #4)
    s.walls(-12.4,12.4,5.6,15.0,0,7.0)
    s.roof_gable(-12.4,12.4,5.6,15.0,7.0,8.1,axis="u",over=0.7)
    # enclosed staircase volume at Waipio (west) end of rear facade
    s.box(-14.0,-12.4,10.5,15.0,0,5.2,"wall")
    s.roof_gable(-14.0,-12.4,10.5,15.0,5.2,5.75,axis="v",over=0.25)
    # rear base stepped down: terrace slab + exposed basement band
    s.box(-12.4,12.4,15.0,16.3,0,0.28,"trim")
    s.box(-12.4,12.4,14.95,15.14,0,2.2,"roof")
    s.box(-12.4,12.4,14.98,15.12,2.2,2.38,"trim")   # basement/main band
    s.box(-12.4,12.4,14.98,15.12,4.28,4.46,"trim") # main/addition band
    # widened entrance lanai recessed under main eave: dark recess,
    # platform, capped concrete walls flanking steps (below)
    s.box(-4.2,2.2,-17.3,-14.9,0,0.42,"trim")
    s.box(-4.0,2.0,-15.1,-14.92,0.42,3.4,"accent")  # dark recessed opening
    s.box(-4.2,2.2,-17.3,-14.9,3.4,3.62,"trim")

    # Openings / features
    front=((-12.6,-15.0),(12.6,-15.0))
    # Waipio front: double ribbon/band of five louvered openings
    for cu in (-11.2,-9.9,-8.6,-7.3,-6.0):
        for h0,h1 in ((1.55,2.35),(2.5,3.3)):
            s.win(front,(cu+12.6)/25.2,1.05,h0,h1)
    # unused Waipio entrance + fixed window
    s.win(front,(-4.4+12.6)/25.2,1.1,0.35,2.85,"door")
    s.win(front,(-5.5+12.6)/25.2,0.8,1.5,2.9)
    # horizontal slider between chimney and lanai
    s.win(front,(-2.9+12.6)/25.2,1.5,1.7,2.95)
    # lanai doorways as trim panels on dark recess
    for cu in (-2.6,-0.4,1.2):
        s.box(cu-0.55,cu+0.55,-15.22,-15.1,0.42,2.85,"trim")
        s.box(cu-0.38,cu+0.38,-15.28,-15.21,1.7,2.6,"accent")
    # Hilo front: perpendicular 2/2 sash right of lanai + paired sliders
    s.win(front,(3.1+12.6)/25.2,0.9,1.2,3.1)
    for cu in (5.6,7.8):
        s.win(front,(cu+12.6)/25.2,1.7,1.8,2.9)
    # rear: six guest rooms, picture window flanked by 2/2 sash
    rear=((12.4,15.0),(-12.4,15.0))
    for cu in (-10.0,-6.0,-2.0,2.0,6.0,10.0):
        s.win(rear,(12.4-cu)/24.8,1.9,4.55,6.75)
        s.win(rear,(12.4-(cu-1.55))/24.8,0.85,4.55,6.75)
        s.win(rear,(12.4-(cu+1.55))/24.8,0.85,4.55,6.75)
    # rear main level windows, basement windows, two makai entrances
    for cu in (-9.0,-5.0,-1.0,3.0,7.0,10.5):
        s.win(rear,(12.4-cu)/24.8,1.3,2.55,3.95)
    for cu in (-7.0,-3.0,1.0,5.0,9.0):
        s.win(rear,(12.4-cu)/24.8,1.1,0.55,1.6)
    s.win(rear,(12.4-(-11.2))/24.8,1.1,0.28,2.5,"door")
    s.win(rear,(12.4-11.3)/24.8,1.1,0.28,2.5,"door")
    # court back-wall windows (atrium suggestion), both sides
    for sgn in (1,-1):
        seg=((10.8*sgn,0.5),(10.8*sgn,5.6)) if sgn>0 else ((10.8*sgn,5.6),(10.8*sgn,0.5))
        for t in (0.3,0.7):
            s.win(seg,t,1.1,1.5,3.1)
    # differentiated sides (Section 7): Waipio kitchen jalousie ribbon +
    # upper picture/sash on addition; Hilo screened sash + upper windows
    west=((-12.6,0.5),(-12.6,-15.0))  # t: v=0.5 -> -15
    for v in (-6.0,-4.5,-3.0,-1.5):
        s.win(west,(0.5-v)/15.5,1.0,1.6,2.8)
    west_rear=((-12.4,15.0),(-12.4,5.6))
    for v in (8.0,13.5):
        s.win(west_rear,(15.0-v)/9.4,1.05,4.6,6.7)
    east=((12.6,-15.0),(12.6,0.5))
    for v in (-10.0,-6.0,-2.0):
        s.win(east,(v+15.0)/15.5,1.05,1.5,3.1)
    east_rear=((12.4,5.6),(12.4,15.0))
    for v in (8.5,12.5):
        s.win(east_rear,(v-5.6)/9.4,1.05,4.6,6.7)
    s.win(east_rear,(11.0-5.6)/9.4,1.0,2.55,3.95)
    # stair-tower windows (west + rear faces)
    s.win(((-14.0,15.0),(-14.0,10.5)),0.5,0.9,3.4,4.7)
    s.win(((-12.4,15.0),(-14.0,15.0)),0.5,0.9,1.6,2.9)

    # Materials / refinement
    # distinct metal-clad chimney stack between entrances, tallest element
    s.chimney(-3.7,-14.55,0,6.0,w=0.95,mat="roof")
    # lanai posts + capped concrete step walls
    for u in (-3.95,1.95):
        s.column(u,-17.05,0.42,3.4,r=0.13,mat="trim")
    for u0,u1 in ((-4.2,-3.35),(1.35,2.2)):
        s.box(u0,u1,-17.3,-15.0,0,0.95,"trim")
        s.box(u0-0.08,u1+0.08,-17.38,-14.95,0.95,1.08,"roof")
    s.steps(((-4.2,-17.3),(2.2,-17.3)),0.5,w=2.2,top=0.42,n=3)
    # unused-entrance landing posts/rail
    for u in (-5.05,-3.75):
        s.column(u,-15.85,0.3,3.3,r=0.11,mat="trim")
    s.box(-5.3,-3.5,-16.05,-14.95,3.3,3.52,"trim")
    # foundation skirt on front + side-front walls only (not across court)
    s.box(-12.6,12.6,-15.12,-14.98,0,0.5,"trim")
    for sgn in (1,-1):
        s.box(min(12.6*sgn,12.72*sgn),max(12.6*sgn,12.72*sgn),-15.0,0.5,0,0.5,"trim")

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Main eave 4.1 m, ridge 5.3 m / rear addition total 8.1 m (stage-5 lowered pitches); see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; two-footprint building (see README)"}))
