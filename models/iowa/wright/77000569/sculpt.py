#!/usr/bin/env python3
"""Eagle Grove Public Library, Eagle Grove (77000569). Evidence: NPS nomination Text + Photos read/viewed
(cache-first, paced). Nomination: 1903 Carnegie, Smith & Gage, Beaux-Arts; round conical-roofed entrance pavilion at corner flanked at right angles by two 31-ft wings, curved bookstack area rear; 3 bays south, 4 east incl. rusticated sandstone basement entrance; dressed-stone raised basement, brick common bond, high diamond-paned windows with stone jack-arch lintels/sills, corner pilasters, full entablature with parapet, doorway flanked by four engaged Ionic columns, terracotta Carnegie medallion above, curved steps. Photo: red-brick corner pavilion with conical roof, parapeted wings, tall windows.
Match: Assumptive candidate da4fc35a score 19.1 dist 20.9 m, 1180.8 m2 — rejected as the historic plan on size/shape; modelled documented form centred on its anchor, held wrong-building, rematch to d2dae5a1 (Historical Society) owed by coordinator.
footprintProblem: wrong-building. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'da4fc35a-54f8-4884-a6cf-044de7eb657e', 'version': 4, 'outline': [[-93.906966, 42.66449], [-93.906802, 42.664492], [-93.906806, 42.664632], [-93.907181, 42.664627], [-93.907178, 42.664489], [-93.907116, 42.66449], [-93.907116, 42.664459], [-93.907085, 42.664459], [-93.907085, 42.664485], [-93.907041, 42.664485], [-93.907039, 42.664418], [-93.907219, 42.664416], [-93.907215, 42.664242], [-93.906967, 42.664245], [-93.906968, 42.664284], [-93.90681, 42.664286], [-93.906814, 42.664464], [-93.906965, 42.664462], [-93.906966, 42.66449]]},
]
import math, sys
from pathlib import Path

REF = "77000569"; NAME = 'Eagle Grove Public Library'
GERS = "da4fc35a-54f8-4884-a6cf-044de7eb657e"
ANG = 0; EAVE = 6.3; TOTAL = 9.0
WALL = [0.58, 0.36, 0.27, 1]; ROOF = [0.34, 0.32, 0.3, 1]
ACCENT = [0.2, 0.26, 0.32, 1]; TEXTURE = "brick"
ANCHOR = (-93.90701795, 42.66444281)
WKB = "010300000001000000130000002a858abb0b7a57c08884effd0d554540965b5a0d097a57c0bd3b8d0f0e554540aeb4311b097a57c0aff1f4a512554540f262bc410f7a57c03246da7c12554540da09e5330f7a57c0e18739f70d554540c98a86310e7a57c08884effd0d554540768c2b2e0e7a57c0a0843efd0c554540820cd3ad0d7a57c0f38299000d554540404b57b00d7a57c0c91759d70d5545402f281df60c7a57c0469561dc0d554540882b67ef0c7a57c0be2d58aa0b5545409f33b3e00f7a57c0ca3736960b55454033dc80cf0f7a57c0d9113ddf055545401243bcbf0b7a57c0740415fa05554540fa00eec30b7a57c085df974407554540190c642c097a57c0bb963556075545404fc3013e097a57c01d3059260d554540a1e69ab80b7a57c011f868160d5545402a858abb0b7a57c08884effd0d554540"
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
    s.walls(-9.0,6.0,-9.0,-2.0,0,EAVE)                           # south wing (31 ft + pavilion)
    s.walls(2.0,9.0,-2.0,9.0,0,EAVE)                             # east wing at right angle
    s.cyl(6.0,-6.0,3.15,0,EAVE,mat="wall",seg=20)                # round entrance pavilion, SE corner
    s.cone(6.0,-6.0,3.45,EAVE,8.35,seg=20)                       # low conical pavilion roof
    arc=[(-3.8+3.9*math.cos(math.radians(a)),4.2+3.9*math.sin(math.radians(a))) for a in range(0,271,30)]
    s.prism(arc,0,5.85,"wall",cap="roof")                         # curved bookstack rear, FLAT cap (no disc/cone)
    s.band(-9.0,6.0,-9.0,-2.0,EAVE,EAVE+0.55,mat="trim",off=0.14)  # parapet/entablature
    s.band(2.0,9.0,-2.0,9.0,EAVE,EAVE+0.55,mat="trim",off=0.14)
    s.box(-8.7,5.7,-8.7,-2.3,EAVE+0.42,EAVE+0.58,"roof")         # flat roof behind parapet, south wing
    s.box(2.3,8.7,-1.7,8.7,EAVE+0.42,EAVE+0.58,"roof")           # flat roof behind parapet, east wing
def openings(s):
    S=((-9.0,-9.0),(6.0,-9.0)); E=((9.0,-2.0),(9.0,9.0))
    for u in (-6.8,-3.4,0.0): s.win(S,(u+9.0)/15.0,1.25,2.15,5.35)   # 3 south bays, diamond-paned
    for v in (-0.2,2.6,5.4,8.0): s.win(E,(v+2.0)/11.0,1.25,2.15,5.35)  # 4 east bays
    for u in (-6.8,-3.4,0.0): s.win(S,(u+9.0)/15.0,0.95,0.35,1.35)   # basement windows
    d=(6.0+2.34,-6.0-2.34)                                       # SE diagonal door point on pavilion
    s.win(((d[0]-1.1,d[1]+1.1),(d[0]+1.1,d[1]-1.1)),0.5,1.35,1.05,3.75,"door")
    s.win(((d[0]-1.1,d[1]+1.1),(d[0]+1.1,d[1]-1.1)),0.5,1.15,4.5,5.65,"disc")  # terracotta Carnegie medallion
    for v in (0.5,4.0,7.5): s.win(((9.0,9.0),(2.0,9.0)),(9.0-v)/7.0,1.1,2.15,5.35)
    for u in (-7.0,-3.5): s.win(((-9.0,2.0),(-9.0,-9.0)),(2.0-u)/11.0,1.1,2.15,5.35)
def refinement(s):
    s.band(-9.0,6.0,-9.0,-2.0,0,1.55,mat="trim",off=0.12)        # dressed-stone raised basement
    s.band(2.0,9.0,-2.0,9.0,0,1.55,mat="trim",off=0.12)
    s.cyl(6.0,-6.0,3.42,0,1.55,mat="trim",seg=20)
    s.cyl(6.0,-6.0,3.42,5.85,6.35,mat="trim",seg=20)             # pavilion entablature
    s.band(-9.0,6.0,-9.0,-2.0,5.85,6.32,mat="trim",off=0.14)
    s.band(2.0,9.0,-2.0,9.0,5.85,6.32,mat="trim",off=0.14)
    for a in (225,245,265,285):                                  # four engaged Ionic columns flanking door
        x=6.0+3.28*math.cos(math.radians(a)); y=-6.0+3.28*math.sin(math.radians(a)); s.column(x,y,1.05,5.85,r=0.23)
    for cx,cy in ((-9.0,-9.0),(9.0,-2.0),(9.0,9.0),(-9.0,-2.0)): s.box(cx-0.28,cx+0.28,cy-0.28,cy+0.28,1.55,5.85,"trim")  # corner pilasters
    s.steps(((7.2,-9.4),(9.4,-7.2)),0.5,w=2.6,top=1.0,n=4)       # curved-look entrance steps

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.3 m, total 9.0 m; stage-5 fix: hip wing roofs and giant rear disc removed, flat parapeted roofs + flat-capped curved stacks, stronger Ionic columns/medallion/pilasters; still wrong-building pending rematch; held: Index outline is a 34x43 m, 1180 m2 complex 20.9 m from the NRHP point, far larger than the 1903 Carnegie (31-ft wings, round entrance pavilion); candidate d2dae5a1 named Eagle Grove Historical Society (the museum use in the nomination) 42 m east is likely the historic building. Historic form modelled centred on anchor pending rematch.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
