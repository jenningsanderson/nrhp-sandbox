#!/usr/bin/env python3
"""Greene Inn (76000009), Narragansett, Washington County, RI.
Evidence: 1887-88 Shingle Style, 3.5-storey main section roughly H-shaped in plan, longitudinal axis N-S, facing east at NW corner of Ocean/South Pier Rds; plain wooden shingles (patterned originally in gable peaks/band), complex intersecting gambrel roofs with hipped/gabled dormers.
Evidence: SE semi-octagonal tower equal height, hipped roof, fieldstone to first-floor sills; L-shaped east verandah (NE wing glazed later), massive stone chimney centre of east front with iron G, south shed-roofed porte-cochere with cross gable, 2.5-storey cross-gabled NW service wing (remnant Southern Hotel), glazed passageway. Photo p.1 general view facing NW viewed.
Match: Chosen nearest ce6ef1a4 score 32.9 dist 7.1m area 449.7m2, nearest <=25m on Ocean Rd frontage, flagged assumptive; rejected d3794606 (20.6, 19.4m, similar 452.1m2) as southern neighbour across South Pier Rd and 139e3b1d (29.0m) north neighbour. H-plan/service wing within footprint approximated, identity provisional.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5, stage-7
and stage-9 judge-fix rounds (candidate; see README/JUDGE.md)."""
import sys
from pathlib import Path
REF="76000009"; NAME="Greene Inn"; GERS="ce6ef1a4-4c2f-42c3-a8dc-1221082afeeb"
ANG=0; EAVE=9.2; TOTAL=13.5
WALL=[0.42, 0.36, 0.3]; ROOF=[0.3, 0.27, 0.24]; ACCENT=[0.2, 0.22, 0.26]; TEXTURE="shingle"
ANCHOR=(-71.45617058, 41.4232705)
FOOTPRINTS=[
 {'gersId': 'ce6ef1a4-4c2f-42c3-a8dc-1221082afeeb', 'version': 4, 'outline': [[-71.4561305, 41.4233357], [-71.4561449, 41.4233287], [-71.4561441, 41.4233314], [-71.4561996, 41.4233402], [-71.4562007, 41.4233366], [-71.4562503, 41.4233445], [-71.4562575, 41.4233189], [-71.4563233, 41.4233294], [-71.4563552, 41.4232173], [-71.45629, 41.4232069], [-71.4562969, 41.4231829], [-71.4561906, 41.4231659], [-71.4561813, 41.4231551], [-71.4561622, 41.423152], [-71.4561549, 41.4231555], [-71.4560603, 41.4231404], [-71.4560152, 41.4232993], [-71.4560319, 41.4233185], [-71.4560666, 41.423324], [-71.4560831, 41.423316], [-71.4561008, 41.4233189], [-71.4561129, 41.4233328], [-71.4561305, 41.4233357]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000017000000520dfb3d31dd51c0595d3ddd2fb644402eef607a31dd51c0a6fa84a22fb64440dbf0057731dd51c0592f2bb92fb64440b19cce5f32dd51c0820afd0230b6444063ba6b6432dd51c09419cae42fb644409252753433dd51c082380f2730b644408143a85233dd51c0aca34f502fb64440c779a46634dd51c0b83764a82fb6444003d770ec34dd51c0fb4c07fc2bb644407adff8da33dd51c08478c9a42bb6444009b1e9f733dd51c0fcdc75db2ab6444087ef0e3a32dd51c026a4da4c2ab64440fe220d1332dd51c05cd141f229b64440f8aaf0c231dd51c0569e40d829b64440405a52a431dd51c0afcf9cf529b6444041608a1730dd51c0e5cef17629b64440a69e605a2fdd51c0b8f5e4ab2eb64440b21b6ca02fdd51c059a5f44c2fb6444011f3f63130dd51c053ce177b2fb6444088b02b7730dd51c0d0effb372fb644407ceb68c130dd51c0aca34f502fb64440283229f430dd51c07ca9e9c42fb64440520dfb3d31dd51c0595d3ddd2fb64440",-71.45617058,41.4232705)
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
    # stage-5: single clean gambrel per H-plan leg, no redundant gable layer
    # stage-7: gambrel break raised/inset narrowed so the steep lower slope
    # and shallow upper slope read as a two-slope gambrel, not a gable slab
    panels(s, 3.0, 11.5, -12.5, 5.5, 0, 9.2); gambrel_v(s, 3.0, 11.5, -12.5, 5.5, 9.2, 11.6, 12.9, 1.6)
    panels(s, -8.5, -1.0, -12.5, 5.5, 0, 9.2); gambrel_v(s, -8.5, -1.0, -12.5, 5.5, 9.2, 11.6, 12.9, 1.6)
    panels(s, -1.0, 3.0, -8.0, 1.0, 0, 8.6); gable_u(s, -1.0, 3.0, -8.0, 1.0, 8.6, 10.8)
    panels(s, -14.0, -8.5, 0.5, 7.0, 0, 6.8); gable_u(s, -14.0, -8.5, 0.5, 7.0, 6.8, 9.6)
    # semi-octagonal SE tower attached to corner, photo diameter, stone base
    tower = [(9.3, -7.3), (11.42, -8.18), (12.3, -10.3), (11.42, -12.42),
             (9.3, -13.3), (7.18, -12.42), (7.18, -8.18)]
    s.prism(tower, 0, 10.4, mat="wall")
    base = [(9.3, -7.02), (11.68, -8.0), (12.58, -10.3), (11.68, -12.6),
            (9.3, -13.58), (6.92, -12.6), (6.92, -8.0)]
    # stage-9: fieldstone visibly raised to the first-floor sills in pale
    # stone tone (trim) against the dark shingles, as in the photo, with
    # dark coursing bands and a stone cap -- not a low dark plinth. The
    # stage-7 dark roof-tone base at 1.7 m still read as a plinth.
    s.prism(base, 0, 2.15, mat="trim")
    for hb in (0.5, 1.0, 1.5):
        course = [(9.3, -6.96), (11.74, -7.96), (12.64, -10.3), (11.74, -12.64),
                  (9.3, -13.64), (6.86, -12.64), (6.86, -7.96)]
        s.prism(course, hb, hb+0.12, mat="accent")
    cap = [(9.3, -6.94), (11.76, -7.94), (12.66, -10.3), (11.76, -12.66),
           (9.3, -13.66), (6.84, -12.66), (6.84, -7.94)]
    s.prism(cap, 2.15, 2.32, mat="roof")  # stone cap at sill level
    s.cone(9.3, -10.3, 3.45, 10.4, 13.4, seg=8)
    centre(s, 9.3, -10.3)
    for h0, h1 in [(2.45, 4.05), (4.4, 6.6), (7.4, 9.0)]:  # sills on fieldstone cap
        s.win(((12.3, -11.3), (12.3, -9.3)), 0.5, 1.15, h0, h1)
        s.win(((11.42, -12.42), (9.3, -13.3)), 0.5, 1.05, h0, h1)
        s.win(((11.42, -8.18), (12.3, -10.3)), 0.5, 1.05, h0, h1)
    # east front windows, varied groupings; massive stone chimney centre-east
    centre(s, 7.25, -3.5)
    for v in (-6.0, -0.5, 2.0):
        for h0, h1 in [(1.2, 3.6), (4.4, 6.6), (7.4, 9.0)]:
            s.win(((11.5, -12.5), (11.5, 5.5)), (v+12.5)/18, 1.15, h0, h1)
    # stage-9: massive east chimney in pale fieldstone tone (trim, as the
    # photo shows it light against dark shingles) with dark coursing, and
    # a large dark iron 'G' standing well proud of its east face so it
    # reads at render distance (stage-7 pale ticks on dark stone did not)
    s.box(11.3, 12.5, -4.6, -2.4, 0, 12.2, mat="trim")
    for hb in (2.0, 4.0, 6.0, 10.6):
        s.box(12.48, 12.58, -4.58, -2.42, hb, hb+0.12, mat="accent")
    s.box(11.22, 12.58, -4.68, -2.32, 12.2, 12.42, mat="roof")
    # iron G: 1.7 m wide x 2.9 m tall, 0.34 m proud, dark on pale stone
    s.box(12.5, 12.84, -4.32, -3.98, 7.4, 10.3, mat="accent")  # G left shank
    s.box(12.5, 12.84, -4.32, -2.68, 9.96, 10.3, mat="accent") # G top bar
    s.box(12.5, 12.84, -4.32, -2.68, 7.4, 7.74, mat="accent")  # G foot bar
    s.box(12.5, 12.84, -3.5, -2.68, 8.68, 9.0, mat="accent")   # G cross stroke
    s.box(12.5, 12.84, -3.02, -2.68, 7.74, 9.0, mat="accent")  # G right stem
    # L-shaped verandah: east leg + glazed NE wing, bracketed 2nd-storey projection
    flat_cap(s, 11.4, 13.7, -6.5, 5.6, 3.75)
    s.box(13.55, 13.72, -6.5, 5.6, 3.3, 3.58, mat="trim")  # verandah beam/fascia
    for v in (-6, -3, 0, 3, 5): s.column(13.35, v, 0, 3.55, r=0.18)
    # stage-7: glazed NE wing in dark shingle wall, not a pale cream box;
    # glazing/mullions stay pale against it
    panels(s, 11.5, 14.2, 2.5, 5.5, 0, 3.4, mat="wall")
    centre(s, 12.85, 4.0)
    for u in (12.3, 13.4): s.win(((11.5, 5.5), (14.2, 5.5)), (u-11.5)/2.7, 0.95, 0.7, 3.0)
    s.win(((14.2, 2.5), (14.2, 5.5)), 0.5, 1.6, 0.7, 3.0)
    centre(s, 12.85, 4.0)
    for u in (12.2, 13.1, 14.0): s.box(u-0.07, u+0.07, 5.42, 5.58, 0.2, 3.3, mat="trim")
    s.box(11.5, 12.35, 2.8, 5.5, 6.6, 9.2, mat="wall")
    centre(s, 7.25, -3.5)
    for v in (3.4, 4.7): s.win(((12.35, 2.8), (12.35, 5.5)), (v-2.8)/2.7, 1.0, 7.1, 8.8)
    s.brackets(((12.2, 2.9), (12.2, 5.4)), 6.6, n=4)
    # south + north + west windows
    for u in (-6, -3, 0, 5, 8):
        for h0, h1 in [(1.2, 3.6), (4.4, 6.6), (7.4, 9.0)]:
            centre(s, 7.25 if u > 3 else -4.75, -3.5)
            s.win(((-8.5, -12.5), (11.5, -12.5)), (u+8.5)/20, 1.1, h0, h1)
    for u in (-6, -3, 5, 8):
        for h0, h1 in [(4.4, 6.6), (7.4, 9.0)]:
            centre(s, 7.25 if u > 3 else -4.75, -3.5)
            s.win(((-8.5, 5.5), (11.5, 5.5)), (u+8.5)/20, 1.1, h0, h1)
    centre(s, -4.75, -3.5)
    for v in (-9, -5, -1, 3):
        for h0, h1 in [(1.2, 3.6), (4.4, 6.6)]:
            s.win(((-8.5, -12.5), (-8.5, 5.5)), (v+12.5)/18, 1.05, h0, h1)
    # porte-cochere south with pediment cross-gable cue
    for u in (-1, 1, 3): s.column(u, -14.6, 0, 3.6, r=0.15)
    slope_v(s, -2.5, 4.5, -15.0, -12.4, 3.9, 4.7)
    panels(s, -0.5, 2.5, -14.9, -13.9, 4.55, 5.3); gable_v(s, -0.5, 2.5, -14.9, -13.9, 5.3, 6.1)
    # dormers on gambrel slopes + service wing windows
    centre(s, 7.25, -3.5)
    s.dormer(10.6, -5.0, "E", 9.9, w=1.4, h=1.6, depth=1.6)
    s.dormer(10.6, 1.0, "E", 9.9, w=1.4, h=1.6, depth=1.6)
    centre(s, -4.75, -3.5)
    s.dormer(-7.6, -5.0, "W", 9.9, w=1.4, h=1.6, depth=1.6)
    s.dormer(-7.6, 1.0, "W", 9.9, w=1.4, h=1.6, depth=1.6)
    centre(s, -11.25, 3.75)
    for t in (0.3, 0.7):
        s.win(((-14.0, 0.5), (-14.0, 7.0)), t, 1.0, 1.2, 3.4)
        s.win(((-14.0, 0.5), (-14.0, 7.0)), t, 1.0, 4.2, 6.2)
    # patterned-shingle band cue + stone base + eave bands
    centre(s, 7.25, -3.5); s.band(3.0, 11.5, -12.5, 5.5, 6.75, 7.05, mat="accent", off=0.2)
    centre(s, -4.75, -3.5); s.band(-8.5, -1.0, -12.5, 5.5, 6.75, 7.05, mat="accent", off=0.2)
    centre(s, 7.25, -3.5); s.band(3.0, 11.5, -12.5, 5.5, 8.9, 9.22, mat="trim", off=0.2)
    centre(s, -4.75, -3.5); s.band(-8.5, -1.0, -12.5, 5.5, 8.9, 9.22, mat="trim", off=0.2)
    s.chimney(-4.75, -3.5, 11.0, 13.5, w=1.4, mat="roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 9.2m/gambrel ridge 13.2m, tower 13.6m from 3.5 storeys and NW photo; Overture height 5.80m is ML fragment, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=9,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
