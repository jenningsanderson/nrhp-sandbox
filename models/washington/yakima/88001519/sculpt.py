#!/usr/bin/env python3
"""Union Pacific Freight Building (88001519) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): Union Pacific Freight 2st brick head house 90x40ft 7 bays + 1st freight depot 6 loading bays.
Footprint: Overture 2026-12-16.0 GERS b3e443e9-d302-4613-bc3d-921d8a220bb8, 56.9 x 29.5 m in local u/v frame
(u at -71.3 deg from east), area 1095.4 m2, rectangularity 0.65; sculpt
origin = footprint ring vertex-mean anchor (-120.5098342, 46.6010087), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "88001519"; NAME = 'Union Pacific Freight Building'; GERS = "b3e443e9-d302-4613-bc3d-921d8a220bb8"
ANGLE = -71.3; EAVE = 8.2; TOTAL = 9.0
WALL = [0.55, 0.34, 0.27, 1]; ROOF = [0.32, 0.3, 0.29, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-120.5098342, 46.6010087)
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
U0, U1 = -23.27, 33.65; V0, V1 = -14.26, 15.26   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U1,V1),(U0,V1)),0.071,1.8,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.214,1.8,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.357,1.8,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,1.8,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.643,1.8,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.786,1.8,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.929,1.8,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.071,0.95,4.95,6.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.214,0.95,4.95,6.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.357,0.95,4.95,6.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,4.95,6.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.643,0.95,4.95,6.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.786,0.95,4.95,6.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.929,0.95,4.95,6.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U1,V1),(U0,V1)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,4.95,6.55,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,4.95,6.55,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,4.95,6.55,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,4.95,6.55,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.95,6.55,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,4.95,6.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.083,0.95,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.25,0.95,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.417,0.95,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.583,0.95,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.75,0.95,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.917,0.95,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.083,0.95,4.95,6.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.25,0.95,4.95,6.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.417,0.95,4.95,6.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.583,0.95,4.95,6.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.75,0.95,4.95,6.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.917,0.95,4.95,6.55,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.box(U0,U1,V0,V0+(V1-V0)*0.45,0,5.2,mat='wall')  # 1st freight depot rear
    s.box(U0,U1,V0,V0+(V1-V0)*0.45,5.2,5.55,mat='roof')
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 8.2m/total 9.0m from stories+photo proportion; Overture height 7.794615268707275 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
