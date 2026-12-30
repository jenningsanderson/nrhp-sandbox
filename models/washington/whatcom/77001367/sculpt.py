#!/usr/bin/env python3
"""Young Women's Christian Association (77001367) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): YWCA Bellingham red pressed brick Flemish terra cotta Free Classic portico Doric pairs Palladian opening tall French doors paired 6/6 low hip eyebrow dormers.
Footprint: Overture 2026-12-16.0 GERS a0780904-d5d3-4bbe-b729-cc4a47ce4774, 35.1 x 15.2 m in local u/v frame
(u at 44.9 deg from east), area 531.9 m2, rectangularity 1.0; sculpt
origin = footprint ring vertex-mean anchor (-122.4789538, 48.7452485), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "77001367"; NAME = "Young Women's Christian Association"; GERS = "a0780904-d5d3-4bbe-b729-cc4a47ce4774"
ANGLE = 44.9; EAVE = 7.6; TOTAL = 10.0
WALL = [0.55, 0.34, 0.27, 1]; ROOF = [0.32, 0.3, 0.29, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-122.4789538, 48.7452485)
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
U0, U1 = -17.56, 17.56; V0, V1 = -7.59, 7.59   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.1,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.1,0.95,4.65,6.25,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,4.65,6.25,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,4.65,6.25,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,4.65,6.25,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,4.65,6.25,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.7,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,4.65,6.25,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.65,6.25,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,4.65,6.25,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,4.65,6.25,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,4.65,6.25,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,4.65,6.25,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,4.65,6.25,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,4.65,6.25,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,4.65,6.25,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,4.65,6.25,'rect')
    s.box((U0+U1)/2-2.6,(U0+U1)/2+2.6,V0-2.2,V0,0,0.45,mat='trim')  # portico deck
    for _cu in ((U0+U1)/2-2.3,(U0+U1)/2-0.8,(U0+U1)/2+0.8,(U0+U1)/2+2.3): s.column(_cu,V0-1.95,0.45,6.4,r=0.17)
    s.roof_gable((U0+U1)/2-2.8,(U0+U1)/2+2.8,V0-2.2,V0,6.4,7.9,axis='v',over=0.25)  # pediment
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.8,3.98,mat='trim',off=0.04)  # story belt
    s.dormer(U0+(U1-U0)*0.12,V0+0.55,'S',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.dormer(U0+(U1-U0)*0.38,V0+0.55,'S',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.dormer(U0+(U1-U0)*0.62,V0+0.55,'S',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.dormer(U0+(U1-U0)*0.88,V0+0.55,'S',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.6m/total 10.0m from stories+photo proportion; Overture height 12.447813034057617 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
