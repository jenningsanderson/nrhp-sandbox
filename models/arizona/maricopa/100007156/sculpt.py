#!/usr/bin/env python3
"""Wright, David and Gladys, House (100007156), 4505 North Rubicon Ave. (formally 5212 East Exeter Blvd.), Phoenix.
Evidence: Frank Lloyd Wright 1952 David & Gladys Wright House: 270-degree arc concrete-block house on seven piers, spiraling ramp NE entry to SW door, second ramp to roof deck, turquoise sheet-metal roof, porthole windows, mahogany (SAH/Wikipedia; NPS stub). Footprint is the arc ring.
MATCH: score 57.5 dist 1.5m name-sim 0.76, margin 56.6; identity confident Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east / v north (angle 0 deg), ranges hand-specified within footprint.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100007156"; NAME="Wright, David and Gladys, House"; GERS="b297e959-9a15-4a6b-9279-a79d780207ef"
ANG=0; EAVE=5.6; TOTAL=6.7
WALL=[0.8, 0.74, 0.66, 1]; ROOF=[0.35, 0.62, 0.6, 1]; ACCENT=[0.08,0.11,0.15,1]; TEXTURE="ashlar"
ANCHOR=(-111.96906415,33.50142191)
FOOTPRINTS=[{'gersId': 'b297e959-9a15-4a6b-9279-a79d780207ef', 'version': 2, 'outline': [[-111.9690885, 33.5015177], [-111.969099, 33.5015144], [-111.9691086, 33.501511], [-111.9691194, 33.5015059], [-111.969128, 33.5015008], [-111.9691345, 33.5014954], [-111.9691462, 33.5014975], [-111.969158, 33.501497], [-111.9691676, 33.5014947], [-111.9691757, 33.5014903], [-111.9691821, 33.5014847], [-111.9691862, 33.5014791], [-111.9691895, 33.5014724], [-111.9691908, 33.5014646], [-111.9691908, 33.5014562], [-111.9691882, 33.501449], [-111.9691835, 33.5014428], [-111.9691794, 33.5014383], [-111.9691828, 33.5014271], [-111.9691841, 33.5014137], [-111.9691848, 33.501402], [-111.9691821, 33.5013891], [-111.9691788, 33.5013774], [-111.9691734, 33.5013657], [-111.9691674, 33.5013545], [-111.969158, 33.5013427], [-111.9691479, 33.5013326], [-111.9691359, 33.5013237], [-111.9691238, 33.5013164], [-111.969111, 33.5013097], [-111.9690963, 33.5013041], [-111.9690809, 33.5013002], [-111.9690642, 33.501298], [-111.9690487, 33.5012974], [-111.9690313, 33.5012985], [-111.9690132, 33.5013019], [-111.9689997, 33.5013058], [-111.968987, 33.5013114], [-111.9689756, 33.5013176], [-111.9689642, 33.5013243], [-111.9689521, 33.5013326], [-111.9689421, 33.5013405], [-111.968934, 33.5013489], [-111.9689441, 33.5013556], [-111.968938, 33.5013662], [-111.9689334, 33.5013768], [-111.9689287, 33.5013886], [-111.968926, 33.5014003], [-111.9689253, 33.5014137], [-111.9689273, 33.5014255], [-111.9689293, 33.5014355], [-111.968934, 33.5014473], [-111.9689387, 33.5014579], [-111.9689448, 33.5014668], [-111.9689522, 33.5014766], [-111.9689613, 33.5014851], [-111.9689712, 33.5014928], [-111.9689813, 33.5014998], [-111.9689922, 33.5015055], [-111.9690027, 33.5015092], [-111.9690138, 33.5015122], [-111.9690271, 33.5015136], [-111.9690397, 33.5015141], [-111.9690521, 33.5015133], [-111.9690536, 33.5015227], [-111.9690675, 33.5015216], [-111.9690782, 33.50152], [-111.9690885, 33.5015177]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000200000044000000809bc58b05fe5bc0bdee63bb31c0404086e5cfb705fe5bc08d3cb59f31c040406ed113e005fe5bc0c9ca2f8331c04040d33a600d06fe5bc022a0675831c04040d368723106fe5bc07c759f2d31c0404038bbb54c06fe5bc0170c530031c04040bb82c87d06fe5bc04cc3f01131c0404008aa46af06fe5bc06405bf0d31c04040f1958ad706fe5bc005cf73fa30c04040fce483f906fe5bc070e18ad530c0404097d75b1407fe5bc0e1f890a630c04040022f8e2507fe5bc05210977730c040401a88653307fe5bc05eec623f30c040406265d93807fe5bc0058df4fd2fc040406265d93807fe5bc02fb07db72fc04040d3aaf12d07fe5bc053ce177b2fc04040a9143b1a07fe5bc0476815472fc040403ebd080907fe5bc01dbb55212fc0404020764b1707fe5bc000ea61c32ec040406853bf1c07fe5bc018a2f9522ec04040f0f1ae1f07fe5bc01213d4f02dc0404097d75b1407fe5bc012899d842dc040407f7e840607fe5bc00dfa77222dc04040cd49deef06fe5bc0076b52c02cc040405cd6b3d606fe5bc0e9995e622cc0404008aa46af06fe5bc04f4b62ff2bc040402cdfe98406fe5bc096b5a8aa2bc040404af8945206fe5bc0d81a00602bc040409eb1d41f06fe5bc06779c3222bc0404068cc24ea05fe5bc073558fea2ac040402dcb7cac05fe5bc0e46c95bb2ac04040682be56b05fe5bc0383dde9a2ac040405daed92505fe5bc06dc669882ac04040ceaed6e404fe5bc0f04861832ac040403993db9b04fe5bc055849b8c2ac040401cd9f04f04fe5bc01af620a92ac040405d55511704fe5bc0c625d8c92ac04040f2cf0ce203fe5bc0550ed2f82ac04040ce273cb203fe5bc06174d42c2bc04040ab7f6b8203fe5bc0559808652bc04040fe38ab4f03fe5bc096b5a8aa2bc04040edcdb92503fe5bc084d4edec2bc04040e17ec00303fe5bc05bb164332cc04040bd491d2e03fe5bc04ed5986b2cc040408176871403fe5bc0ef2884c42cc0404022403c0103fe5bc0907c6f1d2dc04040f9a985ed02fe5bc02acb6b802dc040409f8f32e202fe5bc0305a91e22dc0404016f142df02fe5bc018a2f9522ec04040e76ca6e702fe5bc0b3f0f5b52ec04040b7e809f002fe5bc0d6c6d8092fc04040e17ec00303fe5bc07115d56c2fc040400a15771703fe5bc01169c0c52fc0404046e80c3103fe5bc0d003691030c04040c998165003fe5bc0c95a9e6230c04040bda5417603fe5bc034f7eba930c0404004b1c79f03fe5bc0f99683ea30c04040e07b24ca03fe5bc0abf93b2531c040401045dcf703fe5bc0cfa10c5531c04040168fe62304fe5bc05252167431c04040da17755204fe5bc0c3c5408d31c0404004dc3d8a04fe5bc0e73fff9831c04040a40117bf04fe5bc0cffd309d31c04040b06719f304fe5bc028017b9631c040408c0464f904fe5bc0cf5955e531c040407407b13305fe5bc0691e1bdc31c040400f11926005fe5bc01c25afce31c04040809bc58b05fe5bc0bdee63bb31c0404025000000f156a71405fe5bc072ab7bbf2cc0404015ff774405fe5bc0b39a09e12cc04040b008597105fe5bc02a4135142dc040401516815605fe5bc0246a58422dc04040d99e0f8505fe5bc072bfe8972dc04040276a696e05fe5bc0832adac12dc04040df8cf56805fe5bc0ee7e70992ec04040623dff8705fe5bc047dededa2ec0404057ee056605fe5bc0b87f1b182fc040408084bc7905fe5bc0caea0c422fc04040b0f14f5f05fe5bc0355948652fc04040c8331e5b05fe5bc058e7734930c0404068e6c93505fe5bc07c61325530c040404b5af10d05fe5bc07c61325530c04040158c4aea04fe5bc041a5a54d30c04040c25fddc204fe5bc05eec623f30c04040e694809804fe5bc0ffb5172c30c040409e89fa6e04fe5bc08e42ed1230c04040bcd0b76004fe5bc05eec623f30c040403920ae4104fe5bc0b2bcab1e30c04040e6f3401a04fe5bc0a051baf42fc04040634337fb03fe5bc01169c0c52fc0404099b5b9d603fe5bc03b8c497f2fc0404028428fbd03fe5bc07df1a0342fc04040feabd8a903fe5bc041d9efe42ec040402e3075a103fe5bc0ee7e70992ec040402e3075a103fe5bc036e9b6442ec04040750de9a603fe5bc0f4cb16ff2dc04040ce273cb203fe5bc0bfb854a52dc04040f8bdf2c503fe5bc054eef4392dc04040c24b70ea03fe5bc0b9292f432dc04040b66fa42204fe5bc0adc32c0f2dc040405179854f04fe5bc019d643ea2cc04040875e358504fe5bc05464becd2cc04040f2e379ba04fe5bc08aed49bb2cc04040574dc6e704fe5bc00d7041b62cc04040f156a71405fe5bc072ab7bbf2cc04040",-111.96906415,33.50142191)
T,_th=uv_transform(ANG)
def N(u0,u1,v): return ((u0,v),(u1,v))
def S(u0,u1,v): return ((u1,v),(u0,v))
def W(u,v0,v1): return ((u,v0),(u,v1))
def E(u,v0,v1): return ((u,v1),(u,v0))
# --- Stage-5 systemic fix primitives (flat strip-panel openings) ---
# Openings are flat dark panels on the modelled wall plane, subdivided into
# fine sub-panels over a slightly larger trim backing panel: no fan/bowtie
# triangulation. Walls/roofs are likewise panelized so no large wall/roof
# shard crosses an opening in painter-sorted renders. Accent = dark glass
# only; posts/rails/vigas use wood/trim tones (roof mat when it is the
# darker wood/tile tone, else trim).
WOOD = 'roof' if sum(ROOF[:3]) < 1.95 else 'trim'
def _panel(s, seg, t, w, h0, h1, mat, off, shift=0.0):
    a, b = seg; L = math.hypot(b[0]-a[0], b[1]-a[1]) or 1.0
    d = ((b[0]-a[0])/L, (b[1]-a[1])/L); n = (-d[1], d[0])  # left = outward for N/S/E/W segs
    c = (a[0]+(b[0]-a[0])*t+d[0]*shift+n[0]*off, a[1]+(b[1]-a[1])*t+d[1]*shift+n[1]*off)
    cols = max(1, math.ceil(w/0.6)); rows = max(1, math.ceil(abs(h1-h0)/1.6))
    for i in range(cols):
        for j in range(rows):
            p = (c[0]+d[0]*(-w/2+w*i/cols), c[1]+d[1]*(-w/2+w*i/cols))
            q = (p[0]+d[0]*w/cols, p[1]+d[1]*w/cols)
            s.B.wall(s.T(*p), s.T(*q), h0+(h1-h0)*(j+1)/rows, mat, h0+(h1-h0)*j/rows, 0)
def _win(s, seg, t, w, h0, h1, kind='rect', mat='accent'):
    if kind == 'disc':  # stepped flat-panel round window, trim ring backing
        for k, f in enumerate((0.55, 0.88, 1.0, 0.88, 0.55)):
            y0 = h0+(h1-h0)*k/5; y1 = h0+(h1-h0)*(k+1)/5
            _panel(s, seg, t, w*f+0.2, y0-0.04, y1+0.04, 'trim', 0.18)
            _panel(s, seg, t, w*f, y0, y1, mat, 0.32)
        return
    if kind == 'arch':  # rectangular panel + stepped arch head strips
        spring = h1-w*0.38
        _panel(s, seg, t, w+0.22, h0-0.05, spring+0.05, 'trim', 0.18)
        _panel(s, seg, t, w, h0, spring, mat, 0.32)
        for k, f in enumerate((0.92, 0.72, 0.42)):
            y0 = spring+(h1-spring)*k/3; y1 = spring+(h1-spring)*(k+1)/3
            _panel(s, seg, t, w*f+0.22, y0-0.03, y1+0.03, 'trim', 0.18)
            _panel(s, seg, t, w*f, y0, y1, mat, 0.32)
        _panel(s, seg, t, 0.07, h0, h1-w*0.25, 'trim', 0.4)  # centre mullion
        return
    _panel(s, seg, t, w+0.2, h0-0.06, h1+0.06, 'trim', 0.18)  # trim backing
    _panel(s, seg, t, w, h0, h1, mat, 0.32)                    # dark glass/door panel
    if kind == 'door':
        _panel(s, seg, t, 0.08, h0, h1, 'trim', 0.4)
        _panel(s, seg, t, w*0.7, h1-0.75, h1-0.15, 'trim', 0.38)  # glazed upper panel frame
        _panel(s, seg, t, w*0.58, h1-0.68, h1-0.22, mat, 0.44)
    else:  # casement mullions: verticals at panel joints + mid rail
        for sh in ([0.0] if w <= 1.3 else [-w/6, w/6]):
            _panel(s, seg, t, 0.06, h0, h1, 'trim', 0.4, shift=sh)
        _panel(s, seg, t, w, (h0+h1)/2-0.035, (h0+h1)/2+0.035, 'trim', 0.4)
def _quad(s, pts, mat):
    def mix(i, j, nu, nv):
        u0, v0 = i/nu, j/nv
        return tuple((pts[0][k]*(1-u0)+pts[1][k]*u0)*(1-v0)+(pts[3][k]*(1-u0)+pts[2][k]*u0)*v0 for k in range(3))
    nu = max(1, math.ceil(max(math.dist(pts[0], pts[1]), math.dist(pts[3], pts[2]))/1.05))
    nv = max(1, math.ceil(max(math.dist(pts[1], pts[2]), math.dist(pts[0], pts[3]))/1.05))
    for i in range(nu):
        for j in range(nv):
            q = [mix(i, j, nu, nv), mix(i+1, j, nu, nv), mix(i+1, j+1, nu, nv), mix(i, j+1, nu, nv)]
            s.B.roof_quad(mat, (s.T(q[0][0], q[0][1]), q[0][2]), (s.T(q[1][0], q[1][1]), q[1][2]),
                          (s.T(q[2][0], q[2][1]), q[2][2]), (s.T(q[3][0], q[3][1]), q[3][2]))
def _tri(s, pts, mat):
    n = max(1, math.ceil(max(math.dist(pts[0], pts[1]), math.dist(pts[1], pts[2]), math.dist(pts[2], pts[0]))/1.05))
    def mix(i, j):
        return tuple(pts[0][k]+(pts[1][k]-pts[0][k])*i/n+(pts[2][k]-pts[0][k])*j/n for k in range(3))
    def P3(p):
        x, y = s.T(p[0], p[1]); return [x, p[2], -y]
    for i in range(n):
        for j in range(n-i):
            s.B.g.triangle(mat, P3(mix(i, j)), P3(mix(i+1, j)), P3(mix(i, j+1)))
            if j < n-i-1:
                s.B.g.triangle(mat, P3(mix(i+1, j)), P3(mix(i+1, j+1)), P3(mix(i, j+1)))
def flat(s, u0, u1, v0, v1, h):
    # Pale inset flat roof behind a wall parapet with trim coping.
    s.box(u0+0.4, u1-0.4, v0+0.4, v1-0.4, h-0.06, h+0.02, mat='trim')
    _quad(s, [(u0+0.4, v0+0.4, h+0.08), (u1-0.4, v0+0.4, h+0.08), (u1-0.4, v1-0.4, h+0.08), (u0+0.4, v1-0.4, h+0.08)], 'trim')
    s.walls(u0, u1, v0, v1, h, h+0.22, mat='wall')
    s.band(u0, u1, v0, v1, h+0.22, h+0.3, mat='trim', off=0.04)
def vigas(s, u0, u1, v, h, sgn=1):
    # Log viga ends seated into the wall (v = wall face, sgn = outward v sign).
    u = u0
    while u <= u1:
        s.box(u-0.12, u+0.12, min(v-0.45*sgn, v+0.55*sgn), max(v-0.45*sgn, v+0.55*sgn),
              h, h+0.24, mat=WOOD); u += 1.1
def vigas_v(s, v0, v1, u, h, sgn=1):
    v = v0
    while v <= v1:
        s.box(min(u-0.45*sgn, u+0.55*sgn), max(u-0.45*sgn, u+0.55*sgn), v-0.12, v+0.12,
              h, h+0.24, mat=WOOD); v += 1.1
def install(s):
    seg0, box0, col0 = s.seg, s.box, s.column
    def walls(u0, u1, v0, v1, h0, h1, mat='wall', sides='NESW'):
        for side, (p, q) in {'N': ((u0, v1), (u1, v1)), 'S': ((u1, v0), (u0, v0)),
                             'E': ((u1, v0), (u1, v1)), 'W': ((u0, v1), (u0, v0))}.items():
            if side not in sides: continue
            L = math.hypot(q[0]-p[0], q[1]-p[1]); n = max(1, math.ceil(L/0.6))
            m = max(1, math.ceil(abs(h1-h0)/1.6))
            for i in range(n):
                a = (p[0]+(q[0]-p[0])*i/n, p[1]+(q[1]-p[1])*i/n)
                b = (p[0]+(q[0]-p[0])*(i+1)/n, p[1]+(q[1]-p[1])*(i+1)/n)
                for j in range(m):
                    seg0(a, b, h0+(h1-h0)*j/m, h0+(h1-h0)*(j+1)/m, mat)
    s.walls = walls
    def band(u0, u1, v0, v1, h0, h1, mat='trim', off=0.06):
        for seg in (N(u0, u1, v1), S(u0, u1, v0), E(u1, v0, v1), W(u0, v0, v1)):
            L = math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1])
            _panel(s, seg, 0.5, L, h0, h1, mat, max(off, 0.2))
    s.band = band
    s.win = lambda seg, t, w, h0, h1, kind='rect', mat='accent': _win(s, seg, t, w, h0, h1, kind, mat)
    def roof_hip(u0, u1, v0, v1, eave, ridge, inset, over=0.25, mat='roof'):
        u0 -= over; u1 += over; v0 -= over; v1 += over
        if (u1-u0) >= (v1-v0):
            vm = (v0+v1)/2; a, b = u0+inset, u1-inset
            _quad(s, [(u0, v0, eave), (u1, v0, eave), (b, vm, ridge), (a, vm, ridge)], mat)
            _quad(s, [(u1, v1, eave), (u0, v1, eave), (a, vm, ridge), (b, vm, ridge)], mat)
            _tri(s, [(u1, v0, eave), (u1, v1, eave), (b, vm, ridge)], mat)
            _tri(s, [(u0, v1, eave), (u0, v0, eave), (a, vm, ridge)], mat)
        else:
            um = (u0+u1)/2; a, b = v0+inset, v1-inset
            _quad(s, [(u1, v0, eave), (u1, v1, eave), (um, b, ridge), (um, a, ridge)], mat)
            _quad(s, [(u0, v1, eave), (u0, v0, eave), (um, a, ridge), (um, b, ridge)], mat)
            _tri(s, [(u0, v1, eave), (u1, v1, eave), (um, b, ridge)], mat)
            _tri(s, [(u1, v0, eave), (u0, v0, eave), (um, a, ridge)], mat)
    s.roof_hip = roof_hip
    def roof_gable(u0, u1, v0, v1, eave, ridge, axis='u', over=0.25, mat='roof', gable='wall'):
        u0 -= over; u1 += over; v0 -= over; v1 += over
        if axis == 'u':
            vm = (v0+v1)/2
            _quad(s, [(u0, v0, eave), (u1, v0, eave), (u1, vm, ridge), (u0, vm, ridge)], mat)
            _quad(s, [(u1, v1, eave), (u0, v1, eave), (u0, vm, ridge), (u1, vm, ridge)], mat)
            for u in (u0+over, u1-over):
                _tri(s, [(u, v0+over, eave), (u, v1-over, eave), (u, vm, ridge)], gable)
        else:
            um = (u0+u1)/2
            _quad(s, [(u1, v0, eave), (u1, v1, eave), (um, v1, ridge), (um, v0, ridge)], mat)
            _quad(s, [(u0, v1, eave), (u0, v0, eave), (um, v0, ridge), (um, v1, ridge)], mat)
            for v in (v0+over, v1-over):
                _tri(s, [(u0+over, v, eave), (u1-over, v, eave), (um, v, ridge)], gable)
    s.roof_gable = roof_gable
    def roof_shed_u(u0, u1, v0, v1, h_u0, h_u1, over=0.2, mat='roof'):
        _quad(s, [(u0-over, v1+over, h_u0), (u0-over, v0-over, h_u0),
                  (u1+over, v0-over, h_u1), (u1+over, v1+over, h_u1)], mat)
        for v in (v0, v1):
            _tri(s, [(u0, v, h_u0), (u1, v, h_u1), (u1, v, h_u0)], 'wall')
    s.roof_shed_u = roof_shed_u
    def roof_shed_v(u0, u1, v0, v1, h_v0, h_v1, over=0.2, mat='roof'):
        _quad(s, [(u0-over, v0-over, h_v0), (u1+over, v0-over, h_v0),
                  (u1+over, v1+over, h_v1), (u0-over, v1+over, h_v1)], mat)
        for u in (u0, u1):
            _tri(s, [(u, v0, h_v0), (u, v1, h_v1), (u, v1, h_v0)], 'wall')
    s.roof_shed_v = roof_shed_v
    def prism(pts, h0, h1, mat='wall', cap=None):
        for i in range(len(pts)):
            p, q = pts[i], pts[(i+1) % len(pts)]
            n = max(1, math.ceil(math.hypot(q[0]-p[0], q[1]-p[1])/0.9))
            for k in range(n):
                seg0((p[0]+(q[0]-p[0])*k/n, p[1]+(q[1]-p[1])*k/n),
                     (p[0]+(q[0]-p[0])*(k+1)/n, p[1]+(q[1]-p[1])*(k+1)/n), h0, h1, mat)
        if cap:
            if len(pts) == 4:
                _quad(s, [(p[0], p[1], h1) for p in pts], cap)
            else:
                cu = sum(p[0] for p in pts)/len(pts); cv = sum(p[1] for p in pts)/len(pts)
                for i in range(len(pts)):
                    _tri(s, [(cu, cv, h1), (pts[i][0], pts[i][1], h1),
                             (pts[(i+1) % len(pts)][0], pts[(i+1) % len(pts)][1], h1)], cap)
    s.prism = prism
    def box(u0, u1, v0, v1, h0, h1, mat='trim'):
        m = WOOD if mat == 'accent' else mat
        box0(u0, u1, v0, v1, h0, h1, mat=m)
        if h1-h0 > 0.05 and u1-u0 > 0.4 and v1-v0 > 0.4:  # panelized top, no diagonal shard
            _quad(s, [(u0, v0, h1+0.012), (u1, v0, h1+0.012), (u1, v1, h1+0.012), (u0, v1, h1+0.012)], m)
    s.box = box
    def column(u, v, h0, h1, r=0.11, mat='trim'):
        col0(u, v, h0, h1, max(r, 0.13), WOOD if mat == 'trim' else mat)
    s.column = column
    def chimney(u, v, h0, h1, w=0.7, mat='wall'):
        h1 = min(h1, TOTAL)  # seated: shaft extends down into the roof, cap within total
        box(u-w/2, u+w/2, v-w/2, v+w/2, max(0.0, h0-1.5), h1, mat)
        box(u-w/2-0.09, u+w/2+0.09, v-w/2-0.09, v+w/2+0.09, h1-0.14, h1, 'trim')
    s.chimney = chimney
    def rail(seg, h0, h1, n=9):
        L = math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1])
        _panel(s, seg, 0.5, L, h1-0.09, h1, WOOD, 0.12)
        _panel(s, seg, 0.5, L, h0+0.35, h0+0.42, WOOD, 0.12)
        for i in range(n):
            _panel(s, seg, (i+0.5)/n, 0.06, h0, h1, WOOD, 0.12)
    s.rail = rail
    def dormer(u, v, face, h_base, w=1.0, h=1.5, depth=1.3):
        # Closed dormer box seated into the slope it faces; window on its front.
        if face in 'SN':
            sgn = 1 if face == 'S' else -1; v1 = v+sgn*depth
            s.walls(u-w/2, u+w/2, min(v, v1), max(v, v1), h_base-0.9, h_base+h)
            s.roof_gable(u-w/2, u+w/2, min(v, v1), max(v, v1), h_base+h,
                         min(TOTAL, h_base+h+w*0.5), axis='v', over=0.1)
            s.win(S(u-w/2, u+w/2, v) if face == 'S' else N(u-w/2, u+w/2, v),
                  0.5, w*0.6, h_base+0.2, h_base+h-0.15)
        else:
            sgn = 1 if face == 'W' else -1; u1 = u+sgn*depth
            s.walls(min(u, u1), max(u, u1), v-w/2, v+w/2, h_base-0.9, h_base+h)
            s.roof_gable(min(u, u1), max(u, u1), v-w/2, v+w/2, h_base+h,
                         min(TOTAL, h_base+h+w*0.5), axis='u', over=0.1)
            s.win(W(u, v-w/2, v+w/2) if face == 'W' else E(u, v-w/2, v+w/2),
                  0.5, w*0.6, h_base+0.2, h_base+h-0.15)
    s.dormer = dormer
    return s
def build():
    s=install(UVSculptor(PTS,T,_th))  # stage-5 panelized openings/walls/roofs
    # Stage 1: footprint lock + massing
    import math as _m
    for i in range(27):
     a0=_m.radians(200-10*i); a1=_m.radians(200-10*(i+1))
     pts=[(0.5+11.5*_m.cos(a0),-1.3+11.5*_m.sin(a0)),(0.5+11.5*_m.cos(a1),-1.3+11.5*_m.sin(a1)),(0.5+7.6*_m.cos(a1),-1.3+7.6*_m.sin(a1)),(0.5+7.6*_m.cos(a0),-1.3+7.6*_m.sin(a0))]  # arc centred on footprint
     s.prism(pts,2.6,5.6,mat='wall',cap='roof')
    for i in range(7):
     a=_m.radians(195-40*i); s.cyl(0.5+9.5*_m.cos(a),-1.3+9.5*_m.sin(a),0.55,0,2.6,mat='wall',seg=10)
    for i in range(18):  # spiral ramp descending outside arc
     a0=_m.radians(200-10*i); a1=_m.radians(200-10*(i+1)); h=2.6-2.4*i/17
     pts=[(0.5+12.3*_m.cos(a0),-1.3+12.3*_m.sin(a0)),(0.5+12.3*_m.cos(a1),-1.3+12.3*_m.sin(a1)),(0.5+11.3*_m.cos(a1),-1.3+11.3*_m.sin(a1)),(0.5+11.3*_m.cos(a0),-1.3+11.3*_m.sin(a0))]  # ramp seated against arc wall, inside footprint
     s.prism(pts,max(0,h-0.25),h,mat='wall',cap='trim')
    # Stage 2: openings/features
    import math as _m
    for i in range(0,27,3):  # portholes high, clear of the window band below
     a=_m.radians(195-10*i); p=(0.5+11.5*_m.cos(a),-1.3+11.5*_m.sin(a)); q=(0.5+11.5*_m.cos(a-0.17),-1.3+11.5*_m.sin(a-0.17))
     s.win((q,p),0.5,0.8,4.65,5.45,'disc')
    for i in (1,5,9,13,17,21,25):  # windows on modules between portholes, no overlap
     a=_m.radians(195-10*i); p=(0.5+11.5*_m.cos(a),-1.3+11.5*_m.sin(a)); q=(0.5+11.5*_m.cos(a-0.17),-1.3+11.5*_m.sin(a-0.17))
     s.win((q,p),0.5,1.4,3.0,4.35)
    # Stage 3: materials/refinement
    s.cyl(0.5,-1.3,1.4,0,0.5,mat='trim',seg=16)  # courtyard pond rim
    # Second ramp to the roof deck: stepped ramp inside the courtyard, seated
    # against the inner arc wall, rising from entry level to a roof-deck landing
    # attached to the arc roof (floating ramp-head slab removed).
    import math as _m
    for i in range(12):
     a0=_m.radians(-50+10*i); a1=_m.radians(-50+10*(i+1)); h=2.7+2.9*i/11
     pts=[(0.5+7.7*_m.cos(a0),-1.3+7.7*_m.sin(a0)),(0.5+7.7*_m.cos(a1),-1.3+7.7*_m.sin(a1)),(0.5+6.0*_m.cos(a1),-1.3+6.0*_m.sin(a1)),(0.5+6.0*_m.cos(a0),-1.3+6.0*_m.sin(a0))]
     s.prism(pts,h-0.28,h,mat='wall',cap='trim')
     s.cyl(0.5+6.8*_m.cos(a0),-1.3+6.8*_m.sin(a0),0.16,0,h-0.28,mat=WOOD,seg=8)  # ramp support post
    a0=_m.radians(70); a1=_m.radians(95)  # roof-deck landing joining ramp head to arc roof
    pts=[(0.5+11.5*_m.cos(a0),-1.3+11.5*_m.sin(a0)),(0.5+11.5*_m.cos(a1),-1.3+11.5*_m.sin(a1)),(0.5+6.0*_m.cos(a1),-1.3+6.0*_m.sin(a1)),(0.5+6.0*_m.cos(a0),-1.3+6.0*_m.sin(a0))]
    s.prism(pts,5.6,5.88,mat='wall',cap='roof')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 6.7m from nomination/photo proportion and footprint height where plausible.",photo_credit="web sources cited in README; NPS PDF stub not digitized")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
