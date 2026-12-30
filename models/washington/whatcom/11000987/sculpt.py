#!/usr/bin/env python3
"""Bellingham City Hall (11000987) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7 only; photos not digitized): Bellingham City Hall Art Deco granite base glass-block vertical panels lanterns rear wing side pilasters window bands.
Footprint: Overture 2026-12-16.0 GERS 573968e2-35cc-49de-a352-2cf36e13f4d3, 54.4 x 43.6 m in local u/v frame
(u at 0.1 deg from east), area 1866.7 m2, rectangularity 0.79; sculpt
origin = footprint ring vertex-mean anchor (-122.4789333, 48.7553677), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "11000987"; NAME = 'Bellingham City Hall'; GERS = "573968e2-35cc-49de-a352-2cf36e13f4d3"
ANGLE = 0.1; EAVE = 11.0; TOTAL = 13.5
WALL = [0.82, 0.8, 0.74, 1]; ROOF = [0.42, 0.4, 0.38, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-122.4789333, 48.7553677)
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
U0, U1 = -27.42, 26.97; V0, V1 = -26.68, 16.97   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.056,1.4,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,1.4,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.278,1.4,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.389,1.4,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.611,1.4,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.722,1.4,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,1.4,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.944,1.4,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.056,1.4,4.52,6.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,1.4,4.52,6.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.278,1.4,4.52,6.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.389,1.4,4.52,6.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.4,4.52,6.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.611,1.4,4.52,6.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.722,1.4,4.52,6.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,1.4,4.52,6.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.944,1.4,4.52,6.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.056,1.4,8.18,9.78,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,1.4,8.18,9.78,'rect')
    s.win(((U0,V0),(U1,V0)),0.278,1.4,8.18,9.78,'rect')
    s.win(((U0,V0),(U1,V0)),0.389,1.4,8.18,9.78,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.4,8.18,9.78,'rect')
    s.win(((U0,V0),(U1,V0)),0.611,1.4,8.18,9.78,'rect')
    s.win(((U0,V0),(U1,V0)),0.722,1.4,8.18,9.78,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,1.4,8.18,9.78,'rect')
    s.win(((U0,V0),(U1,V0)),0.944,1.4,8.18,9.78,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.071,1.4,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,1.4,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,1.4,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,1.4,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,1.4,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,1.4,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,1.4,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.071,1.4,4.52,6.12,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,1.4,4.52,6.12,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,1.4,4.52,6.12,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,1.4,4.52,6.12,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,1.4,4.52,6.12,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,1.4,4.52,6.12,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,1.4,4.52,6.12,'rect')
    s.win(((U0,V1),(U0,V0)),0.071,1.4,8.18,9.78,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,1.4,8.18,9.78,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,1.4,8.18,9.78,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,1.4,8.18,9.78,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,1.4,8.18,9.78,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,1.4,8.18,9.78,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,1.4,8.18,9.78,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,1.4,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,1.4,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,1.4,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,1.4,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,1.4,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,1.4,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,1.4,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,1.4,4.52,6.12,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,1.4,4.52,6.12,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,1.4,4.52,6.12,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,1.4,4.52,6.12,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,1.4,4.52,6.12,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,1.4,4.52,6.12,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,1.4,4.52,6.12,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,1.4,8.18,9.78,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,1.4,8.18,9.78,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,1.4,8.18,9.78,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,1.4,8.18,9.78,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,1.4,8.18,9.78,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,1.4,8.18,9.78,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,1.4,8.18,9.78,'rect')
    s.win(((U1,V1),(U0,V1)),0.062,1.4,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.188,1.4,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.312,1.4,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.438,1.4,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.562,1.4,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.688,1.4,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.812,1.4,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.938,1.4,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.062,1.4,4.52,6.12,'rect')
    s.win(((U1,V1),(U0,V1)),0.188,1.4,4.52,6.12,'rect')
    s.win(((U1,V1),(U0,V1)),0.312,1.4,4.52,6.12,'rect')
    s.win(((U1,V1),(U0,V1)),0.438,1.4,4.52,6.12,'rect')
    s.win(((U1,V1),(U0,V1)),0.562,1.4,4.52,6.12,'rect')
    s.win(((U1,V1),(U0,V1)),0.688,1.4,4.52,6.12,'rect')
    s.win(((U1,V1),(U0,V1)),0.812,1.4,4.52,6.12,'rect')
    s.win(((U1,V1),(U0,V1)),0.938,1.4,4.52,6.12,'rect')
    s.win(((U1,V1),(U0,V1)),0.062,1.4,8.18,9.78,'rect')
    s.win(((U1,V1),(U0,V1)),0.188,1.4,8.18,9.78,'rect')
    s.win(((U1,V1),(U0,V1)),0.312,1.4,8.18,9.78,'rect')
    s.win(((U1,V1),(U0,V1)),0.438,1.4,8.18,9.78,'rect')
    s.win(((U1,V1),(U0,V1)),0.562,1.4,8.18,9.78,'rect')
    s.win(((U1,V1),(U0,V1)),0.688,1.4,8.18,9.78,'rect')
    s.win(((U1,V1),(U0,V1)),0.812,1.4,8.18,9.78,'rect')
    s.win(((U1,V1),(U0,V1)),0.938,1.4,8.18,9.78,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.67,3.85,mat='trim',off=0.04)  # story belt
    s.box((U0+U1)/2-1.2,(U0+U1)/2+1.2,(V0+V1)/2-1.2,(V0+V1)/2+1.2,11.0,14.2,mat='trim')  # central lantern
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 11.0m/total 13.5m from stories+photo proportion; Overture height 6.259467124938965 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
