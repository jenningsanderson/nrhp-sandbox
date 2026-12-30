#!/usr/bin/env python3
"""First National Bank Building, 502 S. Main St., Rock Springs (80004054).
Evidence: Section 7 read; Photos 1 (NW facade), 2 (NW+NE), 3 (NW+SW) viewed. 40x140 ft
rectangular 3-storey + basement row/end building, 3 bays across main (NW) facade, glazed
architectural terra cotta on N/S/W facades, brick stretcher-bond east facade, plinth, belt
course at first-floor height, terra-cotta panels at third storey, sloping roof obscured by
parapet with entablature on three sides, decorated pediment/sign on north facade, single
exterior stack chimney, flat openings with decorated heads, two-sash mullioned main windows
with six-pane transom, upper windows fixed centre pane flanked by double-hung sidelights
with three-sash transom and lugsills, central north double-leaf door with double-curved
pediment head and engaged columns, SW-corner first-floor drive-in alteration (1969).
Match: exact-name top candidate, point-in-footprint, footprint 12.6x43.2 m = 41x142 ft
against nomination 40x140 ft. u=NE along facade, v=NW; facade at +v.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stages: 1 massing, 2 openings/features, 3 materials/refinement (candidate = stage 3)."""
FOOTPRINTS=[
 {'gersId': '7d62c03a-a0c0-4c60-a3be-21ebed430c45', 'version': 1, 'outline': [[-109.2194325, 41.5863878], [-109.2197281, 41.5867048], [-109.2198509, 41.5866408], [-109.2195554, 41.5863237], [-109.2194325, 41.5863878]]},
]
import math, sys
from pathlib import Path
REF = '80004054'; NAME = 'First National Bank Building'
GERS = '7d62c03a-a0c0-4c60-a3be-21ebed430c45'
ANG = 34; EAVE = 11.4; TOTAL = 12.6
WALL = [0.92, 0.88, 0.78, 1]; ROOF = [0.35, 0.34, 0.33, 1]
ACCENT = [0.16, 0.18, 0.22, 1]; TEXTURE = 'ashlar'
ANCHOR = (-109.219641725, 41.586514275)
WKB = '010300000001000000050000007dcb9c2e0b4e5bc0fee263c10ecb4440c8e07206104e5bc0ff33942419cb4440c15f8209124e5bc0e83fb50b17cb444041aa17320d4e5bc0532faea70ccb44407dcb9c2e0b4e5bc0fee263c10ecb4440'
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4, shed_v_step=30.0)
    s.walls(-6.3, 6.3, -21.4, 21.4, 0, EAVE)
    s.band(-6.3, 6.3, -21.4, 21.4, EAVE, TOTAL - 0.5, mat="wall", off=0.12)  # parapet
    s.roof_shed_v(-6.0, 6.0, -21.0, 21.0, 11.2, 12.0, over=0.05)  # sloping roof behind parapet
    s.box(-6.3, -5.4, -19.5, -18.4, 0, 14.2, "accent")  # exterior stack chimney, SE end of SW side
    F = ((-6.3, 21.4), (6.3, 21.4)); SW = ((-6.3, -21.4), (-6.3, 21.4)); NE = ((6.3, 21.4), (6.3, -21.4)); BK = ((6.3, -21.4), (-6.3, -21.4))
    s.win(F, 0.5, 1.9, 0.15, 3.1, "door")  # central double-leaf door
    for t in (0.18, 0.82):
        s.win(F, t, 2.6, 0.7, 3.9)  # tall main windows + transom read
    for fl in (5.0, 8.5):
        for t in (0.18, 0.5, 0.82):
            s.win(F, t, 2.5, fl, fl + 2.3)  # upper 3 bays x2 floors
    for i in range(7):  # SW long side bays
        t = 0.08 + i * 0.14
        s.win(SW, t, 1.7, 5.0, 7.3); s.win(SW, t, 1.7, 8.5, 10.8)
        if i >= 4: s.win(SW, t, 1.9, 0.7, 3.9)  # ground tall windows toward NW end
    s.win(SW, 0.16, 5.5, 0.4, 3.4)  # SW drive-in alteration opening (1969)
    for i in range(6):  # NE brick side, plainer upper windows
        t = 0.12 + i * 0.16
        s.win(NE, t, 1.4, 5.2, 7.3); s.win(NE, t, 1.4, 8.7, 10.8)
    for t in (0.3, 0.7):
        s.win(BK, t, 1.5, 5.2, 7.3); s.win(BK, t, 1.5, 8.7, 10.8)
    s.win(BK, 0.5, 1.2, 0.15, 2.6, "door")
    s.band(-6.3, 6.3, -21.4, 21.4, 11.55, 12.15, mat="trim", off=0.28)  # entablature cornice
    s.band(-6.3, 6.3, -21.4, 21.4, 4.15, 4.45, mat="trim", off=0.14)  # belt course
    s.band(-6.3, 6.3, -21.4, 21.4, 0, 0.65, mat="trim", off=0.1)  # plinth
    s.seg((6.3, 21.4), (6.3, -21.4), 0, EAVE, "accent", off=0.03)  # brick east facade overlay
    for t in (0.18, 0.5, 0.82):  # terra-cotta third-storey panels on facade
        u = -6.3 + 12.6 * t
        s.box(u - 1.35, u + 1.35, 21.4, 21.58, 10.95, 11.5, "trim")
    for u in (-5.2, 5.2):
        s.box(u - 0.28, u + 0.28, 21.4, 21.62, 9.2, 10.5, "trim")  # facade cartouches
    s.box(-3.6, 3.6, 21.25, 21.62, 12.15, 12.6, "trim")  # decorated pediment/sign panel
    s.cyl(0, 21.45, 0.16, 12.6, 13.5, mat="trim")  # pediment finial
    s.box(-1.35, 1.35, 21.4, 21.75, 3.55, 3.95, "trim")  # door pediment head
    for u in (-1.25, 1.25):
        s.column(u, 21.62, 0.15, 3.55, r=0.17)  # engaged door columns
    s.steps(F, 0.5, w=2.6, top=0.3, n=2)
    return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'Three storeys: ground 4.2 m, upper floors 3.4 m each, parapet/cornice to 12.6 m, from nomination (40x140 ft, 3 storeys) and Photos 1-3 proportion.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "pending-judge"}))
