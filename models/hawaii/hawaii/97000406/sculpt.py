#!/usr/bin/env python3
"""A. J. Williamson House (97000406), 31 Halaulani Pl, Hilo. Evidence: Craftsman/bungalow (1921),
basically one-story, 3184 sq ft, long rectangular plan, intersecting gables on triangular brackets,
coursed cut lava-rock foundation nearly one story high at front of sloping lot (battered, enlarged
under porch square columns, garage beneath porch), corrugated-metal roof, exposed rafters, vented
gable ends (two rectangular slat vents on front gable), horizontal boards at porch/gables, vertical
boards elsewhere, 1-over-1 casements, generous front porch/lanai (part enclosed 1957), angled
concrete entry stair, protruding entry bay with thin double doors. Maid's quarters (1941, L-shaped)
and carport are separate, not in footprint. Photos: front, side, interiors, rear (5) viewed.
Footprint 5.7 m from NRHP point, 433 m2 incl porch. Frame u at 63 deg, front = v- protrusion.
Anchor = ring vertex-mean. No args."""
import math, sys
from pathlib import Path
REF = "97000406"; NAME = "A. J. Williamson House"
GERS = "3b6aa140-6396-4bde-9413-8fa870e77577"
FOOTPRINTS=[
 {'gersId': '3b6aa140-6396-4bde-9413-8fa870e77577', 'version': 1, 'outline': [[-155.0926949, 19.7332939], [-155.0928117, 19.7333493], [-155.0929319, 19.7331244], [-155.0928416, 19.7330816], [-155.0928272, 19.7331085], [-155.0927739, 19.7330833], [-155.0927214, 19.7331814], [-155.0927296, 19.7331852], [-155.0926863, 19.7332662], [-155.092705, 19.7332751], [-155.0926949, 19.7332939]]},
]
ANG = 63; EAVE = 5.6; TOTAL = 7.9  # main ridge; cross gable lower
WALL = [0.84, 0.82, 0.76, 1]; ROOF = [0.66, 0.68, 0.64, 1]  # light corrugated metal
ACCENT = [0.4, 0.34, 0.28, 1]; TEXTURE = "wood"  # coursed lava-rock tone
ANCHOR = (-155.0927653090909, 19.733203890909092)
WKB = "0103000000010000000b00000031804b5bf76263c036db2626b9bb3340f5053e50f86263c0640b9cc7bcbb33402ae8514cf96263c04ee6690aaebb3340ab76f28ef86263c0a24c593cabbb3340bc85bf70f86263c06ceba7ffacbb3340844df800f86263c067bede58abbb33407594de92f76263c01609b7c6b1bb3340e1eb10a4f76263c046e97706b2bb334031694249f76263c01f436c55b7bb33409fe57970f76263c09c78bdeab7bb334031804b5bf76263c036db2626b9bb3340"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization, P)
install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def massing(s):
    # Main long block; front lanai v=-5.2..1.0 built as bays, not a solid box:
    # open section u=-12.3..2.2 (recessed main wall at v=1.0, columns+rail),
    # enclosed section u=2.2..9.9 under the cross gable (front photo: the
    # prominent gable is over the enclosed end bay, entry/garage at other end).
    s.walls(-15.8,12.2,1.0,11.6,0,5.6)
    s.box(-12.3,9.9,-5.2,1.0,2.05,2.3,"trim")             # lanai deck
    s.walls(2.2,9.9,-5.2,1.0,2.3,5.0,sides="ESW")        # enclosed lanai bay
    s.walls(-1.4,2.4,-5.2,-2.4,2.3,5.0,sides="ESW")      # protruding entry bay
    # battered lava foundation: wider at base, stepped, enlarged piers below
    s.box(-12.5,10.1,-5.75,1.0,0,1.1,"accent")
    s.box(-12.3,9.9,-5.4,1.0,1.1,2.2,"accent")
    s.roof_gable(-15.8,12.2,1.0,11.6,5.6,7.9,axis="u",over=0.7)   # main gable
    # cross gable over enclosed end bay only, ridge below main ridge, ending
    # at v=5.2 where it dies into the main front slope (no rear poke-through)
    s.roof_gable(2.2,9.9,-5.2,5.2,5.1,7.4,axis="v",over=0.55)
    s.roof_shed_v(-12.3,2.2,-5.2,1.0,4.55,5.35,over=0.35) # porch shed, subordinate

