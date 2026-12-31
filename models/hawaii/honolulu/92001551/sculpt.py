#!/usr/bin/env python3
"""Church of the Crossroads (92001551). Evidence: four interconnected buildings around an open grassy court, red-column colonnade with hipped roof recalling Beijing Summer Palace; sanctuary/chapel cruciform with attached Music Tower on east side, lanai access through three monkeypod doors, concrete faced with plaster, light-green patterned concrete-block panels (geometric/stylized tropical leaf reliefs) at chapel corners, between doors and centre of Music Tower shaft, clerestory jalousie windows alternating with wood panels, three long jalousie windows each side wall, exposed wood truss roof; two small Japanese-influenced classroom buildings c.1937 east and southwest; 1957 Administration Building with vented gable auditorium and intersecting hip roofs; all wood-shingle roofs. Photos viewed: courtyard looking north to chapel/tower, courtyard SW to classrooms/auditorium, from University Ave SW.
Match: REASSIGNED - NRHP point falls inside Our Redeemer Evangelical Lutheran Church footprint (1404 University Ave) 200 m north, rejected as a different named church; this Overture footprint is named 'Church of the Crossroads' (religious, OSM) at 1212 University Ave place coordinates. Complex-partial: only the named sanctuary footprint modelled; courtyard, colonnade, classroom and administration buildings (unnamed footprint north) not modelled.
Local frame u at 22 deg (front/lanai faces NE +u to University Ave, Music Tower at SE/-v end). Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "92001551"; NAME = "Church of the Crossroads"
GERS = "7d50fdea-0364-4909-b7b2-bae6c00171e2"
FOOTPRINTS=[
 {'gersId': '7d50fdea-0364-4909-b7b2-bae6c00171e2', 'version': 1, 'outline': [[-157.8216047, 21.2939785], [-157.8217576, 21.2939097], [-157.821653, 21.2936936], [-157.8215109, 21.2937448], [-157.8216047, 21.2939785]]},
]
ANG = 22; EAVE = 5.6; TOTAL = 14.5
WALL = [0.88, 0.84, 0.74, 1]; ROOF = [0.42, 0.25, 0.17, 1]  # red-brown shingle / red columns
ACCENT = [0.52, 0.7, 0.52, 1]  # light-green patterned concrete block
TEXTURE = "stucco"
ANCHOR = (-157.82163155, 21.29383165)
WKB = "01030000000100000005000000ad97f0954aba63c0263acb2c424b3540aa2798d64bba63c0287a85aa3d4b354021753bfb4aba63c0650bf7802f4b3540d7193ad149ba63c0bc5ef5db324b3540ad97f0954aba63c0263acb2c424b3540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def massing(s):
    # Sanctuary: cruciform body inside the named rectangular footprint,
    # nave along v, transepts at centre, lanai on the NE (+u) front.
    s.walls(-7.5, 5.5, -12.5, 12.5, 0, EAVE)
    s.walls(-8.5, 6.5, -4.5, 4.5, 0, EAVE)          # transept bar
    s.roof_hip(-7.5, 5.5, -12.5, 12.5, EAVE, 9.6, inset=5.0, over=0.85)
    s.roof_gable(-8.5, 6.5, -4.5, 4.5, EAVE+0.15, 8.6, axis="u", over=0.4)
    # Lanai across the front under its own hipped roof, red columns.
    s.roof_hip(5.5, 8.7, -7, 7, 4.3, 5.7, inset=2.4, over=0.55)
    for v in (-6.4, -3.2, 0, 3.2, 6.4):
        s.column(8.35, v, 0, 4.3, 0.17, "roof")     # red lanai columns
    s.box(5.5, 8.7, -7, 7, 0, 0.22, "trim")         # lanai deck
    # Music Tower on the east (SE, -v) side: tall concrete shaft,
    # patterned-block panel at its centre, low pyramidal cap.
    # Slim shaft (Photo 1) with open cap: corner posts + flat overhanging
    # slab instead of the former wide shaft and pyramidal cap.
    s.walls(3.9, 7.3, -12.5, -9.1, 0, 12.9)
    for (u, v) in [(4.1, -12.3), (7.1, -12.3), (4.1, -9.3), (7.1, -9.3)]:
        s.column(u, v, 12.9, 14.0, 0.13, "roof")
    s.box(3.5, 7.7, -12.9, -8.7, 14.0, TOTAL, "roof")

def openings(s):
    front = ((5.5, -12.5), (5.5, 12.5))
    # Three monkeypod doors from the lanai into the chapel.
    for t in (0.38, 0.5, 0.62):
        s.win(front, t, 1.5, 0.22, 3.4, mat="roof")  # monkeypod doors
    # Clerestory jalousies alternating with wood panels, both sides.
    for seg in (((-7.5, -12.5), (-7.5, 12.5)), front):
        for i in range(7):
            # Jalousies (pale) alternating with wood panels (red-brown).
            s.win(seg, (i+0.5)/7, 1.7, 4.15, 5.25,
                  mat="roof" if i % 2 == 0 else "trim")
    # Three long jalousie windows on each side wall.
    for seg in (((-7.5, -12.5), (5.5, -12.5)), ((5.5, 12.5), (-7.5, 12.5))):
        for t in (0.28, 0.5, 0.72):
            s.win(seg, t, 2.3, 1.1, 3.7, mat="roof")  # long jalousies, dark
    # Transept end windows.
    s.win(((6.5, -4.5), (6.5, 4.5)), 0.5, 2.6, 1.2, 4.4, mat="roof")
    s.win(((-8.5, 4.5), (-8.5, -4.5)), 0.5, 2.6, 1.2, 4.4, mat="roof")
    # No invented tower slits: one small opening under the cap only.
    s.win(((7.3, -12.5), (7.3, -9.1)), 0.5, 0.9, 11.2, 12.5, mat="roof")
    s.steps(((8.7, -7), (8.7, 7)), 0.5, w=3.2, top=0.22, n=2)

def materials(s):
    # Light-green patterned concrete-block panels: chapel corners,
    # between the doors, centre of the Music Tower shaft (accent mat
    # is the red colonnade; panels use trim-toned boxes).
    for v in (-12.5, 12.5):
        s.box(5.35, 5.75, v-0.75, v+0.75, 0, EAVE, "accent")
        s.box(-7.65, -7.25, v-0.75, v+0.75, 0, EAVE, "accent")
    for v in (-1.6, 1.6):
        s.box(5.35, 5.75, v-0.55, v+0.55, 0, 4.1, "accent")
    # Patterned-block panel at the centre of the Music Tower shaft, with
    # raised leaf-relief studs in a regular cast-block grid.
    s.box(7.18, 7.52, -11.5, -10.1, 1.2, 12.4, "accent")
    for i in range(9):
        for v in (-11.15, -10.8, -10.45):
            s.box(7.52, 7.62, v-0.11, v+0.11, 1.9+i*1.2, 2.35+i*1.2, "trim")
    # Red colonnade hint returning along the courtyard side.
    for u in (-6, -2, 2):
        s.column(u, 12.9, 0, 3.6, 0.15, "roof")  # red colonnade columns
    s.box(-7.5, 5.5, 12.55, 13.25, 3.6, 3.95, "roof")
    s.band(-7.5, 5.5, -12.5, 12.5, EAVE-0.32, EAVE, mat="trim", off=0.1)

def build():
    s = UVSculptor(PTS, T, _th)
    massing(s); openings(s); materials(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 5.6 m / total 14.5 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
