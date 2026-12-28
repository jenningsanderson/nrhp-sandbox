#!/usr/bin/env python3
"""MANUAL bespoke model: Joshua and Martha Armitage House (05000408),
1117 East Broadway, Helena. Built by hand from nomination Section 7
(incl. continuation p.1: east/west/rear elevations) + Photos PDF
pp.1,3,5,7,9 zoomed (all 18 pp. contact-sheet viewed), NOT the generic
generator. Overture/OSM footprint (w637997223) roots it: main block
x-3.7..3.95, y-7.39..5.72; two-story north bay x-1.19..3.89 to y6.77
(eastern two-thirds, >half width per text); east bay to x5.05,
west bay to x-4.83. Porch is NOT in the OSM footprint and is built
proud of the north front (depth inferred from photos).
Heights: Overture ML height 4.64 m is below a two-story eave and is
not used as eave; eave 6.35 m / main ridge 8.9 m from two-story
massing + photo proportions (labeled inference). Double front gable:
smaller pedimented north-bay gable before larger main gable, main roof
gabled north / hipped south, pedimented cross-gables over east and
west central bays. One-story porch: 4 square columns, 3 bays, east +
central open with balustrade, west bay enclosed (pair of 9-light fixed
north, single 9-light west, clapboard kneewall), flat/hipped deck roof
with balustraded balcony. Eastlake door + large picture window with
full-width transom in north bay; balcony door west, 1/1 window east
at second story. East elevation 3 bays (central bay pair + singles),
cinder-block chimney; west central-bay + south-bay singles; rear
centered enclosed shed-roof porch. Clapboard walls (hue not in text
or B/W photos: warm grey inferred), white trim, dark asphalt roof.
"""
# --- shared-in-script manual builder primitives (duplicated per bespoke
# script, following pipeline/manual/04001085.py prototype pattern) ---
import io, json, math, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_nrhp_models as bm
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]

def _wkb_polygon(hexs):
    data = bytes.fromhex(hexs); pos = 0
    def take(fmt):
        nonlocal pos
        v = struct.unpack_from(fmt, data, pos)[0]; pos += struct.calcsize(fmt); return v
    def geom():
        endian = '<' if take('B') == 1 else '>'
        t = take(endian + 'I') % 1000
        if t == 3:
            rings = []
            for _ in range(take(endian + 'I')):
                rings.append([(take(endian + 'd'), take(endian + 'd'))
                              for _ in range(take(endian + 'I'))])
            return rings
        if t == 6:
            return geom() if take(endian + 'I') else []
        raise ValueError(f'WKB type {t}')
    return geom()[0][:-1]

def footprint_world(gers):
    cache = json.loads((ROOT / '.cache-nrhp-match/overture-montana.json').read_text())
    b = [x for x in cache['buildings'] if x['id'] == gers][0]
    ring = _wkb_polygon(b['geometry_wkb_hex'])
    lon0 = sum(p[0] for p in ring) / len(ring)
    lat0 = sum(p[1] for p in ring) / len(ring)
    return [[(lon - lon0) * 111320 * math.cos(math.radians(lat0)),
             (lat - lat0) * 110540] for lon, lat in ring]

