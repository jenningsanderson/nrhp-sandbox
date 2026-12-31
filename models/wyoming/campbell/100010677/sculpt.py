#!/usr/bin/env python3
"""Campbell County State Experiment Farm, Exhibition Hall, 2910 Doubletree Lane, Gillette (100010677).
Evidence: NPS Text/Photos both 2 KB placeholders (not digitized). Substitute evidence: 1934 exhibition hall ('WPA Building') of the University of Wyoming Campbell County State Experiment Farm, now in CAM-PLEX Park; Wikimedia Commons photo shows one-story brown horizontal-siding hall, shallow hip roof with wide eaves, small gabled entrance porch with posts and steps at the front end, large four-pane front window, regularly spaced side windows, raised foundation. Mapillary pano 115317494122429 by gillettegis (CC BY-SA 4.0) 46 m west is tree-obscured and was not relied on for form.
Match: Candidate 9c56cffc 'WPA Building' v2 accepted despite 304 m from NRHP point: NRHP polygon overlap 1.00, Overture name is the building's common name, centroid 44.28812,-105.45793 matches published coordinates exactly, 18.4 x 9.9 m hall plan, height 6.12 m, 1 floor. Other candidates are park shelters (35-45 m2). footprintProblem: none; anchor unverified. Identity confidence high, architectural detail confidence low (no nomination).
Local frame u at 82 deg from east; coordinates are metres in that frame
relative to the footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '9c56cffc-7397-44bf-a1e6-f7361035ea77', 'version': 2, 'outline': [[-105.4578966, 44.2881981], [-105.4579703, 44.2882069], [-105.4580077, 44.2880448], [-105.4579606, 44.2880392], [-105.4578908, 44.288031], [-105.4578534, 44.288193], [-105.4578966, 44.2881981]]},
]
import math, sys
from pathlib import Path
REF = "100010677"; NAME = "Campbell County State Experiment Farm, Exhibition Hall"
GERS = "9c56cffc-7397-44bf-a1e6-f7361035ea77"
ANG = 82; EAVE = 3.7; TOTAL = 5.9
WALL = [0.55, 0.38, 0.28, 1]; ROOF = [0.3, 0.28, 0.26, 1]; ACCENT = [0.2, 0.2, 0.2, 1]; TEXTURE = "clapboard"
ANCHOR = (-105.45792514285714, 44.28813015714286)
WKB = "01030000000100000007000000c67c8a2d4e5d5ac07a22e3ace32446408442a9624f5d5ac0a3fdb4f6e32446403c3487ff4f5d5ac035e4e9a6de244640d2f6f9394f5d5ac0a6fbef77de244640eac836154e5d5ac0f99d2633de24464032d758784d5d5ac0d3f71a82e3244640c67c8a2d4e5d5ac07a22e3ace3244640"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder, [True, 2.4])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(-1, 0)
    # Massing.

    s.walls(-10.5, 7.9, -4.7, 5.2, 0, 3.7)               # hall 18.4 x 9.9 m
    # Ridge 5.9 m reconciles photo pitch with Overture height 6.12 m (was 5.25).
    s.roof_hip(-10.5, 7.9, -4.7, 5.2, 3.7, 5.9, 4.2, over=0.45)  # shallow hip, wide eaves

    # Openings/features. White-trimmed windows per photo: trim panel behind glazing.

    seg = ((-10.5, 5.2), (-10.5, -4.7))                  # front (south) end
    def window(sg, t, w):
        s.win(sg, t, w + 0.32, 1.1, 3.0, mat="trim")     # white trim surround
        s.win(sg, t, w, 1.25, 2.85)
    s.win(seg, 0.36, 1.15, 0.35, 2.5, "door")
    window(seg, 0.72, 1.9)                               # large four-pane front window
    window(seg, 0.09, 1.35)                              # second front window, far side of porch (photo)
    # PROVISIONAL: side/rear counts unobserved (one photo only; side partly
    # tree-obscured) — regular spacing asserted as provisional, not evidence.
    for v in (5.2, -4.7):                                # long sides (provisional)
        sg = ((-10.5, v), (7.9, v)) if v > 0 else ((7.9, v), (-10.5, v))
        for t in (0.22, 0.48, 0.74):
            window(sg, t, 1.35)
    window(((7.9, -4.7), (7.9, 5.2)), 0.5, 1.3)         # rear window (provisional)

    # Materials/refinement.

    s.band(-10.5, 7.9, -4.7, 5.2, 0, 0.35, mat="trim", off=0.04)   # raised foundation
    s.band(-10.5, 7.9, -4.7, 5.2, 3.52, 3.7, mat="trim", off=0.04)  # eave trim
    for v in (-0.2, 3.0):
        s.column(-11.9, v, 0.35, 2.8, 0.09, "trim")             # porch posts
    s.roof_gable(-12.2, -10.4, -0.5, 3.3, 2.8, 3.55, axis="u", over=0.12)  # single gabled porch roof (redundant flat box removed stage 5)
    s.steps(((-10.5, 5.2), (-10.5, -4.7)), 0.36, w=1.8, top=0.35, n=3)

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Brown horizontal siding, dark shallow hip roof, white window trim, dark glazing. Eave 3.7 m, ridge 5.9 m, reconciling photo pitch with Overture height 6.12 m.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "pending-rejudge after stage-5 fix; see README"}))
