#!/usr/bin/env python3
"""Carnegie Library, Sheldon (77001504). Evidence: nomination Section 7 +
Photos viewed. 1908 Beaux Arts, one storey 54x60 ft, raised rusticated
limestone foundation, yellow brick, tiled hip roof, brick chimney west rear,
symmetrical facade, projecting entrance pavilion, classical pediment, Ionic
cornice/full entablature/pulvinated frieze/dentils, two Tuscan columns within
rusticated sandstone pilasters framing semicircular rusticated-ashlar doorway,
two windows each side wall + one each side of pavilion with label molds, six
narrow rear windows, modillion cornice, low flat-roofed concrete-block garage
attached rear. Match: top candidate 5c2ac0b1 named 'Prairie Historical Museum'
(the library's present use; nomination present-use museum), 2.9 m, 387 m2.
Outline merges library + rear garage (L-shape), modelled split. u along
front (SE), v to rear (NE). Anchor = ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '5c2ac0b1-90dd-4277-ae99-9c3746cf2adc', 'version': 2, 'outline': [[-95.8542684, 43.1799428], [-95.8543133, 43.1798358], [-95.8542929, 43.179832], [-95.8543309, 43.1797413], [-95.8541348, 43.1796937], [-95.8540956, 43.1797844], [-95.8541112, 43.1797879], [-95.8540913, 43.1798363], [-95.8541025, 43.1798394], [-95.8540762, 43.1798999], [-95.8542684, 43.1799428]]},
]
import math, sys
from pathlib import Path

REF = "77001504"; NAME = 'Carnegie Library'
GERS = "5c2ac0b1-90dd-4277-ae99-9c3746cf2adc"
ANG = -18; EAVE = 6.4; TOTAL = 9.4
WALL = [0.78, 0.62, 0.36, 1]; ROOF = [0.45, 0.28, 0.2, 1]
ACCENT = [0.2, 0.26, 0.3, 1]; TEXTURE = "brick"
ANCHOR = (-95.85418171, 43.17981935)
WKB = "0103000000010000000b00000066005e55acf657c049939c5d089745406c02b111adf657c033d307dc049745401fad20bcacf657c01b6327bc0497454095dd825badf657c0ca9e4ec30197454008180225aaf657c00c66023400974540146a9780a9f657c05e2adb2c039745406ec905c2a9f657c0b75b374a0397454014538e6ea9f657c01b9139e004974540a33b889da9f657c021c43afa04974540afd2382fa9f657c0df86bdf50697454066005e55acf657c049939c5d08974540"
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
    s.B.c = s.T(0, 0)
    return s

def massing(s):
    s.walls(-8.9,7.9,-12.0,5.5,0,EAVE)                      # 54x60ft library on outline front/sides
    s.roof_hip(-8.9,7.9,-12.0,5.5,EAVE,9.15,6.2)            # tiled hip roof
    s.walls(-3.4,2.4,-14.2,-12.0,0,6.4)                     # projecting entrance pavilion, full eave height
    s.roof_gable(-3.4,2.4,-14.2,-11.6,6.4,8.35,axis="v",over=0.5)  # raised triangular pediment
    s.walls(-8.0,5.2,5.5,11.0,0,2.9,mat="trim")             # rear concrete-block garage in outline
    s.box(-8.15,5.35,5.35,11.15,2.9,3.08,"roof")            # low flat garage roof (not hip-like)
def openings(s):
    F=((-8.9,-12.0),(7.9,-12.0)); W=((-8.9,5.5),(-8.9,-12.0)); E=((7.9,-12.0),(7.9,5.5)); R=((7.9,5.5),(-8.9,5.5))
    for u in (-6.2,5.2): s.win(F,(u+8.9)/16.8,1.35,2.2,5.3) # one window each side of pavilion
    for v in (-7.5,-1.0):
        s.win(W,(5.5-v)/17.5,1.35,2.2,5.3); s.win(E,(v+12.0)/17.5,1.35,2.2,5.3)
    for i in range(6): s.win(R,0.14+i*0.145,0.72,2.6,5.1)   # six narrow rear windows
    P=((-3.4,-14.2),(2.4,-14.2))
    s.win(P,0.5,1.9,0.75,4.4,"arch")                        # semicircular rusticated doorway
    s.win(P,0.5,0.85,6.75,7.6,"disc")                       # pediment oculus
    s.steps(P,0.5,w=2.6,top=0.75,n=4)
    for u in (-2.15,1.15): s.column(u,-14.5,0.75,5.95,r=0.38)  # full-height Tuscan columns
    for u in (-3.15,2.15):
        s.box(u-0.4,u+0.4,-14.45,-13.95,0.6,6.4,"trim")     # rusticated pilasters
        for h in (1.6,2.9,4.2): s.box(u-0.46,u+0.46,-14.5,-13.9,h,h+0.22,"wall")  # rustication joints
def refinement(s):
    s.band(-8.9,7.9,-12.0,5.5,0,1.55,mat="trim",off=0.12)   # rusticated limestone foundation
    s.band(-8.9,7.9,-12.0,5.5,5.75,6.4,off=0.16)            # Ionic cornice/entablature
    s.brackets(((-8.9,-12.0),(7.9,-12.0)),5.75,n=16)        # modillions, front
    s.brackets(((-8.9,5.5),(-8.9,-12.0)),5.75,n=16)
    s.brackets(((7.9,-12.0),(7.9,5.5)),5.75,n=16)
    s.box(-3.85,2.85,-14.65,-11.9,5.95,6.45,"trim")         # Ionic pavilion entablature
    s.brackets(((-3.4,-14.2),(2.4,-14.2)),5.95,n=8)         # dentils/modillions under pediment
    s.chimney(-6.6,3.6,7.4,9.7,w=0.85,mat="wall")            # west-rear brick chimney

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'One-storey yellow-brick block 16.8x17.5 m, hip roof to 9.15 m, pedimented pavilion+columns, rear garage.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