class Builder:
    """Local plan coords (u,v) metres -> world (x east, y north) via
    orthonormal basis (bu, bv); glTF [x, height, -y]."""
    def __init__(self, bu=(1.0, 0.0), bv=(0.0, 1.0)):
        self.g = bm.Geometry(); self.bu = bu; self.bv = bv
    def W(self, p, h):
        x = self.bu[0] * p[0] + self.bv[0] * p[1]
        y = self.bu[1] * p[0] + self.bv[1] * p[1]
        return [x, h, -y]
    def outward(self, a, b, ref=(0.0, 0.0)):
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
        n = [dy / L, -dx / L]; mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
        if (mid[0] - ref[0]) * n[0] + (mid[1] - ref[1]) * n[1] < 0:
            n = [-n[0], -n[1]]
        return n, L
    def _n3(self, n):
        wx = self.bu[0] * n[0] + self.bv[0] * n[1]
        wy = self.bu[1] * n[0] + self.bv[1] * n[1]
        return [wx, 0, -wy]
    def wall(self, a, b, h0, h1, mat='wall', off=0.0, ref=(0.0, 0.0), uv_v=None):
        n, L = self.outward(a, b, ref)
        a2 = [a[0] + n[0] * off, a[1] + n[1] * off]
        b2 = [b[0] + n[0] * off, b[1] + n[1] * off]
        v0, v1 = uv_v if uv_v else (0.0, max(0.4, (h1 - h0) / 2.2))
        # quad with explicit uvs via two triangles
        A, B, C, D = self.W(a2, h0), self.W(b2, h0), self.W(b2, h1), self.W(a2, h1)
        u = max(0.5, L / 2.2)
        self.g.triangle(mat, A, B, C, (0, v0), (u, v0), (u, v1), self._n3(n))
        self.g.triangle(mat, A, C, D, (0, v0), (u, v1), (0, v1), self._n3(n))
    def rect_block(self, u0, u1, v0, v1, h0, h1, mat='wall', uv_v=None):
        c = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]; ref = ((u0+u1)/2, (v0+v1)/2)
        for i in range(4):
            self.wall(c[i], c[(i+1) % 4], h0, h1, mat, 0.0, ref, uv_v)
        self.flat(u0, u1, v0, v1, h1, mat if mat != 'wall' else 'roof')
    def flat(self, u0, u1, v0, v1, h, mat='roof'):
        self.g.quad(mat, self.W((u0, v0), h), self.W((u1, v0), h),
                    self.W((u1, v1), h), self.W((u0, v1), h), u=2, v=2,
                    normal=[0, 1, 0])
    def poly_face(self, a, b, t, width, outline, mat, off=0.07, ref=(0.0, 0.0)):
        n, L = self.outward(a, b, ref)
        d = [(b[0]-a[0]) / L, (b[1]-a[1]) / L]
        cx = a[0] + (b[0]-a[0]) * t + n[0] * off
        cy = a[1] + (b[1]-a[1]) * t + n[1] * off
        pts = [self.W((cx + d[0]*u*width, cy + d[1]*u*width), h) for u, h in outline]
        cen = [sum(p[i] for p in pts) / len(pts) for i in range(3)]
        for i in range(len(pts)):
            self.g.triangle(mat, cen, pts[i], pts[(i+1) % len(pts)],
                            normal=self._n3(n))
    def _rect_outline(self, h0, h1):
        return [(-0.5, h0), (0.5, h0), (0.5, h1), (-0.5, h1)]
    def rect_win(self, a, b, t, w, h0, h1, mat='accent', trim=True,
                 cols=1, rows=1, ref=(0.0, 0.0)):
        if trim:
            self.poly_face(a, b, t, w+0.16, self._rect_outline(h0-0.06, h1+0.08), 'trim', 0.05, ref)
        self.poly_face(a, b, t, w, self._rect_outline(h0, h1), mat, 0.075, ref)
        n, L = self.outward(a, b, ref)
        for i in range(1, cols):
            tt = t + (i/cols - 0.5) * w / L
            self.poly_face(a, b, tt, 0.07, self._rect_outline(h0, h1), 'trim', 0.09, ref)
        for i in range(1, rows):
            hh = h0 + (h1-h0) * i / rows
            self.poly_face(a, b, t, w, self._rect_outline(hh-0.035, hh+0.035), 'trim', 0.09, ref)
        if trim:  # sill
            self.poly_face(a, b, t, w+0.24, self._rect_outline(h0-0.17, h0-0.05), 'trim', 0.09, ref)
    def arch_win(self, a, b, t, w, h0, h1, mat='accent', pointed=False,
                 trim=True, ref=(0.0, 0.0), mullion=True):
        def outline(wid, hh0, hh1):
            r = wid / 2; spring = hh1 - (r * 1.25 if pointed else r)
            o = [(-0.5, hh0), (0.5, hh0), (0.5, spring)]
            for i in range(1, 9):
                ang = math.pi * i / 8
                lift = (r*1.25) * math.sin(ang) ** 0.8 if pointed else r * math.sin(ang)
                o.append((0.5 * math.cos(ang), spring + lift))
            o.append((-0.5, spring)); return o
        if trim:
            self.poly_face(a, b, t, w+0.3, outline(w+0.3, h0-0.05, h1+0.15), 'trim', 0.05, ref)
        self.poly_face(a, b, t, w, outline(w, h0, h1), mat, 0.075, ref)
        if mullion:
            self.poly_face(a, b, t, 0.08, self._rect_outline(h0, h1-w*0.35), 'trim', 0.09, ref)
            self.poly_face(a, b, t, w, self._rect_outline((h0+h1)/2-0.04, (h0+h1)/2+0.04), 'trim', 0.09, ref)
    def disc(self, a, b, t, diam, hc, mat='accent', off=0.08, ring=False,
             ref=(0.0, 0.0), seg=16, squash=1.0):
        if ring:
            self.disc(a, b, t, diam+0.34, hc, 'trim', off-0.02, False, ref, seg, squash)
        o = [(0.5*math.cos(2*math.pi*i/seg),
              hc + diam/2*squash*math.sin(2*math.pi*i/seg)) for i in range(seg)]
        self.poly_face(a, b, t, diam, o, mat, off, ref)
    def door(self, a, b, t, w=1.0, h0=0.8, h1=2.9, mat='accent', ref=(0.0, 0.0), lights=0):
        self.poly_face(a, b, t, w+0.18, self._rect_outline(h0-0.03, h1+0.09), 'trim', 0.05, ref)
        self.poly_face(a, b, t, w, self._rect_outline(h0, h1), mat, 0.075, ref)
        if lights:
            self.rect_win(a, b, t, w*0.62, h1-0.85, h1-0.15, 'accent', False,
                          cols=lights, rows=lights, ref=ref)
    def box(self, cu, cv, hc, du, dv, dh, mat='trim', yaw=0.0):
        # axis-aligned (or yaw-rotated in local plan) box via 4 walls + top
        c, s = math.cos(yaw), math.sin(yaw)
        corners = []
        for su, sv in [(-1,-1), (1,-1), (1,1), (-1,1)]:
            corners.append((cu + (su*du/2)*c - (sv*dv/2)*s,
                            cv + (su*du/2)*s + (sv*dv/2)*c))
        for i in range(4):
            self.wall(corners[i], corners[(i+1) % 4], hc-dh/2, hc+dh/2,
                      mat, 0.0, (cu, cv))
        self.g.quad(mat, self.W(corners[0], hc+dh/2), self.W(corners[1], hc+dh/2),
                    self.W(corners[2], hc+dh/2), self.W(corners[3], hc+dh/2),
                    normal=[0, 1, 0])
    def column(self, cu, cv, h0, h1, r=0.11, mat='trim', seg=8):
        for i in range(seg):
            a0, a1 = 2*math.pi*i/seg, 2*math.pi*(i+1)/seg
            p0 = (cu + r*math.cos(a0), cv + r*math.sin(a0))
            p1 = (cu + r*math.cos(a1), cv + r*math.sin(a1))
            self.wall(p0, p1, h0, h1, mat, 0.0, (cu, cv))
    def roof_quad(self, p1, p2, p3, p4, mat='roof'):
        # p = (u, v, h)
        self.g.quad(mat, self.W(p1[:2], p1[2]), self.W(p2[:2], p2[2]),
                    self.W(p3[:2], p3[2]), self.W(p4[:2], p4[2]), u=3, v=2)
    def roof_tri(self, p1, p2, p3, mat='roof'):
        self.g.triangle(mat, self.W(p1[:2], p1[2]), self.W(p2[:2], p2[2]),
                        self.W(p3[:2], p3[2]))
    def gable_wall(self, a, b, eave, peak, mat='wall', uv_v=None):
        mid = ((a[0]+b[0])/2, (a[1]+b[1])/2)
        n, L = self.outward(a, b, (mid[0], mid[1]-0.001) if False else (0, 0))
        # fan with uv so texture band can be selected
        v0, v1 = uv_v if uv_v else (0.0, 1.0)
        A, B, C = self.W(a, eave), self.W(b, eave), self.W(mid, peak)
        self.g.triangle(mat, A, B, C, (0, v0), (max(0.5, L/2.2), v0),
                        (max(0.5, L/4.4), v1), self._n3(n))
    def gable_roof_ns(self, u0, u1, v0, v1, eave, ridge, mat='roof', ridge_u=None):
        """Ridge runs north-south (v direction) at ridge_u (default centre)."""
        ru = (u0+u1)/2 if ridge_u is None else ridge_u
        self.roof_quad((u0, v0, eave), (u0, v1, eave), (ru, v1, ridge), (ru, v0, ridge), mat)
        self.roof_quad((ru, v0, ridge), (ru, v1, ridge), (u1, v1, eave), (u1, v0, eave), mat)
    def gable_roof_ew(self, u0, u1, v0, v1, eave, ridge, mat='roof', ridge_v=None):
        rv = (v0+v1)/2 if ridge_v is None else ridge_v
        self.roof_quad((u0, v0, eave), (u1, v0, eave), (u1, rv, ridge), (u0, rv, ridge), mat)
        self.roof_quad((u0, rv, ridge), (u1, rv, ridge), (u1, v1, eave), (u0, v1, eave), mat)
    def hip_roof_ew(self, u0, u1, v0, v1, eave, ridge, inset, mat='roof'):
        rv = (v0+v1)/2
        self.roof_quad((u0, v0, eave), (u1, v0, eave), (u1-inset, rv, ridge), (u0+inset, rv, ridge), mat)
        self.roof_quad((u0+inset, rv, ridge), (u1-inset, rv, ridge), (u1, v1, eave), (u0, v1, eave), mat)
        self.roof_tri((u0, v1, eave), (u0, v0, eave), (u0+inset, rv, ridge), mat)
        self.roof_tri((u1, v0, eave), (u1, v1, eave), (u1-inset, rv, ridge), mat)
    def pyramid(self, cu, cv, du, dv, eave, peak, mat='roof', yaw=0.0):
        c, s = math.cos(yaw), math.sin(yaw); corners = []
        for su, sv in [(-1,-1), (1,-1), (1,1), (-1,1)]:
            corners.append((cu + (su*du/2)*c - (sv*dv/2)*s,
                            cv + (su*du/2)*s + (sv*dv/2)*c))
        for i in range(4):
            a, b = corners[i], corners[(i+1) % 4]
            self.roof_tri((a[0], a[1], eave), (b[0], b[1], eave), (cu, cv, peak), mat)
    def cone(self, cu, cv, r, eave, peak, mat='roof', seg=8, phase=0.0):
        for i in range(seg):
            a0 = phase + 2*math.pi*i/seg; a1 = phase + 2*math.pi*(i+1)/seg
            self.roof_tri((cu+r*math.cos(a0), cv+r*math.sin(a0), eave),
                          (cu+r*math.cos(a1), cv+r*math.sin(a1), eave),
                          (cu, cv, peak), mat)
    def railing(self, a, b, h0, h1, mat='trim', spacing=0.55):
        n, L = self.outward(a, b)
        self.wall(a, b, h1-0.09, h1, mat, 0.0, (0, 0))
        self.wall(a, b, h0, h0+0.07, mat, 0.0, (0, 0))
        count = max(2, int(L / spacing))
        for i in range(count + 1):
            t = i / count
            cu, cv = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
            self.box(cu, cv, (h0+h1)/2, 0.055, 0.055, h1-h0, mat)
    def steps(self, a, b, t, w, top, ref=(0.0, 0.0), nsteps=5):
        n, L = self.outward(a, b, ref)
        cu, cv = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
        yaw = math.atan2(b[1]-a[1], b[0]-a[0])
        for i in range(nsteps):
            hh = top * (nsteps-i) / nsteps; off = 0.3 + i*0.32
            self.box(cu + n[0]*off, cv + n[1]*off, hh/2, w, 0.34, hh, 'trim', yaw=yaw)
    def chimney(self, cu, cv, top, du=0.55, dv=0.55, mat='roof', base=0.0):
        self.box(cu, cv, (base+top)/2, du, dv, top-base, mat)
        self.box(cu, cv, top+0.06, du+0.16, dv+0.16, 0.12, 'trim')

