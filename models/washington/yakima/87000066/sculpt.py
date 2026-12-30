#!/usr/bin/env python3
"""Dills, Harrison, House (87000066) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): American Foursquare 2st central hip flared eaves, corner bays, stone lower/shingle upper, full+side porch octagonal columns.
Footprint: Overture 2026-12-16.0 GERS 00fb8362-8bd0-4e40-a38d-0c9def8baabc, 20.1 x 16.3 m in local u/v frame
(u at -2.9 deg from east), area 327.7 m2, rectangularity 1.0; sculpt
origin = footprint ring vertex-mean anchor (-120.5309177, 46.5974361), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "87000066"; NAME = 'Dills, Harrison, House'; GERS = "00fb8362-8bd0-4e40-a38d-0c9def8baabc"
ANGLE = -2.9; EAVE = 6.6; TOTAL = 9.4
WALL = [0.76, 0.7, 0.6, 1]; ROOF = [0.4, 0.36, 0.32, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-120.5309177, 46.5974361)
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
U0, U1 = -10.04, 10.04; V0, V1 = -8.17, 8.16   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,4.15,5.75,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,4.15,5.75,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,4.15,5.75,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,4.15,5.75,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.125,0.95,4.15,5.75,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,4.15,5.75,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,4.15,5.75,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,4.15,5.75,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,4.15,5.75,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,4.15,5.75,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,4.15,5.75,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,4.15,5.75,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,4.15,5.75,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,4.15,5.75,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,4.15,5.75,'rect')
    _pr=(U0+0.4,U1-0.4,V0-1.9,V0); s.box(_pr[0],_pr[1],_pr[2],_pr[3],0,0.42,mat='trim')  # porch deck
    s.box(_pr[0]-0.15,_pr[1]+0.15,_pr[2]-0.15,_pr[3]+0.15,2.85,3.0700000000000003,mat='roof')  # porch roof
    for _cu in [U0+0.7,(U0+U1)/2,U1-0.7]: s.column(_cu,V0-1.65,0.42,2.85,r=0.13)
    _pw=(U1,U1+1.9,V0-1.9,V1-0.4); s.box(_pw[0],_pw[1],_pw[2],_pw[3],0,0.42,mat='trim')  # wrap return
    s.box(_pw[0]-0.15,_pw[1]+0.15,_pw[2]-0.15,_pw[3]+0.15,2.85,3.0700000000000003,mat='roof')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.3,3.48,mat='trim',off=0.04)  # story belt
    s.dormer(U0+(U1-U0)*0.25,V0+0.55,'S',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.dormer(U0+(U1-U0)*0.75,V0+0.55,'S',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.6m/total 9.4m from stories+photo proportion; Overture height 6.367414951324463 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
