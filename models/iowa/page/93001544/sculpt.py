#!/usr/bin/env python3
"""White, W. T. S., House and Carriage House, Clarinda (93001544). Evidence: NPS nomination Text + Photos read/viewed
(cache-first, paced). Section 7: 1906, 2-1/2 story wood-frame Colonial Revival/Queen Anne, main block 40x40 ft, clapboard, saddleback/cross-gabled shingled roof, east front porch across entire front on ten Tuscan columns with dentil cornice and brick piers, hipped gable with cameo leaded window above porch, south bay each level with balcony railing, north stained-glass bay, diamond-light second-storey sash, attic window bands, two gabled dormers east slope, two brick chimneys; carriage house west, 2 story 25x30 ft, hipped roof, tin cupola. Photo: white cross-gabled house, columned wrap porch, grouped columns, steep gables.
Match: Assumptive candidate b54427af score 23.8 dist 16.2 m, 225.4 m2; size matches 40x40 ft main + east/west porches + side bays, accepted as house. Carriage house separate.
footprintProblem: one-of-several. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'b54427af-f341-4c11-929a-af38dc576eda', 'version': 2, 'outline': [[-95.0383, 40.741679], [-95.038301, 40.741657], [-95.038116, 40.741654], [-95.038113, 40.741773], [-95.038319, 40.741776], [-95.038322, 40.741679], [-95.0383, 40.741679]]},
]
import math, sys
from pathlib import Path

REF = "93001544"; NAME = 'White, W. T. S., House and Carriage House'
GERS = "b54427af-f341-4c11-929a-af38dc576eda"
ANG = 0; EAVE = 7.6; TOTAL = 11.4
WALL = [0.93, 0.91, 0.86, 1]; ROOF = [0.32, 0.31, 0.3, 1]
ACCENT = [0.2, 0.24, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-95.03825310, 40.74169956)
WKB = "01030000000100000007000000bf3b438273c257c07a11b754ef5e44407d7ac78473c257c050acae9eee5e44403edcc47f70c257c04a79ad84ee5e44405b23827170c257c0fb873e69f25e44408f13cbd273c257c0bff9c385f25e4440b38d89de73c257c0cd0f1258ef5e4440bf3b438273c257c07a11b754ef5e4440"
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
    s.B.c = s.T(3.0, 1.75)
    return s

def massing(s):
    s.walls(-3.1,9.1,-4.35,7.85,0,EAVE)                          # 40x40 ft main block, front east
    s.roof_gable(-3.1,9.1,-4.35,7.85,EAVE,11.2,axis="u",over=0.45)  # east-facing front gable
    s.roof_gable(-1.0,7.5,-4.35,7.85,EAVE,10.9,axis="v",over=0.4)   # cross gable (south gable in photo)
    s.box(9.0,11.95,-4.55,8.05,0,0.35,"trim")                    # east porch floor, open between columns
    s.box(9.0,11.95,-4.55,8.05,3.35,3.62,"roof")                 # porch roof
    s.walls(-5.8,-3.1,-2.5,6.0,0,3.2)                            # enclosed back porch west
    s.box(-5.95,-3.0,-2.65,6.15,3.2,3.45,"roof")
    s.walls(3.8,8.2,-5.0,-4.35,0,6.9)                            # south bay, both levels
    s.walls(0.5,4.5,7.85,8.5,0,6.9)                              # north stained-glass bay
    s.chimney(6.8,4.6,9.2,12.0,w=0.85); s.chimney(3.0,1.8,10.0,12.3,w=0.95)
def openings(s):
    E=((9.1,-4.35),(9.1,7.85)); S=((-3.1,-4.35),(9.1,-4.35)); N=((9.1,7.85),(-3.1,7.85))
    s.win(E,0.5,1.5,0.25,2.75,"door")                            # main entrance east
    for v in (-2.6,6.2): s.win(E,(v+4.35)/12.2,1.45,0.9,2.9)     # leaded two-part windows
    for v in (-2.8,0.2,3.2,6.2): s.win(E,(v+4.35)/12.2,1.0,4.35,6.55)  # diamond-light upper sash
    for v in (0.55,1.75,2.95): s.win(E,(v+4.35)/12.2,0.62,8.3,9.65)  # grouped attic sash, front gable (not cameo)
    for v in (-3.2,-1.6,0.0,3.4,5.0,6.6): s.win(E,(v+4.35)/12.2,0.65,6.95,7.5)  # attic window band, east
    for u in (-2.2,-0.6,5.6,7.2): s.win(S,(u+3.1)/12.2,0.55,6.75,7.35)           # attic band, south
    for u in (-1.5,1.2): s.win(S,(u+3.1)/12.2,1.05,0.95,2.9); s.win(S,(u+3.1)/12.2,1.0,4.35,6.55)
    s.win(((3.8,-5.0),(8.2,-5.0)),0.5,1.6,0.95,2.95); s.win(((3.8,-5.0),(8.2,-5.0)),0.5,1.6,4.3,6.6)
    for u in (-1.5,6.8): s.win(N,(9.1-u)/12.2,1.0,0.95,2.9); s.win(N,(9.1-u)/12.2,1.0,4.35,6.55)
    s.win(((4.5,8.5),(0.5,8.5)),0.5,1.7,1.0,3.1); s.win(((4.5,8.5),(0.5,8.5)),0.5,1.7,4.3,6.6)
    for v in (-1.0,4.8): s.dormer(9.35,v,"E",7.65,w=1.5,h=1.95,depth=2.2)  # pair of gabled dormers, EAST slope of cross gable
    s.steps(((11.8,-1.5),(11.8,5.0)),0.5,w=3.2,top=0.55,n=3)
def refinement(s):
    s.band(-3.1,9.1,-4.35,7.85,0,0.65,mat="trim",off=0.1)        # brick-over-concrete basement
    s.band(-3.1,9.1,-4.35,7.85,7.25,7.62,mat="trim",off=0.13)    # dentil cornice band
    for v in (-4.1,-3.75,-2.0,-0.3,1.4,3.1,4.8,6.5,7.35,7.7): s.column(11.55,v,0.35,3.35,r=0.16)  # ten Tuscan columns, grouped at corners
    for i in range(28): s.box(11.82,11.98,-4.4+i*0.45,-4.22+i*0.45,3.12,3.34,"trim")  # porch dentil cornice
    for v in (-4.1,-2.0,-0.3,1.4,3.1,4.8,6.5,7.7): s.box(11.38,11.72,v-0.2,v+0.2,3.05,3.35,"trim")  # Tuscan capitals
    s.rail(((11.55,-4.1),(11.55,-1.2)),0.45,1.25,n=10); s.rail(((11.55,4.6),(11.55,7.6)),0.45,1.25,n=10)
    s.rail(((3.8,-5.12),(8.2,-5.12)),3.55,4.25,n=12)             # south balcony railing

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.6 m, total 11.4 m; stage-5 fix: east-slope dormer pair relocated onto slope, grouped attic sash + attic bands, dentil cornice/grouped Tuscan columns; carriage house still separate one-of-several; held: Footprint covers the house only (17.6x13.5 m incl. porches/bays); the contributing 25x30 ft carriage house west on the lot is a separate building not in this outline and is not modelled.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