def texture(draw_fn):
    def make(color):
        img = Image.new('RGB', (256, 256), tuple(int(c*255) for c in color[:3]))
        draw_fn(ImageDraw.Draw(img), color)
        buf = io.BytesIO(); img.save(buf, 'JPEG', quality=80); return buf.getvalue()
    return make

def finish(ref, name, gers, B, wall, roof, accent, eave, total, note,
           review):
    model = {'slug': ref, 'name': name, 'nrhpRef': ref, 'buildingId': gers,
             'photoTitle': '', 'photoCredit': 'NRHP nomination Photos PDF',
             'photoPage': '', 'photoPdfPage': review['photoPagesViewed'][0],
             'wallColor': wall, 'roofColor': roof, 'accentColor': accent,
             'eaveHeightM': eave, 'totalHeightM': total, 'heightNote': note}
    bm.OUT = ROOT / 'public/models/montana'
    result = bm.write_gltf(model, B.g, b'')
    out = {
        'ref': ref, 'name': name, 'manual': True,
        'method': 'manual-bespoke',
        'script': f'pipeline/manual/{ref}.py',
        'model': f'public/models/montana/{ref}.gltf',
        'bytes': result['bytes'], 'triangles': result['triangles'],
        'eaveHeightM': eave, 'totalHeightM': total,
        'heightNote': note,
        'iterations': review['iterations'],
        'gaps': review['gaps'],
        'materials': {
            'nrhpAssetUrl': f'https://npgallery.nps.gov/AssetDetail/NRIS/{ref}',
            'textPdfUrl': f'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{ref}.pdf',
            'photosPdfUrl': f'https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{ref}.pdf',
            'textCache': f'.cache-nrhp-text/{ref}.txt (Section 7 read; cache-first, no NPS fetch this session)',
            'photosCache': f'.cache-nrhp-photos/{ref}.pdf',
            'photoPagesViewed': review['photoPagesViewed'],
            'photoPagesZoomed': review['photoPagesZoomed'],
            'evidenceQuotes': review['evidenceQuotes'],
            'overtureRelease': '2026-11-18.0',
            'gersId': gers,
            'review': f'public/data/nrhp-enrich/manual-review/{ref}-REVIEW.md',
            'reviewRenders': review['renders'],
            'script': f'pipeline/manual/{ref}.py',
        },
        'provenanceNote': 'Manual bespoke model from NRHP nomination Section 7 + Photos PDF viewed, render-vs-photo review loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; GitHub later model+metadata/text only, no images.',
    }
    rpath = ROOT / f'public/data/nrhp-enrich/manual-review/{ref}-result.json'
    rpath.parent.mkdir(parents=True, exist_ok=True)
    rpath.write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in ('ref', 'bytes', 'triangles',
          'eaveHeightM', 'totalHeightM', 'iterations')}))
    return out

