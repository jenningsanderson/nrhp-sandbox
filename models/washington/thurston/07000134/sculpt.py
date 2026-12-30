#!/usr/bin/env python3
"""General Administration Building (07000134) — manual bespoke sculpt, Thurston County, Washington.
Evidence (S7+photos): General Administration 4st International 216x120ft off-white concrete window banding concrete awnings sandstone pylon W of entry brass seal flat parapet penthouses.
Footprint: Overture 2026-12-16.0 GERS 88c3dfea-cd07-4ee2-ae92-03f1a5a39e41, 69.4 x 70.1 m in local u/v frame
(u at -0.0 deg from east), area 4677.6 m2, rectangularity 0.96; sculpt
origin = footprint ring vertex-mean anchor (-122.9026544, 47.0383687), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "07000134"; NAME = 'General Administration Building'; GERS = "88c3dfea-cd07-4ee2-ae92-03f1a5a39e41"
ANGLE = -0.0; EAVE = 14.5; TOTAL = 15.2
WALL = [0.86, 0.84, 0.8, 1]; ROOF = [0.46, 0.44, 0.42, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-122.9026544, 47.0383687)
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
U0, U1 = -39.48, 29.9; V0, V1 = -18.84, 51.24   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.045,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.136,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.227,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.318,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.409,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.591,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.682,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.773,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.864,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.955,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.045,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.136,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.227,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.318,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.409,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.591,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.682,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.773,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.864,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.955,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.045,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.136,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.227,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.318,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.409,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.591,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.682,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.773,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.864,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.955,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.045,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.136,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.227,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.318,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.409,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.591,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.682,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.773,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.864,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.955,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.071,2.2,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,2.2,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,2.2,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,2.2,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,2.2,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,2.2,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,2.2,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.071,2.2,4.47,6.08,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,2.2,4.47,6.08,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,2.2,4.47,6.08,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,2.2,4.47,6.08,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,2.2,4.47,6.08,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,2.2,4.47,6.08,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,2.2,4.47,6.08,'rect')
    s.win(((U0,V1),(U0,V0)),0.071,2.2,8.1,9.7,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,2.2,8.1,9.7,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,2.2,8.1,9.7,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,2.2,8.1,9.7,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,2.2,8.1,9.7,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,2.2,8.1,9.7,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,2.2,8.1,9.7,'rect')
    s.win(((U0,V1),(U0,V0)),0.071,2.2,11.72,13.32,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,2.2,11.72,13.32,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,2.2,11.72,13.32,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,2.2,11.72,13.32,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,2.2,11.72,13.32,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,2.2,11.72,13.32,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,2.2,11.72,13.32,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,2.2,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,2.2,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,2.2,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,2.2,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,2.2,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,2.2,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,2.2,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,2.2,4.47,6.08,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,2.2,4.47,6.08,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,2.2,4.47,6.08,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,2.2,4.47,6.08,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,2.2,4.47,6.08,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,2.2,4.47,6.08,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,2.2,4.47,6.08,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,2.2,8.1,9.7,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,2.2,8.1,9.7,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,2.2,8.1,9.7,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,2.2,8.1,9.7,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,2.2,8.1,9.7,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,2.2,8.1,9.7,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,2.2,8.1,9.7,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,2.2,11.72,13.32,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,2.2,11.72,13.32,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,2.2,11.72,13.32,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,2.2,11.72,13.32,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,2.2,11.72,13.32,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,2.2,11.72,13.32,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.05,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.15,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.35,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.45,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.55,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.65,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.85,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.95,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.05,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.15,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.35,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.45,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.55,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.65,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.85,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.95,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.05,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.15,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.35,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.45,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.55,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.65,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.85,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.95,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.05,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.15,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.35,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.45,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.55,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.65,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.85,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.95,2.2,11.72,13.32,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.62,3.8,mat='trim',off=0.04)  # story belt
    s.box(U0+(U1-U0)*0.30,U0+(U1-U0)*0.42,V0-1.2,V0,0,14.5,mat='trim')  # sandstone pylon
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 14.5m/total 15.2m from stories+photo proportion; Overture height 10.988752365112305 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
