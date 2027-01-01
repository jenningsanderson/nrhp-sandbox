#!/usr/bin/env python3
"""Barnes, John George Moroni, House (42 W. Center St., Kaysville). Evidence: c.1884/1896 William Allen 2-story brick multi-hip+gable, irregular massing 2 sections; tower projects furthest on north facade: 3-part bay, rounded bellcast roof, windows both floors each section, 3 brick stringcourses, gable dormer on tower ogee bargeboard + round-arch window; recessed hip sections behind tower (entrance doors both floors, broad rounded-arch screened opening + canopy), third section 2 sash/floor, massive brick porch 1920s, west 2 windows/floor, east beveled corner, rear complex sleeping porch/extensions, 7 chimneys, asbestos shingles. Photos p.1 viewed (north facade, tower+porch).
MATCH: Point-in-footprint score 90, 0.0 m, 276 m2 L-trace; accepted.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "82004120"; NAME = 'Barnes, John George Moroni, House'; GERS = "684f091b-7963-46b8-988b-ade1cd85fff8"
ANG = 0; EAVE = 6.8; TOTAL = 11.2
WALL = [0.56, 0.29, 0.21, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.9396084, 41.03516355)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.9395053, 41.0350752], [-111.9395093, 41.0352674], [-111.9396031, 41.0352663], [-111.9396021, 41.0352137], [-111.9396986, 41.0352126], [-111.9396963, 41.0350993], [-111.9396265, 41.0351001], [-111.939626, 41.0350738], [-111.9395053, 41.0350752]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000009000000cb7ad6da20fc5bc049731a587d8444406c729deb20fc5bc0b7ce64a483844440186e0a7522fc5bc052932a9b8384444030b0d87022fc5bc082efece18184444035c6980524fc5bc01db4b2d881844440052bf3fb23fc5bc066ce44227e8444401efd2fd722fc5bc00dcbfa287e8444402a1e17d522fc5bc025f95b4c7d844440cb7ad6da20fc5bc049731a587d844440", *ANCHOR)
T, _th = uv_transform(ANG)
_loc = [(x * math.cos(_th) + y * math.sin(_th), -x * math.sin(_th) + y * math.cos(_th))
        for x, y in PTS]
U0 = min(p[0] for p in _loc); U1 = max(p[0] for p in _loc)
V0 = min(p[1] for p in _loc); V1 = max(p[1] for p in _loc)
CU = (U0 + U1) / 2; CV = (V0 + V1) / 2; Wd = U1 - U0; Dp = V1 - V0

def R(a, b, c, d):
    return {"S": ((a, c), (b, c)), "N": ((b, d), (a, d)),
             "E": ((b, c), (b, d)), "W": ((a, d), (a, c))}
def W(s, seg, ts, w, h0, h1, kind="rect"):
    for t in ts: s.win(seg, t, w, h0, h1, kind)
def vol(s, a, b, c, d, eave, ridge=None, axis="u", hip=False, inset=2.6, over=0.35):
    s.walls(a, b, c, d, 0, eave)
    if ridge:
        if hip: s.roof_hip(a, b, c, d, eave, ridge, inset, over=over)
        else: s.roof_gable(a, b, c, d, eave, ridge, axis=axis, over=over)
def flat(s, a, b, c, d, h):
    s.walls(a, b, c, d, 0, h)
    s.box(a - 0.12, b + 0.12, c - 0.12, d + 0.12, h - 0.28, h, "roof")
    s.band(a, b, c, d, h - 0.55, h, off=0.1)
def porch(s, a, b, c, d, deck, roofh, edge, cols, hip=True):
    s.box(a, b, c, d, 0, deck, "trim")
    for i in range(cols):
        t = i / max(1, cols - 1)
        u = a + 0.3 + (b - a - 0.6) * t; v = c + 0.3 + (d - c - 0.6) * t
        if edge == "S": s.column(u, c + 0.28, deck, roofh - 0.32, 0.11)
        elif edge == "N": s.column(u, d - 0.28, deck, roofh - 0.32, 0.11)
        elif edge == "W": s.column(a + 0.28, v, deck, roofh - 0.32, 0.11)
        else: s.column(b - 0.28, v, deck, roofh - 0.32, 0.11)
    if hip: s.roof_hip(a, b, c, d, roofh - 0.32, roofh + 0.55,
                       min(1.3, abs(b - a) / 3, abs(d - c) / 1.6), over=0.3)
    else: s.roof_gable(a, b, c, d, roofh - 0.32, roofh + 0.75, axis=("u" if edge in "EW" else "v"), over=0.3)

def new_sculptor():
    if not getattr(Builder, "_ut11_panelized", False):
        install_panelization(Builder, [True, 2.4]); Builder._ut11_panelized = True
    return UVSculptor(PTS, T, _th, gable_panel_step=2.2)

def massing(s):
    a,b,c,d=U0+0.3,CU+1.6,V0+0.6,CV+2.2
    vol(s,a,b,c,d,6.8,9.6,hip=True,inset=3.2)
    vol(s,CU-1.2,U1-0.3,CV-1.4,V1-1.6,6.8,9.6,hip=True,inset=3.0)
    s.cyl(U1-2.7,V1-1.7,2.65,0,8.1,seg=8); s.cone(U1-2.7,V1-1.7,3.15,8.1,11.2,seg=8)
    porch(s,CU-2.6,CU+2.4,V1-1.8,V1+0.4,0.7,3.8,"N",6)

def openings(s):
    for rect in [R(U0+0.3,CU+1.6,V0+0.6,CV+2.2),R(CU-1.2,U1-0.3,CV-1.4,V1-1.6)]:
     for h0,h1 in [(1.0,3.3),(4.3,6.4)]:
      W(s,rect["N"],[0.16,0.38,0.62,0.86],1.15,h0,h1,"arch")
      W(s,rect["S"],[0.16,0.38,0.62,0.86],1.1,h0,h1)
      W(s,rect["E"],[0.25,0.55,0.85],1.1,h0,h1)
      W(s,rect["W"],[0.25,0.55,0.85],1.1,h0,h1)
    W(s,((CU-2.6,V1-1.8),(CU+2.4,V1-1.8)),[0.5],1.5,0.7,3.4,"door")
    s.dormer(U1-2.7,V1-0.6,"N",8.2,w=1.5,h=1.5,depth=1.5)
    for u,v in [(U0+2.4,CV+0.6),(CU-1.8,V0+2.2),(CU+2.2,CV+1.2),(U1-4.6,CV+0.4)]:
     s.chimney(u,v,8.4,10.4,0.8)

def materials(s):
    s.band(U0+0.3,CU+1.6,V0+0.6,CV+2.2,0.0,0.7)
    s.band(CU-1.2,U1-0.3,CV-1.4,V1-1.6,3.8,4.05)
    s.band(CU-1.2,U1-0.3,CV-1.4,V1-1.6,6.45,6.8)
    s.steps(((CU-2.6,V1+0.4),(CU+2.4,V1+0.4)),0.5,2.4,0.7,4)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.8/hip 9.6 m, tower bellcast cone 11.2 m, photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=3, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
