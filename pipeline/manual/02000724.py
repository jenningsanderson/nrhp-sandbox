#!/usr/bin/env python3
"""MANUAL bespoke model: Temple Emanu-El (02000724), 515 N. Ewing St.,
Helena. Built by hand from nomination Section 7 + Photos PDF
pp.1,3,5,7,9,13,15,17 zoomed (all 30 pp. contact-sheet viewed), NOT
the generic generator. Overture/OSM footprint (w96841530) is rotated
~30 deg: local frame u=east along 27.4 m long axis, v=north across
13.8 m; main block u-21.9..5.5, v-6.29..7.53 (text 85x40 ft), east
stucco addition/garage u5.5..10.8, v-3.81..2.58. Two-story + daylight
basement, granite facade trimmed gray/red sandstone, porphyry/gray
sandstone sides, asphalt hipped roof with clipped gable east.
West front: pointed-arch entry flanked by buttressed square towers,
keyhole window + rose on front and outer side, paired small arched
windows above sandstone banding, FLAT tower roofs (copper onion domes
to 70 ft removed in historic period - not modeled). Pediment dormer
between towers with cross. North/south five bays, squared buttresses,
basement/first/arched-second windows. East stucco addition + garage.
Heights: Overture ML 5.88 m is not an eave (sanctuary 30 ft);
eave 9.45 m, ridge 12.4 m, towers 11.9 m inferred (labeled).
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


REF, GERS = '02000724', 'a1bba443-eab6-4fcb-8560-0017c169fe9c'
EAVE, RIDGE, TOWER_H = 9.45, 12.4, 11.9

def _stone(d, color):
    for y in range(0, 256, 32):
        d.line([(0, y), (256, y)], fill=(88, 80, 72), width=3)
    for row, y in enumerate(range(0, 256, 32)):
        for x in range((row % 2) * 32, 256, 64):
            d.line([(x, y), (x, y+32)], fill=(96, 88, 79), width=2)
bm.facade_texture = texture(_stone)

REVIEW = {
 'iterations': 2,
 'photoPagesViewed': list(range(1, 31)),
 'photoPagesZoomed': [1, 3, 5, 7, 9, 13, 15, 17],
 'renders': ['public/data/nrhp-enrich/manual-review/02000724-render1.png',
   'public/data/nrhp-enrich/manual-review/02000724-render2.png',
   'public/data/nrhp-enrich/manual-review/02000724-render2-south.png'],
 'evidenceQuotes': [
   'imposing rectangular structure eighty-five feet by forty feet',
   'distinctive keyhole windows and a subtly pointed arch over the entry',
   'original sanctuary rose to a height of thirty feet',
   'facade is of locally quarried granite trimmed in gray and red sandstone. The sides are of porphyry and gray sandstone',
   'asphalt-shingled, hipped roof features a clipped gable end at the rear (east) elevation',
   'west (front) elevation features a large, arched entry flanked by buttressed square towers',
   'Each of the towers contains a large, stained glass keyhole window and rose window above on its front (west) and side (north and south, respectively) elevations',
   'Copper clad cupolas or "onion domes," rising to a grand height of seventy feet, originally crowned the towers. They were painted black and studded with golden stars of David',
   'domes were removed during the historic period',
   'north and south elevations each contain five bays, separated by squared, decorative buttresses',
   'east (rear) elevation is dominated by a centered, concrete block addition and attached garage built prior to 1953. Both the addition and garage are stuccoed'],
 'gaps': [
   'Overture ML height 5.88 m not used as eave; eave 9.45 m / ridge 12.4 m / towers 11.9 m inferred from 30-ft sanctuary and photo proportions.',
   'Onion domes (original, 70 ft) deliberately not modeled: removed in historic period, flat caps in photos.',
   'Addition vs garage split within merged east footprint (u5.5..10.8) approximate from Photos pp.9,13.',
   'Stained glass flat accent; Hebrew inscription removed 1930s not modeled; cornerstone date not modeled.',
   'Metal rear stair simplified to steps; interior/office conversion not modeled.'],
}

def keyhole(B, a, b, t, ref):
    # keyhole: tall round-arched light + rose above, sandstone surround
    B.arch_win(a, b, t, 1.25, 2.3, 6.1, ref=ref)
    B.disc(a, b, t, 1.05, 7.15, 'accent', 0.09, ring=True, ref=ref)
    B.rect_win(a, b, t, 0.55, 0.55, 1.55, ref=ref)  # basement window

def build():
    pts = footprint_world(GERS)
    # local basis from long south edge (pts[2]->pts[3] direction = east)
    dx, dy = pts[3][0]-pts[2][0], pts[3][1]-pts[2][1]
    L = math.hypot(dx, dy); bu = (dx/L, dy/L); bv = (-bu[1], bu[0])
    B = Builder(bu, bv)
    # main block walls + sandstone banding + cornice
    B.rect_block(-21.9, 5.5, -6.29, 7.53, 0.0, EAVE, 'wall')
    for a, b in [((-21.9, 7.53), (5.5, 7.53)), ((5.5, -6.29), (-21.9, -6.29))]:
        for h0, h1, off in [(3.15, 3.42, 0.12), (6.35, 6.62, 0.12),
                            (EAVE-0.42, EAVE, 0.24)]:
            B.wall(a, b, h0, h1, 'trim', off, ref=(-8, 0.6))
    # hipped roof, clipped gable east
    B.hip_roof_ew(-22.15, 5.75, -6.55, 7.8, EAVE, RIDGE, inset=5.2)
    B.gable_wall((5.5, -2.6), (5.5, 3.85), EAVE, RIDGE-1.15)
    B.chimney(4.6, -5.5, 12.15, 0.8, 0.8, base=9.0)       # SE stone/concrete chimney
    B.column(-6.0, 3.4, 11.2, 12.5, 0.14, 'accent', seg=8)  # stovepipe north of ridge

    # --- twin west towers (proud of front), flat caps, buttresses
    for v0, v1, side in [(4.25, 7.75, 'N'), (-6.5, -3.0, 'S')]:
        B.rect_block(-22.55, -19.25, v0, v1, 0.0, TOWER_H-0.45, 'wall')
        B.box(-20.9, (v0+v1)/2, TOWER_H-0.28, 3.65, v1-v0+0.35, 0.38, 'trim')  # cornice
        B.flat(-22.4, -19.4, v0+0.15, v1-0.15, TOWER_H-0.05, 'roof')
        for cv in (v0+0.18, v1-0.18):  # corner buttress strips
            B.box(-22.62, cv, 4.4, 0.34, 0.5, 8.8, 'wall')
        west = ((-22.55, v0), (-22.55, v1))
        keyhole(B, west[0], west[1], 0.5, ref=(-20.9, (v0+v1)/2))
        outer_v = v1 if side == 'N' else v0
        outer = ((-22.55, outer_v), (-19.25, outer_v))
        keyhole(B, outer[0], outer[1], 0.5, ref=(-20.9, (v0+v1)/2))
        # paired small arched windows above roofline banding, west + outer
        for a, b in (west, outer):
            B.arch_win(a, b, 0.36, 0.52, 9.85, 11.05, ref=(-20.9, (v0+v1)/2))
            B.arch_win(a, b, 0.64, 0.52, 9.85, 11.05, ref=(-20.9, (v0+v1)/2))
    # --- central pointed-arch entry, doors, steps, pediment + cross
    front = ((-21.9, -3.0), (-21.9, 4.25))
    B.arch_win(front[0], front[1], 0.5, 3.7, 1.35, 7.7, pointed=True,
               ref=(-8, 0.6), mullion=False)
    B.door(front[0], front[1], 0.44, 0.95, 1.35, 3.85, mat='roof', ref=(-8, 0.6), lights=1)
    B.door(front[0], front[1], 0.56, 0.95, 1.35, 3.85, mat='roof', ref=(-8, 0.6), lights=1)
    B.steps(front[0], front[1], 0.5, 3.4, 1.35, ref=(-8, 0.6), nsteps=6)
    # pediment dormer between towers
    B.gable_wall((-22.32, -1.55), (-22.32, 2.8), 8.55, 11.3)
    B.roof_quad((-22.2, -1.7, 8.55), (-19.6, -1.7, 8.55), (-19.6, 0.62, 11.05), (-22.2, 0.62, 11.05))
    B.roof_quad((-22.2, 0.62, 11.05), (-19.6, 0.62, 11.05), (-19.6, 2.95, 8.55), (-22.2, 2.95, 8.55))
    B.disc((-22.32, -1.55), (-22.32, 2.8), 0.5, 0.85, 9.5, 'trim', 0.1, ring=True, ref=(-8, 0.6))
    B.box(-22.32, 0.62, 11.8, 0.14, 0.14, 1.05, 'trim')   # cross (later church use)
    B.box(-22.32, 0.62, 11.93, 0.14, 0.72, 0.14, 'trim')
    # --- north / south five bays with buttresses
    for v, flip in [(7.53, False), (-6.29, True)]:
        a, b = ((5.5, v), (-19.25, v)) if flip else ((-19.25, v), (5.5, v))
        centers = [-16.6, -12.1, -7.6, -3.1, 1.4]
        for cu in centers:
            t = (cu - a[0]) / (b[0] - a[0])
            B.rect_win(a, b, t, 0.95, 0.55, 1.6, cols=2, rows=2, ref=(-8, 0.6))
            B.rect_win(a, b, t, 1.05, 2.65, 4.85, rows=2, ref=(-8, 0.6))
            B.poly_face(a, b, t, 1.25, B._rect_outline(4.95, 5.45), 'trim', 0.09, ref=(-8, 0.6))
            B.arch_win(a, b, t, 1.05, 5.55, 8.45, ref=(-8, 0.6))
        for cu in [-18.85, -14.35, -9.85, -5.35, -0.85, 3.65]:
            B.box(cu, v + (-0.22 if flip else 0.22), 4.35, 0.62, 0.48, 8.7, 'wall')
    # --- east stucco addition + garage
    B.rect_block(5.5, 8.2, -3.81, 2.58, 0.0, 7.35, 'trim')
    B.box(6.85, -0.6, 7.5, 2.95, 6.65, 0.3, 'trim')       # addition parapet cap
    B.rect_block(8.2, 10.82, -3.81, 2.58, 0.0, 3.35, 'trim')
    B.flat(8.2, 10.82, -3.81, 2.58, 3.42, 'roof')
    B.wall((8.2, 2.58), (10.82, 2.58), 3.35, 3.85, 'trim', 0.05, ref=(9.5, -0.6))
    B.wall((10.82, 2.58), (10.82, -3.81), 3.35, 3.85, 'trim', 0.05, ref=(9.5, -0.6))
    north_g = ((8.2, 2.58), (10.82, 2.58))
    for t in (0.28, 0.72):  # arched garage doors, north
        B.arch_win(north_g[0], north_g[1], t, 1.55, 0.1, 2.75, mat='accent',
                   ref=(9.5, -0.6), mullion=True)
    south_g = ((10.82, -3.81), (8.2, -3.81))
    for t in (0.3, 0.7):    # garage windows, south (photo p.9)
        B.rect_win(south_g[0], south_g[1], t, 0.95, 1.35, 2.45, cols=3, rows=2, ref=(9.5, -0.6))
    # addition/rear doors south + east wall doors with steps
    B.door((8.2, -3.81), (5.5, -3.81), 0.35, 0.95, 0.9, 2.95, ref=(6.8, -0.6))
    B.box(6.85, -4.25, 3.25, 2.2, 0.9, 0.14, 'roof')      # flat overhang
    B.steps((8.2, -3.81), (5.5, -3.81), 0.35, 1.4, 0.9, ref=(6.8, -0.6), nsteps=4)
    B.door((5.5, -5.6), (5.5, -3.9), 0.5, 0.95, 1.1, 3.1, ref=(-8, 0.6))
    B.steps((5.5, -5.6), (5.5, -3.9), 0.5, 1.3, 1.1, ref=(-8, 0.6), nsteps=4)
    return B

def main():
    finish(REF, 'Temple Emanu-El', GERS, build(),
           [0.52, 0.47, 0.41, 1], [0.32, 0.30, 0.29, 1], [0.22, 0.25, 0.33, 1],
           EAVE, RIDGE,
           'Manual model from nomination Section 7 + photos; Overture footprint/GERS roots it, ML height 5.88 m not an eave so eave 9.45 m / ridge 12.4 m / towers 11.9 m inferred from 30-ft sanctuary+photo proportions; onion domes removed, flat caps modeled.',
           REVIEW)

if __name__ == '__main__':
    main()
