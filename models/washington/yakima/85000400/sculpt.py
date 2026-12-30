#!/usr/bin/env python3
"""LaFramboise Farmstead (85000400) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): 2st Queen Anne clapboard/shingle E-W gable+N gable+S hip extension wrap porch turned columns swept dormer.
Footprint: Overture 2026-12-16.0 GERS cb3be06d-9bbe-4d02-a975-d94e85b79874, 18.0 x 11.9 m in local u/v frame
(u at 89.1 deg from east), area 200.7 m2, rectangularity 0.94; sculpt
origin = footprint ring vertex-mean anchor (-120.4309739, 46.5767772), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "85000400"; NAME = 'LaFramboise Farmstead'; GERS = "cb3be06d-9bbe-4d02-a975-d94e85b79874"
ANGLE = 89.1; EAVE = 6.4; TOTAL = 9.4
WALL = [0.84, 0.78, 0.66, 1]; ROOF = [0.42, 0.36, 0.3, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-120.4309739, 46.5767772)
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
U0, U1 = -6.71, 11.3; V0, V1 = -5.78, 6.13   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='u',over=0.35)
    s.roof_gable(U0+(U1-U0)*0.28,U0+(U1-U0)*0.72,V0,V1,EAVE,TOTAL-0.25,axis='v',over=0.35)  # cross gable
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,4.05,5.65,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,4.05,5.65,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,4.05,5.65,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,4.05,5.65,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U1,V1),(U0,V1)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,4.05,5.65,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,4.05,5.65,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,4.05,5.65,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,4.05,5.65,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.05,5.65,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,4.05,5.65,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,4.05,5.65,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,4.05,5.65,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,4.05,5.65,'rect')
    _pr=(U0+0.4,U1-0.4,V1,V1+1.9); s.box(_pr[0],_pr[1],_pr[2],_pr[3],0,0.42,mat='trim')  # porch deck
    s.box(_pr[0]-0.15,_pr[1]+0.15,_pr[2]-0.15,_pr[3]+0.15,2.85,3.0700000000000003,mat='roof')  # porch roof
    for _cu in [U0+0.7,(U0+U1)/2,U1-0.7]: s.column(_cu,V1+1.65,0.42,2.85,r=0.13)
    _pw=(U1,U1+1.9,V0-1.9,V1-0.4); s.box(_pw[0],_pw[1],_pw[2],_pw[3],0,0.42,mat='trim')  # wrap return
    s.box(_pw[0]-0.15,_pw[1]+0.15,_pw[2]-0.15,_pw[3]+0.15,2.85,3.0700000000000003,mat='roof')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.2,3.38,mat='trim',off=0.04)  # story belt
    s.dormer(U0+(U1-U0)*0.25,V1-0.55,'N',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.dormer(U0+(U1-U0)*0.75,V1-0.55,'N',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.4m/total 9.4m from stories+photo proportion; Overture height 5.047301769256592 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
