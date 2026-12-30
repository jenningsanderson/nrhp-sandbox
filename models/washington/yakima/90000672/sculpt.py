#!/usr/bin/env python3
"""Gleed, James, Barn (90000672) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): Barn 66x44ft vertical board, gable wood shingle, shed stable, polygonal crib silo, louvered cupola, sliding doors.
Footprint: Overture 2026-12-16.0 GERS 4b22e54f-631a-4118-a11a-04c85780413c, 20.1 x 10.6 m in local u/v frame
(u at -89.9 deg from east), area 195.9 m2, rectangularity 0.92; sculpt
origin = footprint ring vertex-mean anchor (-120.6049399, 46.6621894), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "90000672"; NAME = 'Gleed, James, Barn'; GERS = "4b22e54f-631a-4118-a11a-04c85780413c"
ANGLE = -89.9; EAVE = 6.8; TOTAL = 10.4
WALL = [0.55, 0.42, 0.3, 1]; ROOF = [0.45, 0.4, 0.34, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-120.6049399, 46.6621894)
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
U0, U1 = -10.22, 9.85; V0, V1 = -7.0, 3.61   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='u',over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V1),(U0,V0)),0.25,0.8,4.25,5.85,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.8,4.25,5.85,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V1),(U0,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U1,V1),(U0,V1)),0.125,0.8,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.8,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.8,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.8,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.8,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.8,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.8,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.8,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.8,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.8,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.8,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.8,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.8,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.8,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.8,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.8,4.25,5.85,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.8,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.8,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.8,4.25,5.85,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.8,4.25,5.85,'rect')
    s.cyl(U1-1.2,V0+1.2,1.55,0,TOTAL-0.6,mat='trim',seg=14)  # silo
    s.cone(U1-1.2,V0+1.2,1.75,TOTAL-0.6,TOTAL+0.7,mat='roof',seg=14)
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.4,3.58,mat='trim',off=0.04)  # story belt
    s.box((U0+U1)/2-0.75,(U0+U1)/2+0.75,(V0+V1)/2-0.75,(V0+V1)/2+0.75,TOTAL-0.15,TOTAL+0.95,mat='trim')  # cupola
    s.pyramid((U0+U1)/2,(V0+V1)/2,0.95,0.95,TOTAL+0.95,TOTAL+1.85,mat='roof')
    s.box(U0-0.25,U0+0.05,(V0+V1)/2-1.7,(V0+V1)/2+1.7,0.1,3.6,mat='accent')  # sliding barn door
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.8m/total 10.4m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
