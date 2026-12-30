#!/usr/bin/env python3
"""Flatiron Building (83003358) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): Flatiron triangular plan 7st flat roof 46ft cylindrical water tower on roof.
Footprint: Overture 2026-12-16.0 GERS 2d5087a6-f624-4409-8777-5b7d29957235, 37.9 x 23.6 m in local u/v frame
(u at 46.3 deg from east), area 533.2 m2, rectangularity 0.6; sculpt
origin = footprint ring vertex-mean anchor (-122.480745, 48.7516757), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "83003358"; NAME = 'Flatiron Building'; GERS = "2d5087a6-f624-4409-8777-5b7d29957235"
ANGLE = 46.3; EAVE = 22.0; TOTAL = 22.8
WALL = [0.55, 0.34, 0.27, 1]; ROOF = [0.32, 0.3, 0.29, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-122.480745, 48.7516757)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model

def footprint_pts():
    """Overture 2026-12-16.0 footprint from WA cache (refilled if missing),
    re-rooted at ring vertex-mean sculpt origin."""
    cache = ROOT / ".cache-nrhp-match/wa-2026-12-16.0/overture-washington-buildings.json"
    data = json.loads(cache.read_text()) if cache.exists() else []
    rows = data["buildings"] if isinstance(data, dict) else data
    hit = [x for x in rows if x["id"] == GERS]
    if not hit:
        sys.path.insert(0, str(ROOT))
        from pipeline.footprints import ensure
        ensure("washington", GERS)
        data = json.loads(cache.read_text()); rows = data["buildings"] if isinstance(data, dict) else data
        hit = [x for x in rows if x["id"] == GERS]
    raw = bytes.fromhex(hit[0]["geometry_wkb_hex"]); e = "<" if raw[0] == 1 else ">"
    off = 5; nr = struct.unpack_from(e + "I", raw, off)[0]; off += 4; rings = []
    for _ in range(nr):
        n = struct.unpack_from(e + "I", raw, off)[0]; off += 4
        rings.append([struct.unpack_from(e + "dd", raw, off + i * 16) for i in range(n)]); off += n * 16
    ring = rings[0][:-1]
    lon0 = sum(p[0] for p in ring) / len(ring); lat0 = sum(p[1] for p in ring) / len(ring)
    return [[(lo - lon0) * 111320 * math.cos(math.radians(lat0)), (la - lat0) * 110540] for lo, la in ring]

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -18.98, 18.9; V0, V1 = -6.64, 16.95   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    _uv=[(p[0]*_U[0]+p[1]*_U[1],p[0]*_V[0]+p[1]*_V[1]) for p in PTS]
    s.prism(_uv,0,EAVE,mat='wall')  # walls follow Overture footprint ring
    s.prism(_uv,EAVE,EAVE+0.35,mat='wall',cap='roof')  # parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.1,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.1,0.95,3.99,5.59,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,3.99,5.59,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,3.99,5.59,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,3.99,5.59,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,3.99,5.59,'rect')
    s.win(((U0,V0),(U1,V0)),0.1,0.95,7.14,8.74,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,7.14,8.74,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,7.14,8.74,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,7.14,8.74,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,7.14,8.74,'rect')
    s.win(((U0,V0),(U1,V0)),0.1,0.95,10.28,11.88,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,10.28,11.88,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,10.28,11.88,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,10.28,11.88,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,10.28,11.88,'rect')
    s.win(((U0,V0),(U1,V0)),0.1,0.95,13.42,15.02,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,13.42,15.02,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,13.42,15.02,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,13.42,15.02,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,13.42,15.02,'rect')
    s.win(((U0,V0),(U1,V0)),0.1,0.95,16.56,18.16,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,16.56,18.16,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,16.56,18.16,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,16.56,18.16,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,16.56,18.16,'rect')
    s.win(((U0,V0),(U1,V0)),0.1,0.95,19.71,21.31,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,19.71,21.31,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,19.71,21.31,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,19.71,21.31,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,19.71,21.31,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.1,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.1,0.95,3.99,5.59,'rect')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,3.99,5.59,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,3.99,5.59,'rect')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,3.99,5.59,'rect')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,3.99,5.59,'rect')
    s.win(((U0,V1),(U0,V0)),0.1,0.95,7.14,8.74,'rect')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,7.14,8.74,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,7.14,8.74,'rect')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,7.14,8.74,'rect')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,7.14,8.74,'rect')
    s.win(((U0,V1),(U0,V0)),0.1,0.95,10.28,11.88,'rect')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,10.28,11.88,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,10.28,11.88,'rect')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,10.28,11.88,'rect')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,10.28,11.88,'rect')
    s.win(((U0,V1),(U0,V0)),0.1,0.95,13.42,15.02,'rect')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,13.42,15.02,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,13.42,15.02,'rect')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,13.42,15.02,'rect')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,13.42,15.02,'rect')
    s.win(((U0,V1),(U0,V0)),0.1,0.95,16.56,18.16,'rect')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,16.56,18.16,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,16.56,18.16,'rect')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,16.56,18.16,'rect')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,16.56,18.16,'rect')
    s.win(((U0,V1),(U0,V0)),0.1,0.95,19.71,21.31,'rect')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,19.71,21.31,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,19.71,21.31,'rect')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,19.71,21.31,'rect')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,19.71,21.31,'rect')
    s.win(((U1,V0),(U1,V1)),0.1,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.1,0.95,3.99,5.59,'rect')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,3.99,5.59,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,3.99,5.59,'rect')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,3.99,5.59,'rect')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,3.99,5.59,'rect')
    s.win(((U1,V0),(U1,V1)),0.1,0.95,7.14,8.74,'rect')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,7.14,8.74,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,7.14,8.74,'rect')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,7.14,8.74,'rect')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,7.14,8.74,'rect')
    s.win(((U1,V0),(U1,V1)),0.1,0.95,10.28,11.88,'rect')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,10.28,11.88,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,10.28,11.88,'rect')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,10.28,11.88,'rect')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,10.28,11.88,'rect')
    s.win(((U1,V0),(U1,V1)),0.1,0.95,13.42,15.02,'rect')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,13.42,15.02,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,13.42,15.02,'rect')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,13.42,15.02,'rect')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,13.42,15.02,'rect')
    s.win(((U1,V0),(U1,V1)),0.1,0.95,16.56,18.16,'rect')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,16.56,18.16,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,16.56,18.16,'rect')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,16.56,18.16,'rect')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,16.56,18.16,'rect')
    s.win(((U1,V0),(U1,V1)),0.1,0.95,19.71,21.31,'rect')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,19.71,21.31,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,19.71,21.31,'rect')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,19.71,21.31,'rect')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,19.71,21.31,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,3.99,5.59,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,3.99,5.59,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,3.99,5.59,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,3.99,5.59,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,7.14,8.74,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,7.14,8.74,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,7.14,8.74,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,7.14,8.74,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,10.28,11.88,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,10.28,11.88,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,10.28,11.88,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,10.28,11.88,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,13.42,15.02,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,13.42,15.02,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,13.42,15.02,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,13.42,15.02,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,16.56,18.16,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,16.56,18.16,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,16.56,18.16,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,16.56,18.16,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,19.71,21.31,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,19.71,21.31,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,19.71,21.31,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,19.71,21.31,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.cyl((U0+U1)/2,(V0+V1)/2,1.6,22.0,27.0,mat='trim',seg=16)  # roof water tower
    s.cone((U0+U1)/2,(V0+V1)/2,1.85,27.0,28.4,mat='roof',seg=16)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 22.0m/total 22.8m from stories+photo proportion; Overture height 19.526412963867188 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
