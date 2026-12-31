#!/usr/bin/env python3
"""Palmer--Northrup House (73000010), North Kingstown, Washington County, RI.
Evidence: Old part c.1640s 1.5-storey gabled house about 24x17ft; before 1740/45 expanded south-east, raised to two full stories, new gabled roof, house about 33x24ft; original stone chimney heightened in brick, second brick chimney in new part - two chimneys of clearly different ages.
Evidence: Four completely different facades, none symmetrical; windows replaced/restored varying 12-over-12, 9-over-9 to 6-over-6; batten doors. Photo p.1 (east looking west, small ell at left): shingled long facade with irregular sash, white clapboard gable end, tall stone chimney and shorter brick chimney, low ell/carport at left.
Match: Chosen nearest 754c92ba score 30.8 dist 9.2m area 152.7m2, nearest <=25m on Post Rd frontage, flagged assumptive; footprint larger than documented 33x24ft (73m2) core, so ell/addition mass is included and flagged too-big/merged. All other candidates 147m+ away, rejected.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 and stage-7
judge-fix rounds (candidate; see README/JUDGE.md)."""
import sys
from pathlib import Path
REF="73000010"; NAME="Palmer--Northrup House"; GERS="754c92ba-64b1-4c1e-8211-948ba44fa6e1"
ANG=0; EAVE=5.6; TOTAL=8.2
WALL=[0.62, 0.55, 0.46]; ROOF=[0.28, 0.26, 0.24]; ACCENT=[0.34, 0.2, 0.16]; TEXTURE="shingle"
ANCHOR=(-71.46091421, 41.57710702)
FOOTPRINTS=[
 {'gersId': '754c92ba-64b1-4c1e-8211-948ba44fa6e1', 'version': 2, 'outline': [[-71.4609398, 41.5770872], [-71.4609327, 41.5770858], [-71.4609428, 41.5770582], [-71.460891, 41.5770476], [-71.460881, 41.5770752], [-71.4608322, 41.5770653], [-71.4607978, 41.5771601], [-71.4609932, 41.5771999], [-71.4610097, 41.5771544], [-71.4609219, 41.5771365], [-71.4609398, 41.5770872]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000309ba50980dd51c059784dfeddc944400c0adeeb7fdd51c035fe8ef2ddc94440e8d43a1680dd51c0bf71080bddc944405401f73c7fdd51c01e1e1db2dcc94440429605137fdd51c095aaa399ddc9444066fc56467edd51c006949746ddc9444066440eb67ddd51c02e07d561e0c944406b6b9fe980dd51c092e0b2afe1c94440e228d42e81dd51c00a5f0432e0c94440a7a091be7fdd51c0f969dc9bdfc94440309ba50980dd51c059784dfeddc94440",-71.46091421,41.57710702)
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
    # stage-5: main block at documented c.33x24 ft (10.0x7.3 m) core
    panels(s, -5.0, 5.0, -3.65, 3.65, 0, 5.6); gable_u(s, -5.0, 5.0, -3.65, 3.65, 5.6, 8.0)
    # subordinate low ell/carport west, arched opening south + west
    panels(s, -9.5, -5.0, -3.2, 1.2, 0, 2.7); gable_u(s, -9.5, -5.0, -3.2, 1.2, 2.7, 4.0)
    centre(s, -7.25, -1.0)
    s.win(((-9.5, -3.2), (-5.0, -3.2)), 0.42, 1.7, 0.1, 2.2, "arch")  # stage-7: arch shrunk to photo
    s.win(((-9.5, -3.2), (-9.5, 1.2)), 0.5, 1.5, 0.1, 2.15, "arch")
    s.win(((-9.5, -3.2), (-5.0, -3.2)), 0.85, 0.85, 0.9, 2.3)
    # chimneys swapped to photo: tall pale stone west, shorter dark brick east
    s.box(-4.2, -3.0, -0.55, 0.55, 5.0, 8.9, mat="trim")
    s.box(-4.28, -2.92, -0.62, 0.62, 8.78, 8.9, mat="roof")  # stage-7: cap slab shrunk
    s.box(0.35, 1.25, -0.45, 0.45, 5.0, 8.4, mat="accent")
    s.box(0.28, 1.32, -0.52, 0.52, 8.3, 8.4, mat="roof")  # stage-7: cap slab shrunk
    # white clapboard east gable-end slab, segmented, face at u=5.06
    for i in range(4):
        a, b = -3.65+7.3*i/4, -3.65+7.3*(i+1)/4
        s.box(4.96, 5.06, a, b, 0, 5.6, mat="trim")
    tri(s, (5.06, -3.65, 5.6), (5.06, 3.65, 5.6), (5.06, 0, 8.0), "trim")
    # asymmetric fenestration (four different facades, none symmetrical)
    centre(s, 0, 0)
    # stage-7: shingled long (south) facade corrected to the photographed
    # two window bays up and two down; ground sash shortened to photo scale
    for u, w, h0, h1 in [(-2.6, 0.95, 1.15, 2.85), (0.4, 0.9, 1.15, 2.85)]:
        s.win(((-5.0, -3.65), (5.0, -3.65)), (u+5)/10, w, h0, h1)
    for u, w in [(-2.6, 0.85), (0.4, 0.9)]:
        s.win(((-5.0, -3.65), (5.0, -3.65)), (u+5)/10, w, 3.9, 5.3)
    for u, w, h0, h1 in [(-2.5, 0.9, 1.1, 3.0), (1.8, 0.8, 1.3, 2.8)]:
        s.win(((-5.0, 3.65), (5.0, 3.65)), (u+5)/10, w, h0, h1)
    for u in (-3.4, 0.9, 3.6):
        s.win(((-5.0, 3.65), (5.0, 3.65)), (u+5)/10, 0.85, 3.8, 5.3)
    s.win(((-5.0, 3.65), (5.0, 3.65)), 0.62, 1.0, 0.1, 2.55, "door")
    # east gable end as photographed: door off-centre, varied sash, attic light
    s.win(((5.08, -3.65), (5.08, 3.65)), ( -0.8+3.65)/7.3, 1.0, 0.1, 2.6, "door")
    s.win(((5.08, -3.65), (5.08, 3.65)), (1.7+3.65)/7.3, 0.9, 1.0, 3.0)
    s.win(((5.08, -3.65), (5.08, 3.65)), (-1.9+3.65)/7.3, 0.8, 3.8, 5.3)
    s.win(((5.08, -3.65), (5.08, 3.65)), (1.3+3.65)/7.3, 0.95, 3.7, 5.35)
    s.win(((5.08, -3.65), (5.08, 3.65)), 0.53, 0.65, 6.1, 7.1)
    s.win(((-5.0, -3.65), (-5.0, 3.65)), 0.38, 0.85, 3.8, 5.3)
    s.win(((-5.0, -3.65), (-5.0, 3.65)), 0.7, 0.8, 1.1, 2.9)
    s.band(-5.0, 5.0, -3.65, 3.65, 5.35, 5.62, mat="trim", off=0.2)
    s.band(-5.0, 5.0, -3.65, 3.65, 0, 0.4, mat="roof", off=0.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/ridge 8.2m, chimneys 9.0m from two-storey form and east photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=7,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
