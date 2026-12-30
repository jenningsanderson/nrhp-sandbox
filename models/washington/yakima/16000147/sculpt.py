#!/usr/bin/env python3
"""First Baptist Church (16000147) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7 only; photos not digitized): First Baptist stone (basalt/granite/sandstone), hip+gable, SE+E towers crenellated flat, red tile-look roof, round-arch entries.
Footprint: Overture 2026-12-16.0 GERS d8ad6d82-f59f-452d-84bf-6401fc2af72e, 40.9 x 26.7 m in local u/v frame
(u at 18.7 deg from east), area 853.5 m2, rectangularity 0.78; sculpt
origin = footprint ring vertex-mean anchor (-120.4989324, 46.604168), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "16000147"; NAME = 'First Baptist Church'; GERS = "d8ad6d82-f59f-452d-84bf-6401fc2af72e"
ANGLE = 18.7; EAVE = 8.6; TOTAL = 12.4
WALL = [0.72, 0.68, 0.6, 1]; ROOF = [0.36, 0.34, 0.32, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-120.4989324, 46.604168)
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
U0, U1 = -27.16, 13.73; V0, V1 = -11.4, 15.3   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    s.roof_gable(U0+(U1-U0)*0.28,U0+(U1-U0)*0.72,V0,V1,EAVE,TOTAL-0.25,axis='u',over=0.35)  # cross gable
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.1,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.1,0.95,5.15,6.75,'arch')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,5.15,6.75,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,5.15,6.75,'arch')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,5.15,6.75,'arch')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,5.15,6.75,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.1,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.1,0.95,5.15,6.75,'arch')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,5.15,6.75,'arch')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,5.15,6.75,'arch')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,5.15,6.75,'arch')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,5.15,6.75,'arch')
    s.win(((U1,V0),(U1,V1)),0.1,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.1,0.95,5.15,6.75,'arch')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,5.15,6.75,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,5.15,6.75,'arch')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,5.15,6.75,'arch')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,5.15,6.75,'arch')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,5.15,6.75,'arch')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,5.15,6.75,'arch')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,5.15,6.75,'arch')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,5.15,6.75,'arch')
    _tc=(U0+0.9,V0+0.9)  # tower centre (uv)
    s.box(_tc[0]-1.25,_tc[0]+1.25,_tc[1]-1.25,_tc[1]+1.25,0,11.7,mat='wall')  # square tower
    s.box(_tc[0]-1.4,_tc[0]+1.4,_tc[1]-1.4,_tc[1]+1.4,11.7,12.4,mat='trim')  # crenellated parapet
    s.win(((U0,V0),(U1,V0)), 0.08, 0.7, 6.3999999999999995, 7.8999999999999995, 'arch')  # tower window
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,4.3,4.48,mat='trim',off=0.04)  # story belt
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 8.6m/total 12.4m from stories+photo proportion; Overture height 10.720587730407715 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