def openings(s):
    front=((-12.3,-5.2),(9.9,-5.2))
    s.win(front,(0.5+12.3)/22.2,1.25,2.3,4.75,"door")    # thin double doors, entry bay
    for u in (-0.85,1.85):                                # full-length sidelights flanking doors
        s.win(((-1.4,-5.2),(2.4,-5.2)),(u+1.4)/3.8,0.55,2.35,4.75)
    for u in (4.6,8.1):                                   # enclosed-lanai picture windows
        s.win(front,(u+12.3)/22.2,1.9,2.9,4.7)
    recessed=((-12.3,1.0),(2.2,1.0))                      # open-lanai recessed wall
    for u in (-9.5,-6.0,-3.5):
        s.win(recessed,(u+12.3)/14.5,1.5,2.9,4.9)
    s.win(front,(-11.0+12.3)/22.2,2.6,0.25,2.05,"door")  # garage under porch
    back=((12.2,11.6),(-15.8,11.6))
    for i in range(7):
        s.win(back,0.1+i*0.13,1.35,3.0,5.0)
    for seg in (((12.2,1.0),(12.2,11.6)),((-15.8,11.6),(-15.8,1.0))):
        for t in (0.32,0.68):
            s.win(seg,t,1.3,3.0,5.0)
    # both slat vents on the cross-gable front, clear of roof planes
    gable=((2.2,-5.2),(9.9,-5.2))
    for t in (0.4,0.6):
        s.win(gable,t,0.95,5.85,6.5)

def materials(s):
    for u in (-12.0,-8.0,-4.0,2.2,6.0,9.6):              # square porch columns on lava piers
        s.box(u-0.22,u+0.22,-5.45,-5.0,2.3,4.6,"trim")
        s.box(u-0.48,u+0.48,-5.75,-4.85,0,1.15,"accent") # enlarged battered pier base
        s.box(u-0.38,u+0.38,-5.6,-4.9,1.15,2.2,"accent")
    for h in (0.55,1.1,1.65):                             # lava coursing lines
        s.box(-12.5,10.1,-5.78,-5.68,h,h+0.07,"wall")
    s.band(-15.8,12.2,1.0,11.6,5.35,5.6,mat="trim",off=0.07)   # eave trim
    # horizontal boards: enclosed lanai front + cross gable (vs vertical elsewhere)
    for h in (2.75,3.35,3.95,4.55):
        s.box(2.2,9.9,-5.32,-5.18,h,h+0.09,"trim")
    for h,w in ((5.45,6.6),(5.95,5.2),(6.45,3.7)):
        s.box(6.05-w/2,6.05+w/2,-5.32,-5.18,h,h+0.09,"trim")
    # 1-over-1 casement muntin, one-third from top, on long-side windows
    for i in range(7):
        u=12.2-(0.1+i*0.13)*28.0
        s.box(u-0.67,u+0.67,11.62,11.74,4.3,4.38,"trim")
    for u in (-9.5,-6.0,-3.5):
        s.box(u-0.75,u+0.75,0.86,0.98,4.2,4.28,"trim")
    # triangular gable brackets under cross-gable and main eaves
    for u in (2.6,6.05,9.5):
        for du in (-1,1):
            s.B.g.triangle("trim",P(s.T(u,-5.75),4.55),P(s.T(u,-5.2),4.55),P(s.T(u,-5.2),5.15))
    for u in (-14.5,-10.0,-5.5,-1.0,3.5,8.0,11.5):       # rafter tails, main front eave
        s.box(u-0.07,u+0.07,0.35,1.05,5.32,5.48,"trim")
    for v in (-4.5,-2.5,-0.5,1.5,3.5):                    # rafter tails, cross-gable eaves
        s.box(1.75,2.3,v-0.07,v+0.07,4.82,4.98,"trim")
        s.box(9.8,10.35,v-0.07,v+0.07,4.82,4.98,"trim")
    # vertical-board battens on rear, stopping at stepped rear foundation
    s.box(-15.8,12.2,11.55,11.95,0,1.4,"accent")
    for i in range(24):
        u=-15.2+i*1.16
        s.box(u-0.045,u+0.045,11.58,11.72,1.4,5.6,"trim")
    # angled concrete entry stair, landing on the lava foundation/deck edge
    s.steps(((-2.2,-6.7),(2.2,-5.0)),0.5,w=2.0,top=2.2,n=6)
    s.rail(((-12.1,-5.35),(-4.2,-5.35)),2.3,3.25,n=10)   # open lanai rail

def build():
    s = UVSculptor(PTS, T, _th); s.shed_v_step = 100.0; s.gable_panel_step = 1.8
    massing(s); openings(s); materials(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Lava foundation to ~2.2 m front, eave 5.6 m, main ridge 7.9 m, cross gable 7.4 m over enclosed lanai end.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
