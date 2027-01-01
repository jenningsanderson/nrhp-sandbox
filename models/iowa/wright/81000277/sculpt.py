#!/usr/bin/env python3
"""Wright County Courthouse, Clarion (81000277). Evidence: NPS nomination Text + Photos read/viewed
(cache-first, paced). Inventory: 1891-92, W.R. Parsons & Son, brick on gray stone base, three stories, clock tower considerably higher above multi-gabled roof, castle-like turrets around entryways, very large polygonal projection at rear, front entrance recessed in one-story projecting pavilion with stone roof, balustrade and semicircular bay to one side, medieval elements, bracketed eaves, gable ends slight cornice returns, large lunette windows in gable ends (filled), aluminum sash. Photo: red-brick 3-storey block, steep cross gables, central clock tower with pyramidal cap, arched windows, stone banding.
Match: Top candidate 7c0410eb point-in-footprint score 90, 779.6 m2, Overture height 14.4 m; outline 32.2x29.2 m with SW lobe taken as polygonal projection.
footprintProblem: none. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '7c0410eb-ab52-449c-a5da-3448f0c7d4d5', 'version': 5, 'outline': [[-93.732057, 42.732229], [-93.732413, 42.732235], [-93.732418, 42.732044], [-93.732448, 42.732045], [-93.73245, 42.731972], [-93.732361, 42.731971], [-93.732361, 42.731995], [-93.732092, 42.731991], [-93.732089, 42.732096], [-93.73206, 42.732096], [-93.732057, 42.732229]]},
]
import math, sys
from pathlib import Path

REF = "81000277"; NAME = 'Wright County Courthouse'
GERS = "7c0410eb-ab52-449c-a5da-3448f0c7d4d5"
ANG = 0; EAVE = 11.0; TOTAL = 24.6
WALL = [0.6, 0.4, 0.29, 1]; ROOF = [0.33, 0.32, 0.31, 1]
ACCENT = [0.2, 0.24, 0.29, 1]; TEXTURE = "brick"
ANCHOR = (-93.73225508, 42.73208211)
WKB = "0103000000010000000b0000008bf4ec03da6e57c0b91567b1b95d4540346b84d9df6e57c0b33e8adfb95d4540e79f2af0df6e57c0fd1cd59fb35d4540e6406a6ee06e57c0511b30a3b35d4540b7bccd76e06e57c0644ada43b15d45405ed6c402df6e57c040d01b38b15d4540a0974000df6e57c05d2b4602b25d4540deaa9097da6e57c0877ce1dfb15d4540efd0668bda6e57c050430a54b55d4540962cdd13da6e57c0fd44af50b55d45408bf4ec03da6e57c0b91567b1b95d4540"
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
    s.B.c = s.T(1.5, 3.5)
    return s

def massing(s):
    s.walls(-12.5,15.5,-9.5,16.5,0,EAVE)                         # three-storey brick main block
    s.box(-12.5,15.5,-9.5,16.5,EAVE-0.05,EAVE+0.22,"roof")  # roof deck filling cross-gable corners
    s.roof_gable(-4.5,7.5,-9.5,16.5,EAVE,15.1,axis="v",over=0.45)  # cross gable S-N (no hip muddle)
    s.roof_gable(-12.5,15.5,-1.5,8.5,EAVE,15.1,axis="u",over=0.45) # cross gable E-W
    s.prism([(-12.5,-12.2),(-15.8,-10.5),(-16.0,-6.0),(-14.5,-3.8),(-12.5,-3.8)],0,9.6,"wall")  # polygonal projection, W lobe
    s.roof_hip(-16.0,-12.5,-12.2,-3.8,9.6,11.8,1.6,over=0.35)
    s.walls(-1.2,4.2,-12.3,-9.5,0,4.1)                           # one-story entrance pavilion, S
    s.box(-1.45,4.45,-12.55,-9.4,4.1,4.45,"trim")                # stone pavilion roof
    s.cyl(6.1,-10.6,1.85,0,4.1,mat="wall",seg=14)                # semicircular bay beside entrance
    s.cone(6.1,-10.6,2.05,4.1,5.3,seg=14)
    s.walls(-0.5,4.5,-9.5,-4.5,0,21.2)                           # TALL FRONT clock tower, proud of south face
    s.pyramid(2.0,-7.0,2.85,2.85,21.2,TOTAL)                     # pyramidal tower cap
    for cx,cy in ((-12.5,-9.5),(15.5,-9.5),(-12.5,16.5),(15.5,16.5)):
        s.cyl(cx,cy,1.0,0,11.6,mat="wall",seg=12); s.cone(cx,cy,1.22,11.6,13.1,seg=12)  # small castle turrets
def openings(s):
    S=((-12.5,-9.5),(15.5,-9.5)); N=((15.5,16.5),(-12.5,16.5)); E=((15.5,-9.5),(15.5,16.5)); W=((-12.5,16.5),(-12.5,-9.5))
    for u in (-9.5,-6.0,9.0,12.5):
        s.win(S,(u+12.5)/28.0,1.3,3.0,6.1,"arch"); s.win(S,(u+12.5)/28.0,1.3,7.0,10.1,"arch"); s.win(S,(u+12.5)/28.0,1.0,0.5,2.0)
    for u in (-9.0,-4.5,0.0,4.5,9.0,13.0):
        s.win(N,(15.5-u)/28.0,1.3,3.0,6.1,"arch"); s.win(N,(15.5-u)/28.0,1.3,7.0,10.1,"arch")
    for v in (-5.0,0.0,5.0,10.0,14.0):
        s.win(E,(v+9.5)/26.0,1.3,3.0,6.1,"arch"); s.win(E,(v+9.5)/26.0,1.3,7.0,10.1,"arch")
        s.win(W,(16.5-v)/26.0,1.3,3.0,6.1,"arch"); s.win(W,(16.5-v)/26.0,1.3,7.0,10.1,"arch")
    s.win(((-1.2,-12.3),(4.2,-12.3)),0.5,1.9,0.3,3.5,"arch")     # recessed front entrance arch
    s.win(S,(-8.5+12.5)/28.0,2.0,11.5,13.2,"disc"); s.win(S,(11.5+12.5)/28.0,2.0,11.5,13.2,"disc")  # gable lunettes (filled)
    for seg in (((4.5,-9.5),(4.5,-4.5)),((4.5,-4.5),(-0.5,-4.5)),((-0.5,-4.5),(-0.5,-9.5)),((-0.5,-9.5),(4.5,-9.5))):
        s.win(seg,0.5,1.85,17.3,19.15,"disc")                     # clock faces, high on tower
        s.win(seg,0.38,0.8,19.7,20.9,"arch"); s.win(seg,0.62,0.8,19.7,20.9,"arch")  # paired belfry arches above clock
    for h0,h1 in ((3.0,6.1),(7.0,10.1),(11.2,14.2),(14.9,16.7)):
        s.win(((-0.5,-9.5),(4.5,-9.5)),0.5,1.5,h0,h1,"arch")     # stacked tower-front arched windows
def refinement(s):
    s.band(-12.5,15.5,-9.5,16.5,0,2.4,mat="trim",off=0.13)       # gray stone base
    for h in (6.45,10.45): s.band(-12.5,15.5,-9.5,16.5,h,h+0.42,mat="trim",off=0.14)  # stone banding
    s.band(-0.5,4.5,-9.5,-4.5,20.75,21.25,mat="trim",off=0.18)   # tower cornice
    s.band(-0.5,4.5,-9.5,-4.5,16.85,17.2,mat="trim",off=0.15)
    s.band(-0.5,4.5,-9.5,-4.5,10.45,10.85,mat="trim",off=0.15)
    s.rail(((-1.45,-12.55),(4.45,-12.55)),4.45,5.2,n=12)         # pavilion balustrade
    s.steps(((-1.2,-12.3),(4.2,-12.3)),0.5,w=3.4,top=0.6,n=3)
    s.brackets(S:=((-12.5,-9.5),(15.5,-9.5)),10.95,n=16)         # bracketed eaves

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 11.0 m, total 24.6 m; stage-5 fix: tall dominant front clock tower with high clock faces/paired belfry, small turrets, hip roof muddle removed; held: Footprint fits main block plus west polygonal lobe; held pending independent judge: front orientation assumed south, entrance pavilion/semicircular bay and clock-tower detail estimated from single photo, lunettes filled in per inventory.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
