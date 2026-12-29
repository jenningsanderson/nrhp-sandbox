#!/usr/bin/env python3
"""MANUAL bespoke model: First Presbyterian Church of Whitefish (04001085).

Built by hand from nomination Section 7 + Photos PDF pp.1,3,5 (viewed),
NOT the generic generator. Overture/OSM footprint roots it; heights:
nave parapet 7.75m (Overture), tower ~10.1m (photo ratio ~1.3x nave;
castellation removed, flat parapet). Plan coords: x=east, y=north (m,
centroid origin); glTF [x, height, -y].
Evidence: massive 1-story light/yellow brick, flat parapetted roof,
15ft daylight basement, concrete below watertable, corbelled blind-arch
cornice, recessed square NW tower w/ paired doors N+W beneath paired
arched windows, large circular floral window above each entry, west
front 3 tall arched openings + 4 concrete shields, north nave mirrors
west (3), sanctuary 1 shorter arched N+S, 1982 addition: 7 tall narrow
arched N recessed bay, 2 arched N east bay, east 3 arched + 1 circular,
south addition basement windows only. Each main opening = pair of arched
lights + small circular light between arch heads, concrete hoodmold.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import io, json, math, shutil, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
from PIL import Image, ImageDraw

ROOT = _REPO
REF, GERS = "04001085", "995c5d60-f733-4b3b-86a6-7f1177335d53"
NAVE_H, TOWER_H, SANC_H, ADD_H = 7.75, 10.1, 7.15, 7.3
WATER = 2.25  # watertable / basement top (photo proportion)

def plain_brick(color):
    img = Image.new("RGB", (128, 128), tuple(int(c*255) for c in color[:3]))
    d = ImageDraw.Draw(img)
    for y in range(0, 128, 10):
        d.line([(0, y), (128, y)], fill=(120, 100, 78), width=1)
    for row, y in enumerate(range(0, 128, 10)):
        for x in range((row % 2) * 16, 128, 32):
            d.line([(x, y), (x, y+10)], fill=(130, 110, 86), width=1)
    buf = io.BytesIO(); img.save(buf, "JPEG", quality=72); return buf.getvalue()
bm.facade_texture = plain_brick  # no baked generic window

def footprint():
    # 2026-12-29 redo: stdlib WKB polygon parse (shapely not installed in
    # this environment); same exterior ring + area centroid shapely gave.
    import struct
    cache = json.loads((ROOT/".cache-nrhp-match/overture-montana.json").read_text())
    b = [x for x in cache["buildings"] if x["id"] == GERS][0]
    raw = bytes.fromhex(b["geometry_wkb_hex"])
    endian = "<" if raw[0] == 1 else ">"
    gtype = struct.unpack_from(endian + "I", raw, 1)[0] % 1000
    off = 5
    if gtype == 6:  # MultiPolygon: first polygon
        off += 4 + 5
    elif gtype != 3:
        raise ValueError(f"04001085 footprint WKB type {gtype}, expected Polygon")
    nrings = struct.unpack_from(endian + "I", raw, off)[0]; off += 4
    rings = []
    for _ in range(nrings):
        n = struct.unpack_from(endian + "I", raw, off)[0]; off += 4
        rings.append([struct.unpack_from(endian + "dd", raw, off + i * 16)
                      for i in range(n)])
        off += n * 16
    ring = rings[0][:-1]  # exterior, drop closing point
    # polygon area centroid (shapely .centroid equivalent for a simple ring)
    a2 = cx = cy = 0.0
    for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
        cross = x1 * y2 - x2 * y1
        a2 += cross; cx += (x1 + x2) * cross; cy += (y1 + y2) * cross
    lon0, lat0 = cx / (3 * a2), cy / (3 * a2)
    pts = [[(lon-lon0)*111320*math.cos(math.radians(lat0)), (lat-lat0)*110540]
           for lon, lat in ring]
    return pts

def P(p, h): return [p[0], h, -p[1]]

class Builder:
    def __init__(self, pts):
        self.g = bm.Geometry(); self.pts = pts
        cx = sum(p[0] for p in pts)/len(pts); cy = sum(p[1] for p in pts)/len(pts)
        self.c = (cx, cy)
    def outward(self, a, b):
        dx, dy = b[0]-a[0], b[1]-a[1]; L = math.hypot(dx, dy)
        n = [dy/L, -dx/L]; mid = [(a[0]+b[0])/2, (a[1]+b[1])/2]
        if (mid[0]-self.c[0])*n[0] + (mid[1]-self.c[1])*n[1] < 0: n = [-n[0], -n[1]]
        return n, L
    def wall(self, a, b, h, mat="wall", h0=0.0, off=0.0):
        n, L = self.outward(a, b)
        a2 = [a[0]+n[0]*off, a[1]+n[1]*off]; b2 = [b[0]+n[0]*off, b[1]+n[1]*off]
        self.g.quad(mat, P(a2, h0), P(b2, h0), P(b2, h), P(a2, h),
                    u=max(0.5, L/2.2), v=max(0.4, (h-h0)/2.2),
                    normal=[n[0], 0, -n[1]])
    def strip(self, a, b, h0, h1, mat, off):
        self.wall(a, b, h1, mat, h0, off)
    def face_pt(self, a, b, t, h, off=0.07):
        n, _ = self.outward(a, b)
        return [a[0]+(b[0]-a[0])*t + n[0]*off, h, -(a[1]+(b[1]-a[1])*t + n[1]*off)], n
    def poly_on_face(self, a, b, t_center, width_m, outline, mat, off=0.07):
        """outline: list of (u_frac_of_width, height) CCW-ish; fan triangulate."""
        n, L = self.outward(a, b)
        d = [(b[0]-a[0])/L, (b[1]-a[1])/L]
        cx = a[0]+(b[0]-a[0])*t_center + n[0]*off
        cy = a[1]+(b[1]-a[1])*t_center + n[1]*off
        pts3 = [[cx + d[0]*u*width_m, h, -(cy + d[1]*u*width_m)] for u, h in outline]
        cen = [sum(p[0] for p in pts3)/len(pts3), sum(p[1] for p in pts3)/len(pts3),
               sum(p[2] for p in pts3)/len(pts3)]
        for i in range(len(pts3)):
            self.g.triangle(mat, cen, pts3[i], pts3[(i+1) % len(pts3)],
                            normal=[n[0], 0, -n[1]])
    def arch(self, a, b, t, w, h0, h1, mat="accent", trim=True, paired=True):
        """Tall arched opening: paired lights + small circle + hoodmold."""
        def outline(wid, hh0, hh1):
            r = wid/2; spring = hh1 - r; o = [(-0.5, hh0), (0.5, hh0), (0.5, spring)]
            for i in range(1, 9):
                ang = math.pi*i/8
                o.append((0.5*math.cos(ang), spring + r*math.sin(ang)))
            o.append((-0.5, spring)); return o
        if trim:
            self.poly_on_face(a, b, t, w+0.34, outline(w+0.34, h0-0.06, h1+0.17), "trim", 0.055)
        self.poly_on_face(a, b, t, w, outline(w, h0, h1), mat, 0.075)
        if not paired:
            self.poly_on_face(a, b, t, w+0.3, [(-0.5, h0-0.16), (0.5, h0-0.16), (0.5, h0-0.02), (-0.5, h0-0.02)], "trim", 0.09)
            return
        # mullion + small circular light between arch heads
        n, L = self.outward(a, b)
        self.poly_on_face(a, b, t, 0.12, [(-0.5, h0), (0.5, h0), (0.5, h1-w*0.28), (-0.5, h1-w*0.28)], "trim", 0.09)
        self.disc(a, b, t, w*0.34, h1-w*0.30, "trim", 0.09)
        self.disc(a, b, t, w*0.26, h1-w*0.30, mat, 0.105)
        # concrete sill
        self.poly_on_face(a, b, t, w+0.3, [(-0.5, h0-0.16), (0.5, h0-0.16), (0.5, h0-0.02), (-0.5, h0-0.02)], "trim", 0.09)
    def disc(self, a, b, t, diam, h_center, mat="accent", off=0.08, ring=False, seg=16):
        if ring: self.disc(a, b, t, diam+0.36, h_center, "trim", off-0.02)
        o = [(0.5*math.cos(2*math.pi*i/seg), h_center + diam/2*math.sin(2*math.pi*i/seg)) for i in range(seg)]
        self.poly_on_face(a, b, t, diam, o, mat, off)
        if ring:  # floral spokes
            for k in range(4):
                ang = k*math.pi/4
                self.poly_on_face(a, b, t, diam*0.92,
                    [(-0.5*math.cos(ang), h_center-diam*0.46*math.sin(ang)),
                     (0.5*math.cos(ang), h_center+diam*0.46*math.sin(ang)),
                     (0.5*math.cos(ang), h_center+diam*0.46*math.sin(ang)+0.07),
                     (-0.5*math.cos(ang), h_center-diam*0.46*math.sin(ang)+0.07)], "trim", off+0.02)
    def rect_win(self, a, b, t, w, h0, h1, mat="accent"):
        self.poly_on_face(a, b, t, w+0.18, [(-0.5, h0-0.05), (0.5, h0-0.05), (0.5, h1+0.05), (-0.5, h1+0.05)], "trim", 0.055)
        self.poly_on_face(a, b, t, w, [(-0.5, h0), (0.5, h0), (0.5, h1), (-0.5, h1)], mat, 0.075)
        self.poly_on_face(a, b, t, 0.09, [(-0.5, h0), (0.5, h0), (0.5, h1), (-0.5, h1)], "trim", 0.09)
    def door_pair(self, a, b, t, w=1.9, h0=1.05, h1=3.15):
        # arched transom window above paired paneled doors (photo p.1)
        self.arch(a, b, t, w, h1, h1+1.75)
        self.poly_on_face(a, b, t, w, [(-0.5, h0), (0.5, h0), (0.5, h1), (-0.5, h1)], "accent", 0.075)
        self.poly_on_face(a, b, t, 0.1, [(-0.5, h0), (0.5, h0), (0.5, h1), (-0.5, h1)], "trim", 0.09)
        for s in (-0.25, 0.25):
            n, L = self.outward(a, b)
            self.poly_on_face(a, b, t + s*w/L, w*0.36,
                [(-0.5, h0+0.25), (0.5, h0+0.25), (0.5, h1-0.3), (-0.5, h1-0.3)], "trim", 0.085)
            self.poly_on_face(a, b, t + s*w/L, w*0.28,
                [(-0.5, h0+0.38), (0.5, h0+0.38), (0.5, h1-0.43), (-0.5, h1-0.43)], "accent", 0.095)
    def steps(self, a, b, t, w=2.25, top=1.05):
        n, L = self.outward(a, b)
        cx = a[0]+(b[0]-a[0])*t; cy = a[1]+(b[1]-a[1])*t
        yaw = math.atan2(-(b[1]-a[1])/L, (b[0]-a[0])/L)
        for i in range(5):
            hh = top*(5-i)/5; off = 0.35 + i*0.34
            self.g.box("trim", [cx+n[0]*off, hh/2, -(cy+n[1]*off)], [w, hh, 0.36], yaw=yaw)
    def cornice(self, a, b, h):
        """Corbelled blind-arch band + parapet cap along an edge."""
        self.strip(a, b, h-0.85, h-0.18, "wall", 0.16)
        n, L = self.outward(a, b)
        count = max(2, int(L/0.85))
        for i in range(count):
            t = (i+0.5)/count
            self.disc(a, b, t, 0.34, h-0.52, "trim", 0.20, seg=8)
            self.poly_on_face(a, b, t, 0.34, [(-0.5, h-0.85), (0.5, h-0.85), (0.5, h-0.52), (-0.5, h-0.52)], "trim", 0.20)
        self.strip(a, b, h-0.18, h, "trim", 0.22)

def build():
    pts = footprint()
    B = Builder(pts); g = B.g
    # edge heights by index (see footprint printout in REVIEW.md)
    heights = [TOWER_H, NAVE_H, NAVE_H, SANC_H, ADD_H, ADD_H,
               ADD_H, ADD_H, SANC_H, NAVE_H, NAVE_H]
    # main walls: concrete basement below watertable, brick above
    for i in range(len(pts)):
        a, b = pts[i], pts[(i+1) % len(pts)]
        if i == 0: continue  # diagonal NW chamfer replaced by tower volume
        B.wall(a, b, WATER, "roof", 0.0, 0.03)
        B.strip(a, b, WATER-0.12, WATER+0.08, "trim", 0.10)  # watertable
        B.wall(a, b, heights[i], "wall", WATER, 0.0)
    # zoned flat roofs (nave / sanctuary / addition at own heights)
    for (x0,x1,y0,y1,h) in [(-19.5,-0.8,-7.7,9.5,NAVE_H),(-0.9,6.4,-7.6,7.5,SANC_H),
                            (6.3,17.8,-10.6,10.0,ADD_H)]:
        g.box("roof",[(x0+x1)/2,h-0.18,-(y0+y1)/2],[x1-x0,0.12,y1-y0])
    # cornices on original building edges
    for i in (1, 2, 8, 9, 10):
        B.cornice(pts[i], pts[(i+1) % len(pts)], heights[i])
    for i in (4, 5, 6):  # addition plain parapet cap
        B.strip(pts[i], pts[(i+1) % len(pts)], ADD_H-0.22, ADD_H, "trim", 0.14)

    # --- NW square tower: full-height volume proud of nave planes ---
    tx0, tx1, ty0, ty1 = -19.75, -14.85, 4.85, 9.62
    tcx, tcy = (tx0+tx1)/2, (ty0+ty1)/2
    g.box("roof", [tcx, WATER/2, -tcy], [tx1-tx0+0.06, WATER, ty1-ty0+0.06])
    g.box("wall", [tcx, (TOWER_H+WATER)/2, -tcy], [tx1-tx0, TOWER_H-WATER, ty1-ty0])
    # tower cornice + flat parapet (castellation removed)
    for a, b in [([tx0, ty1], [tx1, ty1]), ([tx1, ty1], [tx1, ty0]),
                 ([tx1, ty0], [tx0, ty0]), ([tx0, ty0], [tx0, ty1])]:
        B.cornice(a, b, TOWER_H)
    g.box("roof", [tcx, TOWER_H-0.12, -tcy], [tx1-tx0-0.3, 0.1, ty1-ty0-0.3])
    tN = ([tx0, ty1], [tx1, ty1]); tW = ([tx0, ty0], [tx0, ty1])
    for (a, b) in (tN, tW):
        B.disc(a, b, 0.5, 1.75, 7.75, "accent", 0.09, ring=True)  # circular floral window
        B.door_pair(a, b, 0.5)
        B.steps(a, b, 0.5)
    # third single door in recessed north wall east of tower
    B.arch([tx1, ty0], [tx1, ty1], 0.82, 0.95, 1.05, 3.35, paired=False)  # recess-wall door, tower east face

    # --- nave west front (edge1): 3 tall arched + shields + basement ---
    a, b = pts[1], pts[2]
    for t in (0.42, 0.64, 0.86):
        B.arch(a, b, t, 1.55, 2.75, 6.55)
        B.rect_win(a, b, t, 1.5, 0.75, 1.95)
    for t in (0.31, 0.53, 0.75, 0.96):
        B.disc(a, b, t, 0.55, 5.9, "trim", 0.07)
    # north nave (edge10): 3 arched mirroring west
    a, b = pts[10], pts[0]
    for t in (0.26, 0.50, 0.74):
        B.arch(a, b, t, 1.55, 2.75, 6.55)
        B.rect_win(a, b, t, 1.5, 0.75, 1.95)
    # south nave (edge2): same fenestration as north
    a, b = pts[2], pts[3]
    for t in (0.22, 0.47, 0.72):
        B.arch(a, b, t, 1.55, 2.75, 6.55)
        B.rect_win(a, b, t, 1.5, 0.75, 1.95)
    # sanctuary north/south shorter single arched (edges 8 west part, 3)
    B.arch(pts[8], pts[9], 0.88, 1.35, 2.9, 5.9)
    B.rect_win(pts[8], pts[9], 0.88, 1.4, 0.75, 1.95)
    B.arch(pts[3], pts[4], 0.5, 1.2, 2.9, 5.6)  # south step face approx
    # addition recessed north bay: 7 tall narrow arched (edge8 east part)
    a, b = pts[8], pts[9]
    for i in range(7):
        B.arch(a, b, 0.06 + i*0.11, 0.58, 3.15, 6.25, paired=False)
    # addition north east bay (edge6): 2 arched + basement casements
    a, b = pts[6], pts[7]
    for t in (0.30, 0.68):
        B.arch(a, b, t, 1.25, 2.9, 5.8)
        B.rect_win(a, b, t, 1.1, 0.8, 1.9)
    # east addition (edge5): 3 arched south 3/4 + circular at north
    a, b = pts[5], pts[6]
    for t in (0.22, 0.45, 0.68):
        B.arch(a, b, t, 1.25, 2.9, 5.8)
        B.rect_win(a, b, t, 1.1, 0.8, 1.9)
    B.disc(a, b, 0.90, 1.7, 5.2, "accent", 0.09, ring=True)
    # south addition (edge4): basement windows only + doors west side
    a, b = pts[4], pts[5]
    for t in (0.35, 0.55, 0.75, 0.92):
        B.rect_win(a, b, t, 1.1, 0.8, 1.9)
    B.door_pair(a, b, 0.12, w=1.6, h0=2.3, h1=4.2)
    B.steps(a, b, 0.12, w=2.0, top=2.3)
    return B

def main():
    B = build()
    model = {"slug": REF, "name": "First Presbyterian Church of Whitefish",
             "nrhpRef": REF, "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.80, 0.69, 0.50, 1],   # light yellow brick (text)
             "roofColor": [0.63, 0.61, 0.57, 1],   # concrete basement/roof
             "accentColor": [0.22, 0.30, 0.36, 1], # dark art glass / doors
             "eaveHeightM": NAVE_H, "totalHeightM": TOWER_H,
             "heightNote": "Manual model from nomination text+photos; nave parapet Overture height 7.75m, tower 10.1m by photo ratio (~1.3x), flat parapet, castellation removed."}
    bm.OUT = ROOT/"public/models/montana"
    result = bm.write_gltf(model, B.g, b"")
    print(result)
    # manifest update (legacy paths; skipped if absent in restructured repo)
    mpath = ROOT/"public/models/montana/manifest.json"
    if not mpath.exists():
        print("legacy manifest/packet absent; model written to public/models/montana")
        return
    man = json.loads(mpath.read_text())
    for m in man["models"]:
        if m["nrhpRef"] == REF:
            m.update({"bytes": result["bytes"], "triangles": result["triangles"],
                      "eaveHeightM": NAVE_H, "totalHeightM": TOWER_H,
                      "heightNote": model["heightNote"],
                      "applied": {"manual": True, "method": "manual-bespoke",
                                  "script": "models/montana/flathead/04001085/sculpt.py",
                                  "review": "public/data/nrhp-enrich/manual-review/04001085-REVIEW.md"}})
            m["provenance"]["method"] = "MANUAL bespoke modeling from NRHP nomination Section 7 + Photos PDF viewed, render-vs-photo review loop; Overture footprint/GERS roots it. No generic generator, no photo textures."
            m["conflicts"] = [c for c in m.get("conflicts", []) if c["type"] != "stories-vs-height"]
            entry = m
    mpath.write_text(json.dumps(man, indent=1))
    # by-gers packet
    packet = ROOT/"public/models/by-gers"/GERS
    shutil.copy(ROOT/"public/models/montana"/f"{REF}.gltf", packet/"model.gltf")
    meta = json.loads((packet/"metadata.json").read_text())
    meta["model"] = entry
    meta["manualModeling"] = {"manual": True, "script": "models/montana/flathead/04001085/sculpt.py",
        "sourcesViewed": [".cache-nrhp-text/04001085.txt Section 7",
                          ".cache-nrhp-photos/04001085.pdf pp.1,3,5"],
        "review": "public/data/nrhp-enrich/manual-review/04001085-REVIEW.md"}
    (packet/"metadata.json").write_text(json.dumps(meta, indent=1))
    print("manifest+packet updated")

if __name__ == "__main__":
    main()
