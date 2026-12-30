#!/usr/bin/env python3
"""Schmidt, Trueman and Virginia, House (15000500) — manual bespoke sculpt, Thurston County, Washington.
Evidence (S7 only; photos not digitized): Schmidt Modern Ranch obtuse S-shape low gables ends covered porch flagstone patio brick/vertical cedar shake 2 short brick chimneys garage NW large windows.
Footprint: Overture 2026-12-16.0 GERS d0c30505-f426-40c7-afaa-26421ddd6b1d, 28.9 x 16.2 m in local u/v frame
(u at -59.8 deg from east), area 297.7 m2, rectangularity 0.64; sculpt
origin = footprint ring vertex-mean anchor (-122.8939264, 47.0222909), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "15000500"; NAME = 'Schmidt, Trueman and Virginia, House'; GERS = "d0c30505-f426-40c7-afaa-26421ddd6b1d"
ANGLE = -59.8; EAVE = 6.2; TOTAL = 8.0
WALL = [0.66, 0.52, 0.42, 1]; ROOF = [0.38, 0.36, 0.34, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-122.8939264, 47.0222909)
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
U0, U1 = -15.04, 13.84; V0, V1 = -8.63, 7.56   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='u',over=0.35)
    s.roof_gable(U0+(U1-U0)*0.28,U0+(U1-U0)*0.72,V0,V1,EAVE,TOTAL-0.25,axis='v',over=0.35)  # cross gable
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.083,1.6,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.25,1.6,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.75,1.6,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.917,1.6,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.083,1.6,3.95,5.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.25,1.6,3.95,5.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.417,1.6,3.95,5.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.583,1.6,3.95,5.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.75,1.6,3.95,5.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.917,1.6,3.95,5.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.167,1.6,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,1.6,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,1.6,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,1.6,3.95,5.55,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,1.6,3.95,5.55,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,1.6,3.95,5.55,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,1.6,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,1.6,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,1.6,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,1.6,3.95,5.55,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,1.6,3.95,5.55,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,1.6,3.95,5.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.1,1.6,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.3,1.6,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,1.6,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.7,1.6,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.9,1.6,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.1,1.6,3.95,5.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.3,1.6,3.95,5.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,1.6,3.95,5.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.7,1.6,3.95,5.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.9,1.6,3.95,5.55,'rect')
    _pr=(U0+0.4,U1-0.4,V0-1.9,V0); s.box(_pr[0],_pr[1],_pr[2],_pr[3],0,0.42,mat='trim')  # porch deck
    s.box(_pr[0]-0.15,_pr[1]+0.15,_pr[2]-0.15,_pr[3]+0.15,2.85,3.0700000000000003,mat='roof')  # porch roof
    for _cu in [U0+0.7,(U0+U1)/2,U1-0.7]: s.column(_cu,V0-1.65,0.42,2.85,r=0.13)
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.1,3.28,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.3,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    s.chimney(U0+(U1-U0)*0.57,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.2m/total 8.0m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
