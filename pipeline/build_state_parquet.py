#!/usr/bin/env python3
"""Crawl models/<state>/<county>/<NRHP_ID>/sculpt.py, run each (final stage),
capture model directly into <state>.parquet — valid GeoParquet, Hilbert-sorted,
GLB blob, Polygon-Z envelope (footprint if in the county index, else anchor point
buffered by model bounds), provenance/review columns. Ships every building with a model, quality
noted honestly (scores/verdict/footprint fit); only no-model or
truly-impossible entries are skipped and listed.
Usage: uv run build-state-parquet montana [--out montana.parquet] [--limit N]
       (a models/<state> path also works)
Packages/parquet are NOT committed to GitHub: zip download / S3 publish.
"""
import argparse, hashlib, json, math, os, subprocess, sys, tempfile, time
from pathlib import Path
import yaml

YAML_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)  # the C one is about 9x faster

def hilbert(x, y, bits=16):
    d = 0; s = 1 << (bits-1)
    while s:
        rx, ry = (1 if x & s else 0), (1 if y & s else 0)
        d += s*s*((3*rx) ^ ry)
        if ry == 0:
            if rx == 1: x, y = s-1-(x & (s-1)), s-1-(y & (s-1))
            x, y = y, x
        s //= 2
    return d

def gltf_to_glb(data: bytes) -> bytes:
    if data[:4] == b"glTF": return data
    js = data; pad = (4 - len(js) % 4) % 4; js += b" " * pad
    import struct
    return b"glTF" + struct.pack("<II", 2, 12+8+len(js)) + struct.pack("<I", len(js)) + b"JSON" + js

def model_height(glb: bytes) -> float:
    """Metres from the ground (y=0) to the top of the model, chimneys and spires included."""
    size = int.from_bytes(glb[12:16], "little"); doc = json.loads(glb[20:20 + size])
    return round(max(doc["accessors"][p["attributes"]["POSITION"]]["max"][1]
                     for m in doc["meshes"] for p in m["primitives"]), 2)

