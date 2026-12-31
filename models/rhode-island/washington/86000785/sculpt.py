#!/usr/bin/env python3
"""Shadow Farm (86000785), South Kingston, Washington County, RI.
Evidence: Main house 1884, enlarged c.1904: horizontally spreading symmetrical 2.5-storey entrance front focused on porte-cochere and cross-gabled entrance pavilion; first story granite rubble with brick trim, double dentillated beltcourse, twin square-fronted triad bay windows flanking entrance, second story wood shingle, 24/2 sash, wide eaves, roof in two steps to high central ridge, shed dormers, central pilastered brick chimney plus four matching chimneys (Section 7).
Evidence: South lake elevation bolder cross-gabled central pavilion, herringbone brick terrace partly glassed porch, gable-on-hip roof with recessed flanking gabled wings, 1.5-storey west ell c.1904. Photos/rendering pp.1,3 viewed. Outbuilding complex west not modelled.
Match: Reassigned by size/form: rejected top 46990420 score 66.1 dist 3.9m area 226.1m2 and 36c16699 east as northern condominium/segment masses, a0698b18 small block; chosen ad6ef17d score 48.0 dist 22.0m area 523.7m2 as spreading main-house footprint south of NRHP point. Identity: assumptive/reassigned within estate polygon, held.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement,
stage-5 fix round implementing JUDGE.md concrete fixes (candidate)."""
import sys
from pathlib import Path
REF="86000785"; NAME="Shadow Farm"; GERS="ad6ef17d-7fff-4ff1-b7e7-f56cedab3281"
ANG=0; EAVE=6.4; TOTAL=10.6
WALL=[0.53, 0.45, 0.37]; ROOF=[0.35, 0.33, 0.31]; ACCENT=[0.58, 0.57, 0.54]; TEXTURE="shingle"  # stage-7: accent = granite-rubble first story in cool granite grey (was [0.53,0.41,0.34], a second brown against the warm shingle wall); brick chimneys/door/terrace take the warm wall brown, glazing roof-dark
ANCHOR=(-71.49068062143, 41.43733542143)
FOOTPRINTS=[
 {'gersId': 'ad6ef17d-7fff-4ff1-b7e7-f56cedab3281', 'version': 4, 'outline': [[-71.4906149, 41.4372146], [-71.4904825, 41.4372072], [-71.4904612, 41.437422], [-71.490544, 41.4374266], [-71.4905507, 41.4373587], [-71.4906684, 41.4373653], [-71.4906667, 41.4373822], [-71.4908142, 41.4373904], [-71.4908125, 41.4374073], [-71.4908903, 41.4374117], [-71.490902, 41.4372932], [-71.4907548, 41.437285], [-71.4907563, 41.4372699], [-71.4906102, 41.4372618], [-71.4906149, 41.4372146]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000008a9b093c66df51c0b72ae4a5f6b74440a930b61064df51c0b2c9d067f6b744403e7d5fb763df51c08446b071fdb74440f04fa91265df51c043b34698fdb74440ea61c32e65df51c07f8fb05efbb7444090cb6e1c67df51c0dff30d96fbb744401f6f4d1567df51c0206dd223fcb74440655af67f69df51c0ccca9b68fcb74440f4fdd47869df51c00d4460f6fcb744401d1b26bf6adf51c0a231491bfdb74440a0e238f06adf51c0b0613c39f9b74440b916d28668df51c0040473f4f8b7444095b31c8d68df51c03903c875f8b744406105532866df51c02265d531f8b744408a9b093c66df51c0b72ae4a5f6b74440",-71.49068062143,41.43733542143)
T,_th=uv_transform(ANG)

# --- stage-5 fix helpers (hand-specified per building; primitives only) ---
import math as _math
from sculpt_lib import P as _P
def _inside(s, inside):
    old = s.B.c
    if inside is not None: s.B.c = s.T(*inside)
    return old
def walls_seg(s, u0, u1, v0, v1, h0, h1, mat="wall", sides="NESW", panel=1.7):
    """Segment long walls into ~panel-metre bays so painter-sorted renders
    cannot bowtie a single wall triangle across the openings (stage-5)."""
    old = _inside(s, ((u0+u1)/2, (v0+v1)/2))
    for side, (p, q) in {"N": ((u0, v1), (u1, v1)), "S": ((u1, v0), (u0, v0)),
                         "E": ((u1, v0), (u1, v1)), "W": ((u0, v1), (u0, v0))}.items():
        if side not in sides: continue
        n = max(1, int(_math.ceil(_math.hypot(q[0]-p[0], q[1]-p[1]) / panel)))
        for i in range(n):
            a = (p[0]+(q[0]-p[0])*i/n, p[1]+(q[1]-p[1])*i/n)
            b = (p[0]+(q[0]-p[0])*(i+1)/n, p[1]+(q[1]-p[1])*(i+1)/n)
            s.seg(a, b, h0, h1, mat)
    s.B.c = old
def win(s, seg, t, w, h0, h1, mat="roof", mull=1, inside=None, arch=False):
    """Proud opening: trim frame, dark glazing, trim sash bars (stage-5)."""
    old = _inside(s, inside); a, b = s.T(*seg[0]), s.T(*seg[1])
    s.B.poly(a, b, t, w+0.2, [(-.5, h0-.07), (.5, h0-.07), (.5, h1+.07), (-.5, h1+.07)], "trim", 0.10)
    s.B.poly(a, b, t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], mat, 0.14)
    if arch:  # segmental brick arch head in accent
        o = [(-.5, h1)] + [(0.5*_math.cos(_math.pi*i/8), h1 + (w/2)*0.55*_math.sin(_math.pi*i/8)) for i in range(1, 8)] + [(-.5, h1)]
        s.B.poly(a, b, t, w+0.24, o, "accent", 0.12)
    L = _math.hypot(b[0]-a[0], b[1]-a[1]) or 1
    for k in range(mull):
        tt = t + (k-(mull-1)/2) * (w/max(mull, 1)) / L
        s.B.poly(a, b, tt, 0.07, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "trim", 0.17)
    s.B.poly(a, b, t, w, [(-.5, (h0+h1)/2-.035), (.5, (h0+h1)/2-.035),
                           (.5, (h0+h1)/2+.035), (-.5, (h0+h1)/2+.035)], "trim", 0.17)
    s.B.c = old
def door(s, seg, t, w=1.1, h0=0.0, h1=2.4, mat="accent", side=0.0, inside=None):
    """Proud door with optional glazed sidelights (stage-5)."""
    old = _inside(s, inside); a, b = s.T(*seg[0]), s.T(*seg[1])
    s.B.poly(a, b, t, w+0.24+2*side, [(-.5, h0-.04), (.5, h0-.04), (.5, h1+.1), (-.5, h1+.1)], "trim", 0.10)
    if side:
        L = _math.hypot(b[0]-a[0], b[1]-a[1]) or 1
        for sgn in (-1, 1):
            tt = t + sgn*(w/2+side/2+0.06)/L
            s.B.poly(a, b, tt, side, [(-.5, h0+.15), (.5, h0+.15), (.5, h1-.15), (-.5, h1-.15)], "roof", 0.14)
            for hh in (h0+(h1-h0)/3, h0+2*(h1-h0)/3):
                s.B.poly(a, b, tt, side, [(-.5, hh-.03), (.5, hh-.03), (.5, hh+.03), (-.5, hh+.03)], "trim", 0.17)
    s.B.poly(a, b, t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], mat, 0.14)
    s.B.poly(a, b, t, w*0.62, [(-.5, h1-.85), (.5, h1-.85), (.5, h1-.18), (-.5, h1-.18)], "trim", 0.16)
    s.B.c = old
def hip_seg(s, u0, u1, v0, v1, eave, ridge, inset, over=0.3):
    """Hipped roof, long slopes panelled along u (stage-5)."""
    u0 -= over; u1 += over; v0 -= over; v1 += over
    vm = (v0+v1)/2; a, b = u0+inset, u1-inset
    n = max(1, int(_math.ceil((b-a)/1.8)))
    xs = [u0, a] + [a+(b-a)*i/n for i in range(1, n)] + [b, u1]
    for x0, x1 in zip(xs, xs[1:]):
        t0, t1 = min(max(x0, a), b), min(max(x1, a), b)
        s.B.roof_quad("roof", (s.T(x0, v0), eave), (s.T(x1, v0), eave), (s.T(t1, vm), ridge), (s.T(t0, vm), ridge))
        s.B.roof_quad("roof", (s.T(x1, v1), eave), (s.T(x0, v1), eave), (s.T(t0, vm), ridge), (s.T(t1, vm), ridge))
    s.B.g.triangle("roof", _P(s.T(u1, v0), eave), _P(s.T(u1, v1), eave), _P(s.T(b, vm), ridge))
    s.B.g.triangle("roof", _P(s.T(u0, v1), eave), _P(s.T(u0, v0), eave), _P(s.T(a, vm), ridge))

def shed_dormer(s, u, v_front, face):
    """Shed dormer bracketing the cross gable, either slope (stage-5)."""
    sgn = 1 if face == "N" else -1
    v_back = v_front - sgn*1.9; lo, hi = min(v_front, v_back), max(v_front, v_back)
    walls_seg(s, u-1.25, u+1.25, lo, hi, 6.45, 7.85, sides=face+"EW")
    s.roof_shed_v(u-1.25, u+1.25, lo, hi, 7.9 if face == "S" else 8.5,
                  8.5 if face == "S" else 7.9, over=0.16)
    for du in (-0.62, 0.62):
        win(s, ((u-1.25, v_front), (u+1.25, v_front)), (du+1.25)/2.5, 0.85, 6.7, 7.7,
            inside=(u, (lo+hi)/2))

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.8)
    # stage-5 massing: spreading main block, two-step roof, cross-gable pavilion,
    # recessed flanking gabled wings (south), lower west ell
    walls_seg(s, -17, 17, -8, 6, 0, 6.4)
    hip_seg(s, -17, 17, -8, 6, 6.4, 7.75, 3.4)          # lower roof step, wide eaves
    walls_seg(s, -13.5, 13.5, -5.5, 3.5, 7.55, 7.95, sides="NESW")
    hip_seg(s, -13.5, 13.5, -5.5, 3.5, 7.95, 10.35, 4.6)  # upper step to high ridge
    walls_seg(s, -4, 4, -9, 7, 0, 7.0)                   # cross-gabled entrance pavilion
    s.roof_gable(-4, 4, -9, 7, 7.0, 10.6, axis="v")
    for a, b in ((-14, -7), (7, 14)):                    # recessed south gabled wings
        walls_seg(s, a, b, -9.2, -6, 0, 5.6)
        s.roof_gable(a, b, -9.2, -6, 5.6, 7.8, axis="v")
    walls_seg(s, -18.5, -14, -6, 2, 0, 4.6)              # 1.5-storey west ell
    s.roof_gable(-18.5, -14, -6, 2, 4.6, 6.5, axis="v")
    # materials split: granite-rubble first story, dentil beltcourse, shingle above
    for (u0, u1, v0, v1) in ((-17, 17, -8, 6), (-4, 4, -9, 7)):
        s.band(u0, u1, v0, v1, 0, 3.05, mat="accent", off=0.12)
        s.band(u0, u1, v0, v1, 3.05, 3.42, mat="trim", off=0.18)
    for u in [x*0.85 for x in range(-19, 20)]:           # dentils, entrance front
        s.box(u-0.14, u+0.14, 6.14, 6.3, 3.08, 3.38, mat="trim")
    s.band(-17, 17, -8, 6, 6.05, 6.45, mat="trim", off=0.16)
    s.brackets(((-17, 6.25), (17, 6.25)), 6.05, n=21)
    # twin square triad bays flanking entrance: glazed, granite below/shingle above
    for u in (-11, 11):
        walls_seg(s, u-2.2, u+2.2, 6, 7.5, 0, 3.05, mat="accent", sides="NEW")
        walls_seg(s, u-2.2, u+2.2, 6, 7.5, 3.05, 5.9, sides="NEW")
        s.band(u-2.2, u+2.2, 6, 7.5, 3.05, 3.42, mat="trim", off=0.14)
        hip_seg(s, u-2.2, u+2.2, 6, 7.5, 5.9, 6.7, 1.4, over=0.22)
        for du in (-1.35, 0, 1.35):
            win(s, ((u-2.2, 7.5), (u+2.2, 7.5)), (du+2.2)/4.4, 0.9, 0.85, 2.85, inside=(u, 6.4))
            win(s, ((u-2.2, 7.5), (u+2.2, 7.5)), (du+2.2)/4.4, 0.9, 3.7, 5.65, inside=(u, 6.4))
        win(s, ((u-2.2, 6), (u-2.2, 7.5)), 0.5, 0.85, 3.7, 5.65, inside=(u, 6.4))
        win(s, ((u+2.2, 6), (u+2.2, 7.5)), 0.5, 0.85, 3.7, 5.65, inside=(u, 6.4))
    # porte-cochere: roof on four posts with lattice side panels
    for u in (-3.1, 3.1):
        s.column(u, 10.3, 0, 3.5, r=0.19); s.column(u, 7.3, 0, 3.5, r=0.16)
        for i in range(8):
            v = 7.6 + i*0.36; s.box(u-0.035, u+0.035, v-0.035, v+0.035, 0.3, 3.35, mat="trim")
        for hh in (1.1, 2.1, 3.0):
            s.box(u-0.035, u+0.035, 7.5, 10.2, hh-0.035, hh+0.035, mat="trim")
    s.box(-3.7, 3.7, 6.9, 10.9, 3.5, 3.78, mat="trim")
    hip_seg(s, -3.7, 3.7, 6.9, 10.9, 3.78, 4.75, 1.8, over=0.18)
    door(s, ((-4, 7), (4, 7)), 0.5, w=1.7, h1=3.0, mat="wall", side=0.45, inside=(0, -1))  # stage-7: warm brown, accent now granite grey
    for du in (-2.2, 0, 2.2):  # pavilion triad above entrance
        win(s, ((-4, 7), (4, 7)), (du+4)/8, 1.0, 3.85, 6.1, inside=(0, -1))
    win(s, ((-4, 7), (4, 7)), 0.5, 0.95, 7.5, 9.3, inside=(0, -1))
    # regular 24/2 sash both fronts (paired at wings)
    for u in (-15.5, -6.5, 6.5, 15.5):
        win(s, ((-17, 6), (17, 6)), (u+17)/34, 1.05, 0.9, 2.85, inside=(0, -1))
        win(s, ((-17, 6), (17, 6)), (u+17)/34, 1.05, 3.8, 5.85, inside=(0, -1))
    for u in (-15.5, -6.5, 6.5, 15.5):
        win(s, ((-17, -8), (17, -8)), (u+17)/34, 1.05, 3.8, 5.85, inside=(0, -1))
    for a, b in ((-14, -7), (7, 14)):
        for du in (-1.6, 1.6):
            win(s, ((a, -9.2), (b, -9.2)), (du+3.5)/7, 1.0, 0.9, 2.85, inside=((a+b)/2, -7.6))
            win(s, ((a, -9.2), (b, -9.2)), (du+3.5)/7, 1.0, 3.6, 5.3, inside=((a+b)/2, -7.6))
    for du in (-2.2, 0, 2.2):
        win(s, ((-4, -9), (4, -9)), (du+4)/8, 1.05, 3.85, 6.2, inside=(0, -1))
    shed_dormer(s, -8.5, 6.3, "N"); shed_dormer(s, 8.5, 6.3, "N")
    shed_dormer(s, -8.5, -8.3, "S"); shed_dormer(s, 8.5, -8.3, "S")
    # south brick terrace + glassed porch
    s.box(-9, 9, -11.2, -9, 0, 0.35, mat="wall")  # stage-7: brick terrace warm brown, accent now granite grey
    walls_seg(s, -5, 5, -10.7, -9, 0.35, 0.8, mat="accent", sides="SEW")
    for u in (-3.6, -1.2, 1.2, 3.6):
        win(s, ((-5, -10.7), (5, -10.7)), (u+5)/10, 1.7, 0.85, 2.65, mull=2, inside=(0, -9.8))
    s.roof_shed_v(-5, 5, -10.7, -9, 2.85, 3.4, over=0.2)
    for u, v, w in ((0, -1, 1.15), (-7, -1, 0.95), (7, -1, 0.95), (-14, -1, 0.95), (14, -1, 0.95)):
        s.chimney(u, v, 8.2, 11.45, w=w, mat="wall")  # pilastered brick chimneys (stage-7 warm brown; accent now granite grey)
        s.box(u-w/2-0.14, u-w/2+0.02, v-0.2, v+0.2, 8.6, 11.3, mat="trim")
        s.box(u+w/2-0.02, u+w/2+0.14, v-0.2, v+0.2, 8.6, 11.3, mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 10.6m from 2.5 storeys, low wide eaves and high central ridge in text/photos; Overture ML height 5.09m under-reads.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
