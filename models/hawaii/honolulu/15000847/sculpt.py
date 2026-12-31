#!/usr/bin/env python3
"""Guard, J.B., House (15000847). Evidence: One-story Dickey house: steep double-pitch hipped wood-shake roof (upper 10/12, lower 6/12, transition 3.5ft from rafter ends), L roof over garage/breezeway/kitchen/living/open lanai/guest, separate hip master, flat enclosed-lanai roof ocean side, white stucco CMU, patterned masonry grillwork, chimney art-deco fluted cap. Photos viewed: rear ocean elevation + courtyard (shake roof, white walls, sliders).
Local frame u at 10.8 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "15000847"; NAME = 'Guard, J.B., House'
GERS = "161111e6-1d18-4100-b57d-f056a26713ee"
FOOTPRINTS=[
 {'gersId': '161111e6-1d18-4100-b57d-f056a26713ee', 'version': 4, 'outline': [[-157.7087395, 21.2755708], [-157.7087431, 21.2755886], [-157.7084805, 21.2756356], [-157.7085001, 21.2757311], [-157.7085467, 21.2757228], [-157.708573, 21.2758506], [-157.7087851, 21.2758126], [-157.7087734, 21.2757556], [-157.7088085, 21.2757494], [-157.7087886, 21.2756529], [-157.7088015, 21.2756506], [-157.7087835, 21.275563], [-157.7087395, 21.2755708]]},
]
ANG = 10.8; EAVE = 3.1; TOTAL = 6.4
WALL = [0.94, 0.92, 0.87, 1]; ROOF = [0.56, 0.47, 0.38, 1]; ACCENT = [0.3, 0.26, 0.22, 1]; TEXTURE = "stucco"
ANCHOR = (-157.708693625, 21.275690299999997)
WKB = "0103000000010000000d00000045bc75feadb663c089bbd5ce8b46354080780206aeb663c0822678f98c463540522b4cdfabb663c0049dff0d90463540cfd66608acb663c078fd3850964635400a06216aacb663c0f5c2f8c49546354084ba48a1acb663c0fc9419259e4635408c0c175eaeb663c021d390a79b463540cba88d45aeb663c059b043eb974635400fd4298faeb663c041e43e8397463540e2186e65aeb663c02d8c3e309146354062bb7b80aeb663c06e1fa80991463540390ebc5aaeb663c0d6fcf84b8b46354045bc75feadb663c089bbd5ce8b463540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization, P)

install_panelization(Builder, [False, 2.6])  # plain stucco planes
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
a, b, c, d = (-11.8, 20.6, -12.1, 15.1)  # footprint bounds in UV frame (m)
S = ((a, c), (b, c)); N = ((b, d), (a, d)); E = ((b, c), (b, d)); W = ((a, d), (a, c))


def build():
    s = UVSculptor(PTS, T, _th)
    # L-plan prism with a real breezeway/open-lanai notch carved into the
    # long wall (u 1.5..7.0, recessed to v=-9.4) under the continuous roof.
    pts = [(-7.1, -12.1), (1.5, -12.1), (1.5, -9.4), (7.0, -9.4), (7.0, -12.1),
           (20.6, -12.1), (20.6, 0.7), (15.6, 0.7), (15.6, 15.1), (-6.8, 15.1),
           (-6.8, 8.6), (-10.5, 8.6), (-10.5, -2.2), (-11.8, -2.2), (-11.8, -12.1)]
    s.prism(pts, 0, EAVE, mat="wall")
    # Dickey double-pitch hips with deep eaves and a clear pitch break:
    # shallow 6/12 lower skirt, steep 10/12 upper. Main hip starts east of
    # the ocean enclosed lanai, which gets its own nearly flat roof.
    s.roof_hip(-6.8, 20.6, -12.1, 0.7, 3.08, 4.4, inset=2.3, over=1.15)
    s.roof_hip(-6.8, 20.6, -12.1, 0.7, 4.2, TOTAL, inset=6.8, over=-2.1)
    s.roof_hip(-6.8, 15.6, 0.7, 15.1, 3.08, 4.4, inset=2.3, over=1.15)
    s.roof_hip(-6.8, 15.6, 0.7, 15.1, 4.2, TOTAL - 0.4, inset=6.2, over=-2.1)
    s.box(-12.6, -6.5, -12.9, 1.4, 3.05, 3.32, "roof")  # flat enclosed-lanai roof
    s.band(-12.6, -6.5, -12.9, 1.4, 3.32, 3.5, mat="trim", off=0.05)  # parapet lip
    # Facade at photo scale: modest sliders (two horizontal muntins in the
    # originals) with pale patterned-masonry grill panels between them,
    # mostly white stucco showing. No oversized black panels.
    for u in (-4.5, 10.5, 14.5, 18.0):
        s.win(((u - 1.6, -12.1), (u + 1.6, -12.1)), 0.5, 1.55, 0.75, 2.5)
    for u in (-1.5, 8.8, 12.5, 16.3):
        s.win(((u - 0.8, -12.1), (u + 0.8, -12.1)), 0.5, 0.85, 1.35, 2.6, mat="trim")
    for u in (-3.0, 3.0, 9.0):
        s.win(((u - 1.4, 15.1), (u + 1.4, 15.1)), 0.5, 1.4, 0.8, 2.45)
    s.win(((12.6, 15.1), (14.2, 15.1)), 0.5, 0.85, 1.35, 2.6, mat="trim")  # grill
    # Open-lanai recess: columns at the mouth, entry doors on the back
    # wall, floor slab; garage bay at the east end with grill beside it.
    for u in (1.9, 4.25, 6.6):
        s.column(u, -11.9, 0, 2.95, r=0.13)
    s.box(1.5, 7.0, -12.3, -9.4, 0.02, 0.18, "trim")
    s.win(((2.6, -9.4), (5.9, -9.4)), 0.5, 2.6, 0.15, 2.6, "door")  # entry sliders
    s.win(((20.6, -9.6), (20.6, -5.4)), 0.5, 3.5, 0.1, 2.55, "door")  # garage
    s.win(((20.6, -4.2), (20.6, -2.6)), 0.5, 0.85, 1.35, 2.6, mat="trim")  # garage grill
    s.win(((-11.8, -9.5), (-11.8, -4.5)), 0.5, 3.2, 0.35, 2.6)  # enclosed-lanai glass
    # Stucco chimney, enlarged, with art-deco fluted cap: stepped slabs
    # and corner flutes above the roof.
    s.chimney(2.0, 7.5, 4.0, 6.85, w=1.3, mat="wall")
    s.box(1.22, 2.78, 6.72, 8.28, 6.85, 7.02, "trim")
    for du in (-0.62, 0.62):
        for dv in (-0.62, 0.62):
            s.box(2.0 + du - 0.11, 2.0 + du + 0.11, 7.5 + dv - 0.11,
                  7.5 + dv + 0.11, 6.7, 7.22, "wall")  # fluted corners
    s.box(1.45, 2.55, 6.95, 8.05, 7.14, 7.3, "trim")
    s.seg((-6.8, -12.1), (1.5, -12.1), 2.8, 2.98, mat="trim", off=0.08)
    s.seg((7.0, -12.1), (20.6, -12.1), 2.8, 2.98, mat="trim", off=0.08)
    s.box(-13.2, -11.7, -11, -3, 0.05, 0.25, "trim")  # ocean lanai slab
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.1 m / total 6.4 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
