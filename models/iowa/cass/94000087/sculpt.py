#!/usr/bin/env python3
"""Chicago, Rock Island & Pacific Railroad Depot (94000087). Evidence: nomination Section 7 + Photos viewed.
1898 Renaissance Revival depot + attached baggage/express building as one complex: symmetrical rectangular depot, two-storey central pavilion flanked by one-storey hipped-roof wings, one-storey hipped express cube, dark red vitrified brick foundation to sills, terra-cotta beltcourse, pale buff brick above, iron canopy ~8 ft deep wrapping whole complex at top of first-floor windows on large brackets, dentilled pressed-metal cornice, rounded red tile roofs with crests/acroteria, parapet gables with large half-round windows, paired single-light sash in wings, five-panel doors with transoms, ATLANTIC in red terra cotta on north pavilion. Photos May/Mar 1993 south/north confirm pavilion, tile hips, canopy.
Match: Named candidate 'Rock Island Atlantic City Depot' 83dacb82, 770.3 m2 skewed parallelogram ~53x14.5 m at -11 deg; outline appears to include canopy/platform edge, so building modelled inside it (depot u -13..24, express u -25..-16) with canopy to outline edge.
Anchor = footprint ring vertex-mean. No arguments; writes candidate.gltf
beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '83dacb82-9eef-442d-9b75-a8de1a6b1f86', 'version': 2, 'outline': [[-95.0134193, 41.4103458], [-95.0134535, 41.4102225], [-95.0128168, 41.410126], [-95.0127924, 41.4102567], [-95.0134193, 41.4103458]]},
]
import math, sys
from pathlib import Path
REF = "94000087"; NAME = 'Chicago, Rock Island & Pacific Railroad Depot'
GERS = "83dacb82-9eef-442d-9b75-a8de1a6b1f86"
ANG = -11; EAVE = 5.2; TOTAL = 10.8
WALL = [0.82, 0.72, 0.52, 1]; ROOF = [0.55, 0.28, 0.2, 1]
ACCENT = [0.45, 0.2, 0.16, 1]; TEXTURE = "brick"
ANCHOR = (-95.01312050, 41.41023775)
WKB = "01030000000100000005000000a7a89fdcdbc057c086860f3686b4444012a1116cdcc057c0accabe2b82b44440b8358efdd1c057c0a19e3e027fb44440cae83697d1c057c081bba24a83b44440a7a89fdcdbc057c086860f3686b44440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,1.2]  # stage-5: fine panels, see _quad_poly
install_panelization(Builder,PANEL)

# Stage-5 systemic fix (2026-12-31): Builder.poly fan-triangulated regular
# rectangular windows from their centroid; the painter-sorted renderer then
# overdrew fan triangles with wall panels, leaving irregular shards (judge
# regression). Emit 4-point outlines as one regular quad, other outlines as
# offset-boosted fans, proud of 1.2 m wall panels; bands likewise proud.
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
    return _orig_strip(self, a, b, h0, h1, mat, off*2.4 + 0.14)
Builder.strip = _proud_strip
PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)
def _sculptor():
    s = UVSculptor(PTS, T, _th, gable_panel_step=0.8)
    s.B.c = s.T(-0.5, 0)  # stage-5: plan centre, outward offsets point out
    return s
def massing(s):
    s.walls(-13,24,-5.5,5.5,0,EAVE)                          # depot: one-storey wings
    s.roof_hip(-13,0,-5.5,5.5,EAVE,7.8,3.2,over=0.4)         # west wing tile hip
    s.roof_hip(11,24,-5.5,5.5,EAVE,7.8,3.2,over=0.4)         # east wing tile hip
    s.walls(0,11,-5.8,5.8,0,7.4)                             # two-storey central pavilion
    s.roof_gable(0,11,-5.8,5.8,7.4,TOTAL,axis="v",over=0.35) # parapet-gable tile roof
    s.walls(-25,-16,-5,5,0,4.8)                              # baggage/express cube
    s.roof_hip(-25,-16,-5,5,4.8,7.2,2.8,over=0.4)
def openings(s):
    S=((24,-5.5),(-13,-5.5)); N=((-13,5.5),(24,5.5))
    # stage-5: paired single-light sash as regular narrow pairs (was 1.5 m marks)
    for tc in (0.12,0.24,0.76,0.88):
        for dt in (-0.014,0.014): s.win(S,tc+dt,0.62,1.2,3.2); s.win(N,tc+dt,0.62,1.2,3.2)
    for t in (0.42,0.58): s.win(S,t,1.1,0.15,3.1,"door"); s.win(N,t,1.1,0.15,3.1,"door")
    for seg in (((0,-5.8),(11,-5.8))),(((11,5.8),(0,5.8))):
        for t in (0.25,0.5,0.75): s.win(seg,t,0.95,4.6,6.8)
        s.win(seg,0.5,1.9,8.2,9.9,"disc")                     # half-round parapet-gable window
    ES=((-16,-5),(-25,-5)); EN=((-25,5),(-16,5))
    for t in (0.3,0.7): s.win(ES,t,1.1,1.2,3.2); s.win(EN,t,1.1,1.2,3.2)
    s.win(((-25,5),(-25,-5)),0.5,2.2,0.6,3.4,"door")         # elevated freight doorway, express west
def refinement(s):
    S=((24,-5.5),(-13,-5.5)); N=((-13,5.5),(24,5.5))
    s.band(-13,24,-5.5,5.5,0,1.1,mat="accent",off=0.09); s.band(-25,-16,-5,5,0,1.1,mat="accent",off=0.09)  # red vitrified brick base
    s.band(-13,24,-5.5,5.5,1.1,1.32,mat="trim",off=0.12)     # terra-cotta beltcourse/sills
    s.box(-26,25,-7.9,-5.4,3.35,3.55,"accent"); s.box(-26,25,5.4,7.9,3.35,3.55,"accent")  # iron canopy N+S
    s.box(23.9,25.6,-7.9,7.9,3.35,3.55,"accent"); s.box(-26.6,-24.9,-7.9,7.9,3.35,3.55,"accent")  # stage-5: canopy wraps east+west ends (whole complex)
    for u in range(-25,26,5): s.column(u,-7.7,0,3.35,r=0.09,mat="accent"); s.column(u,7.7,0,3.35,r=0.09,mat="accent")
    for v in (-6,-3,0,3,6): s.column(25.4,v,0,3.35,r=0.09,mat="accent"); s.column(-26.4,v,0,3.35,r=0.09,mat="accent")
    s.band(0,11,-5.8,5.8,3.55,4.5,mat="accent",off=0.08)     # red brick repeat above canopy, pavilion
    s.brackets(S,EAVE,n=24); s.brackets(N,EAVE,n=24)          # dentilled cornice
    # stage-5: roof crest along pavilion ridge + acroteria + ATLANTIC panel
    s.box(5.38,5.62,-5.7,5.7,TOTAL-0.05,TOTAL+0.22,"trim")    # tile roof crest
    for v in (-5.7,5.7): s.cone(5.5,v,0.22,TOTAL, TOTAL+0.55,mat="trim")  # acroteria, pavilion gable ends
    for u in (-6.5,17.5): s.cone(u,0,0.2,7.55,8.05,mat="trim")        # acroteria, wing/express hips
    s.box(2.2,8.8,5.78,6.08,6.85,7.32,"accent")               # ATLANTIC terra-cotta lettering panel, north pavilion
    for i in range(8): s.box(2.55+0.78*i,2.95+0.78*i,6.02,6.16,6.95,7.22,"trim")  # letter ticks (lettering not modelled)
def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 5.2 m, total 10.8 m; footprint_problem too-big.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge", "footprintProblem": "too-big"}))
