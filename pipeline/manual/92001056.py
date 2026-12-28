#!/usr/bin/env python3
"""MANUAL bespoke model: Herman Kemna House (92001056), 635 First St.,
Helena. Built by hand from nomination Section 7 + Photos PDF
pp.1,3,5,7 zoomed (all 12 pp. contact-sheet viewed), NOT the generic
generator. Overture/OSM footprint is a plain 14.2x13.7 m rectangle
(match provisional/low confidence in manifest) and roots the extents;
towers/veranda/gambrel massing are placed within it from text+photos.
Shingle style: wood frame entirely sided square-butt wood shingles
(originally unpainted; photos dark), shingle roof, multi-planed
gambrel/gable/shed/hip roofline, daylight basement rubblestone.
North front: central entry, large open semicircular veranda spanning
north side on round columns singly/in pairs on shingled bases/granite
piers, plain entablature; gabled second-floor balcony with elliptical
opening, tripartite windows, later 4-pane window above; paneled oak
door, 9/1 windows either side, oval stained glass west. Square towers
set diagonally at NE/NW corners, pyramidal roofs, engaged shingled
corner columns; NE tower taller with circular balcony opening and
large square fixed window w/ stained transom, NW slightly shorter, no
second-story opening. East: two-story gambrel mass, eyebrow dormer
over tripartite 9/1 windows, pair 1/1 first story. South planar gable,
paired 1/1 second, doors/windows first incl. floral stained glass.
West: shed dormer, stone chimney, oval stained glass, fixed windows.
Heights: Overture ML 4.73 m is not an eave for a 2-story house with
14-ft hall/10-ft rooms; eave 6.7 m, central ridge 9.6 m, NE tower cap
10.2 m from text ceilings + photo proportions (labeled inference;
manifest generic total was 10.27 m).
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

REF, GERS = '92001056', '4c914a5f-25e8-4450-9dac-70df0496e1a3'
EAVE, RIDGE, TOWER = 6.7, 9.6, 10.2

def _shingle(d, color):
    for y in range(0, 256, 18):
        d.line([(0, y), (256, y)], fill=(52, 44, 38), width=2)
    for row, y in enumerate(range(0, 256, 18)):
        for x in range((row % 2) * 18, 256, 36):
            d.line([(x, y), (x, y+18)], fill=(66, 56, 47), width=1)
bm.facade_texture = texture(_shingle)

REVIEW = {
 'iterations': 4,
 'photoPagesViewed': list(range(1, 13)),
 'photoPagesZoomed': [1, 3, 5, 7],
 'renders': ['public/data/nrhp-enrich/manual-review/92001056-render1.png',
   'public/data/nrhp-enrich/manual-review/92001056-render2.png',
   'public/data/nrhp-enrich/manual-review/92001056-render2-east.png',
   'public/data/nrhp-enrich/manual-review/92001056-render3.png',
   'public/data/nrhp-enrich/manual-review/92001056-render3-east.png',
   'public/data/nrhp-enrich/manual-review/92001056-render4-east.png'],
 'evidenceQuotes': [
   'house is two stories high, and composed of distinct masses with a multi-planed roofline which combines gambrel, gable, shed and hip roofed elements',
   'entirely sided with wooden, square butt shingles which were originally unpainted',
   'large, open, semi-circular veranda with steps fully spans the north side, and is supported on round columns',
   'veranda is emphasized by a gabled, second floor balcony with an elliptical opening centered above it',
   'On both the northeast and northwest corners, square towers are set diagonally to the planes of the main block',
   'Both are capped with pyramidal roofs, visually supported by shingled columns engaged on each corner',
   'northeast tower houses a balcony on the second story with a circular opening; the northwest tower is slightly shorter, and has no openings',
   'two-story, gambrel-roofed massing dominates the east elevation',
   'eyebrow-like dormer projection covers recessed tripartite windows, each arranged 9over-1',
   'south facade by contrast is now simply planar; an expansive wall surface capped by a gently sloping gable'],
 'gaps': [
   'Overture match is provisional/low confidence and footprint is a plain rectangle; tower/veranda/gambrel placement within it is from text+photos, not footprint detail.',
   'Overture ML height 4.73 m not used as eave; heights inferred from 14-ft/10-ft ceilings and photo proportions.',
   'Garage (second contributing building) not modeled; single-building footprint only.',
   'Stained glass rendered as flat dark accent; shingle hue from B/W tonal value (originally unpainted).',
   'West/south secondary window positions approximate where text gives counts without locations.'],
}

def tower(B, cu, cv, top_eave, peak, circular_faces):
    # diagonal square tower: box rotated 45 deg, pyramidal cap, corner columns
    B.box(cu, cv, top_eave/2, 3.0, 3.0, top_eave, 'wall', yaw=math.pi/4)
    B.pyramid(cu, cv, 3.55, 3.55, top_eave, peak, 'roof', yaw=math.pi/4)
    for su, sv in [(-1,-1), (1,-1), (1,1), (-1,1)]:
        # corners of rotated square
        x = cu + (su*1.5)*math.cos(math.pi/4) - (sv*1.5)*math.sin(math.pi/4)
        y = cv + (su*1.5)*math.sin(math.pi/4) + (sv*1.5)*math.cos(math.pi/4)
        B.column(x, y, 2.9, top_eave, 0.2, 'wall', seg=8)
    # faces: NE, NW, SE, SW diagonal planes through corner points
    c = [(cu+2.12, cv), (cu, cv+2.12), (cu-2.12, cv), (cu, cv-2.12)]
    faces = {'NE': (c[1], c[0]), 'NW': (c[2], c[1]), 'SW': (c[3], c[2]), 'SE': (c[0], c[3])}
    for name, (a, b) in faces.items():
        if name in circular_faces:
            B.disc(a, b, 0.5, 1.55, 5.55, 'accent', 0.09, ring=True, ref=(cu, cv))
            B.rect_win(a, b, 0.5, 1.15, 1.5, 3.1, cols=1, ref=(cu, cv))  # square fixed + transom
            B.rect_win(a, b, 0.5, 1.15, 3.18, 3.62, cols=2, ref=(cu, cv))

def build():
    pts = footprint_world(GERS)  # 14.2 x 13.7 rectangle, roots extents
    B = Builder()
    # main block + flared shingle skirt over foundation
    B.rect_block(-5.7, 5.7, -6.6, 4.7, 0.0, EAVE, 'wall')
    B.box(0, -0.95, 0.4, 11.9, 11.8, 0.8, 'wall')
    # central N-S gable roof + south gable wall + north balcony gable
    # main roof: west slope full; east slope only N/S of gambrel mass
    B.roof_quad((-6.0, -6.85, EAVE), (-6.0, 4.95, EAVE), (0.0, 4.95, RIDGE), (0.0, -6.85, RIDGE))
    for v0, v1 in [(-6.85, -5.4), (2.4, 4.95)]:
        B.roof_quad((0.0, v0, RIDGE), (0.0, v1, RIDGE), (6.0, v1, EAVE), (6.0, v0, EAVE))
    B.gable_wall((-5.7, -6.6), (5.7, -6.6), EAVE, RIDGE)
    B.gable_wall((-2.25, 4.7), (2.25, 4.7), EAVE, RIDGE)
    # east gambrel mass: profile wall at east, roof planes westward
    east = ((6.85, -5.5), (6.85, 2.5))
    B.wall(east[0], east[1], 0.0, EAVE, 'wall', 0.0, ref=(0, 0))
    B.wall((5.7, 2.5), (6.85, 2.5), 0.0, EAVE, 'wall', 0.0, ref=(0, 0))
    B.wall((6.85, -5.5), (5.7, -5.5), 0.0, EAVE, 'wall', 0.0, ref=(0, 0))
    # gambrel profile (gable end) as stacked quads/triangles at x=6.85
    prof = [(-5.5, EAVE), (-4.1, 8.55), (-1.5, 9.35), (1.1, 8.55), (2.5, EAVE)]
    for i in range(len(prof)-1):
        (v0, h0), (v1, h1) = prof[i], prof[i+1]
        B.roof_quad((6.85, v0, EAVE), (6.85, v1, EAVE), (6.85, v1, h1), (6.85, v0, h0), 'wall')
        B.roof_quad((3.2, v0, h0), (6.84, v0, h0), (6.84, v1, h1), (3.2, v1, h1), 'roof')
    # eyebrow dormer + tripartite windows, east second story
    B.rect_win(east[0], east[1], 0.5, 2.0, 4.55, 5.85, cols=3, rows=2)
    B.disc(east[0], east[1], 0.5, 2.55, 5.92, 'wall', 0.14, ref=(0, 0), squash=0.26)
    B.rect_win(east[0], east[1], 0.42, 0.9, 1.6, 3.3, rows=2)
    B.rect_win(east[0], east[1], 0.58, 0.9, 1.6, 3.3, rows=2)
    # towers NE (taller, circular) / NW (shorter, plain)
    tower(B, 5.55, 4.85, 7.55, TOWER, circular_faces=('NE', 'NW'))
    tower(B, -5.55, 4.85, 7.15, 9.75, circular_faces=())
    # NW tower first-story square window on NW face only
    a, b = (-5.55-2.12, 4.85), (-5.55, 4.85+2.12)
    B.rect_win(a, b, 0.5, 1.15, 1.5, 3.1, ref=(-5.55, 4.85))
    # semicircular veranda across north
    cx, cy, r = 0.0, 4.55, 4.9
    seg = 14
    arc = [(cx + r*math.cos(math.pi*i/seg), cy + r*math.sin(math.pi*i/seg))
           for i in range(seg+1)]  # east -> north -> west
    for i in range(seg):
        a, b = arc[i], arc[i+1]
        B.wall(a, b, 0.0, 0.72, 'wall', 0.0, ref=(cx, cy))       # deck skirt/base
        B.roof_tri((cx, cy, 0.73), (a[0], a[1], 0.73), (b[0], b[1], 0.73), 'wall')  # deck floor
        B.wall(a, b, 3.55, 4.02, 'wall', 0.06, ref=(cx, cy))     # entablature band
        B.roof_quad((a[0], a[1], 4.02), (b[0], b[1], 4.02),
                    (cx+(b[0]-cx)*0.55, cy+(b[1]-cy)*0.55, 4.14),
                    (cx+(a[0]-cx)*0.55, cy+(a[1]-cy)*0.55, 4.14), 'roof')
    for i in range(0, seg+1, 2):
        px, py = arc[i]
        B.column(px, py, 0.72, 3.55, 0.13, 'wall', seg=8)
        B.box(px, py, 0.55, 0.5, 0.5, 0.75, 'trim')              # granite pier/base
    B.steps((cx-1.1, cy+r), (cx+1.1, cy+r), 0.5, 2.2, 0.72, ref=(cx, cy), nsteps=4)
    # north front: door, 9/1 windows, oval west, balcony arch + tripartite
    north = ((-5.7, 4.7), (5.7, 4.7))
    B.door(north[0], north[1], 0.5, 1.15, 0.72, 3.05)
    B.rect_win(north[0], north[1], 0.36, 0.95, 1.55, 3.25, cols=3, rows=2)
    B.rect_win(north[0], north[1], 0.64, 0.95, 1.55, 3.25, cols=3, rows=2)
    B.disc(north[0], north[1], 0.17, 0.75, 2.45, 'accent', 0.09, ring=True, squash=1.35)
    # elliptical balcony opening (dark recess) + tripartite + 4-pane above
    B.arch_win(north[0], north[1], 0.5, 2.85, 4.25, 7.75, trim=False, mullion=False)
    B.rect_win(north[0], north[1], 0.5, 2.3, 4.45, 5.75, trim=False, cols=3, rows=1)
    B.rect_win(north[0], north[1], 0.5, 0.95, 6.55, 7.65, trim=False, cols=2, rows=1)
    B.disc(north[0], north[1], 0.5, 3.9, 4.18, 'wall', 0.22, squash=0.30)  # curved balcony front
    # south planar gable elevation
    south = ((5.7, -6.6), (-5.7, -6.6))
    B.rect_win(south[0], south[1], 0.44, 0.9, 4.7, 6.15, rows=2)
    B.rect_win(south[0], south[1], 0.56, 0.9, 4.7, 6.15, rows=2)
    B.door(south[0], south[1], 0.62, 1.0, 0.25, 2.45)
    B.rect_win(south[0], south[1], 0.78, 0.95, 1.5, 3.15, rows=2)
    B.rect_win(south[0], south[1], 0.34, 0.95, 1.5, 3.15, rows=2)   # floral stained upper
    B.door(south[0], south[1], 0.10, 0.95, 0.25, 2.4)
    B.rect_win(south[0], south[1], 0.20, 0.8, 1.6, 2.9, rows=2)
    # west elevation: shed dormer, stone chimney, oval + fixed windows
    west = ((-5.7, 4.7), (-5.7, -6.6))
    B.rect_win(west[0], west[1], 0.30, 0.9, 1.6, 3.25, rows=2)
    B.disc(west[0], west[1], 0.52, 0.7, 2.4, 'accent', 0.09, ring=True, squash=1.35)
    B.rect_win(west[0], west[1], 0.72, 1.5, 1.85, 3.0, cols=2)
    B.box(-4.55, -2.3, 7.8, 1.7, 2.4, 1.05, 'wall')             # shed dormer body
    B.roof_quad((-5.55, -3.65, 8.42), (-5.55, -0.95, 8.42), (-3.6, -0.95, 8.95), (-3.6, -3.65, 8.95))
    B.rect_win((-5.42, -3.4), (-5.42, -1.2), 0.5, 1.6, 7.4, 8.18, cols=2, ref=(0, -2.3))
    B.chimney(-2.6, -3.4, 10.15, 0.75, 0.75, base=7.6)           # stone chimney
    return B

def main():
    finish(REF, 'Kemna, Herman, House', GERS, build(),
           [0.43, 0.37, 0.31, 1], [0.29, 0.25, 0.21, 1], [0.16, 0.26, 0.28, 1],
           EAVE, TOWER,
           'Manual model from nomination Section 7 + photos; Overture rectangle footprint/GERS roots extents (match provisional), ML height 4.73 m not an eave so eave 6.7 m / ridge 9.6 m / NE tower 10.2 m inferred from ceilings+photo proportions.',
           REVIEW)

if __name__ == '__main__':
    main()
