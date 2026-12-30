#!/usr/bin/env python3
"""Brackett, E. William, House (90001605) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): 2.5st Colonial Revival nearly square 47x46ft, side-gable, 3 facade dormers, pedimented portico clustered Tuscan columns, Palladian central window, clapboard, dentillated cornice, E conservatory, rear 2st hip wing/porch, brick chimneys.
Footprint: Overture 2026-12-16.0 GERS 0ed19f19-920e-4bc3-af02-c7d7fc78a39f, 15.2 x 13.3 m in local u/v frame
(u at 89.1 deg from east), area 201.6 m2, rectangularity 1.0; sculpt
origin = footprint ring vertex-mean anchor (-120.5441675, 46.5923625), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "90001605"; NAME = 'Brackett, E. William, House'; GERS = "0ed19f19-920e-4bc3-af02-c7d7fc78a39f"
ANGLE = 89.1; EAVE = 7.0; TOTAL = 9.6
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.38, 0.36, 0.34, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-120.5441675, 46.5923625)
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
U0, U1 = -7.58, 7.58; V0, V1 = -6.66, 6.66   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='v',over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U1,V0),(U1,V1)),0.1,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.1,0.95,3.65,5.25,'rect')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,3.65,5.25,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,3.65,5.25,'rect')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,3.65,5.25,'rect')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,3.65,5.25,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,1.7,0.12,2.45,'door')
    s.steps(((U1,V0),(U1,V1)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V0),(U1,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,3.65,5.25,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,3.65,5.25,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,3.65,5.25,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,3.65,5.25,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,3.65,5.25,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,3.65,5.25,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,3.65,5.25,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,3.65,5.25,'rect')
    s.win(((U0,V1),(U0,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.125,0.95,3.65,5.25,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,3.65,5.25,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,3.65,5.25,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,3.65,5.25,'rect')
    s.box(U1,U1+2.2,(V0+V1)/2-2.6,(V0+V1)/2+2.6,0,0.45,mat='trim')  # portico deck
    for _cv in ((V0+V1)/2-2.3,(V0+V1)/2-0.8,(V0+V1)/2+0.8,(V0+V1)/2+2.3): s.column(U1+1.95,_cv,0.45,6.4,r=0.17)
    s.roof_gable(U1,U1+2.2,(V0+V1)/2-2.8,(V0+V1)/2+2.8,6.4,7.9,axis='u',over=0.25)  # pediment
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,2.8,2.98,mat='trim',off=0.04)  # story belt
    s.dormer(U1-0.55,V0+(V1-V0)*0.17,'E',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.dormer(U1-0.55,V0+(V1-V0)*0.5,'E',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.dormer(U1-0.55,V0+(V1-V0)*0.83,'E',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.chimney(U0+(U1-U0)*0.3,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    s.chimney(U0+(U1-U0)*0.57,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.0m/total 9.6m from stories+photo proportion; Overture height 6.688210964202881 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