REF, GERS = '05000408', 'ab334da4-b814-4b84-8ddb-99f58ac975d3'
EAVE, RIDGE, BAY_RIDGE = 6.35, 8.9, 7.95

def _clapboard(d, color):
    for y in range(0, 256, 14):
        d.line([(0, y), (256, y)], fill=(96, 92, 84), width=2)
bm.facade_texture = texture(_clapboard)

REVIEW = {
 'iterations': 3,
 'photoPagesViewed': list(range(1, 19)),
 'photoPagesZoomed': [1, 3, 5, 7, 9],
 'renders': ['public/data/nrhp-enrich/manual-review/05000408-render1.png',
   'public/data/nrhp-enrich/manual-review/05000408-render2.png',
   'public/data/nrhp-enrich/manual-review/05000408-render2-east.png',
   'public/data/nrhp-enrich/manual-review/05000408-render3.png'],
 'evidenceQuotes': [
   'two-story rectangular wood-frame house',
   'roofline is gabled toward the facade (north) and hipped at the rear (south) with protruding, gabled bays on the north, east, and west sides',
   'north elevation bay is more than half the width of the house, and dominates the facade',
   'Four, square, wooden columns support its deck (flattopped, hipped) roof and effectively divide the porch into three bays',
   'west bay is enclosed by a pair of nine-light fixed windows on its north side and a single nine-light fixed window to the west',
   'balustrade of similar design circles the deck of the roof, creating a balcony',
   'single, large picture window is centered in the bay at the first story level, and features a full-width transom above',
   'east elevation is divided into three bays',
   'rear of the home features a centered, enclosed shed-roofed porch',
   'pedimented gable ends show a Neoclassical influence, as do the boxed eaves, sleek cornices, and capped porch columns'],
 'gaps': [
   'Overture ML height 4.64 m is below a two-story eave; eave 6.35 m / ridge 8.9 m inferred from two-story massing and photo proportions, no dimension in text.',
   'Porch absent from OSM footprint; porch depth/straight front line inferred from Photos pp.1,3.',
   'Wall hue not stated and photos are B/W; warm-grey clapboard is labeled inference.',
   'Main door position within north bay inferred (text does not locate it relative to picture window).',
   'Terrace/retaining wall and raised lot not modeled; foundation height simplified.'],
}

