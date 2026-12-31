#!/usr/bin/env python3
"""Ward, George R., House (16000029). Evidence: One-story H-plan bungalow 3319sqft, complex steep gable asphalt-shingle roof six gable ends, flat porch/rear roofs, weatherboard-as-shingle + brick, recessed front porch 4 columns metal awning, plate-glass + octagonal bay, jalousies, shutters, brick chimney. Photo viewed NE facade roofline/chimney. Servants/garage/bomb shelter/pond not modelled.
Local frame u at -92.2 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "16000029"; NAME = 'Ward, George R., House'
GERS = "f00d19c4-24f7-4208-9f80-2a5948819d90"
FOOTPRINTS=[
 {'gersId': 'f00d19c4-24f7-4208-9f80-2a5948819d90', 'version': 4, 'outline': [[-157.822096, 21.308945], [-157.822171, 21.308948], [-157.822177, 21.308804], [-157.822094, 21.308801], [-157.822098, 21.308712], [-157.822023, 21.30871], [-157.82202, 21.308792], [-157.821961, 21.30879], [-157.821958, 21.308848], [-157.821972, 21.308849], [-157.821967, 21.30896], [-157.822044, 21.308963], [-157.822046, 21.308925], [-157.822097, 21.308927], [-157.822096, 21.308945]]},
]
ANG = -92.2; EAVE = 3.3; TOTAL = 6.6
WALL = [0.93, 0.91, 0.85, 1]; ROOF = [0.36, 0.32, 0.3, 1]; ACCENT = [0.45, 0.28, 0.22, 1]; TEXTURE = "clapboard"
ANCHOR = (-157.8220517142857, 21.308855285714287)
WKB = "0103000000010000000f0000008445459c4eba63c04243ff04174f354007978e394fba63c0242a5437174f3540c0d023464fba63c0bddf68c70d4f35409c8713984eba63c0dbf813950d4f35406d0377a04eba63c0fce1e7bf074f3540eab12d034eba63c0bbf2599e074f35400e15e3fc4dba63c0354415fe0c4f3540ccb227814dba63c0f35487dc0c4f3540f015dd7a4dba63c05d6f9ba9104f3540494739984dba63c0fd6662ba104f354085ecbc8d4dba63c0acc5a700184f3540f0fb372f4eba63c08eacfc32184f3540d8b969334eba63c0b3ea73b5154f354079245e9e4eba63c0f5d901d7154f35408445459c4eba63c04243ff04174f3540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization, P)

install_panelization(Builder, [False, 2.6])  # plain weatherboard planes
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
a, b, c, d = (-11.9, 16.0, -12.8, 9.7)  # footprint bounds in UV frame (m)
S = ((a, c), (b, c)); N = ((b, d), (a, d)); E = ((b, c), (b, d)); W = ((a, d), (a, c))


def build():
    s = UVSculptor(PTS, T, _th)
    pts = [(-9.7, -5.0), (-9.8, -12.8), (6.2, -12.8), (6.2, -4.1), (16.0, -4.2),
           (15.9, 3.6), (6.9, 3.6), (6.8, 9.7), (0.4, 9.7), (0.4, 8.3),
           (-11.9, 8.3), (-11.9, 0.3), (-7.7, 0.3), (-7.7, -5.0)]
    s.prism(pts, 0, EAVE, mat="wall")
    # Three steep gables = the documented six gable ends (2 + 2 wing ends,
    # east/west centre-bar ends), centre bar lowered so ends articulate.
    s.roof_gable(-9.8, 6.2, -12.8, -4.1, EAVE, TOTAL, axis="u", over=0.55)
    s.roof_gable(-11.9, 6.8, 0.3, 9.7, EAVE, TOTAL, axis="u", over=0.55)
    s.roof_gable(-7.7, 16.0, -4.2, 3.6, EAVE + 0.1, TOTAL - 0.85, axis="v", over=0.5)
    # Louvered vent in every gable end + cornice returns at the front ends.
    for seg in (((-9.8, -12.8), (-9.8, -4.1)), ((6.2, -12.8), (6.2, -4.1)),
                ((-11.9, 0.3), (-11.9, 8.3)), ((6.8, 0.3), (6.8, 9.7)),
                ((-7.7, -4.2), (-7.7, 3.6)), ((16.0, -4.2), (16.0, 3.6))):
        (p, q) = seg
        s.seg((p[0] + (q[0] - p[0]) * 0.42, p[1] + (q[1] - p[1]) * 0.42),
              (p[0] + (q[0] - p[0]) * 0.58, p[1] + (q[1] - p[1]) * 0.58),
              4.05, 4.85, mat="roof", off=0.06)  # louvered vent panel
    for (u, v) in ((6.35, -12.5), (6.35, -4.4), (6.95, 0.6), (6.95, 9.4)):
        s.box(u - 0.16, u + 0.16, v - 0.55, v + 0.55, 3.18, 3.42, "trim")
    # Recessed front porch: four columns, sliding entry doors, and the
    # metal awning sloping over the full porch width.
    s.roof_shed_u(13.0, 17.0, -4.45, 3.85, 3.5, 2.92, over=0.1, mat="trim")
    for v in (-3.4, -1.2, 1.0, 3.0):
        s.column(16.1, v, 0, 3.0, r=0.13)
    s.win(((16.0, -4.2), (16.0, 3.6)), 0.5, 2.6, 0.2, 2.7, "door")
    s.steps(((16.6, -4.2), (16.6, 3.6)), 0.5, w=3.0, top=0.45, n=3)
    # Jalousie windows in a regular rhythm on every elevation (the
    # documented remainder-of-windows type), modest and evenly sized.
    def jal(seg, ts):
        for t in ts:
            s.win(seg, t, 0.95, 1.05, 2.45)
    jal(((-9.8, -12.8), (6.2, -12.8)), (0.14, 0.36, 0.58, 0.8))
    jal(((-11.9, 8.3), (6.8, 8.3)), (0.12, 0.32, 0.52, 0.72, 0.9))
    jal(((-9.8, -4.1), (6.2, -4.1)), (0.25, 0.55, 0.85))
    jal(((-11.9, 0.3), (6.8, 0.3)), (0.3, 0.62))
    jal(((6.2, -4.15), (13.0, -4.2)), (0.3, 0.7))
    jal(((6.9, 3.6), (15.9, 3.6)), (0.25, 0.55, 0.82))
    jal(((16.0, -4.2), (16.0, 3.6)), (0.14, 0.86))
    jal(((-11.9, 0.3), (-11.9, 8.3)), (0.3, 0.7))
    # East gable plate glass with attached decorative shutters flanking.
    s.win(((6.2, -12.8), (6.2, -4.1)), 0.5, 1.9, 0.95, 2.75)
    for v in (-10.05, -6.85):
        s.box(6.18, 6.34, v - 0.3, v + 0.3, 0.95, 2.75, "roof")
    # Octagonal bay at the west gable: plate-glass centre lite, jalousie
    # flanks on the diagonal facets, shutters flanking in turn.
    cu, cv, r = -10.15, -8.45, 1.65
    bay = [(cu + r * math.cos(math.pi / 8 + i * math.pi / 4),
            cv + r * math.sin(math.pi / 8 + i * math.pi / 4)) for i in range(8)]
    s.prism(bay, 0.35, 2.9, mat="wall", cap="roof")
    s.win((bay[3], bay[4]), 0.5, 1.05, 0.85, 2.6)          # centre plate glass
    s.win((bay[2], bay[3]), 0.5, 0.8, 0.95, 2.5)           # jalousie flank
    s.win((bay[4], bay[5]), 0.5, 0.8, 0.95, 2.5)           # jalousie flank
    for p in (bay[2], bay[5]):
        s.box(p[0] - 0.09, p[0] + 0.09, p[1] - 0.3, p[1] + 0.3, 0.95, 2.5, "roof")
    s.chimney(-2.0, 5.0, 4.6, 7.4, w=0.85, mat="accent")  # brick chimney
    for p, q in (((-9.8, -12.8), (6.2, -12.8)), ((-11.9, 8.3), (0.4, 8.3)),
                 ((6.9, 3.6), (15.9, 3.6)), ((6.2, -4.1), (16.0, -4.2))):
        s.seg(p, q, 0, 0.5, mat="accent", off=0.07)  # foundation / grillwork base
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.3 m / total 6.6 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
