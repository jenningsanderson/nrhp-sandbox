#!/usr/bin/env python3
"""Wailuku School (00000666). Evidence: Single-story native-stone school (1904), random ashlar with triangular zigzag stones, hipped roof (mansard specified, hip built), outset stone front porch with large side openings, vertical concrete entrance bands, concrete water table, small basement under left wing, composition shingles, concrete trim. Photo front viewed.
Local frame u at 85 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "00000666"; NAME = "Wailuku School"
GERS = "efc669ae-5392-4d92-b28f-a46b46da8175"
FOOTPRINTS=[
 {'gersId': 'efc669ae-5392-4d92-b28f-a46b46da8175', 'version': 4, 'outline': [[-156.505185, 20.88503], [-156.505168, 20.885212], [-156.505317, 20.885224], [-156.505334, 20.885043], [-156.505185, 20.88503]]},
]
ANG = 85; EAVE = 4.3; TOTAL = 5.35
WALL = [0.30,0.27,0.24,1]; ROOF = [0.50,0.47,0.43,1]  # dark native stone; pale composition shingles
ACCENT = [0.14,0.18,0.20,1]; TEXTURE = "stone"
ANCHOR = (-156.505251, 20.88512725)
WKB = "01030000000100000005000000c1adbb792a9063c098fa795391e234408bdf14562a9063c0d906ee409de234409ca38e8e2b9063c062a2410a9ee23440d27135b22b9063c0c18d942d92e23440c1adbb792a9063c098fa795391e23440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

# Panelize large wall planes (<=2.6 m): single-quad walls mis-sort in
# centroid/painter renderers, drawing blank triangular facets over
# openings (judge stage-4 defect, all Maui tranche A).
install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)

    # Massing / roof
    s.walls(-10.1,10.1,-7.8,7.8,0,EAVE)
    # very low shallow hip, wide eaves, barely above porch pediment (photo)
    s.roof_hip(-10.1,10.1,-7.8,7.8,EAVE,TOTAL,inset=6.5,over=1.1)
    s.walls(-3.3,3.3,-10.4,-7.7,0,0.85)  # outset stone porch base
    s.box(-3.3,3.3,-10.4,-7.7,0.85,1.0,"trim")  # porch deck
    s.roof_gable(-3.5,3.5,-10.6,-7.5,4.35,5.15,axis="v",over=0.3,gable="trim")  # low porch pediment

    # Openings / features
    front=((-10.1,-7.8),(10.1,-7.8)); back=((10.1,7.8),(-10.1,7.8))
    # five tall windows per front wing (1994 photo, left wing; right symmetric)
    for cu in (-9.45,-8.15,-6.85,-5.55,-4.25,4.25,5.55,6.85,8.15,9.45):
        s.win(front,(cu+10.1)/20.2,0.88,1.45,3.65)
    for i in range(7):  # rear classroom/library windows
        u=-8.4+i*2.8
        s.win(back,(10.1-u)/20.2,1.25,1.45,3.65)
    for seg in (((10.1,-7.8),(10.1,7.8)),((-10.1,7.8),(-10.1,-7.8))):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,1.25,1.45,3.65)
    s.win(front,0.5,2.1,1.0,3.55,"door")  # entry through porch
    for u in (-3.15,3.15):  # porch side walls with large openings (piers + lintel)
        s.box(u-0.22,u+0.22,-10.4,-9.55,0.85,4.55,"wall")
        s.box(u-0.22,u+0.22,-8.45,-7.7,0.85,4.55,"wall")
        s.box(u-0.22,u+0.22,-10.4,-7.7,3.85,4.55,"wall")
        s.box(u-0.22,u+0.22,-10.4,-7.7,0.85,1.45,"wall")
    for u in (-3.15,3.15):  # vertical concrete entrance bands
        s.box(u-0.34,u+0.34,-10.62,-10.32,0.85,4.6,"trim")
    s.box(-3.49,3.49,-10.62,-10.32,4.25,4.62,"trim")

    # Materials / refinement
    s.band(-10.1,10.1,-7.8,7.8,0.92,1.18,mat="trim",off=0.09)  # concrete water table
    s.band(-10.1,10.1,-7.8,7.8,3.92,4.3,mat="trim",off=0.08)  # eave trim
    s.box(2.75,3.55,-10.68,-10.28,0.25,1.0,"trim")  # cornerstone block, porch front corner
    s.steps(((-3.3,-10.4),(3.3,-10.4)),0.5,w=3.4,top=1.0,n=5)  # central entrance stairs

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 4.3 m / total 5.35 m (stage-5 shallow hip per photo); see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; reassigned from nearest campus footprint (see README)"}))
