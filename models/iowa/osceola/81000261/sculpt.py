#!/usr/bin/env python3
"""Osceola County Courthouse, Sibley (81000261). Evidence: Iowa Site Inventory
(Section 7 equivalent) + Photos viewed. 1902-03, E.N. Kinney architect; brick
and stone, entrance porch with Roman Doric columns in antis, oculi surmounting
windows above porch, wide friezes; tower/cupola+statue of Justice and original
parapets removed 1961, parapets replaced, aluminum sash, windows partially
filled -- so NO cupola modelled. Photos (W+S elevations): raised basement +
two tall floors, flat parapet with raised corner piers, stone banding,
two-storey south portico, paired tall windows. Match REASSIGNED within
candidates to named 'Osceola County Courthouse' 5a4e4a7a (581 m2) over top
fragment f63bddd5 (105 m2, 13 m from NRHP point): name+size+SE-corner address
converge, NRHP point sits ~102 m E of the named footprint. Outline = main
block + south porch projection + north rear projection, modelled as such.
u E along south front, v N. Anchor = ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '5a4e4a7a-549a-49fe-af9d-e8b3e6ff1e6e', 'version': 2, 'outline': [[-95.7493881, 43.402193], [-95.7494961, 43.4022019], [-95.7495239, 43.4020236], [-95.7493962, 43.4020131], [-95.749401, 43.4019825], [-95.749366, 43.4019796], [-95.7493325, 43.4019768], [-95.7493267, 43.4020142], [-95.7491966, 43.4020035], [-95.7491702, 43.4021731], [-95.7492795, 43.4021822], [-95.7492727, 43.4022259], [-95.7493815, 43.4022349], [-95.7493881, 43.402193]]},
]
import math, sys
from pathlib import Path

REF = "81000261"; NAME = 'Osceola County Courthouse'
GERS = "5a4e4a7a-549a-49fe-af9d-e8b3e6ff1e6e"
ANG = -4; EAVE = 11.5; TOTAL = 13.0
WALL = [0.55, 0.32, 0.24, 1]; ROOF = [0.25, 0.24, 0.23, 1]
ACCENT = [0.16, 0.2, 0.24, 1]; TEXTURE = "brick"
ANCHOR = (-95.74934854, 43.40209264)
WKB = "0103000000010000000e000000be6081f9f5ef57c00ed76a0f7bb34540b17e7dbef7ef57c0cd71135a7bb3454081841733f8ef57c02f1c638275b34540caaf7a1bf6ef57c023884e2a75b34540bea59c2ff6ef57c03c889d2974b34540ffaecf9cf5ef57c05fd4491174b345401d554d10f5ef57c018e0ccf973b3454041a1f9f7f4ef57c089c3883375b3454090d14bd6f2ef57c053b0c6d974b34540d1089167f2ef57c05cea7b687ab345400c040132f4ef57c04404d2b47ab3454048927b15f4ef57c0550d67237cb345408eaed2ddf5ef57c0a967e66e7cb34540be6081f9f5ef57c00ed76a0f7bb34540"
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
    s.walls(-13.6,13.8,-9.0,10.5,0,EAVE)                    # main block on outline
    s.box(-13.6,13.8,-9.0,10.5,EAVE-0.15,EAVE,"roof")       # flat roof behind parapet
    s.walls(-3.8,5.1,10.5,15.5,0,10.6)                      # north rear projection in outline
    s.box(-3.8,5.1,10.5,15.5,10.45,10.6,"roof")
    s.box(-3.4,2.2,-12.7,-9.0,0,1.1,"trim")                 # porch podium
    s.box(-3.7,2.5,-13.0,-8.8,10.55,11.0,"trim")            # two-storey portico entablature
    s.box(-3.7,2.5,-13.0,-8.8,11.0,11.5,"wall")             # portico attic/frieze to parapet
    s.box(-3.4,-2.85,-12.7,-9.0,1.1,10.55,"wall")           # antae (columns in antis)
    s.box(1.65,2.2,-12.7,-9.0,1.1,10.55,"wall")
def openings(s):
    S=((-13.6,-9.0),(13.8,-9.0)); W=((-13.6,10.5),(-13.6,-9.0)); E=((13.8,-9.0),(13.8,10.5)); N=((13.8,10.5),(-13.6,10.5))
    for u in (-11.2,-8.2,4.6,7.6,10.6):                     # south bays flanking porch
        t=(u+13.6)/27.4
        s.win(S,t,0.95,0.55,1.85); s.win(S,t,1.7,2.9,6.1); s.win(S,t,1.7,7.1,10.3)  # paired-width tall sash
    for v in (-5.5,-1.5,2.5,6.5):                          # west elevation (photo)
        t=(10.5-v)/19.5
        s.win(W,t,0.95,0.55,1.85); s.win(W,t,1.7,2.9,6.1); s.win(W,t,1.7,7.1,10.3)
    for v in (-5.0,0.0,5.0):
        t=(v+9.0)/19.5; s.win(E,t,1.6,2.9,6.1); s.win(E,t,1.6,7.1,10.3)
    for u in (-10.0,-6.0,8.0,11.5):
        t=(13.8-u)/27.4; s.win(N,t,1.6,2.9,6.1); s.win(N,t,1.6,7.1,10.3)
    # portico: Roman Doric columns in antis, door, windows + oculi above porch
    for u in (-2.35,-0.6,1.15): s.column(u,-12.35,1.1,10.55,r=0.42)  # full two-storey Doric columns
    s.win(S,0.474,1.7,1.1,4.3,"door"); s.steps(S,0.474,w=3.4,top=1.1,n=5)
    for u in (-2.2,1.0):
        t=(u+13.6)/27.4; s.win(S,t,1.4,4.9,9.9)              # tall window behind portico
        s.win(((-3.7,-13.0),(2.5,-13.0)),(u+3.7)/6.2,0.8,10.85,11.65,"disc")  # oculi in portico frieze
def refinement(s):
    s.band(-13.6,13.8,-9.0,10.5,0,2.25,mat="trim",off=0.09) # rusticated stone basement
    for h in (2.25,6.55,10.75): s.band(-13.6,13.8,-9.0,10.5,h,h+0.34,off=0.1)
    s.band(-13.6,13.8,-9.0,10.5,EAVE,12.25,mat="wall",off=0.12)  # replaced parapet
    s.band(-13.6,13.8,-9.0,10.5,12.25,12.48,off=0.18)
    for u,v in ((-13.6,-9.0),(13.8,-9.0),(-13.6,10.5),(13.8,10.5)):
        s.box(u-0.75,u+0.75,v-0.75,v+0.75,0,TOTAL,"wall")   # raised corner piers
        s.box(u-0.9,u+0.9,v-0.9,v+0.9,TOTAL-0.35,TOTAL,"trim")
    s.band(-3.8,5.1,10.5,15.5,10.6,11.15,mat="wall",off=0.1)
    s.chimney(9.5,6.5,EAVE,13.1,w=0.9)

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Main block 27.4x19.5 m on outline + south portico + north rear projection; basement+2 floors, parapet 12.5 m, corner piers 13.0 m; no cupola (removed 1961).')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