class Progress:
    """Status on stderr; stdout stays the final JSON summary."""
    def __init__(self, total):
        self.total, self.done, self.skipped, self.start = total, 0, 0, time.monotonic()
        self.live = sys.stderr.isatty()

    def _print(self, line, end="\n"):
        # On a terminal, wipe the live status line before printing over it.
        print(("\r\033[K" if self.live else "") + line, end=end, file=sys.stderr, flush=True)

    def running(self, name):
        if self.live: self._print(f"[{self.done}/{self.total}] {name}", end="")

    def finished(self, name, problem=None):
        self.done += 1
        if problem:
            self.skipped += 1; self._print(f"  skipped {name}: {problem}")

    def county(self, name, built):
        elapsed = time.monotonic() - self.start
        left = elapsed / self.done * (self.total - self.done) if self.done else 0
        self._print(f"[{self.done}/{self.total}] {name}: {built} built, {elapsed:.0f}s elapsed, about {left:.0f}s left")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("state_dir"); ap.add_argument("--out"); ap.add_argument("--limit", type=int)
    a = ap.parse_args(); state = Path(a.state_dir); state = (state if state.is_dir() else Path("models") / a.state_dir).resolve(); out = Path(a.out or f"{state.name}.parquet")
    repo_path = lambda p: p.relative_to(state.parents[1]).as_posix()  # the file is public: no local paths
    public = state.parents[1] / "public" / "models" / state.name
    public.mkdir(parents=True, exist_ok=True)  # older scripts write here without creating it
    rows, skipped = [], []
    total = sum(1 for _ in state.glob("*/*/sculpt.py"))
    progress = Progress(min(total, a.limit or total))
    print(f"Building {progress.total} models for {state.name}", file=sys.stderr, flush=True)
    for county in sorted(p for p in state.iterdir() if p.is_dir()):
        if a.limit and len(rows) >= a.limit: break
        idx_file = county / "index.yaml"
        if not idx_file.exists(): continue
        index = yaml.load(idx_file.read_text(), Loader=YAML_LOADER) or {}
        by_ref = {}; before_county = len(rows)
        for gers, e in (index.get("models") or {}).items():
            for ref in e.get("nrhpRefs") or []:
                web = next((w for w in e.get("web") or [] if str(w.get("ref")) == str(ref)), {})
                by_ref[str(ref)] = (e, web)
        for bdir in sorted(p for p in county.iterdir() if p.is_dir() and (p/"sculpt.py").exists()):
            ref = bdir.name; e, web = by_ref.get(ref, ({}, {}))
            label = f"{county.name}/{ref} {web.get('name') or ''}".rstrip(); progress.running(label)
            if e.get("leaveOffMap"): skipped.append(ref+":left-off-map"); progress.finished(label, "left off the map: " + e["leaveOffMap"]); continue
            verdict = None; sj_data = {}
            sj = bdir / "stages.json"
            if sj.exists():
                try:
                    sj_data=json.loads(sj.read_text()); verdict=sj_data.get('verdict')
                except Exception: sj_data={}
            judge_text = (bdir/'JUDGE.md').read_text(errors='ignore') if (bdir/'JUDGE.md').exists() else ''
            import re as _re
            _means=[float(x) for x in _re.findall(r'mean\s*(?:[:=]|of)?\s*([0-9]+\.[0-9]+)', judge_text, _re.I)]
            _fits=[float(x) for x in _re.findall(r'footprintFit[^0-9]*([0-9]+\.[0-9]+)', judge_text, _re.I)]
            sj_data.setdefault('meanScore', _means[-1] if _means else None)
            sj_data.setdefault('footprintFit', _fits[-1] if _fits else None)
            publishable = True  # ship everything with a model; quality noted, held only truly impossible/no model
            with tempfile.TemporaryDirectory() as td:
                # sculpt.py writes candidate.gltf beside itself; run in place, capture, restore listing
                before = {p.name for p in bdir.iterdir()}
                readme_backup = (bdir/"README.md").read_bytes() if (bdir/"README.md").exists() else None
                # sculpt.py output location varies by cohort: candidate.gltf beside
                # the script, <county>/models-by-gers/<GERS>.gltf,
                # <state>/by-gers/<GERS>/model.gltf, or public/models/<state>/<REF>.gltf. Only take one this run wrote.
                cands = [bdir / "candidate.gltf",
                         county / "models-by-gers" / f"{e.get('gersId')}.gltf",
                         state / "by-gers" / str(e.get("gersId")) / "model.gltf",
                         public / f"{ref}.gltf"]
                mtime = lambda c: c.stat().st_mtime_ns if c.exists() else None
                old = {c: mtime(c) for c in cands}
                r = subprocess.run([sys.executable, str(bdir/"sculpt.py")], cwd=bdir,
                                   capture_output=True, text=True, timeout=600,
                                   env={**os.environ, "PYTHONPATH": str(Path(__file__).parent), "NRHP_NO_RENDER": "1"})
                cand = next((c for c in cands if mtime(c) not in (None, old[c])), None)
                if readme_backup: (bdir/"README.md").write_bytes(readme_backup)
                if r.returncode or cand is None:
                    skipped.append(ref + ":sculpt-failed")
                    error = (r.stderr.strip().splitlines() or [f"exit code {r.returncode}"])[-1]
                    progress.finished(label, error if r.returncode else "ran, but wrote no model where the index's GERS ID says")
                    continue
                blob = gltf_to_glb(cand.read_bytes())
                for p in bdir.iterdir():
                    if p.name not in before and p.suffix in (".gltf", ".png", ".glb"): p.unlink()
            lon, lat = web.get("lon"), web.get("lat")
            anch = e.get("anchor") or {}
            if anch.get("verified") and anch.get("lon"): lon, lat = anch["lon"], anch["lat"]
            if lon is None: skipped.append(ref+":no-anchor"); progress.finished(label, "no location in the index" + (" (held)" if e.get("status") == "held" else "")); continue
            h = float(web.get("total") or model_height(blob))
            d = 0.0001
            ring = [(lon-d,lat-d,h),(lon+d,lat-d,h),(lon+d,lat+d,h),(lon-d,lat+d,h),(lon-d,lat-d,h)]
            rows.append(dict(nrhp_ref=ref, nrhp_refs=[ref] + [str(x) for x in e.get("nrhpRefs") or [] if str(x) != ref], gers_id=e.get("gersId"), name=web.get("name"),
                state=state.name, county=county.name, city=web.get("city"), address=web.get("address"),
                status=e.get("status"), publishable=True, verdict=verdict, quality_score=(sj_data.get('meanScore') if sj.exists() else None), footprint_fit=(sj_data.get('footprintFit') if sj.exists() else None), review_status=('independent-judge' if verdict else 'undocumented-legacy'), held_reason=e.get('heldReason'), lon=lon, lat=lat,
                height_m=h, model_blob=blob, model_format="glb", model_bytes=len(blob),
                model_sha256=hashlib.sha256(blob).hexdigest(),
                materials_json=json.dumps(web["materials"]) if web.get("materials") else None,
                provenance_json=json.dumps({"index": repo_path(idx_file), "sculpt": repo_path(bdir / "sculpt.py"),
                    "materials": [f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{ref}.pdf",
                                  f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{ref}.pdf"]}),
                _ring=ring, _hilbert=hilbert(int((lon+180)/360*65535), int((lat+90)/180*65535))))
            progress.finished(label)
            if a.limit and len(rows) >= a.limit: break
        progress.county(county.name, len(rows) - before_county)
    print(f"Writing {out}...", file=sys.stderr, flush=True)
    rows.sort(key=lambda r: r["_hilbert"])
    import pyarrow as pa, pyarrow.parquet as pq
    from shapely.geometry import Polygon
    from shapely import to_wkb
    for r in rows:
        r["geometry"] = to_wkb(Polygon(r.pop("_ring"))); r.pop("_hilbert")
        r["bbox"] = {"xmin": r["lon"]-0.0001, "ymin": r["lat"]-0.0001, "xmax": r["lon"]+0.0001, "ymax": r["lat"]+0.0001}
    cols={k:[r.get(k) for r in rows] for k in rows[0]} if rows else {}
    if rows: cols["bbox"]=pa.array(cols["bbox"], type=pa.struct([("xmin",pa.float64()),("ymin",pa.float64()),("xmax",pa.float64()),("ymax",pa.float64())]))
    table = pa.table(cols)
    geo = {"version": "1.1.0", "primary_column": "geometry",
           "columns": {"geometry": {"encoding": "WKB", "geometry_types": ["Polygon Z"],
                       "crs": {"$schema": "https://proj.org/schemas/v0.7/projjson.schema.json",
                               "type": "GeographicCRS", "name": "WGS 84"},
                       "covering": {"bbox": {"xmin": ["bbox","xmin"], "ymin": ["bbox","ymin"],
                                              "xmax": ["bbox","xmax"], "ymax": ["bbox","ymax"]}}}}}
    table = table.replace_schema_metadata({b"geo": json.dumps(geo).encode()})
    pq.write_table(table, out, compression="zstd", compression_level=19, row_group_size=32)
    print(json.dumps({"out": str(out), "rows": len(rows), "skipped": skipped, "bytes": out.stat().st_size}))
if __name__ == "__main__": main()
