#!/usr/bin/env python3
"""MANUAL bespoke model: Appleton House No. 9 (95001264), 1999 Euclid
Ave., Helena. Built by hand from nomination Section 7 + Photos PDF
pp.1,3,5,7 zoomed (all 8 pp. contact-sheet viewed), NOT the generic
generator. Overture/OSM footprint (w835174947) is a rotated rectangle
10.0x15.6 m: local u=across front (NW->NE), v=depth front(-7.81) to
rear(+7.81); faces north on Euclid. Queen Anne/Shingle, 2.5 stories:
unpainted red-orange brick first floor with cut-stone trim, staggered-
butt wood shingles upper (light in photos), steep gable across central
core (ridge across, slopes front/back, gable ends east/west), lower
cross gable to rear. Primary facade: two-story octagonal bay rising
to conical peak, parlor bay windows, second-floor balcony enframed by
bay (later glass-enclosed), cap above roof slope; wooden porch with
lattice work + bentwood arched openings wraps northwest corner,
central pediment with scrollwork. East: low-relief gabled masses,
narrow two-story stair bay with ornamental multipane/rounded-arch
windows, paired rear windows with stone lintels. West: low-relief bay
octagonal base/square above, paired windows all levels, rear clapboard
room addition under roofline + small dormer. South rear: cross-gable
end, exterior chimney offset west, plain 1/1 windows, rear entrance
with steps, shed-roof clapboard entry. Appendix Design No.521 story
heights (first 9.5 ft, second 8.5 ft, attic 8.5 ft) support eave
~6.0 m / ridge 9.2 m; Overture ML height 5.09 m is near eave, generic
total 7.34 m too low for steep gable (labeled inference).
Two-tone walls: wall texture brick below / shingle above, UV-banded.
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

REF, GERS = '95001264', '8408b94a-c28c-47ba-ae8c-987bad422fa6'
EAVE, RIDGE = 6.0, 9.2
# wall texture v: 0..0.52 brick (bottom), 0.52..1 light shingle (top);
# note JPEG v=0 is image top in glTF UV, so draw shingle at top.
def _brick_shingle(d, color):
    d.rectangle([0, 0, 256, 123], fill=(216, 208, 192))          # shingle upper
    for y in range(0, 123, 16):
        d.line([(0, y), (256, y)], fill=(168, 158, 140), width=2)
    for row, y in enumerate(range(0, 123, 16)):
        for x in range((row % 2) * 16, 256, 32):
            d.line([(x, y), (x, y+16)], fill=(180, 170, 152), width=1)
    d.rectangle([0, 123, 256, 256], fill=(158, 82, 58))          # red-orange brick
    for y in range(123, 256, 14):
        d.line([(0, y), (256, y)], fill=(196, 170, 150), width=2)
    for row, y in enumerate(range(123, 256, 14)):
        for x in range((row % 2) * 20, 256, 40):
            d.line([(x, y), (x, y+14)], fill=(188, 158, 138), width=1)
bm.facade_texture = texture(_brick_shingle)
LOWER, UPPER = (0.52, 1.0), (0.0, 0.48)  # glTF v=0 is image top: brick drawn at image bottom

REVIEW = {
 'iterations': 2,
 'photoPagesViewed': list(range(1, 9)),
 'photoPagesZoomed': [1, 3, 5, 7],
 'renders': ['public/data/nrhp-enrich/manual-review/95001264-render1.png',
   'public/data/nrhp-enrich/manual-review/95001264-render2.png',
   'public/data/nrhp-enrich/manual-review/95001264-render2-east.png'],
 'evidenceQuotes': [
   'two and a half story residence constructed in Queen Anne style',
   'brick masonry on the first floor with wood frame construction on the upper level',
   'Unpainted red-orange brick composes the first floor exterior, while the upper level is finished with staggered-butt wood shingles',
   'roof is a fairly steep gable across the central core, with a lower cross gable projecting to the rear',
   'primary facade features a two story octagonal bay, rising to a conical peak',
   'on the second floor, the bay enframes a balcony, while the cap projects above the slope of the roof',
   'wooden porch heavily trimmed with lattice work and bentwood openings enriches this facade and wraps the northwest corner',
   'central pediment with floral scrollwork crowns the porch',
   'east side is accented by low-relief, gabled masses including a narrow two-story bay at the stairwell',
   'west side, a similar low relief bay projects. This bay is octagonal at the base, and square above',
   'south (rear) elevation completes the projecting rear gable'],
 'gaps': [
   'Overture ML height 5.09 m near eave; eave 6.0 m / ridge 9.2 m inferred from Design No.521 story heights in nomination appendix + photo proportions.',
   'Footprint is a plain rotated rectangle; octagonal bay/porch/side bays placed from text+photos, porch proud of footprint.',
   'Balcony modeled glass-enclosed as in photos/text integrity note, not original open form.',
   'Lattice/scrollwork simplified to frieze band + arched openings; art glass flat accent.',
   'Rear garage/shop (non-contributing) not modeled.'],
}

def two_tone_block(B, u0, u1, v0, v1, h_mid=3.05, h_top=EAVE):
    c = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]; ref = ((u0+u1)/2, (v0+v1)/2)
    for i in range(4):
        B.wall(c[i], c[(i+1) % 4], 0.0, h_mid, 'wall', 0.0, ref, LOWER)
        B.wall(c[i], c[(i+1) % 4], h_mid, h_top, 'wall', 0.0, ref, UPPER)
        B.wall(c[i], c[(i+1) % 4], h_mid-0.09, h_mid+0.09, 'trim', 0.07, ref)

def build():
    pts = footprint_world(GERS)
    # u across front: NW corner pts[3] -> NE corner pts[2]; v depth to rear
    dx, dy = pts[2][0]-pts[3][0], pts[2][1]-pts[3][1]
    L = math.hypot(dx, dy); bu = (dx/L, dy/L); bv = (bu[1], -bu[0])
    # bv should point rear (south-ish): check sign vs rear corner pts[0]
    if bv[1] > 0:
        bv = (-bv[0], -bv[1])
    B = Builder(bu, bv)
    # main core + rear cross-gable block (two-tone)
    two_tone_block(B, -4.6, 4.6, -7.81, 3.4)
    two_tone_block(B, -3.85, 3.85, 3.4, 7.81, h_top=5.55)
    # main steep gable: ridge across at v=-2.1, slopes front/back
    B.roof_quad((-4.95, -8.15, EAVE), (4.95, -8.15, EAVE), (4.95, -2.1, RIDGE), (-4.95, -2.1, RIDGE))
    B.roof_quad((-4.95, -2.1, RIDGE), (4.95, -2.1, RIDGE), (4.95, 3.75, EAVE), (-4.95, 3.75, EAVE))
    B.gable_wall((4.6, -7.81), (4.6, 3.4), EAVE, RIDGE, uv_v=UPPER)   # east gable end
    B.gable_wall((-4.6, 3.4), (-4.6, -7.81), EAVE, RIDGE, uv_v=UPPER)  # west gable end
    # rear cross gable: ridge along v at u=0
    B.gable_roof_ns(-4.15, 4.15, 2.6, 8.1, 5.55, 8.35, ridge_u=0.0)
    B.gable_wall((-3.85, 7.81), (3.85, 7.81), 5.55, 8.35, uv_v=UPPER)
    B.chimney(-1.9, 7.55, 9.35, 0.65, 0.65, mat='roof', base=5.0)  # rear chimney offset west
    B.chimney(2.9, -2.1, 10.0, 0.6, 0.6, mat='roof', base=8.2)     # ridge chimney (photo p.1)

    # --- octagonal front bay (west of centre), conical cap
    cu, cv, r = -0.85, -7.95, 1.95
    seg = 8; phase = math.pi/8
    ring = [(cu + r*math.cos(phase+2*math.pi*i/seg),
             cv + r*math.sin(phase+2*math.pi*i/seg)) for i in range(seg)]
    for i in range(seg):
        a, b = ring[i], ring[(i+1) % seg]
        if b[1] > -6.4 and a[1] > -6.4:
            continue  # rear faces inside house
        B.wall(a, b, 0.0, 3.05, 'roof', 0.0, ref=(cu, cv))   # brick lower (roof mat = brick tone)
        B.wall(a, b, 3.05, 6.55, 'trim', 0.0, ref=(cu, cv))  # shingle upper / enclosed balcony
        mid_v = (a[1]+b[1])/2
        if mid_v < -8.55:  # front-facing facets get windows
            B.rect_win(a, b, 0.5, 0.95, 1.25, 2.75, cols=2, ref=(cu, cv))
            B.rect_win(a, b, 0.5, 0.95, 3.75, 5.55, cols=2, ref=(cu, cv))
    B.box(cu, cv, 6.72, 3.3, 3.3, 0.34, 'trim', yaw=math.pi/8)  # frieze band
    B.rect_win((cu-0.85, cv-1.86), (cu+0.85, cv-1.86), 0.5, 1.25, 6.58, 6.86,
               trim=False, cols=3, ref=(cu, cv))
    B.cone(cu, cv, 2.05, 6.9, 9.3, 'roof', seg=8, phase=phase)   # conical peak
    # --- porch across front, wrapping NW corner; lattice + bentwood arches
    B.box(0.0, -8.85, 0.42, 10.1, 2.15, 0.5, 'trim')              # deck
    for px in (-4.85, -2.9, 1.15, 3.1, 4.85):
        B.column(px, -9.72, 0.67, 3.15, 0.11, 'trim', seg=8)
    B.box(0.0, -8.85, 3.42, 10.35, 2.4, 0.24, 'roof')             # porch roof
    B.wall((-5.05, -9.85), (5.05, -9.85), 2.78, 3.32, 'trim', 0.0, ref=(0, -7))
    for t in (0.14, 0.5, 0.86):  # bentwood arch openings in frieze
        B.arch_win((-5.05, -9.85), (5.05, -9.85), t, 1.45, 2.68, 3.3,
                   mat='accent', trim=False, mullion=False, ref=(0, -7))
    B.gable_wall((-1.15, -9.95), (1.15, -9.95), 3.54, 4.35, mat='trim')  # central pediment
    B.disc((-1.15, -9.95), (1.15, -9.95), 0.5, 0.5, 3.85, 'accent', 0.08, ref=(0, -7))
    # porch wrap west side
    B.box(-5.15, -7.4, 0.42, 1.15, 3.2, 0.5, 'trim')
    B.box(-5.15, -7.4, 3.42, 1.35, 3.4, 0.24, 'roof')
    for py in (-8.85, -7.4, -5.95):
        B.column(-5.62, py, 0.67, 3.15, 0.11, 'trim', seg=8)
    B.steps((3.4, -9.9), (4.9, -9.9), 0.5, 1.4, 0.67, ref=(0, -7), nsteps=3)
    # front wall openings behind porch
    front = ((-4.6, -7.81), (4.6, -7.81))
    B.door(front[0], front[1], 0.82, 1.0, 0.67, 2.85, ref=(0, 0), lights=2)
    B.rect_win(front[0], front[1], 0.66, 1.15, 1.3, 2.8, cols=2, ref=(0, 0))
    B.rect_win(front[0], front[1], 0.78, 1.5, 4.15, 5.15, cols=2, ref=(0, 0))
    B.rect_win(front[0], front[1], 0.12, 0.95, 4.0, 5.5, rows=2, ref=(0, 0))
    # --- east side: narrow stair bay + paired rear windows
    two_tone_block(B, 4.6, 5.35, -4.3, -2.2, h_top=5.2)
    B.gable_roof_ew(4.45, 5.55, -4.55, -1.95, 5.2, 6.15, ridge_v=-3.25)
    east_bay = ((5.35, -4.3), (5.35, -2.2))
    B.arch_win(east_bay[0], east_bay[1], 0.5, 0.85, 3.55, 4.95, ref=(0, -3))
    B.rect_win(east_bay[0], east_bay[1], 0.5, 0.85, 1.35, 2.7, cols=2, rows=2, ref=(0, -3))
    east = ((4.6, -7.81), (4.6, 3.4))
    for t, h0, h1 in [(0.18, 4.0, 5.5), (0.78, 1.35, 2.8), (0.78, 4.0, 5.5)]:
        B.rect_win(east[0], east[1], t, 1.35, h0, h1, cols=2, rows=2, ref=(0, 0))
    # --- west side: octagonal-base/square-above bay + rear addition
    two_tone_block(B, -5.35, -4.6, -1.15, 1.35, h_top=5.35)
    west_bay = ((-5.35, 1.35), (-5.35, -1.15))
    for h0, h1 in [(0.85, 2.2), (3.35, 4.85)]:
        B.rect_win(west_bay[0], west_bay[1], 0.5, 1.35, h0, h1, cols=2, rows=2, ref=(0, 0))
    west = ((-4.6, 3.4), (-4.6, -7.81))
    B.rect_win(west[0], west[1], 0.22, 1.3, 4.0, 5.5, cols=2, rows=2, ref=(0, 0))
    B.rect_block(-4.85, -3.2, 5.1, 7.81, 0.0, 2.75, 'trim')       # clapboard room addition
    B.roof_quad((-5.0, 4.95, 2.85), (-3.05, 4.95, 2.85), (-3.05, 7.95, 3.35), (-5.0, 7.95, 3.35))
    B.rect_win((-4.85, 7.0), (-4.85, 5.6), 0.5, 1.0, 1.15, 2.3, cols=2, ref=(-4, 6.4))
    B.box(-3.55, 5.6, 5.95, 1.15, 1.3, 0.95, 'trim')              # small dormer above
    B.pyramid(-3.55, 5.6, 1.45, 1.6, 6.42, 7.15, 'roof')
    # --- south rear: door, steps, plain windows
    rear = ((-3.85, 7.81), (3.85, 7.81))
    B.door(rear[0], rear[1], 0.78, 0.98, 0.35, 2.5, ref=(0, 0))
    B.steps(rear[0], rear[1], 0.78, 1.35, 0.35, ref=(0, 0), nsteps=2)
    B.rect_win(rear[0], rear[1], 0.3, 0.95, 1.35, 2.8, rows=2, ref=(0, 0))
    B.rect_win(rear[0], rear[1], 0.5, 0.95, 3.9, 5.3, rows=2, ref=(0, 0))
    B.rect_win(rear[0], rear[1], 0.82, 0.95, 3.9, 5.3, rows=2, ref=(0, 0))
    return B

def main():
    finish(REF, 'Appleton House No. 9', GERS, build(),
           [0.72, 0.55, 0.45, 1], [0.35, 0.27, 0.23, 1], [0.18, 0.26, 0.30, 1],
           EAVE, RIDGE,
           'Manual model from nomination Section 7 + photos; Overture footprint/GERS roots it, ML height 5.09 m near eave, eave 6.0 m / ridge 9.2 m from appendix story heights+photo proportions.',
           REVIEW)

if __name__ == '__main__':
    main()
