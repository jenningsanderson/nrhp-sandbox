#!/usr/bin/env python3
"""Capitol Theatre (73001895) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): Capitol Theatre patterned brick, terra-cotta entablature/quoins, 5 niches front, marquee, auditorium volume.
Footprint: Overture 2026-12-16.0 GERS 35079d23-830b-4a86-8e45-e71e55a0baa9, 70.3 x 30.5 m in local u/v frame
(u at 17.7 deg from east), area 2098.3 m2, rectangularity 0.98; sculpt
origin = footprint ring vertex-mean anchor (-120.5021283, 46.6024302), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "73001895"; NAME = 'Capitol Theatre'; GERS = "35079d23-830b-4a86-8e45-e71e55a0baa9"
ANGLE = 17.7; EAVE = 15.5; TOTAL = 16.4
WALL = [0.62, 0.42, 0.33, 1]; ROOF = [0.4, 0.38, 0.36, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-120.5021283, 46.6024302)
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
U0, U1 = -35.12, 35.2; V0, V1 = -15.01, 15.52   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U1,V0),(U1,V1)),0.1,4.18,0.35,3.4,'arch')
    s.win(((U1,V0),(U1,V1)),0.3,4.18,0.35,3.4,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,4.18,0.35,3.4,'arch')
    s.win(((U1,V0),(U1,V1)),0.7,4.18,0.35,3.4,'arch')
    s.win(((U1,V0),(U1,V1)),0.9,4.18,0.35,3.4,'arch')
    s.win(((U1,V0),(U1,V1)),0.1,2.2,4.72,6.33,'arch')
    s.win(((U1,V0),(U1,V1)),0.3,2.2,4.72,6.33,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,2.2,4.72,6.33,'arch')
    s.win(((U1,V0),(U1,V1)),0.7,2.2,4.72,6.33,'arch')
    s.win(((U1,V0),(U1,V1)),0.9,2.2,4.72,6.33,'arch')
    s.win(((U1,V0),(U1,V1)),0.1,2.2,8.6,10.2,'arch')
    s.win(((U1,V0),(U1,V1)),0.3,2.2,8.6,10.2,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,2.2,8.6,10.2,'arch')
    s.win(((U1,V0),(U1,V1)),0.7,2.2,8.6,10.2,'arch')
    s.win(((U1,V0),(U1,V1)),0.9,2.2,8.6,10.2,'arch')
    s.win(((U1,V0),(U1,V1)),0.1,2.2,12.47,14.07,'arch')
    s.win(((U1,V0),(U1,V1)),0.3,2.2,12.47,14.07,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,2.2,12.47,14.07,'arch')
    s.win(((U1,V0),(U1,V1)),0.7,2.2,12.47,14.07,'arch')
    s.win(((U1,V0),(U1,V1)),0.9,2.2,12.47,14.07,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U1,V0),(U1,V1)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V0),(U1,V0)),0.071,2.2,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.214,2.2,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.357,2.2,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,2.2,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.643,2.2,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.786,2.2,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.929,2.2,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.071,2.2,4.72,6.33,'arch')
    s.win(((U0,V0),(U1,V0)),0.214,2.2,4.72,6.33,'arch')
    s.win(((U0,V0),(U1,V0)),0.357,2.2,4.72,6.33,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,2.2,4.72,6.33,'arch')
    s.win(((U0,V0),(U1,V0)),0.643,2.2,4.72,6.33,'arch')
    s.win(((U0,V0),(U1,V0)),0.786,2.2,4.72,6.33,'arch')
    s.win(((U0,V0),(U1,V0)),0.929,2.2,4.72,6.33,'arch')
    s.win(((U0,V0),(U1,V0)),0.071,2.2,8.6,10.2,'arch')
    s.win(((U0,V0),(U1,V0)),0.214,2.2,8.6,10.2,'arch')
    s.win(((U0,V0),(U1,V0)),0.357,2.2,8.6,10.2,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,2.2,8.6,10.2,'arch')
    s.win(((U0,V0),(U1,V0)),0.643,2.2,8.6,10.2,'arch')
    s.win(((U0,V0),(U1,V0)),0.786,2.2,8.6,10.2,'arch')
    s.win(((U0,V0),(U1,V0)),0.929,2.2,8.6,10.2,'arch')
    s.win(((U0,V0),(U1,V0)),0.071,2.2,12.47,14.07,'arch')
    s.win(((U0,V0),(U1,V0)),0.214,2.2,12.47,14.07,'arch')
    s.win(((U0,V0),(U1,V0)),0.357,2.2,12.47,14.07,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,2.2,12.47,14.07,'arch')
    s.win(((U0,V0),(U1,V0)),0.643,2.2,12.47,14.07,'arch')
    s.win(((U0,V0),(U1,V0)),0.786,2.2,12.47,14.07,'arch')
    s.win(((U0,V0),(U1,V0)),0.929,2.2,12.47,14.07,'arch')
    s.win(((U1,V1),(U0,V1)),0.071,2.2,0.35,3.4,'arch')
    s.win(((U1,V1),(U0,V1)),0.214,2.2,0.35,3.4,'arch')
    s.win(((U1,V1),(U0,V1)),0.357,2.2,0.35,3.4,'arch')
    s.win(((U1,V1),(U0,V1)),0.5,2.2,0.35,3.4,'arch')
    s.win(((U1,V1),(U0,V1)),0.643,2.2,0.35,3.4,'arch')
    s.win(((U1,V1),(U0,V1)),0.786,2.2,0.35,3.4,'arch')
    s.win(((U1,V1),(U0,V1)),0.929,2.2,0.35,3.4,'arch')
    s.win(((U1,V1),(U0,V1)),0.071,2.2,4.72,6.33,'arch')
    s.win(((U1,V1),(U0,V1)),0.214,2.2,4.72,6.33,'arch')
    s.win(((U1,V1),(U0,V1)),0.357,2.2,4.72,6.33,'arch')
    s.win(((U1,V1),(U0,V1)),0.5,2.2,4.72,6.33,'arch')
    s.win(((U1,V1),(U0,V1)),0.643,2.2,4.72,6.33,'arch')
    s.win(((U1,V1),(U0,V1)),0.786,2.2,4.72,6.33,'arch')
    s.win(((U1,V1),(U0,V1)),0.929,2.2,4.72,6.33,'arch')
    s.win(((U1,V1),(U0,V1)),0.071,2.2,8.6,10.2,'arch')
    s.win(((U1,V1),(U0,V1)),0.214,2.2,8.6,10.2,'arch')
    s.win(((U1,V1),(U0,V1)),0.357,2.2,8.6,10.2,'arch')
    s.win(((U1,V1),(U0,V1)),0.5,2.2,8.6,10.2,'arch')
    s.win(((U1,V1),(U0,V1)),0.643,2.2,8.6,10.2,'arch')
    s.win(((U1,V1),(U0,V1)),0.786,2.2,8.6,10.2,'arch')
    s.win(((U1,V1),(U0,V1)),0.929,2.2,8.6,10.2,'arch')
    s.win(((U1,V1),(U0,V1)),0.071,2.2,12.47,14.07,'arch')
    s.win(((U1,V1),(U0,V1)),0.214,2.2,12.47,14.07,'arch')
    s.win(((U1,V1),(U0,V1)),0.357,2.2,12.47,14.07,'arch')
    s.win(((U1,V1),(U0,V1)),0.5,2.2,12.47,14.07,'arch')
    s.win(((U1,V1),(U0,V1)),0.643,2.2,12.47,14.07,'arch')
    s.win(((U1,V1),(U0,V1)),0.786,2.2,12.47,14.07,'arch')
    s.win(((U1,V1),(U0,V1)),0.929,2.2,12.47,14.07,'arch')
    s.win(((U0,V1),(U0,V0)),0.125,2.2,0.35,3.4,'arch')
    s.win(((U0,V1),(U0,V0)),0.375,2.2,0.35,3.4,'arch')
    s.win(((U0,V1),(U0,V0)),0.625,2.2,0.35,3.4,'arch')
    s.win(((U0,V1),(U0,V0)),0.875,2.2,0.35,3.4,'arch')
    s.win(((U0,V1),(U0,V0)),0.125,2.2,4.72,6.33,'arch')
    s.win(((U0,V1),(U0,V0)),0.375,2.2,4.72,6.33,'arch')
    s.win(((U0,V1),(U0,V0)),0.625,2.2,4.72,6.33,'arch')
    s.win(((U0,V1),(U0,V0)),0.875,2.2,4.72,6.33,'arch')
    s.win(((U0,V1),(U0,V0)),0.125,2.2,8.6,10.2,'arch')
    s.win(((U0,V1),(U0,V0)),0.375,2.2,8.6,10.2,'arch')
    s.win(((U0,V1),(U0,V0)),0.625,2.2,8.6,10.2,'arch')
    s.win(((U0,V1),(U0,V0)),0.875,2.2,8.6,10.2,'arch')
    s.win(((U0,V1),(U0,V0)),0.125,2.2,12.47,14.07,'arch')
    s.win(((U0,V1),(U0,V0)),0.375,2.2,12.47,14.07,'arch')
    s.win(((U0,V1),(U0,V0)),0.625,2.2,12.47,14.07,'arch')
    s.win(((U0,V1),(U0,V0)),0.875,2.2,12.47,14.07,'arch')
    s.box(U1,U1+2.3,(V0+V1)/2-3.4,(V0+V1)/2+3.4,3.15,3.95,mat='accent')  # marquee
    s.box(U1+0.1,U1+0.55,(V0+V1)/2-0.35,(V0+V1)/2+0.35,3.95,8.6,mat='accent')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.box(U1+0.05,U1+0.28,(V0+V1)/2-2.8,(V0+V1)/2+2.8,EAVE-1.15,EAVE-0.45,mat='accent')  # sign band
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 15.5m/total 16.4m from stories+photo proportion; Overture height 16.28769874572754 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