def build():
    pts = footprint_world(GERS)
    B = Builder(); g = B.g
    # foundation + main walls on exact footprint edges
    for i in range(len(pts)):
        a, b = pts[i], pts[(i+1) % len(pts)]
        B.wall(a, b, 0.0, 0.75, 'roof', 0.04)
        B.wall(a, b, 0.75, EAVE, 'wall')
        B.wall(a, b, EAVE-0.22, EAVE+0.05, 'trim', 0.16)  # boxed eave/cornice
    # main roof: north gable, south hip, ridge x=0.12
    B.roof_quad((-4.0, -4.6, EAVE), (-4.0, 5.95, EAVE), (0.12, 5.95, RIDGE), (0.12, -4.6, RIDGE))
    B.roof_quad((0.12, -4.6, RIDGE), (0.12, 5.95, RIDGE), (4.25, 5.95, EAVE), (4.25, -4.6, EAVE))
    B.roof_quad((-4.0, -4.6, EAVE), (4.25, -4.6, EAVE), (3.95, -7.65, EAVE), (-3.7, -7.65, EAVE))  # south hip slope approx
    B.roof_tri((-4.0, -4.6, EAVE), (-3.7, -7.65, EAVE), (0.12, -4.6, RIDGE))
    B.roof_tri((4.25, -4.6, EAVE), (0.12, -4.6, RIDGE), (3.95, -7.65, EAVE))
    B.gable_wall((-3.7, 5.72), (3.95, 5.72), EAVE, RIDGE)
    # north bay gable (smaller, in front)
    B.gable_roof_ns(-1.45, 4.15, 5.2, 7.02, EAVE, BAY_RIDGE, ridge_u=1.35)
    B.gable_wall((-1.19, 6.77), (3.89, 6.77), EAVE, BAY_RIDGE)
    # east / west central-bay cross gables (pedimented)
    B.gable_roof_ew(3.6, 5.3, -3.0, 1.3, EAVE, 7.7, ridge_v=-0.85)
    B.gable_wall((5.05, 1.05), (5.05, -2.75), EAVE, 7.7)
    B.gable_roof_ew(-5.1, -3.4, -4.1, 0.7, EAVE, 7.7, ridge_v=-1.7)
    B.gable_wall((-4.83, -3.87), (-4.83, 0.43), EAVE, 7.7)
    # chimneys: cinder-block east (text) + ridge chimney (photo p.5)
    B.chimney(4.08, 2.3, 8.35, 0.34, 0.42, mat='trim', base=0.0)
    B.chimney(0.12, -3.6, 9.55, 0.55, 0.55, base=7.8)

    # --- north front: picture window + door in bay, 2nd-story openings
    bay = ((-1.19, 6.77), (3.89, 6.77))
    B.rect_win(bay[0], bay[1], 0.68, 2.1, 1.55, 3.15, cols=2)       # picture window
    B.rect_win(bay[0], bay[1], 0.68, 2.1, 3.25, 3.65, cols=3)       # full-width transom
    B.door(bay[0], bay[1], 0.18, 1.05, 0.85, 3.05, lights=3)        # Eastlake door, 9 lights top
    B.rect_win(bay[0], bay[1], 0.55, 0.95, 4.35, 5.95, rows=2)      # 1/1 east bay, 2nd
    west_n = ((-3.76, 5.72), (-1.18, 5.72))
    B.door(west_n[0], west_n[1], 0.5, 0.95, 3.85, 5.95, lights=1)   # balcony door
    B.rect_win(west_n[0], west_n[1], 0.5, 0.9, 1.6, 3.1, rows=2)

    # --- porch (proud of footprint): deck, columns, roof, balcony
    B.box(0.12, 7.15, 0.72, 8.3, 3.1, 0.28, 'trim')                  # deck
    B.box(0.12, 7.15, 0.3, 8.1, 2.9, 0.6, 'roof')                    # porch foundation/skirt
    cols_x = [-3.75, -1.2, 1.35, 4.0]
    for cx in cols_x:
        B.box(cx, 8.5, 2.2, 0.24, 0.24, 2.7, 'trim')
        B.box(cx, 8.5, 3.62, 0.36, 0.36, 0.16, 'trim')               # capped columns
    B.box(0.12, 7.15, 3.78, 8.55, 3.35, 0.22, 'roof')                # deck roof slab
    B.box(0.12, 8.82, 3.62, 8.55, 0.12, 0.34, 'trim')                # fascia
    # balcony railing on porch roof (north + returns)
    B.railing((-3.95, 8.7), (4.2, 8.7), 3.9, 4.75)
    B.railing((-3.95, 8.7), (-3.95, 5.9), 3.9, 4.75)
    B.railing((4.2, 8.7), (4.2, 6.9), 3.9, 4.75)
    # porch balustrade: central + east open bays
    B.railing((-1.2, 8.5), (4.0, 8.5), 0.86, 1.72)
    B.railing((4.0, 8.5), (4.0, 6.9), 0.86, 1.72)
    # enclosed west bay: kneewall + 9-light fixed windows
    enc_n = ((-3.9, 8.55), (-1.2, 8.55)); enc_w = ((-3.9, 5.9), (-3.9, 8.55))
    B.wall(enc_n[0], enc_n[1], 0.86, 1.62, 'wall', 0.0, ref=(0, 0))
    B.wall(enc_w[0], enc_w[1], 0.86, 1.62, 'wall', 0.0, ref=(0, 0))
    B.rect_win(enc_n[0], enc_n[1], 0.28, 1.05, 1.68, 3.45, cols=3, rows=3, ref=(0, 0))
    B.rect_win(enc_n[0], enc_n[1], 0.74, 1.05, 1.68, 3.45, cols=3, rows=3, ref=(0, 0))
    B.rect_win(enc_w[0], enc_w[1], 0.55, 1.05, 1.68, 3.45, cols=3, rows=3, ref=(0, 0))
    B.wall(enc_n[0], enc_n[1], 3.45, 3.68, 'wall', 0.0, ref=(0, 0))
    B.wall(enc_w[0], enc_w[1], 3.45, 3.68, 'wall', 0.0, ref=(0, 0))
    B.steps((4.15, 6.6), (4.15, 8.4), 0.5, 1.5, 0.86, ref=(0, 0))    # east-side porch access

    # --- east elevation: 3 bays, central bay pair + side singles
    east_bay = ((5.05, -2.75), (5.05, 1.05))
    for h0, h1 in [(1.55, 3.15), (4.35, 5.95)]:
        B.rect_win(east_bay[0], east_bay[1], 0.35, 0.8, h0, h1, rows=2)
        B.rect_win(east_bay[0], east_bay[1], 0.66, 0.8, h0, h1, rows=2)
        B.rect_win((3.95, 1.04), (5.01, 1.05), 0.5, 0.8, h0, h1, rows=2)    # bay north side
        B.rect_win((5.05, -2.75), (4.42, -2.77), 0.5, 0.8, h0, h1, rows=2)  # bay south side
        B.rect_win((3.95, 1.04), (3.89, 6.77), 0.45, 0.9, h0, h1, rows=2)   # north bay of east elev
        B.rect_win((4.46, -7.3), (4.42, -2.77), 0.5, 0.9, h0, h1, rows=2)   # south bay
    # --- west elevation: central bay single + south bay singles
    west_bay = ((-4.83, 0.43), (-4.83, -3.87))
    for h0, h1 in [(1.55, 3.15), (4.35, 5.95)]:
        B.rect_win(west_bay[0], west_bay[1], 0.5, 0.9, h0, h1, rows=2)
        B.rect_win((-3.65, -7.39), (-3.69, -3.86), 0.5, 0.85, h0, h1, rows=2)
    # --- south rear: enclosed shed porch + flanking / upper windows
    B.rect_block(-1.6, 1.6, -8.55, -7.39, 0.0, 2.65, 'wall')
    B.roof_quad((-1.85, -8.8, 2.75), (1.85, -8.8, 2.75), (1.85, -7.3, 3.25), (-1.85, -7.3, 3.25))
    B.rect_win((-1.6, -8.55), (1.6, -8.55), 0.5, 1.9, 1.05, 2.35, cols=2, ref=(0, -8))
    B.door((1.6, -8.55), (1.6, -7.39), 0.5, 0.95, 0.15, 2.25, ref=(0, -8))
    rear = ((-3.65, -7.39), (4.46, -7.3))
    B.rect_win(rear[0], rear[1], 0.16, 0.9, 1.55, 3.15, rows=2)
    B.rect_win(rear[0], rear[1], 0.86, 0.9, 1.55, 3.15, rows=2)
    B.rect_win(rear[0], rear[1], 0.32, 0.9, 4.35, 5.95, rows=2)
    B.rect_win(rear[0], rear[1], 0.68, 0.9, 4.35, 5.95, rows=2)
    return B

def main():
    finish(REF, 'Armitage, Joshua and Martha, House', GERS, build(),
           [0.58, 0.55, 0.49, 1], [0.30, 0.28, 0.27, 1], [0.18, 0.24, 0.28, 1],
           EAVE, RIDGE,
           'Manual model from nomination Section 7 + photos; Overture footprint/GERS roots it, ML height 4.64 m below two-story eave so eave 6.35 m / ridge 8.9 m inferred from massing+photo proportions.',
           REVIEW)

if __name__ == '__main__':
    main()
