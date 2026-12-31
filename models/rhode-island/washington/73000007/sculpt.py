#!/usr/bin/env python3
"""Former Immaculate Conception Church (73000007), Westerly, Washington County, RI.
Evidence: 1886-89 clapboard Carpenter Gothic church on masonry basement half-storey above grade; basically rectangular, moderately pitched roof, basilican plan six longitudinal bays, paired lancet side windows, stained glass.
Evidence: West facade: recessed north bay, broad central gabled section, projected south stair tower/belfry; symmetrically spaced entrances, pyramidal pointed-window grouping on central axis, small pointed gable vent, cross on ridge. Photo p.1 viewed (west/south).
Match: Chosen f033c0ad score 38.4 (>=34) dist 1.6m area 663.6m2, named George Kent Performance Hall (documented concert-hall reuse); rejected 2801e1a3 (28.0, 12.0m) neighbour and f91cc10e named Immaculate Conception Catholic Church 94.3m away (later parish church). East block in footprint is treated as merged addition/hall mass, modelled subordinate and flagged.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 and stage-7
judge-fix rounds (candidate; see README/JUDGE.md)."""
import sys
from pathlib import Path
REF="73000007"; NAME="Former Immaculate Conception Church"; GERS="f033c0ad-11de-4a63-9ee6-f222092b6434"
ANG=0; EAVE=7.8; TOTAL=14.3
WALL=[0.92, 0.9, 0.84]; ROOF=[0.32, 0.3, 0.28]; ACCENT=[0.18, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-71.82481295, 41.38233011)
FOOTPRINTS=[
 {'gersId': 'f033c0ad-11de-4a63-9ee6-f222092b6434', 'version': 3, 'outline': [[-71.8247193, 41.3824194], [-71.8247204, 41.3823915], [-71.8250305, 41.3823984], [-71.8250316, 41.3823694], [-71.8250389, 41.3823696], [-71.825042, 41.3822908], [-71.8250499, 41.382291], [-71.8250514, 41.3822546], [-71.8250015, 41.3822535], [-71.8250013, 41.382257], [-71.8247256, 41.3822509], [-71.8247254, 41.3822549], [-71.8247106, 41.3822545], [-71.8247113, 41.3822345], [-71.8245729, 41.3822315], [-71.8245657, 41.3824162], [-71.8246303, 41.3824176], [-71.8246305, 41.3824143], [-71.8246501, 41.3824147], [-71.8246499, 41.3824178], [-71.8247193, 41.3824194]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001500000052787533c8f451c0902d701ef3b0444005961238c8f451c05a626534f2b04440f6ecb94ccdf451c07805476ef2b04440a90a5751cdf451c0defe017bf1b04440615bf56fcdf451c0077eaf7cf1b04440e4f4f57ccdf451c0e5c7a9e7eeb044405b84189ecdf451c00f4757e9eeb04440382163a4cdf451c06fdffeb7edb04440a96917d3ccf451c009a4c4aeedb0444014aa40d2ccf451c063d520ccedb04440220be24dc8f451c0ec2ef598edb044408e4b0b4dc8f451c02d1e83baedb0444088eaf70ec8f451c0da1f28b7edb044401189e711c8f451c09373620fedb04440bfaa69cdc5f451c0220038f6ecb04440d0b936afc5f451c0f53a9803f3b044409a722abec6f451c018b5560ff3b044402f3201bfc6f451c0e902a8f3f2b0444029893611c7f451c03c0103f7f2b0444094c95f10c7f451c042340411f3b0444052787533c8f451c0902d701ef3b04440",-71.82481295,41.38233011)
T,_th=uv_transform(ANG)

# --- stage-5 panel helpers: segmented walls/roofs so window planes sit proud
# and painter renderers do not bowtie-clip long single-quad walls. Massing and
# every dimension below remain hand-specified for this building.
def centre(s, u, v): s.B.c = T(u, v)
def panels(s, u0, u1, v0, v1, h0, h1, mat="wall"):
    if not getattr(s.B, "_proud", False):  # openings proud + subdivided fans
        import math as _math
        def _poly(a, b, t, w, o, m, off=0.2):
            n, L = s.B.outward(a, b); d = [(b[0]-a[0])/L, (b[1]-a[1])/L]
            oo = off*2.5+0.08
            cx = a[0]+(b[0]-a[0])*t+n[0]*oo; cy = a[1]+(b[1]-a[1])*t+n[1]*oo
            pts = [[cx+d[0]*u*w, h, -(cy+d[1]*u*w)] for u, h in o]
            cen = [sum(p[i] for p in pts)/len(pts) for i in range(3)]
            nn = 2
            for i in range(len(pts)):
                p, q = pts[i], pts[(i+1) % len(pts)]
                def mix(j, k, p=p, q=q):
                    aa, bb, cc = 1-(j+k)/nn, j/nn, k/nn
                    return [cen[x]*aa+p[x]*bb+q[x]*cc for x in range(3)]
                for j in range(nn):
                    for k in range(nn-j):
                        s.B.g.triangle(m, mix(j, k), mix(j+1, k), mix(j, k+1), normal=[n[0], 0, -n[1]])
                        if j+k < nn-1:
                            s.B.g.triangle(m, mix(j+1, k), mix(j+1, k+1), mix(j, k+1), normal=[n[0], 0, -n[1]])
        s.B.poly = _poly; s.B._proud = True
    centre(s, (u0+u1)/2, (v0+v1)/2)
    n = max(1, int(abs(u1-u0)/0.9)+1); m = max(1, int(abs(v1-v0)/0.9)+1)
    rows = max(1, int(abs(h1-h0)/1.6)+1)
    for j in range(rows):
        ha, hb = h0+(h1-h0)*j/rows, h0+(h1-h0)*(j+1)/rows
        for i in range(n):
            a, b = u0+(u1-u0)*i/n, u0+(u1-u0)*(i+1)/n
            s.seg((a, v1), (b, v1), ha, hb, mat); s.seg((b, v0), (a, v0), ha, hb, mat)
        for i in range(m):
            a, b = v0+(v1-v0)*i/m, v0+(v1-v0)*(i+1)/m
            s.seg((u1, a), (u1, b), ha, hb, mat); s.seg((u0, b), (u0, a), ha, hb, mat)
def slope_v(s, u0, u1, v0, v1, h0, h1, mat="roof"):
    n = max(1, int(abs(u1-u0)/0.9)+1)
    for i in range(n):
        a, b = u0+(u1-u0)*i/n, u0+(u1-u0)*(i+1)/n
        s.B.roof_quad(mat, (T(a, v0), h0), (T(b, v0), h0), (T(b, v1), h1), (T(a, v1), h1))
def slope_u(s, u0, u1, v0, v1, h0, h1, mat="roof"):
    n = max(1, int(abs(v1-v0)/0.9)+1)
    for i in range(n):
        a, b = v0+(v1-v0)*i/n, v0+(v1-v0)*(i+1)/n
        s.B.roof_quad(mat, (T(u0, a), h0), (T(u0, b), h0), (T(u1, b), h1), (T(u1, a), h1))
def tri(s, p, q, r, mat="wall"):
    n = 5  # subdivided so gable triangles do not bowtie-clip attic windows
    def mix(i, j):
        a, b, c = 1-(i+j)/n, i/n, j/n
        return (p[0]*a+q[0]*b+r[0]*c, p[1]*a+q[1]*b+r[1]*c, p[2]*a+q[2]*b+r[2]*c)
    for i in range(n):
        for j in range(n-i):
            pts = [mix(i, j), mix(i+1, j), mix(i, j+1)]
            s.B.g.triangle(mat, *[P(T(x[0], x[1]), x[2]) for x in pts])
            if i+j < n-1:
                pts = [mix(i+1, j), mix(i+1, j+1), mix(i, j+1)]
                s.B.g.triangle(mat, *[P(T(x[0], x[1]), x[2]) for x in pts])
def gable_u(s, u0, u1, v0, v1, eave, ridge, gmat="wall"):
    vm = (v0+v1)/2
    slope_v(s, u0-0.3, u1+0.3, v0-0.3, vm, eave, ridge)
    slope_v(s, u0-0.3, u1+0.3, vm, v1+0.3, ridge, eave)
    tri(s, (u0, v0, eave), (u0, v1, eave), (u0, vm, ridge), gmat)
    tri(s, (u1, v1, eave), (u1, v0, eave), (u1, vm, ridge), gmat)
def gable_v(s, u0, u1, v0, v1, eave, ridge, gmat="wall"):
    um = (u0+u1)/2
    slope_u(s, u0-0.3, um, v0-0.3, v1+0.3, eave, ridge)
    slope_u(s, um, u1+0.3, v0-0.3, v1+0.3, ridge, eave)
    tri(s, (u0, v0, eave), (u1, v0, eave), (um, v0, ridge), gmat)
    tri(s, (u1, v1, eave), (u0, v1, eave), (um, v1, ridge), gmat)
def gambrel_u(s, u0, u1, v0, v1, eave, mid, ridge, inset):
    vm = (v0+v1)/2
    slope_v(s, u0-0.25, u1+0.25, v0-0.25, v0+inset, eave, mid)
    slope_v(s, u0-0.25, u1+0.25, v0+inset, vm, mid, ridge)
    slope_v(s, u0-0.25, u1+0.25, vm, v1-inset, ridge, mid)
    slope_v(s, u0-0.25, u1+0.25, v1-inset, v1+0.25, mid, eave)
    for u in (u0, u1):
        pts = [(u, v0, eave), (u, v0+inset, mid), (u, vm, ridge), (u, v1-inset, mid), (u, v1, eave)]
        for i in range(1, 4): tri(s, pts[0], pts[i], pts[i+1])
def gambrel_v(s, u0, u1, v0, v1, eave, mid, ridge, inset):
    um = (u0+u1)/2
    slope_u(s, u0-0.25, u0+inset, v0-0.25, v1+0.25, eave, mid)
    slope_u(s, u0+inset, um, v0-0.25, v1+0.25, mid, ridge)
    slope_u(s, um, u1-inset, v0-0.25, v1+0.25, ridge, mid)
    slope_u(s, u1-inset, u1+0.25, v0-0.25, v1+0.25, mid, eave)
    for v in (v0, v1):
        pts = [(u0, v, eave), (u0+inset, v, mid), (um, v, ridge), (u1-inset, v, mid), (u1, v, eave)]
        for i in range(1, 4): tri(s, pts[0], pts[i], pts[i+1])
def flat_cap(s, u0, u1, v0, v1, h, mat="roof"):
    n = max(1, int(abs(u1-u0)/1.8)+1)
    for i in range(n):
        a, b = u0+(u1-u0)*i/n, u0+(u1-u0)*(i+1)/n
        s.box(a, b, v0, v1, h-0.18, h, mat=mat)

def build():
    s = UVSculptor(PTS, T, _th)
    # stage-5: nave dominates; east merged hall shrunk/lowered/subordinate
    panels(s, -19.5, 7.5, -7.5, 7.0, 0, 7.8); gable_u(s, -19.5, 7.5, -7.5, 7.0, 7.8, 11.2)
    panels(s, 7.5, 17.5, -6.5, 6.0, 0, 4.6, mat="trim")
    s.roof_hip(7.5, 17.5, -6.5, 6.0, 4.6, 6.0, 3.0)
    panels(s, 5.5, 9.0, 6.0, 8.8, 0, 3.6)  # small NE sacristy cue
    gable_u(s, 5.5, 9.0, 6.0, 8.8, 3.6, 4.8)
    # stage-7: south belfry raised so louvered stage + flat corniced cap sit
    # clearly above the 11.2 m nave ridge, as in photo p.1 (no pyramid)
    panels(s, -19.8, -14.6, -8.2, -3.0, 0, 11.4)
    panels(s, -19.5, -14.9, -7.9, -3.3, 11.4, 14.0)
    centre(s, -17.2, -5.6)
    s.band(-19.8, -14.6, -8.2, -3.0, 11.05, 11.4, mat="trim", off=0.12)
    s.band(-19.5, -14.9, -7.9, -3.3, 13.7, 14.0, mat="trim", off=0.14)
    flat_cap(s, -19.75, -14.65, -8.15, -3.05, 14.25)
    # single louvered arch per face (photo p.1; judge said paired - see README)
    s.win(((-19.5, -7.9), (-19.5, -3.3)), 0.5, 1.15, 11.85, 13.55, "gothic")
    s.win(((-19.5, -7.9), (-14.9, -7.9)), 0.5, 1.15, 11.85, 13.55, "gothic")
    s.win(((-14.9, -7.9), (-14.9, -3.3)), 0.5, 1.15, 11.85, 13.55, "gothic")
    s.win(((-19.5, -3.3), (-14.9, -3.3)), 0.5, 1.15, 11.85, 13.55, "gothic")
    for h in (12.15, 12.5, 12.85, 13.2):  # louver slats, proud of each face
        s.box(-19.62, -19.5, -6.15, -5.05, h, h+0.09, mat="trim")
        s.box(-17.75, -16.65, -8.02, -7.9, h, h+0.09, mat="trim")
    # west facade: three entrances, pyramidal five-lancet group, gable vent, cross
    centre(s, -6.0, -0.25)
    for t in (0.18, 0.5, 0.82): s.win(((-19.5, -7.5), (-19.5, 7.0)), t, 1.5, 1.5, 4.2, "door")
    for t, w, h1 in [(0.18, 0.8, 7.2), (0.36, 1.0, 8.6), (0.5, 1.2, 9.4), (0.64, 1.0, 8.6), (0.82, 0.8, 7.2)]:
        s.win(((-19.5, -7.5), (-19.5, 7.0)), t, w, 5.0, h1, "gothic")
    s.win(((-19.5, -7.5), (-19.5, 7.0)), 0.5, 0.5, 9.7, 10.6, "gothic")
    s.box(-19.65, -19.35, -0.45, -0.15, 11.2, 12.4, mat="trim")
    s.box(-19.65, -19.35, -0.75, 0.15, 11.95, 12.15, mat="trim")
    for t in (0.18, 0.5, 0.82): s.steps(((-19.5, -7.5), (-19.5, 7.0)), t, w=2.0, top=1.5, n=5)
    # six longitudinal bays, paired lancets; tower occludes westernmost south bay
    for u in (-17.25, -12.75, -8.25, -3.75, 0.75, 5.25):
        for du in (-0.75, 0.75):
            s.win(((-19.5, 7.0), (7.5, 7.0)), (u+du+19.5)/27, 0.8, 2.8, 6.6, "gothic")
            if u > -14.6:
                s.win(((-19.5, -7.5), (7.5, -7.5)), (u+du+19.5)/27, 0.8, 2.8, 6.6, "gothic")
    centre(s, -17.2, -5.6)  # tower lancets + small south window (photo)
    s.win(((-19.8, -8.2), (-19.8, -3.0)), 0.5, 1.4, 5.2, 10.4, "gothic")
    s.win(((-19.8, -8.2), (-14.6, -8.2)), 0.5, 1.4, 5.2, 10.4, "gothic")
    s.win(((-19.8, -8.2), (-14.6, -8.2)), 0.5, 0.7, 2.6, 4.4, "gothic")
    # chancel triad high in east wall, above subordinate hall roof
    centre(s, -6.0, -0.25)
    for v in (-2.2, 0.0, 2.2):
        s.win(((7.5, -7.5), (7.5, 7.0)), (v+7.5)/14.5, 0.85, 6.1, 7.55, "gothic")
    # stone-grey basement band + basement windows both sides
    s.band(-19.5, 7.5, -7.5, 7.0, 0, 1.6, mat="roof", off=0.2)
    s.band(-19.5, 7.5, -7.5, 7.0, 7.45, 7.8, mat="trim", off=0.2)
    for u in (-15, -10, -5, 0, 5):
        s.win(((-19.5, -7.5), (7.5, -7.5)), (u+19.5)/27, 0.9, 0.35, 1.25)
        s.win(((-19.5, 7.0), (7.5, 7.0)), (u+19.5)/27, 0.9, 0.35, 1.25)
    centre(s, -6.0, -0.25)  # basement side door just east of tower (photo)
    s.box(-14.25, -13.05, -7.72, -7.5, 0, 1.62, mat="trim")
    s.win(((-19.5, -7.74), (7.5, -7.74)), (-13.65+19.5)/27, 1.0, 0.08, 1.5, "door", mat="trim")
    centre(s, 7.25, 7.4)
    s.win(((5.5, 8.8), (9.0, 8.8)), 0.5, 0.8, 1.2, 3.0, "gothic")
    centre(s, 12.5, -0.25)  # plain hall openings, deliberately fewer/generic
    for t in (0.3, 0.65):
        s.win(((7.5, -6.5), (17.5, -6.5)), t, 1.1, 1.3, 3.8)
        s.win(((7.5, 6.0), (17.5, 6.0)), t, 1.1, 1.3, 3.8)
    s.win(((17.5, -6.5), (17.5, 6.0)), 0.5, 1.1, 1.3, 3.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 7.8m/ridge 11.2m, belfry cap 14.25m above ridge from west photo proportions; Overture height 7.38m is eave-scale only.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=7,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
