#!/usr/bin/env python3
"""Cloverfields (78002779) — manual bespoke sculpt, Thurston County, Washington.
Evidence (S7+photos): Cloverfields 3st Dutch Colonial gambrel asbestos shingle clapboard W pediment porch N 2-tier porches Chippendale railings shed dormer bay windows.
Footprint: Overture 2026-12-16.0 GERS f9010173-bba9-454d-93a7-3853814fe9f2, 16.5 x 19.0 m in local u/v frame
(u at -0.5 deg from east), area 221.8 m2, rectangularity 0.71; sculpt
origin = footprint ring vertex-mean anchor (-122.8870591, 47.0197597), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "78002779"; NAME = 'Cloverfields'; GERS = "f9010173-bba9-454d-93a7-3853814fe9f2"
ANGLE = -0.5; EAVE = 8.6; TOTAL = 11.4
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.38, 0.36, 0.34, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.8870591, 47.0197597)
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
U0, U1 = -6.97, 9.56; V0, V1 = -10.8, 8.15   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.9,TOTAL,inset=2.0,over=0.35)  # mansard/gambrel steep-hip approx
    s.band(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.95,EAVE-0.75,mat='trim',off=0.12)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V1),(U0,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.125,0.95,3.72,5.32,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,3.72,5.32,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,3.72,5.32,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,3.72,5.32,'rect')
    s.win(((U0,V1),(U0,V0)),0.125,0.95,6.58,8.18,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,6.58,8.18,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,6.58,8.18,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,6.58,8.18,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V1),(U0,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,3.72,5.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,3.72,5.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,3.72,5.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,3.72,5.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,6.58,8.18,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,6.58,8.18,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,6.58,8.18,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,6.58,8.18,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,3.72,5.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,3.72,5.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,3.72,5.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,3.72,5.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,6.58,8.18,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,6.58,8.18,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,6.58,8.18,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,6.58,8.18,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,3.72,5.32,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,3.72,5.32,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,3.72,5.32,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,6.58,8.18,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,6.58,8.18,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,6.58,8.18,'rect')
    _pr=(U0-1.9,U0,V0+0.4,V1-0.4); s.box(_pr[0],_pr[1],_pr[2],_pr[3],0,0.42,mat='trim')  # porch deck
    s.box(_pr[0]-0.15,_pr[1]+0.15,_pr[2]-0.15,_pr[3]+0.15,5.6,5.819999999999999,mat='roof')  # porch roof
    for _cv in [V0+0.7,(V0+V1)/2,V1-0.7]: s.column(U0-1.65,_cv,0.42,5.6,r=0.13)
    s.box(_pr[0],_pr[1],_pr[2],_pr[3],2.75,2.92,mat='trim')
    for _cv in [V0+0.7,(V0+V1)/2,V1-0.7]: s.column(U0-1.65,_cv,2.92,5.6,r=0.11)
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,2.87,3.05,mat='trim',off=0.04)  # story belt
    s.dormer(U0+0.55,V0+(V1-V0)*0.5,'W',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 8.6m/total 11.4m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
