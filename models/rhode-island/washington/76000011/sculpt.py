#!/usr/bin/env python3
"""Sheffield House (76000011), Charlestown, Washington County, RI.
Evidence: Shingled house facing south/ocean: 1.5-storey gambrel-roofed section three bays wide (east) plus one-storey gabled ell (west), massive stone chimney between sections serving both, centre-chimney/centre-stair-hall plan; late-19th-century ell continuation west, modern enclosed NW porch, north dormer on gambrel section.
Evidence: Entrance south side in westernmost bay of gambrel section, four-panel door with three transom lights; two-over-two sash (19th-century replacements), stone foundation/root cellar west. Photo p.1 south front viewed: long low shingled mass, higher gambrel right, lower ell left, large pale chimney centre, small ell chimney.
Match: Reassigned to 14595d6c score 24.6 dist 15.4m area 71.3m2 by size convergence (documented gambrel+ell ~75m2); rejected nearest c17f5ed9 (27.2, 12.8m, 450.4m2 sprawling merged multi-house footprint, house portion unidentifiable) and 1a14d88f (181.0m2, 27.2m) as neighbours/merged. Identity provisional, frame rotated to footprint long axis.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -55 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5, stage-7
and stage-9 judge-fix rounds (candidate; see README/JUDGE.md)."""
import sys
from pathlib import Path
REF="76000011"; NAME="Sheffield House"; GERS="14595d6c-ef29-472f-8e8a-c111892d6221"
ANG=-55; EAVE=3.4; TOTAL=7.35
WALL=[0.55, 0.49, 0.41]; ROOF=[0.38, 0.34, 0.29]; ACCENT=[0.2, 0.22, 0.26]; TEXTURE="shingle"
ANCHOR=(-71.70809457, 41.33604913)
FOOTPRINTS=[
 {'gersId': '14595d6c-ef29-472f-8e8a-c111892d6221', 'version': 2, 'outline': [[-71.7081081, 41.33599], [-71.7080171, 41.3360185], [-71.7080607, 41.3360968], [-71.708124, 41.336077], [-71.7081149, 41.3360606], [-71.7081426, 41.3360519], [-71.7081081, 41.33599]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000018e2a2a451ed51c03be466b801ab44409060f42650ed51c0ed2c7aa702ab44404e85d3dd50ed51c027254e3805ab4440d06053e751ed51c00af8359204ab4440dc5328c151ed51c0b13ca30804ab4440e2f9563552ed51c01c21a8bf03ab444018e2a2a451ed51c03be466b801ab4440",-71.70809457,41.33604913)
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
    # stage-9: ell/gambrel lengths rebalanced within the same overall
    # footprint span (-8.6..5.4): junction moved west 0.2 -> -0.9, so the
    # gambrel section lengthens 5.2 -> 6.3 m and the ell shortens
    # 8.8 -> 7.7 m (stage-7 ell too long / gambrel too short vs photo).
    # Roof planes separated by a clear step: ell eave 2.45 / ridge 3.95
    # against gambrel eave 3.4 / break 5.1 / ridge 6.6, plus dark
    # flashing strips across both ell slopes at the junction so the two
    # roofs no longer merge into one long slope.
    panels(s, -0.9, 5.4, -3.4, 3.4, 0, 3.4); gambrel_u(s, -0.9, 5.4, -3.4, 3.4, 3.4, 5.1, 6.6, 1.7)
    panels(s, -8.6, -0.9, -2.9, 2.9, 0, 2.45); gable_u(s, -8.6, -0.9, -2.9, 2.9, 2.45, 3.95)
    slope_v(s, -1.3, -0.95, -3.2, 0, 2.52, 4.02, mat="accent")  # S flashing step
    slope_v(s, -1.3, -0.95, 0, 3.2, 4.02, 2.52, mat="accent")   # N flashing step
    # massive pale stone chimney between sections at the new junction,
    # light cap (not dark slab), slightly shrunk from stage-7
    s.box(-1.55, -0.25, -0.85, 0.85, 2.6, 7.0, mat="trim")
    flat_cap(s, -1.63, -0.17, -0.93, 0.93, 7.1, mat="trim")
    s.box(-1.4, -1.1, -0.32, 0.32, 7.05, 7.35, mat="accent")
    s.box(-0.7, -0.4, -0.32, 0.32, 7.05, 7.35, mat="accent")
    s.chimney(-6.5, 0, 3.5, 4.9, w=0.65, mat="accent")  # small ell chimney
    # entrance south, westernmost gambrel bay, three transom lights
    centre(s, 2.25, 0)
    s.win(((-0.9, -3.4), (5.4, -3.4)), (0.2+0.9)/6.3, 1.05, 0.12, 2.4, "door")
    for u in (-0.12, 0.2, 0.52):
        s.win(((-0.9, -3.4), (5.4, -3.4)), (u+0.9)/6.3, 0.27, 2.52, 2.82)
    for u in (2.6, 4.6):  # three-bay gambrel front reads door + two sash
        s.win(((-0.9, -3.4), (5.4, -3.4)), (u+0.9)/6.3, 0.95, 1.0, 2.7)
        s.win(((-0.9, 3.4), (5.4, 3.4)), (u+0.9)/6.3, 0.95, 1.0, 2.7)
    s.dormer(3.4, 2.55, "N", 3.8, w=1.1, h=1.25, depth=1.3)  # north dormer
    # stage-7: photographed white ell door restored (photo wins over the
    # text's silence; stage-5 removal judged wrong), pale trim surround
    centre(s, -4.75, 0)
    for u in (-7.7, -4.0, -2.0):
        s.win(((-8.6, -2.9), (-0.9, -2.9)), (u+8.6)/7.7, 0.9, 0.9, 2.2)
    s.box(-6.52, -5.28, -3.04, -2.9, 0, 2.35, mat="trim")
    s.win(((-8.6, -3.06), (-0.9, -3.06)), (-5.9+8.6)/7.7, 0.95, 0.1, 2.2, "door", mat="trim")  # white door leaf
    s.steps(((-8.6, -2.9), (-0.9, -2.9)), (-5.9+8.6)/7.7, w=1.5, top=0.24, n=2)
    for u in (-7.2, -4.8, -2.4):
        s.win(((-8.6, 2.9), (-0.9, 2.9)), (u+8.6)/7.7, 0.9, 0.9, 2.2)
    centre(s, 2.25, 0)
    for t in (0.35, 0.65):
        s.win(((5.4, -3.4), (5.4, 3.4)), t, 0.9, 1.0, 2.7)
        s.win(((5.4, -3.4), (5.4, 3.4)), t, 0.8, 3.9, 5.2)
    centre(s, -4.75, 0); s.win(((-8.6, -2.9), (-8.6, 2.9)), 0.5, 0.9, 0.9, 2.2)
    # stone foundation bands, eave trim, NW enclosed porch, steps
    centre(s, 2.25, 0)
    s.band(-0.9, 5.4, -3.4, 3.4, 0, 0.4, mat="roof", off=0.2)
    s.band(-0.9, 5.4, -3.4, 3.4, 3.15, 3.42, mat="trim", off=0.2)
    centre(s, -4.75, 0); s.band(-8.6, -0.9, -2.9, 2.9, 0, 0.4, mat="roof", off=0.2)
    panels(s, -2.8, -0.9, 2.9, 4.2, 0, 2.3); slope_v(s, -2.8, -0.9, 2.9, 4.2, 2.6, 2.3)
    centre(s, 2.25, 0); s.steps(((-0.9, -3.4), (5.4, -3.4)), (0.2+0.9)/6.3, w=1.6, top=0.28, n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Gambrel section eave 3.4m/ridge 6.8m, ell eave 2.9m/ridge 5.2m from 1.5/1-storey form and south photo; Overture height 3.89m is eave-scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=9,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
