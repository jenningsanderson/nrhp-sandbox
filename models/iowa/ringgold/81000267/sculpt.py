#!/usr/bin/env python3
"""Ringgold County Courthouse, Madison St. Mount Ayr (81000267).
Evidence: 1926-27 present courthouse, approx 86x91 ft, brick and concrete, three stories (with attic/jail in later accounts), budget-classical/Beaux-Arts stripped to minimal forms, prominently sited on courthouse square, Madison between Fillmore and Taylor; upper window portions filled, aluminium windows/doors at nomination. Photos viewed: east/north elevations, flat roof, stone trim bands and projecting cornice, regular tall window bays, no tower/spire on present building (102 ft tower was demolished 1883-84 predecessor).
Match: Top candidate 1581c828 kept but only as a fragment: 122 m2, 13.0x9.9 m vs nomination 86x91 ft (727 m2); no footprint near the square approaches courthouse size in the extract, surrounding footprints are square-fronting commercial/residential buildings. Model built to nomination dimensions centred near NRHP point, extending well beyond fragment outline. Anchor unverified.
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '1581c828-1574-4971-af5a-be126d8d969d', 'version': 4, 'outline': [[-94.2410985, 40.7126509], [-94.2409484, 40.7126543], [-94.2409518, 40.7127409], [-94.2411019, 40.7127375], [-94.2410985, 40.7126509]]},
]
import math, sys
from pathlib import Path
REF = "81000267"; NAME = "Ringgold County Courthouse"
GERS = "1581c828-1574-4971-af5a-be126d8d969d"
ANG = 0; EAVE = 11.6; TOTAL = 12.4
WALL = [0.52, 0.28, 0.2, 1]; ROOF = [0.32, 0.31, 0.3, 1]
ACCENT = [0.17, 0.21, 0.25, 1]; TEXTURE = "brick"
ANCHOR = (-94.24102515, 40.71269590)
WKB = "01030000000100000005000000572767286e8f57c0847b0a25385b44408181d6b26b8f57c048ed8f41385b4440643a19c16b8f57c0c40204183b5b444039e0a9366e8f57c000917efb3a5b4440572767286e8f57c0847b0a25385b4440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,1.2]  # stage-5: fine panels, see _quad_poly
install_panelization(Builder,PANEL)

# Stage-5 systemic fix (2026-12-31): Builder.poly fan-triangulated regular
# rectangular windows from their centroid; the painter-sorted renderer then
# overdrew fan triangles with wall panels, leaving irregular cream
# fan-triangles. Emit 4-point outlines as one regular quad (2 triangles,
# shared diagonal), other outlines as offset-boosted fans, all proud of the
# 1.2 m wall panels so trim < accent < mullion ordering survives sorting.
# Materials keep explicit baseColorFactor (wall/roof/accent via ModelSpec,
# trim fixed in writer); accent stays dark glazing, trim only a frame border.
_orig_poly = Builder.poly
def _quad_poly(self, a, b, t, width, outline, mat, off=0.07):
    n, L = self.outward(a, b); d = [(b[0]-a[0])/L, (b[1]-a[1])/L]
    off = off*5.0 + 0.10
    cx = a[0] + (b[0]-a[0])*t + n[0]*off; cy = a[1] + (b[1]-a[1])*t + n[1]*off
    pts3 = [[cx + d[0]*u*width, h, -(cy + d[1]*u*width)] for u, h in outline]
    if len(pts3) == 4:
        self.g.quad(mat, *pts3, normal=[n[0], 0, -n[1]])
    else:
        cen = [sum(p[i] for p in pts3)/len(pts3) for i in range(3)]
        for i in range(len(pts3)):
            self.g.triangle(mat, cen, pts3[i], pts3[(i+1) % len(pts3)],
                            normal=[n[0], 0, -n[1]])
Builder.poly = _quad_poly
_orig_strip = Builder.strip
def _proud_strip(self, a, b, h0, h1, mat, off):
    # Bands/beltcourses likewise proud of wall panels (no cream triangles).
    return _orig_strip(self, a, b, h0, h1, mat, off*2.4 + 0.14)
Builder.strip = _proud_strip
def flat_roof(s, u0, u1, v0, v1, h0, h1):
    # Segmented flat roof: tiled slabs read flat, not one diagonal-split quad.
    nu = max(1, round((u1-u0)/3.0)); nv = max(1, round((v1-v0)/3.0))
    for i in range(nu):
        for j in range(nv):
            s.box(u0+(u1-u0)*i/nu, u0+(u1-u0)*(i+1)/nu,
                  v0+(v1-v0)*j/nv, v0+(v1-v0)*(j+1)/nv, h0, h1, "roof")
PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)
def _sculptor():
    s = UVSculptor(PTS, T, _th, gable_panel_step=0.8)
    s.B.c = s.T(4.05, 4.0)  # stage-5: plan centre, so outward offsets point out
    return s
def massing(s):
    s.walls(-9.8,17.9,-9.1,17.1,0,EAVE)
    flat_roof(s,-9.8,17.9,-9.1,17.1,EAVE,EAVE+0.3)  # flat roof, segmented (not pyramidal)
    s.walls(-9.8,17.9,-9.1,17.1,EAVE+0.3,TOTAL)  # parapet walls

def openings(s):
    S=((-9.8,-9.1),(17.9,-9.1)); N=((17.9,17.1),(-9.8,17.1))
    E=((17.9,-9.1),(17.9,17.1)); W=((-9.8,17.1),(-9.8,-9.1))
    for seg,nb in ((S,7),(N,7),(E,6),(W,6)):
        for i in range(nb):
            t=(i+0.5)/nb
            if seg is S and i==3: continue
            s.win(seg,t,1.25,1.2,3.4); s.win(seg,t,1.25,4.6,7.2); s.win(seg,t,1.25,8.3,10.7)
    s.win(S,0.5,1.9,0.15,3.5,"door"); s.win(N,0.5,1.6,0.15,3.3,"door")
    s.steps(S,0.5,w=3.0,top=0.5,n=3)

def refinement(s):
    s.band(-9.8,17.9,-9.1,17.1,0,0.7,mat="trim",off=0.09)
    s.band(-9.8,17.9,-9.1,17.1,3.75,4.05,mat="trim",off=0.1)  # stone trim between floors
    s.band(-9.8,17.9,-9.1,17.1,7.55,7.8,mat="trim",off=0.07)
    s.band(-9.8,17.9,-9.1,17.1,10.7,11.05,mat="trim",off=0.13)  # stone frieze
    s.band(-9.8,17.9,-9.1,17.1,11.05,11.6,mat="trim",off=0.18)  # projecting stone cornice
    for u in (2.6,5.5): s.box(u-0.28,u+0.28,-9.55,-9.1,0,4.3,"trim")  # entrance pilasters
    s.box(2.3,5.8,-9.6,-9.1,4.3,4.65,"trim")  # entrance entablature
    s.band(-9.8,17.9,-9.1,17.1,TOTAL-0.18,TOTAL,mat="trim",off=0.08)  # parapet coping

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 11.6 m, total 12.4 m (nomination dimensions / photo proportion).")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge",
                              "heldReason": "pending-judge; Overture footprint is a 122 m2 fragment of an approx 727 m2 courthouse (too-small), full massing from nomination dimensions; anchor unverified", "footprintProblem": "too-small"}))
