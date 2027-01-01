#!/usr/bin/env python3
"""U. S. Post Office (78001264). Beaux-Arts/Georgian Revival post office: rectangular 3-storey, hipped roof with deck, front 5 bays (sides 5 shorter bays), central 3-bay pavilion advanced slightly, tetrastyle Ionic portico in antis 2 storeys with full entablature/incised name, recessed porch, keystoned jackarches, 12/12 main + 6/6 second sash, attic windows in stone stringcourse, modillion cornice with antefixae, 3 circular lucarnes above cornice. Photo confirms brick, stone basement/trim, portico left/front, side elevation.
Match: Top candidate kept despite named 'Historic United States Post Office' candidate 33911357 282 m away: that footprint is 20x30 m (side longer than front), contradicting nomination 'front five bays, sides five shorter bays'; top is point-in, 25.1x~12 m with south central projection = portico/pavilion, matching photo proportions. No reassignment; named candidate rejected with reason.
Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '12d69bf3-f70b-4bcb-b6fa-23e5343494f7', 'version': 4, 'outline': [[-94.3665041, 41.0589747], [-94.3664129, 41.058975], [-94.3664134, 41.059072], [-94.3665261, 41.0590717], [-94.3665257, 41.0590019], [-94.3665713, 41.0590017], [-94.3665716, 41.0590624], [-94.3666267, 41.0590622], [-94.3666268, 41.0590895], [-94.3667126, 41.0590893], [-94.366712, 41.058975], [-94.3665899, 41.0589754], [-94.3665898, 41.0589531], [-94.3665039, 41.0589534], [-94.3665041, 41.0589747]]},
]
import math, sys
from pathlib import Path
REF = "78001264"; NAME = 'U. S. Post Office'
GERS = "12d69bf3-f70b-4bcb-b6fa-23e5343494f7"
ANG = 0; EAVE = 11.8; TOTAL = 14.2
WALL = [0.5, 0.28, 0.2, 1]; ROOF = [0.3, 0.3, 0.28, 1]
ACCENT = [0.16, 0.2, 0.24, 1]; TEXTURE = "brick"
ANCHOR = (-94.36656334, 41.05901838)
WKB = "0103000000010000000f00000065d69ccd749757c04de5a37b8c8744404895174f739757c00b24287e8c8744403c743051739757c0fe0ddaab8f8744405928e329759757c03fcf55a98f8744402fa93528759757c07073cf5f8d874440be4978e7759757c047f4215e8d8744401d69bae8759757c02e36525b8f874440c995d5cf769757c004b7a4598f87444094f540d0769757c0bc04a73e90874440fe012038789757c09285f93c9087444040c39b35789757c00b24287e8c874440cfe27b35769757c05f2283818c87444005831035769757c0b83f72c68b874440d016c6cc749757c0777ef6c88b87444065d69ccd749757c04de5a37b8c874440"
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
    s.walls(-12.5,12.6,-4.8,6.4,0,EAVE)                     # main block on outline bbox (rear stepped in outline)
    s.roof_hip(-12.5,12.6,-4.8,6.4,EAVE,13.8,6.5,over=0.35)  # stage-5: hip truncated to a visible flat DECK (judge)
    s.box(-6.6,6.8,-0.95,2.55,13.5,13.95,"roof")              # roof deck slab
    for bx in ((-6.85,-6.6),(6.8,7.05)): s.box(bx[0],bx[1],-1.2,2.8,13.9,14.12,"trim")  # deck coping rim strips
    for by in ((-1.2,-0.95),(2.55,2.8)): s.box(-6.85,7.05,by[0],by[1],13.9,14.12,"trim")
    s.walls(-5.2,7.4,-7.2,-4.8,0,8.6,sides="EW")  # antae only; portico open/recessed                       # central pavilion/portico projection in outline (south)
    s.box(-5.5,7.7,-7.5,-4.5,8.2,8.6,"trim")                # stage-5 portico architrave (thickened)
    s.box(-5.65,7.85,-7.65,-4.4,8.6,9.5,"trim")             # deep entablature/frieze, not a floating slab
    s.box(-5.9,8.1,-7.9,-4.3,9.5,9.85,"trim")               # projecting portico cornice
def openings(s):
    S=((-12.5,-4.8),(12.6,-4.8)); N=((12.6,6.4),(-12.5,6.4)); W=((-12.5,6.4),(-12.5,-4.8)); E=((12.6,-4.8),(12.6,6.4))
    for u in (-10,-7.5,9.8):  # outer front bays (centre behind portico below)
        t=(u+12.5)/25.1; s.win(S,t,1.25,1.2,4.4); s.win(S,t,1.15,5.2,7.9); s.win(S,t,1.1,9.6,11.35)
    for v in (-2.5,0.8,4.0):
        s.win(E,(v+4.8)/11.2,1.25,1.2,4.4); s.win(E,(v+4.8)/11.2,1.15,5.2,7.9); s.win(E,(v+4.8)/11.2,1.1,9.6,11.35)
        s.win(W,(6.4-v)/11.2,1.25,1.2,4.4); s.win(W,(6.4-v)/11.2,1.15,5.2,7.9); s.win(W,(6.4-v)/11.2,1.1,9.6,11.35)
    for u in (-9,-4.5,0,4.5,9):
        t=(12.6-u)/25.1; s.win(N,t,1.2,1.2,4.4); s.win(N,t,1.1,5.2,7.9); s.win(N,t,1.1,9.6,11.35)
    for u in (-3.6,-0.4,2.8,6.0):  # tetrastyle Ionic, in antis; stage-5 thickened + base/capital
        s.column(u,-6.85,1.05,8.2,r=0.5)
        s.box(u-0.62,u+0.62,-7.47,-6.23,0.7,1.08,"trim"); s.box(u-0.62,u+0.62,-7.47,-6.23,7.85,8.25,"trim")
    s.win(S,(1.1+12.5)/25.1,1.9,0.7,4.0,"door"); s.steps(S,(1.1+12.5)/25.1,w=3.2,top=0.7,n=4)
    for u in (-2.2,4.4): s.win(S,(u+12.5)/25.1,1.25,1.2,4.4)
    for u in (-2.2,1.1,4.4): s.win(S,(u+12.5)/25.1,1.05,5.4,7.7)  # mezzanine windows in portico
    for u in (-6,1.1,8):  # stage-5: 3 hooded circular LUCARNES on front, above cornice (not discs in slope)
        s.box(u-0.85,u+0.85,-4.98,-3.25,11.5,12.85,"wall")
        s.roof_gable(u-0.85,u+0.85,-4.98,-3.25,12.85,13.55,axis="v",over=0.16)
        s.win(((u-0.85,-4.98),(u+0.85,-4.98)),0.5,0.95,11.78,12.72,"disc")
def refinement(s):
    s.band(-12.5,12.6,-4.8,6.4,0,1.1,mat="trim",off=0.10)   # stone basement
    s.band(-12.5,12.6,-4.8,6.4,9.3,9.7,mat="trim",off=0.12)          # attic stringcourse
    s.band(-12.5,12.6,-4.8,6.4,EAVE-0.45,EAVE,off=0.18)     # modillion cornice
    s.box(-5.2,7.4,-7.2,-4.8,0,0.7,"trim")                  # portico podium
def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Beaux-Arts/Georgian Revival post office: rectangular 3-storey, hipped roof with deck, front 5 bays (sides 5 shorter bays), central 3-bay pavilion advanced slightly, tetrastyle Ioni')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held pending re-judge"}))
