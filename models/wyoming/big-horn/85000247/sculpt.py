#!/usr/bin/env python3
"""Evidence: nomination Section 7 + Photos viewed (side elevation with
3 windows/bell tower/rear chimney; rear three-quarter). One-story rectangular
sandstone school (1903), N-S axis, three 1/1 double-hung windows on east and
west walls, ashlar coursed primary facade, rock-faced random-coursed other
walls, rock-faced lintels/sills, cement stoop, central double door (five
panels each) with stationary transom and 1903 datestone over it, prominent
frame bell tower intersecting hipped roof above front door, hipped tower roof,
bell removed, 11ft8 ceiling, cedar shingles (1980 restoration), rear door
opening added, chimney rebuilt. Front taken as south end (bell/entry end,
opposite rear chimney/door; mountains east in side photo).
Match: top candidate 04fbf176, polygon-overlap 1.00, centroid at published
school coordinates; footprint 8.62 x 21.73 m vs nomination approx 24x46 ft
(7.3x14.0 m) -- DIMENSION CONFLICT. Stage 5 (judge fix): outline cannot be
corroborated from cache evidence and contradicts photo proportions, so model
REBUILT at nomination 7.3x14.0 m centred inside the outline, footprint-fit
penalty recorded honestly; side windows redistributed to photographed even
rhythm; bell tower lowered/narrowed, belfry boarded/louvered, cap ~1.5 m
above ridge; chimney slimmed; ashlar-regular front vs random rock-faced
side coursing differentiated.
u east across front, v north along length. Sculpt origin = footprint
ring vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '04fbf176-d465-4e56-bc5c-4c23b08f15e0', 'version': 1, 'outline': [[-107.9348355, 44.521183], [-107.9348508, 44.5213793], [-107.9349593, 44.521375], [-107.934944, 44.5211787], [-107.9348355, 44.521183]]},
]
import math, sys
from pathlib import Path

REF = "85000247"; NAME = "Lower Shell School House"
GERS = "04fbf176-d465-4e56-bc5c-4c23b08f15e0"
ANG = 3.2; EAVE = 4.3; TOTAL = 8.1
WALL = [0.62, 0.55, 0.44, 1]; ROOF = [0.42, 0.36, 0.3, 1]  # palette in README
ACCENT = [0.25, 0.28, 0.3, 1]; TEXTURE = "stone"
ANCHOR = (-107.9348974, 44.521279)
WKB = "01030000000100000005000000f3e84658d4fb5ac0971de21fb6424640ed287398d4fb5ac0db27918ebc424640d425885fd6fb5ac0dbf97e6abc424640dae55b1fd6fb5ac097efcffbb5424640f3e84658d4fb5ac0971de21fb6424640"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0, 0)
    def strip(seg, t, w, h0, h1, mat="trim", off=0.16):
        s.B.poly(s.T(*seg[0]), s.T(*seg[1]), t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], mat, off)
    # Nomination plan 24x46 ft = 7.3x14.0 m, centred inside the 8.62x21.73 m
    # outline (footprint conflict unresolved; see README).
    W2, L2 = 3.65, 7.0
    s.walls(-W2,W2,-L2,L2,0,EAVE)
    s.roof_hip(-W2,W2,-L2,L2,EAVE,6.6,3.4,over=0.35)
    # frame bell tower over front door: narrow shaft, boarded/louvered belfry
    # (bell absent), steep small hipped cap ~1.5 m above ridge
    s.box(-0.75,0.75,-7.15,-5.65,3.4,5.9,"trim")
    s.box(-0.88,0.88,-7.28,-5.52,5.9,6.08,"wall")          # belfry sill plate
    s.box(-0.78,0.78,-7.18,-5.62,6.08,7.05,"trim")         # boarded belfry shaft
    for i in range(4):                                      # louver slats, front
        s.box(-0.6,0.6,-7.3,-7.16,6.22+i*0.2,6.32+i*0.2,"accent")
    for i in range(4):                                      # louver slats, east
        s.box(0.76,0.9,-6.95,-5.85,6.22+i*0.2,6.32+i*0.2,"accent")
    s.box(-0.9,0.9,-7.3,-5.5,7.05,7.22,"wall")
    s.pyramid(0,-6.4,1.12,1.12,7.22,TOTAL,mat="roof")       # steep hipped cap
    s.chimney(0,5.4,5.6,7.35,w=0.52,mat="wall")             # slim rebuilt chimney
    # openings
    front=((-W2,-L2),(W2,-L2)); rear=((W2,L2),(-W2,L2))
    east=((W2,-L2),(W2,L2)); west=((-W2,L2),(-W2,-L2))
    s.win(front,0.5,1.7,0.25,2.75,"door")                  # central double door
    s.win(front,0.5,1.7,2.85,3.35)                        # stationary transom
    strip(front,0.5,0.85,3.5,3.95,mat="trim",off=0.12)    # 1903 datestone
    for d in (-0.24,0,0.24):
        strip(front,0.5+d/7.3,0.13,3.62,3.84,mat="accent",off=0.2)
    s.steps(front,0.5,w=2.6,top=0.3,n=2)                   # cement stoop
    for seg in (east,west):                                # 3 windows/side, even rhythm
        for v in (-2.8,1.2,5.2):
            t=(v+L2)/(2*L2) if seg is east else (L2-v)/(2*L2)
            s.win(seg,t,0.95,1.5,3.4)
            strip(seg,t,1.3,3.48,3.72,mat="trim",off=0.12) # rock-faced lintel
            strip(seg,t,1.3,1.26,1.46,mat="trim",off=0.12) # sill
    s.win(rear,0.5,1.05,0.2,2.5,"door")                    # added rear door
    strip(front,0.5,2.05,2.78,2.92,mat="trim",off=0.12)
    # coursing: ashlar REGULAR courses on front; rock-faced RANDOM courses
    # (irregular spacing, short staggered lengths) on sides/rear; softened lines
    for i in range(7):
        strip(front,0.5,7.3,0.62+i*0.55,0.66+i*0.55,mat="roof",off=0.045)
    for seg in (east,west):
        for h,tt,ln in ((0.7,0.3,7.0),(1.15,0.68,8.0),(1.75,0.35,6.0),
                        (2.2,0.72,7.5),(2.85,0.4,8.5),(3.55,0.62,6.5),(4.0,0.45,9.0)):
            strip(seg,tt,ln,h,h+0.045,mat="roof",off=0.04)
    for h,tt,ln in ((0.85,0.4,4.5),(1.6,0.62,4.0),(2.45,0.38,5.0),(3.3,0.6,4.2)):
        strip(rear,tt,ln,h,h+0.045,mat="roof",off=0.04)
    s.band(-W2,W2,-L2,L2,0,0.45,mat="trim",off=0.07)  # poured footing/plinth
    for i in range(4):                                     # tower frame siding lines
        s.box(-0.79,0.79,-7.2,-7.13,4.0+i*0.48,4.06+i*0.48,"wall")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "One-story stone school 7.3x14.0 m (nomination 24x46 ft, inside 8.62x21.73 m outline), eave 4.3 m (11ft8 ceiling), hipped ridge 6.6 m, bell-tower cap 8.1 m (~1.5 m above ridge, photo).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"stage": 5, "status": "pending-rejudge",
                              "heldReason": 'stage 3 HELD (mean 2.8, footprint 2.0); stage 5 rebuilt at nomination 7.3x14.0 m inside 8.62x21.73 m outline, footprint-fit penalty recorded, pending re-judge; anchor unverified'}))
