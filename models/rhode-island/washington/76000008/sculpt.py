#!/usr/bin/env python3
"""Babcock House (76000008), Charlestown, Washington County, RI.
Evidence: Two-and-a-half-storey gable-roofed five-bay house, framed centre door slightly off-centre on south facade, large central stone-and-brick chimney, naturally stained wooden shingles with white trim, faces south; original 3-bay east unit plus 1.5-storey west ell, enlarged several times.
Evidence: Irregular fenestration; complex cornice breaks forward at second-storey south windows; bay window above front door, triple connected windows west half of south first floor, one double dormer south and two north (1950s), east entrance door replacing window. Photo p.1 south front viewed.
Match: Reassigned to d2187fa1 score 26.8 dist 13.2m area 117.7m2 (14.1x10.7m E-W long axis) by size/orientation convergence with south-facing five-bay house; rejected nearest 044c434d (31.3, 8.7m, 30.1m2 shed-scale) and 15bcb55d (27.8, 12.2m, 181.4m2, 22m N-S elongated, wrong orientation/scale) as neighbours. Identity provisional.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 and stage-7
judge-fix rounds (candidate; see README/JUDGE.md)."""
import sys
from pathlib import Path
REF="76000008"; NAME="Babcock House"; GERS="d2187fa1-23ba-4628-8466-2d4fcca153ab"
ANG=0; EAVE=6.2; TOTAL=9.4
WALL=[0.48, 0.42, 0.35]; ROOF=[0.34, 0.31, 0.28]; ACCENT=[0.18, 0.2, 0.24]; TEXTURE="shingle"
ANCHOR=(-71.71160722, 41.33766983)
FOOTPRINTS=[
 {'gersId': 'd2187fa1-23ba-4628-8466-2d4fcca153ab', 'version': 2, 'outline': [[-71.7116798, 41.3376836], [-71.7116706, 41.3376128], [-71.7115114, 41.3376244], [-71.7115224, 41.3377094], [-71.7116305, 41.3377015], [-71.7116286, 41.3376873], [-71.7116798, 41.3376836]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000538e6e298ced51c0a132593739ab44409521d8028ced51c0025b6fe536ab4440cc6e1c6789ed51c0732abe4637ab4440c6973f9589ed51c0a146c60f3aab44408315a75a8bed51c0b32781cd39ab44407df9ae528bed51c024e3625639ab4440538e6e298ced51c0a132593739ab4440",-71.71160722,41.33766983)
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
    # stage-7: uniform 2.5-storey five-bay block as photographed; the west
    # ell was raised c.1900 with a full second floor (Section 7), so the
    # stage-5 stepped-down ell is removed - one eave, one ridge, one front
    panels(s, -5.8, 7.6, -5.4, 3.9, 0, 6.2); gable_u(s, -5.8, 7.6, -5.4, 3.9, 6.2, 9.0)
    # chimney shrunk to photo scale: small stack barely breaking east ridge
    s.box(-0.25, 0.65, -1.2, -0.3, 6.0, 8.55, mat="trim")   # stone lower
    s.box(-0.18, 0.58, -1.13, -0.37, 8.55, 9.35, mat="accent")  # brick upper
    s.box(-0.24, 0.64, -1.19, -0.31, 9.26, 9.38, mat="trim")  # stage-7: small pale cap
    # south front: off-centre door, triple window west, bay above door
    centre(s, 0.9, -0.75)
    s.win(((-5.8, -5.4), (7.6, -5.4)), (1.7+5.8)/13.4, 1.15, 0.15, 2.9, "door")
    for u in (4.4, 6.7):
        s.win(((-5.8, -5.4), (7.6, -5.4)), (u+5.8)/13.4, 0.9, 1.2, 2.95)
        s.win(((-5.8, -5.4), (7.6, -5.4)), (u+5.8)/13.4, 0.9, 3.9, 5.7)
    # stage-7: bay above door rescaled to photo (narrower, shallower)
    s.box(1.0, 2.4, -5.95, -5.35, 3.7, 5.55, mat="wall")
    centre(s, 1.7, -5.65); s.win(((1.0, -5.95), (2.4, -5.95)), 0.5, 1.05, 4.0, 5.25)
    s.win(((1.0, -5.95), (1.0, -5.35)), 0.5, 0.42, 4.0, 5.25)
    s.win(((2.4, -5.35), (2.4, -5.95)), 0.5, 0.42, 4.0, 5.25)
    s.roof_hip(1.0, 2.4, -5.95, -5.35, 5.55, 5.95, 0.4)
    centre(s, 0.9, -0.75)
    # stage-7: triple connected window west half, three lights at photo scale
    for u in (-4.15, -3.35, -2.55):
        s.win(((-5.8, -5.4), (7.6, -5.4)), (u+5.8)/13.4, 0.62, 1.25, 2.75)
    for u in (-4.4, -1.6):  # upper south windows aligned with cornice breaks
        s.win(((-5.8, -5.4), (7.6, -5.4)), (u+5.8)/13.4, 0.9, 3.9, 5.7)
    # five-bay cornice breaks at second-storey south window centres
    for u in (-4.4, -1.6, 1.7, 4.4, 6.7):
        # stage-7: cornice-break blocks flush with the uniform front/eave,
        # no longer floating slabs on a lowered ell eave
        s.box(u-0.55, u+0.55, -5.54, -5.38, 5.84, 6.06, mat="trim")
    centre(s, 0.9, -0.75); s.dormer(-2.8, -4.35, "S", 6.3, w=1.8, h=1.25, depth=1.5)
    # stage-7: north dormers lowered/shrunk so their peaks stay below the
    # 9.0 m ridge instead of peeking over it as pyramid peaks
    s.dormer(2.2, 3.35, "N", 6.2, w=1.3, h=1.0, depth=1.3)
    s.dormer(5.6, 3.35, "N", 6.2, w=1.3, h=1.0, depth=1.3)
    for u in (-4.6, -1.4, 1.8, 4.2, 6.6):
        s.win(((-5.8, 3.9), (7.6, 3.9)), (u+5.8)/13.4, 0.9, 1.2, 2.95)
        s.win(((-5.8, 3.9), (7.6, 3.9)), (u+5.8)/13.4, 0.9, 3.9, 5.7)
    centre(s, 0.9, -0.75)  # east entrance door replacing window
    s.win(((7.6, -5.4), (7.6, 3.9)), 0.25, 1.05, 0.15, 2.8, "door")
    s.win(((7.6, -5.4), (7.6, 3.9)), 0.68, 0.95, 3.9, 5.8)
    for t in (0.3, 0.7):
        s.win(((-5.8, -5.4), (-5.8, 3.9)), t, 0.85, 1.2, 2.95)
        s.win(((-5.8, -5.4), (-5.8, 3.9)), t, 0.85, 3.9, 5.7)
    s.band(-5.8, 7.6, -5.4, 3.9, 5.9, 6.22, mat="trim", off=0.2)
    s.band(-5.8, 7.6, -5.4, 3.9, 0, 0.45, mat="roof", off=0.2)
    centre(s, 0.9, -0.75); s.steps(((-5.8, -5.4), (7.6, -5.4)), (1.7+5.8)/13.4, w=1.8, top=0.3, n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 9.0m, chimney 9.4m from 2.5 storeys and south photo; candidate height 5.57m is ML eave-scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=7,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
