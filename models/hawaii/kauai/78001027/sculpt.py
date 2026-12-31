#!/usr/bin/env python3
"""Gulick-Rowell House, Missionary Row, Waimea. Individual sculpt from
nomination Section 7 + Photos PDF pp.1,3 (front facing N, back facing S):
two-story (plus attic) cut-limestone house, stucco over limestone,
clapboard gable ends with double-hung windows, porches on three sides
at both floors 3 ft above grade (rubblestone/concrete first floor, wood
posts and handrail at second), corrugated gable roof - lower pitch over
the second-floor porch, higher pitch creating the attic.
Footprint c989a9c8 (nearest, 17.4 m, assumptive): rectangle
18.8 m (SSW-NNE) x 15.4 m, porches included. Frame: u at 57.2 deg =
SSW back gable (u=-9.4) to NNE front gable (u=9.4); v = u+90,
ESE side v=-7.72, WNW side v=7.72. House core inset for porches on
front and both long sides. Anchor = footprint ring vertex-mean."""
import math, sys
from pathlib import Path
REF = "78001027"; NAME = "Gulick-Rowell House"; GERS = "c989a9c8-3181-4706-9b73-fb9074756232"
ANG = 57.2; EAVE = 6.9; TOTAL = 9.6
# wall = pale clapboard (attic gables, textured); stucco core/posts/rails
# use the plainer cream trim; accent is dark glass
WALL = [0.76, 0.73, 0.66, 1]; ROOF = [0.62, 0.59, 0.55, 1]; ACCENT = [0.16, 0.20, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-159.66920335, 21.9580106)
WKB = "010300000001000000050000008961873169f563c0ae1dd66542f5354091cdfa396af563c0c4a9205047f535406146c2086bf563c0a553b2f73df5354059da4e006af563c08fc7670d39f535408961873169f563c0ae1dd66542f53540"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'c989a9c8-3181-4706-9b73-fb9074756232', 'version': 1, 'outline': [[-159.669091, 21.9580444], [-159.6692171, 21.9581194], [-159.6693157, 21.9579768], [-159.6691896, 21.9579018], [-159.669091, 21.9580444]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS = footprint_from_wkb(WKB, ANCHOR[0], ANCHOR[1])
T, TH = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, TH)
    B = s.B
    # rubblestone porch base 0.91 m (3 ft) over the whole footprint
    s.box(-9.4, 9.4, -7.72, 7.72, 0, 0.91, "wall")
    # stucco-over-limestone core (trim), inset 2.4 m front / 2.5 m sides
    # for the three-side porches; clapboard attic gables (wall) above
    s.walls(-9.4, 7.0, -5.2, 5.2, 0.91, EAVE, mat="trim")
    s.roof_gable(-9.4, 7.0, -5.2, 5.2, EAVE, TOTAL, axis="u", over=0.35,
                 gable="wall")
    # second-floor porch decks (front + both long sides only)
    s.box(7.0, 9.4, -7.72, 7.72, 3.55, 3.75, "trim")
    s.box(-9.4, 7.0, 5.2, 7.72, 3.55, 3.75, "trim")
    s.box(-9.4, 7.0, -7.72, -5.2, 3.55, 3.75, "trim")
    # lower-pitch porch roofs as three clean mitred planes terminating
    # just beyond the posts (no overshooting corner spikes): front plane
    # and both side planes meet on diagonal mitres at the front corners
    def porch_plane(pts):
        B.g.quad("roof", *[P(T(u, v), h) for u, v, h in pts], u=3, v=2)
    porch_plane([(7.0, -5.2, 6.85), (7.0, 5.2, 6.85),
                 (9.58, 7.88, 5.95), (9.58, -7.88, 5.95)])          # front
    porch_plane([(-9.4, 5.2, 6.85), (7.0, 5.2, 6.85),
                 (9.58, 7.88, 5.95), (-9.4, 7.88, 5.95)])           # WNW
    porch_plane([(7.0, -5.2, 6.85), (-9.4, -5.2, 6.85),
                 (-9.4, -7.88, 5.95), (9.58, -7.88, 5.95)])         # ESE
    # thin eave fascia along the three porch-roof edges
    s.box(9.46, 9.6, -7.88, 7.88, 5.76, 5.96, "trim")
    s.box(-9.4, 9.58, 7.76, 7.9, 5.76, 5.96, "trim")
    s.box(-9.4, 9.58, -7.9, -7.76, 5.76, 5.96, "trim")
    # square porch posts, both floors: front row + both long sides.
    # Ground floor is open (no lower railing, photo p.1); the handrail
    # is at the second floor only (Section 7)
    def post(u, v, h0, h1):
        x, y = T(u, v); B.column(x, y, h0, h1, 0.10, "trim", square=True)
    for v in (-7.5, -3.75, 0.0, 3.75, 7.5):
        post(9.2, v, 0.91, 3.55); post(9.2, v, 3.75, 5.95)
    for v in (-7.5, 7.5):
        for u in (-8.6, -4.3, 0.0, 4.3):
            post(u, v, 0.91, 3.55); post(u, v, 3.75, 5.95)
    # second-floor handrails: front, ESE side, WNW side to the balcony
    s.rail(((9.2, -7.5), (9.2, 7.5)), 3.75, 4.65, n=19)
    s.rail(((9.2, -7.5), (-8.6, -7.5)), 3.75, 4.65, n=17)
    s.rail(((-6.2, 7.5), (9.2, 7.5)), 3.75, 4.65, n=15)
    # enclosed side balcony at the back of the WNW porch (photo p.3,
    # right): solid lower panel, screened upper, under the porch roof
    s.box(-9.4, -6.2, 7.38, 7.62, 3.75, 4.72, "trim")
    s.box(-9.52, -9.28, 5.2, 7.62, 3.75, 4.72, "trim")
    s.box(-6.32, -6.08, 5.2, 7.62, 3.75, 5.95, "trim")
    balc_side = ((-9.4, 7.62), (-6.2, 7.62))
    balc_back = ((-9.52, 7.62), (-9.52, 5.2))
    for seg in (balc_side, balc_back):
        s.win(seg, 0.30, 1.05, 4.82, 5.82)
        s.win(seg, 0.72, 1.05, 4.82, 5.82)
    # core front (behind porch): entry door, tall double-hung windows
    # both floors, two clapboard-gable attic windows (photo p.1)
    front = ((7.0, -5.2), (7.0, 5.2))
    s.win(front, 0.50, 1.15, 0.91, 3.15, "door")
    for t in (0.20, 0.80):
        s.win(front, t, 0.98, 1.35, 3.25)
        s.win(front, t, 0.98, 4.20, 6.10)
    for t in (0.35, 0.65):
        s.win(front, t, 0.92, 7.30, 8.70)
    # back gable (photo p.3): two second-floor + two attic windows,
    # ground-floor door and small window under the shed porch roof
    back = ((-9.4, 5.2), (-9.4, -5.2))
    for t in (0.32, 0.68):
        s.win(back, t, 0.98, 4.20, 6.10)
        s.win(back, t, 0.92, 7.30, 8.70)
    s.win(back, 0.50, 1.1, 0.91, 3.05, "door")
    s.win(back, 0.78, 0.9, 1.6, 2.7)
    # back shed porch roof: one clean plane on thin posts, no deck wrap
    porch_plane([(-9.4, -5.2, 3.72), (-9.4, 5.2, 3.72),
                 (-10.55, 5.2, 3.18), (-10.55, -5.2, 3.18)])
    s.box(-10.62, -10.48, -5.2, 5.2, 3.0, 3.2, "trim")
    for v in (-5.2, 0.0, 5.2):
        post(-10.4, v, 0.0, 3.18)
    # long-side tall double-hung windows behind the side porches,
    # two per floor (count unevidenced; kept regular and sparse)
    for seg in (((-9.4, 5.2), (7.0, 5.2)), ((7.0, -5.2), (-9.4, -5.2))):
        for t in (0.30, 0.68):
            s.win(seg, t, 0.98, 1.35, 3.25)
            s.win(seg, t, 0.98, 4.20, 6.10)
    s.chimney(-7.6, 1.8, 8.0, 10.2, w=0.75)  # rear chimney, photo p.3
    s.steps(((9.4, -7.72), (9.4, 7.72)), 0.50, w=2.2, top=0.91, n=4)
    # floor-line and eave bands on the stucco core (clapboard tone)
    s.band(-9.4, 7.0, -5.2, 5.2, 3.42, 3.62, mat="wall", off=0.07)
    s.band(-9.4, 7.0, -5.2, 5.2, 6.55, EAVE, mat="wall", off=0.09)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
    "Porch 0.91m above grade (3ft, nomination); two stories + attic: eave 6.9, ridge total 9.6 from photo proportion vs 15.4m width; chimney to 10.2.",
    photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate"))
