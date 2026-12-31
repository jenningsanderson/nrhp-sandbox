#!/usr/bin/env python3
"""Narragansett Pier Life Saving Station (76000010), Narragansett, Washington County, RI.
Evidence: 1888 life-saving station, Coast Guard House: original oblong block with semi-circular north end, coursed rock-faced granite ashlar, steep slate roof semi-conical over apsidal section, gable parapet at south end with large arch-shaped anchor stone; tall 1.5-storey exterior, two floors plus garret inside.
Evidence: Boathouse first floor reached through four arched openings (west wall + three at apsidal arcade on short masonry columns); three south second-floor windows onto shallow stone balcony with iron railing. Early-1960s flat-roofed L dining/kitchen additions east/south (artificial stone/concrete block, sliding casements), small west/north vestibule/utility additions. Photos p.1 (south gable + dining addition, Towers at left not modelled) and p.3 (apsidal semi-conical roof/arcade) viewed.
Match: Chosen ca09660c score 32.8 dist 7.2m area 654.1m2 named 'Coast Guard House' (documented name), nearest <=25m on Ocean Rd, flagged assumptive; footprint is merged original block + extensive flat additions, modelled with original granite block dominant and additions subordinate. Rejected 5fb000ce Chamber of Commerce 59.3m away.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 and stage-7
judge-fix rounds (candidate; see README/JUDGE.md)."""
import sys
from pathlib import Path
REF="76000010"; NAME="Narragansett Pier Life Saving Station"; GERS="ca09660c-ec89-48b4-9e08-ee5246585400"
ANG=0; EAVE=6.4; TOTAL=11.4
WALL=[0.55, 0.52, 0.48]; ROOF=[0.3, 0.3, 0.32]; ACCENT=[0.22, 0.24, 0.28]; TEXTURE="ashlar"
ANCHOR=(-71.45542765, 41.4302635)
FOOTPRINTS=[
 {'gersId': 'ca09660c-ec89-48b4-9e08-ee5246585400', 'version': 2, 'outline': [[-71.4554135, 41.4303015], [-71.4554156, 41.4302683], [-71.4554239, 41.430265], [-71.4554316, 41.430261], [-71.4554384, 41.4302562], [-71.4554445, 41.4302509], [-71.4554495, 41.430245], [-71.4554535, 41.4302386], [-71.4554564, 41.4302319], [-71.4554575, 41.430227], [-71.4554772, 41.4302278], [-71.4554818, 41.4302257], [-71.4554858, 41.430223], [-71.455489, 41.4302197], [-71.4554913, 41.4302161], [-71.4554926, 41.4302122], [-71.4554929, 41.4302081], [-71.4554922, 41.4302041], [-71.4554905, 41.4302003], [-71.4554878, 41.4301968], [-71.4554843, 41.4301937], [-71.4554801, 41.4301912], [-71.4554605, 41.4301901], [-71.4554622, 41.430169], [-71.4554641, 41.4301453], [-71.4554775, 41.4301458], [-71.4555031, 41.4301469], [-71.4555069, 41.4300961], [-71.4552567, 41.4300855], [-71.4552459, 41.4302247], [-71.4552381, 41.4303279], [-71.4552324, 41.4304023], [-71.4553176, 41.4304057], [-71.455311, 41.4304928], [-71.4553893, 41.4304962], [-71.4553915, 41.4304672], [-71.4553958, 41.4304102], [-71.4554041, 41.4304096], [-71.4554062, 41.4303861], [-71.4554099, 41.4303492], [-71.4554275, 41.43035], [-71.4554311, 41.4303022], [-71.4554135, 41.4303015]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000002b0000000b2aaa7e25dd51c0baf59a1e14b74440a505798725dd51c0b5801a0813b74440461449aa25dd51c085ce6bec12b7444028e494ca25dd51c044dfddca12b74440ed551ae725dd51c05cf399a212b744402829b00026dd51c08b49247612b74440b1dea81526dd51c03e22a64412b7444052d66f2626dd51c0093df60e12b7444040b0993226dd51c01519c2d611b74440f2cd363726dd51c0986da7ad11b74440b784d78926dd51c03e6a5db411b7444016bb229d26dd51c009b3bfa211b74440b7b2e9ad26dd51c0567e198c11b7444004ac55bb26dd51c027cc6a7011b744403447fbc426dd51c039db375211b744407b246fca26dd51c08cab803111b74440da43b1cb26dd51c0b6fc1b0f11b7444051a5c1c826dd51c0740d8eed10b74440e048a0c126dd51c05d9dadcd10b74440872e4db626dd51c0036c51b010b74440da159fa726dd51c0fd38509610b74440a55e019626dd51c07583578110b74440ab07cc4326dd51c00f481d7810b744401c64ed4a26dd51c063601dc70fb744402280e55226dd51c099034e000fb7444016a4198b26dd51c081c17f040fb74440816e79f626dd51c0e6fcb90d0fb744408da6690627dd51c08ed195630db744403c72ffec22dd51c0ed7daa0a0db74440d608b3bf22dd51c038375c9a11b744402ad9fb9e22dd51c0378710fc14b744401885138722dd51c0c44f2d6c17b74440c4526eec23dd51c089c1b28817b7444094a0bfd023dd51c0ed9458631ab74440b19c291925dd51c0b106de7f1ab7444017d8632225dd51c01700998c19b7444017ef6c3425dd51c0b26e72ae17b74440b7fd3c5725dd51c035f169a917b7444052d90b6025dd51c0951348e416b7444094b1906f25dd51c00deebdae15b74440bd8c62b925dd51c0b3ea73b515b7444034057cc825dd51c0cc327a2414b744400b2aaa7e25dd51c0baf59a1e14b74440",-71.45542765,41.4302635)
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
    # stage-5: original granite apsidal block dominant; additions lower/set back
    panels(s, -3.5, 8.5, -7.0, 13.0, 0, 6.8); gable_v(s, -3.5, 8.5, -7.0, 13.0, 6.8, 11.2)
    s.cyl(2.5, 13.0, 6.0, 0, 6.8, seg=16); s.cone(2.5, 13.0, 6.5, 6.8, 11.2, seg=16)
    # flat-roofed L additions, distinct pale concrete-block/artificial-stone trim
    panels(s, 8.5, 13.5, -14.0, 10.0, 0, 3.2, mat="trim"); flat_cap(s, 8.3, 13.7, -14.2, 10.2, 3.5)
    panels(s, -4.0, 8.5, -14.0, -7.0, 0, 3.2, mat="trim"); flat_cap(s, -4.2, 8.7, -14.2, -6.8, 3.5)
    panels(s, 8.5, 13.5, -2.0, 4.0, 3.2, 6.0, mat="trim")  # two-storey east section
    flat_cap(s, 8.3, 13.7, -2.2, 4.2, 6.3)
    panels(s, -6.0, -3.5, -3.0, 3.0, 0, 3.0, mat="trim"); flat_cap(s, -6.2, -3.3, -3.2, 3.2, 3.3)
    # south gable parapet (trim border + granite face) and anchor stone
    tri(s, (-3.9, -7.18, 6.55), (8.9, -7.18, 6.55), (2.5, -7.18, 11.45), "trim")
    tri(s, (-3.5, -7.3, 6.8), (8.5, -7.3, 6.8), (2.5, -7.3, 11.2), "wall")
    centre(s, 2.5, 3.0)
    s.win(((-3.5, -7.35), (8.5, -7.35)), 0.5, 1.5, 7.7, 9.5, "arch")  # anchor stone
    # stage-7: shaped gable parapet (stepped shoulders + apex cap) and the
    # carved anchor relief proud of the anchor stone, pale trim on granite:
    # ring, shank, stock, arms and upturned flukes
    s.box(-4.2, -3.1, -7.55, -7.0, 6.35, 7.15, mat="trim")
    s.box(8.1, 9.2, -7.55, -7.0, 6.35, 7.15, mat="trim")
    s.box(2.05, 2.95, -7.55, -7.0, 11.15, 11.55, mat="trim")
    s.win(((-3.5, -7.58), (8.5, -7.58)), 0.5, 0.55, 9.35, 9.9, "disc")  # anchor ring
    s.box(2.38, 2.62, -7.62, -7.42, 7.95, 9.45, mat="trim")   # shank
    s.box(1.95, 3.05, -7.62, -7.42, 8.95, 9.15, mat="trim")   # stock
    s.box(1.8, 3.2, -7.62, -7.42, 7.9, 8.1, mat="trim")       # arms
    s.box(1.8, 2.02, -7.62, -7.42, 7.9, 8.42, mat="trim")     # west fluke
    s.box(2.98, 3.2, -7.62, -7.42, 7.9, 8.42, mat="trim")     # east fluke
    for t in (0.28, 0.5, 0.72): s.win(((-3.5, -7.0), (8.5, -7.0)), t, 1.15, 4.1, 6.1)
    s.box(-0.5, 5.5, -7.45, -7.05, 3.65, 3.95, mat="trim")  # shallow stone balcony
    s.rail(((-0.4, -7.4), (5.4, -7.4)), 3.95, 4.65, n=9)
    for v in (-3, 2, 7, 11):
        s.win(((8.5, -7.0), (8.5, 13.0)), (v+7)/20, 1.05, 4.1, 6.1)
        s.win(((-3.5, -7.0), (-3.5, 13.0)), (v+7)/20, 1.05, 4.1, 6.1)
    s.win(((-3.5, -7.0), (-3.5, 13.0)), 0.62, 2.2, 0.2, 3.6, "arch")  # west boathouse arch
    # three apsidal arches on the curved arcade, short masonry columns between
    centre(s, 2.5, 13.0)
    import math as _math
    for deg in (-52, 0, 52):
        a = _math.radians(deg)
        px, py = 2.5+6.0*_math.sin(a), 13.0+6.0*_math.cos(a)
        tx, ty = _math.cos(a), -_math.sin(a)
        s.win(((px-1.1*tx, py-1.1*ty), (px+1.1*tx, py+1.1*ty)), 0.5, 2.0, 0.2, 3.6, "arch")
    for deg in (-78, -26, 26, 78):
        a = _math.radians(deg)
        s.column(2.5+6.18*_math.sin(a), 13.0+6.18*_math.cos(a), 0, 3.65, r=0.3, mat="roof")
    # addition sliding casements, wide with mullions
    centre(s, 11.0, -2.0)
    for v in (-11, -6, 7):
        s.win(((13.5, -14.0), (13.5, 10.0)), (v+14)/24, 2.4, 0.9, 2.7)
    for v in (-0.5, 2.5):
        s.win(((13.5, -2.0), (13.5, 4.0)), (v+2)/6, 2.2, 0.9, 2.7)
        s.win(((13.5, -2.0), (13.5, 4.0)), (v+2)/6, 2.2, 3.9, 5.6)
    centre(s, 2.25, -10.5)
    for u in (-2, 2, 6):
        s.win(((-4.0, -14.0), (8.5, -14.0)), (u+4)/12.5, 2.4, 0.9, 2.7)
    s.win(((-4.0, -14.0), (8.5, -14.0)), 0.88, 1.3, 0.15, 2.85, "door")
    centre(s, 2.5, 3.0)
    s.band(-3.5, 8.5, -7.0, 13.0, 6.45, 6.82, mat="trim", off=0.2)
    s.band(-3.5, 8.5, -7.0, 13.0, 0, 0.55, mat="roof", off=0.2)
    s.chimney(7.2, 9.0, 7.5, 11.4, w=0.95, mat="roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Original block eave 6.4m/ridge 10.8m from tall 1.5-storey exterior (two floors+garret) and photos; additions 3.6m; Overture height 2.96m is addition-scale ML, not used for original block.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=7,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
