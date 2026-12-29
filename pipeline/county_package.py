#!/usr/bin/env python3
"""County README (code, committed) + county model archive (zip, not git).

Usage:
  uv run build-county-package models/<state>/<county> [--archive-dir DIR]
Writes <county>/README.md: overall status + table per model linking
individual <NRHP_REF>/README.md. Builds packages (stages.html+GLBs) for
every sculpt.py and zips them as <state>-<county>-models.zip in archive
dir (default ~/workspace/your_files/county-archives). Only code goes to
GitHub; archives are downloadable separately / eventually S3.
"""
import argparse, json, re, sys, zipfile
from pathlib import Path
import yaml
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pipeline.build_sculpting_package import build_package

def front_matter(md):
    if md.startswith("---"):
        end = md.find("\n---", 3)
        if end > 0:
            try: return yaml.safe_load(md[3:end]) or {}
            except Exception: return {}
    return {}

def esc(s): return str(s if s is not None else "—").replace("|", "\\|").replace("\n", " ")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("county_dir")
    ap.add_argument("--archive-dir", default=str(Path.home()/"workspace/your_files/county-archives"))
    ap.add_argument("--skip-packages", action="store_true")
    a = ap.parse_args(); county = Path(a.county_dir).resolve()
    state, slug = county.parent.name, county.name
    idx = yaml.safe_load((county/"index.yaml").read_text()) if (county/"index.yaml").exists() else {}
    models = idx.get("models") or {}
    # index entries: dict by GERS or list
    entries = list(models.values()) if isinstance(models, dict) else list(models)
    by_ref = {}
    for e in entries:
        if isinstance(e, dict):
            for r in (e.get("nrhpRefs") or [e.get("nrhpRef")]):
                if r: by_ref[str(r)] = e
    dirs = sorted(d for d in county.iterdir() if d.is_dir() and (d/"sculpt.py").exists())
    rows, built, failed = [], [], []
    for d in dirs:
        fm = front_matter((d/"README.md").read_text()) if (d/"README.md").exists() else {}
        q = fm.get("quality") or {}
        verdict = q.get("verdict") or fm.get("status") or "unjudged-legacy"
        score = q.get("score") or q.get("mean") or q.get("quality_score") or "—"
        if not a.skip_packages:
            try:
                m = build_package(d); built.append(d.name)
                if m.get("verdict") and m["verdict"] != "UNJUDGED": verdict = m["verdict"]
                if m.get("scores"): score = m["scores"]
            except Exception as e:
                failed.append((d.name, str(e)[:300])); verdict = f"{verdict} (package failed)"
        rows.append((d.name, fm.get("name") or d.name, fm.get("city") or "—",
                     fm.get("gers_id") or (by_ref.get(d.name) or {}).get("gersId") or "—",
                     fm.get("status") or "—", verdict, score))
    # census entries without sculpt
    missing = sorted(set(by_ref) - {d.name for d in dirs})
    counts = idx.get("counts") or {}
    lines = [f"# {idx.get('county') or slug.replace('_',' ').title()} County, {state.title()} — NRHP models", "",
             "Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building",
             "`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the",
             f"separate county archive `{state}-{slug}-models.zip` (download/S3, not git).",
             "Ship everything with quality noted; iterate up to 10 rounds while improving.", "",
             f"- Census entries: {counts.get('entries', len(entries))} · sculpt scripts: {len(dirs)} · packages built: {len(built)} · package failures: {len(failed)} · census refs without sculpt: {len(missing)}",
             f"- Index counts: `{json.dumps(counts)}`", "",
             "| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |",
             "|---|---|---|---|---|---|---|"]
    for ref, name, city, gers, status, verdict, score in rows:
        lines.append(f"| [{ref}]({ref}/README.md) | {esc(name)} | {esc(city)} | `{esc(gers)}` | {esc(status)} | {esc(verdict)} | {esc(score)} |")
    if missing:
        lines += ["", "## Census refs without a sculpt script yet", ""]
        for r in missing:
            e = by_ref[r]; web = (e.get("web") or [{}])[0]
            lines.append(f"- {r} {esc(web.get('name') or e.get('name') or '')} — status {esc(e.get('status'))}, held: {esc(e.get('heldReason'))}")
    if failed:
        lines += ["", "## Package build failures (honest, ship/iterate)", ""]
        lines += [f"- {r}: {esc(e)}" for r, e in failed]
    (county/"README.md").write_text("\n".join(lines)+"\n")
    # archive
    adir = Path(a.archive_dir); adir.mkdir(parents=True, exist_ok=True)
    zpath = adir/f"{state}-{slug}-models.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for name in ("README.md", "index.yaml"):
            if (county/name).exists(): z.write(county/name, f"{slug}/{name}")
        for d in dirs:
            for f in sorted(d.rglob("*")):
                if f.is_file() and f.name not in ("sculpt.py",) and f.suffix not in (".pyc",):
                    z.write(f, f"{slug}/{d.name}/{f.relative_to(d)}")
            # final model glb is stages/*.glb; also include sculpt.py for reproducibility in archive
            z.write(d/"sculpt.py", f"{slug}/{d.name}/sculpt.py")
    print(json.dumps({"county": slug, "scripts": len(dirs), "built": len(built),
                      "failed": failed, "missing": missing, "archive": str(zpath),
                      "archiveBytes": zpath.stat().st_size}))
if __name__ == "__main__": main()
