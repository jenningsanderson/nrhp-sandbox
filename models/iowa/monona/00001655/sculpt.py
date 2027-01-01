#!/usr/bin/env python3
"""Mann School No. 2 (00001655). Evidence: nomination Section 7 + Photos viewed.
1884 one-room country school, standard rectangular form, 1920s east-end cloakroom/basement-stair addition, cement-block foundation over clay base, traditional gable roof, weatherboard siding, bank of 4 windows north and south (4/4 double-hung evenly spaced on original building, one window on extension), weathered cedar shingles, single door into cloakroom, outside basement entrance. Photos: white weatherboard, gable-end door, 4 tall side windows, brick chimney at gable, small stove pipe.
Match: Top candidate point-in-footprint 80.0 m2 rectangle 11.6x6.9 m, fits school+addition; modelled full outline, addition as east 3 m.
Anchor = footprint ring vertex-mean. No arguments; writes candidate.gltf
beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'b6b91234-4806-435a-9cb2-f03bbe05195c', 'version': 4, 'outline': [[-95.953445, 41.929952], [-95.953445, 41.92989], [-95.953305, 41.92989], [-95.953305, 41.929952], [-95.953445, 41.929952]]},
]
import math, sys
from pathlib import Path
REF = "00001655"; NAME = 'Mann School No. 2'
GERS = "b6b91234-4806-435a-9cb2-f03bbe05195c"
ANG = 0; EAVE = 3.5; TOTAL = 5.8
WALL = [0.9, 0.87, 0.8, 1]; ROOF = [0.45, 0.4, 0.36, 1]
ACCENT = [0.4, 0.32, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-95.95337500, 41.92992100)
WKB = "0103000000010000000500000039622d3e05fd57c0c66cc9aa08f7444039622d3e05fd57c05070b1a206f744404087f9f202fd57c05070b1a206f744404087f9f202fd57c0c66cc9aa08f7444039622d3e05fd57c0c66cc9aa08f74440"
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
def _sculptor():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    return s
def massing(s):
    s.walls(-5.8,5.8,-3.45,3.45,0,EAVE)                      # rectangular school + east cloakroom addition
    s.roof_gable(-5.8,5.8,-3.45,3.45,EAVE,TOTAL,axis="u",over=0.4)  # traditional gable, cedar shingles
def openings(s):
    S=((-5.8,-3.45),(5.8,-3.45)); N=((5.8,3.45),(-5.8,3.45))
    for t in (0.16,0.38,0.6,0.82): s.win(S,t,0.95,1.2,2.9); s.win(N,t,0.95,1.2,2.9)  # bank of 4 windows each side
    s.win(S,0.95,0.85,1.2,2.7)                               # one window on extension
    s.win(((-5.8,3.45),(-5.8,-3.45)),0.5,1.05,0.1,2.5,"door")  # gable-end door (photo)
    s.win(((5.8,-3.45),(5.8,3.45)),0.5,1.0,0.1,2.5,"door")     # cloakroom door, east addition
    s.steps(((-5.8,3.45),(-5.8,-3.45)),0.5,w=1.5,top=0.35,n=2)
def refinement(s):
    s.band(-5.8,5.8,-3.45,3.45,0,0.55,mat="trim",off=0.07)   # cement-block foundation
    s.box(2.75,2.9,-3.5,3.5,0,EAVE,"trim")                    # seam at 1920s addition
    s.chimney(-5.2,0,4.6,6.4,w=0.65,mat="accent")             # gable chimney
    s.cyl(3.8,0,0.09,5.2,6.1,mat="accent",seg=8)              # stove pipe
def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.5 m, total 5.8 m; footprint_problem none.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 3, "status": "held-pending-independent-judge"}))
