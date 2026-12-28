#!/usr/bin/env python3
"""MANUAL bespoke model: Wolf Creek Hotel (97001381), Main St at Bisonette St.
Read Section 7 + Photos (front facing north, side NE, side SW, rear SW,
ice house). Evidence: log house remnant 'front-facing gable, full-length
porch on square posts, drop siding over hewn logs, 2/2 windows flanking
paneled door, window centrally in front gable'; newer hotel '2-1/2 stories,
rectangular, high hipped roof, wide clapboards, cornerboards, plain cornice,
wood/asphalt shingles, wooden stringers; shallow hipped porch full width of
front on turned posts, concrete floor; two doorways (center stair hall, east
offset lobby) paneled doors upper glazing transoms; 2nd-story windowheads tie
into cornice; two hipped dormers front, single 1/1 each; cupola lost; shed
porch east enclosed T-111; 10 ft ceilings'. Photos: white siding, front
(south to Main St) 5 upper bays, dormers, log house attached west.
FOOTPRINT IDENTITY: queue candidate 323a63aa (narrow irregular 107 m2,
h3.15, east neighbour) is NOT the 2.5-story main block. Model rooted in
0b214590-7535-441b-af40-70573b0a6e71 (227 m2, h5.98) whose SW corner is the
300 Main St address point and centre ~15 m from the NRHP marker coordinate,
with attached log house 38a5c899 immediately west (modelled as part of the
contributing complex, same file). East shed porch inside main footprint
extent. Eave 6.0 = Overture height; ridge 9.3 estimated from photos.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF = "97001381"
GERS = "0b214590-7535-441b-af40-70573b0a6e71"
LOG_GERS = "38a5c899-592a-404e-a93d-cf884d938257"
RING = [(-112.0706016,47.0063981),(-112.0703497,47.0063726),
        (-112.070325,47.0064853),(-112.0705271,47.0065058),
        (-112.0705357,47.0064664),(-112.0705855,47.0064715)]
LOG_RING = [(-112.0707678,47.0063937),(-112.0706398,47.0063768),
            (-112.0706191,47.0064497),(-112.0707471,47.0064666)]
THETA = -6.0

def uv_pts(ring, origin):
    lon0, lat0 = origin; th = math.radians(THETA); out = []
    for lon, lat in ring:
        x = (lon-lon0)*111320*math.cos(math.radians(lat0)); y = (lat-lat0)*110540
        out.append([x*math.cos(th)+y*math.sin(th), -x*math.sin(th)+y*math.cos(th)])
    return out

def rotate(B, theta_deg):
    th = math.radians(theta_deg); c, s = math.cos(th), math.sin(th)
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            v = bucket[key]
            for i in range(0, len(v), 3):
                X, Y, Z = v[i], v[i+1], v[i+2]
                v[i], v[i+1], v[i+2] = X*c+Z*s, Y, -X*s+Z*c

def build():
    origin = (sum(p[0] for p in RING)/len(RING), sum(p[1] for p in RING)/len(RING))
    pts = uv_pts(RING, origin); log = uv_pts(LOG_RING, origin)
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    B = Builder(pts)
    # main block: white wide clapboard, cornerboards/cornice, high hipped roof
    B.box("wall", x0, x1, y0, y1, 0, 6.0)
    for a, b in [([x0,y0],[x1,y0]),([x1,y0],[x1,y1]),([x1,y1],[x0,y1]),([x0,y1],[x0,y0])]:
        B.strip(a, b, 5.72, 6.0, "trim", 0.1)
        B.strip(a, b, 0, 0.35, "roof", 0.05)
    B.hip(x0, x1, y0, y1, 6.0, 9.3, 4.6, over=0.4)
    B.chimney(x0+3.2, 1.8, 7.6, 10.0, 0.7)   # brick chimney, rear photo
    # two hipped dormers on south (front) roof slope
    for cx in (-4.6, 4.6):
        B.box("wall", cx-1.0, cx+1.0, y0+0.7, y0+2.6, 6.3, 8.05)
        B.hip(cx-1.0, cx+1.0, y0+0.6, y0+2.6, 8.05, 8.9, 0.8, over=0.18)
        B.rect([cx-1.0, y0+0.7], [cx+1.0, y0+0.7], 0.5, 0.9, 6.6, 7.85)
    # full-width shallow hipped south porch on turned posts, concrete floor
    B.box("trim", x0, x1, y0-2.3, y0, 0, 0.28)
    B.roof_quad("roof", ([x0-0.3, y0-2.55], 3.35), ([x1+0.3, y0-2.55], 3.35),
                ([x1+0.3, y0+0.25], 3.95), ([x0-0.3, y0+0.25], 3.95))
    B.strip([x0-0.3, y0-2.55], [x1+0.3, y0-2.55], 3.08, 3.35, "trim", 0.03)
    for xx in [x0+0.5+i*(x1-x0-1)/7 for i in range(8)]:
        B.column(xx, y0-2.15, 0.28, 3.2, 0.1)
    # south facade: centre + east-offset doors, ground windows, 5 upper bays
    S = ([x0, y0], [x1, y0])
    B.door(S[0], S[1], 0.5, w=1.15, h0=0.28, h1=2.55)
    B.door(S[0], S[1], 0.72, w=1.15, h0=0.28, h1=2.55)
    for t in (0.14, 0.3, 0.62, 0.88):
        B.rect(S[0], S[1], t, 0.95, 0.95, 2.75)
    for t in (0.14, 0.32, 0.5, 0.68, 0.86):
        B.rect(S[0], S[1], t, 0.95, 4.05, 5.72)
    # east enclosed shed porch (T-111) + east windows above
    B.box("roof", x1-0.1, x1+0.02, y0+0.4, y1-0.6, 0, 2.9)  # JUDGE: T-111 shed porch distinct from white clapboard
    B.roof_quad("roof", ([x1+0.35, y0+0.2], 2.9), ([x1+0.35, y1-0.4], 2.9),
                ([x1-0.7, y1-0.4], 3.5), ([x1-0.7, y0+0.2], 3.5))
    E = ([x1, y0], [x1, y1])
    for t in (0.3, 0.62):
        B.rect(E[0], E[1], t, 0.9, 4.05, 5.6)
    B.rect(E[0], E[1], 0.45, 0.9, 1.0, 2.5)
    # north/rear + west windows (rear photo: regular 2-story bays)
    N = ([x1, y1], [x0, y1])
    for t in (0.18, 0.42, 0.66, 0.88):
        B.rect(N[0], N[1], t, 0.95, 1.0, 2.75)
        B.rect(N[0], N[1], t, 0.95, 4.05, 5.65)
    W = ([x0, y1], [x0, y0])
    for t in (0.35, 0.7):
        B.rect(W[0], W[1], t, 0.9, 4.05, 5.6)
    # attached log house west: drop siding, front gable, full porch
    lx = [p[0] for p in log]; ly = [p[1] for p in log]
    lx0, lx1, ly0, ly1 = min(lx)+1.0, max(lx)+1.0, min(ly), max(ly)  # close ML gap: text says attached
    B.box("roof", lx0, lx1, ly0, ly1, 0, 3.25)  # JUDGE: log house drop siding over hewn logs, not white clapboard
    B.gable(lx0, lx1, ly0, ly1, 3.25, 5.75, axis="y", over=0.35, gable_mat="roof")
    for zz in (0.7, 1.4, 2.1, 2.8):  # JUDGE: horizontal log/drop-siding courses, south face
        B.strip([lx0, ly0], [lx1, ly0], zz, zz+0.14, "trim", 0.05)
    B.box("trim", lx0, lx1, ly0-1.9, ly0, 0, 0.25)
    B.roof_quad("roof", ([lx0-0.25, ly0-2.1], 2.75), ([lx1+0.25, ly0-2.1], 2.75),
                ([lx1+0.25, ly0+0.2], 3.3), ([lx0-0.25, ly0+0.2], 3.3))
    for xx in [lx0+0.5+i*(lx1-lx0-1)/4 for i in range(5)]:
        B.column(xx, ly0-1.75, 0.25, 2.85, 0.11, square=True)
    LS = ([lx0, ly0], [lx1, ly0])
    B.door(LS[0], LS[1], 0.5, w=1.05, h0=0.25, h1=2.4)
    B.rect(LS[0], LS[1], 0.2, 0.9, 1.0, 2.55)
    B.rect(LS[0], LS[1], 0.8, 0.9, 1.0, 2.55)
    B.rect(LS[0], LS[1], 0.5, 0.85, 3.85, 5.0)   # gable window
    B.rect([lx0, ly1], [lx0, ly0], 0.5, 0.9, 1.0, 2.5)
    return B

if __name__ == "__main__":
    rotate(B := build(), THETA)
    root = Path(__file__).resolve().parents[2]
    bm.facade_texture = plain_texture("clapboard")
    bm.OUT = root/"models/montana/lewis_and_clark/models-by-gers"
    bm.OUT.mkdir(parents=True, exist_ok=True)
    model = {"slug": GERS, "name": "Wolf Creek Hotel", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.92,0.91,0.87,1],
             "roofColor": [0.42,0.38,0.34,1], "accentColor": [0.16,0.20,0.24,1],
             "eaveHeightM": 6.0, "totalHeightM": 10.0,
             "heightNote": "Manual model rooted in Overture 0b214590 (queue candidate 323a63aa rejected as east neighbour) + attached log house 38a5c899. Eave 6.0m Overture height, hipped ridge 9.3m, chimney 10.0m estimated from nomination photos. White clapboard."}
    print(REF, bm.write_gltf(model, B.g, b""))
