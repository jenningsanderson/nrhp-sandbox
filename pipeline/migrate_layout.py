#!/usr/bin/env python3
"""Migrate sculpt scripts to the per-building layout:

    models/<state>/<county_slug>/<NRHP_REF>/sculpt.py
    models/<state>/<county_slug>/<NRHP_REF>/README.md   (YAML front matter)

Source of truth stays models/<state>/<county_slug>/index.yaml
(NRHP ref -> GERS ID, status, held reason). This tool only maps each
index entry's NRHP ref to a sculpt script:

  1. models/<state>/<county>/sculpting/<ref>/sculpt.py  (rebuilds; preferred
     when newer than the manual script, and an already-migrated destination
     from a sculpting source is preserved, never clobbered)
  2. pipeline/manual/<ref>.py                          (original bespoke scripts)

Entries with no script (queued/unmatched, or a shared-GERS sibling ref whose
model was sculpted under another ref) get no directory and are counted in
the report. GitHub-bound output is code only: index.yaml + sculpt.py +
README.md. Packages/models/parquet stay out of git (see .gitignore).

Script paths are patched repo-root-relative: a small bootstrap finds the
repo root (the ancestor containing pipeline/sculpt_lib.py) and puts
pipeline/manual + pipeline on sys.path, so helper imports
(manual_lib, _oregon_builder, build_nrhp_models, ...) resolve from the new
location regardless of cwd. Legacy output destinations inside scripts
(by-gers packets, manual-review renders, public/models) are NOT changed;
running a sculpt.py does not update index.yaml or models-by-gers/.

Usage:
    python3 pipeline/migrate_layout.py [--apply] [--force]
                                       [--states <state> ...]  (default: every state under models/)
                                       [--report PATH]
Default is a dry run printing the JSON report counts.
"""
import argparse
import ast
import collections
import json
import re
import sys
from pathlib import Path

import yaml

try:
    Loader = yaml.CSafeLoader
except AttributeError:  # pragma: no cover
    Loader = yaml.SafeLoader

ROOT = Path(__file__).resolve().parent.parent
BOOTSTRAP = (
    "# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---\n"
    "import sys as _sys\n"
    "from pathlib import Path as _Path\n"
    "_REPO = next(q for q in _Path(__file__).resolve().parents "
    "if (q / 'pipeline/sculpt_lib.py').exists())\n"
    "for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):\n"
    "    if str(_p) not in _sys.path:\n"
    "        _sys.path.insert(0, str(_p))\n"
)


def norm_ref(r):
    s = str(r).strip()
    return s.zfill(8) if s.isdigit() else s


def first(*vals):
    for v in vals:
        if v is not None and v != "":
            return v
    return None


def trunc(v, n=400):
    if v is None:
        return None
    s = str(v).strip()
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def patch_script(text, ref, dest_rel):
    """Make a pipeline/manual/<ref>.py runnable from its new home."""
    s = text
    s = s.replace(f"pipeline/manual/{ref}.py", f"{dest_rel}/sculpt.py")
    s = re.sub(r"pipeline/manual/\{(?:REF|ref)\}\.py", f"{dest_rel}/sculpt.py", s)
    s = re.sub(r"sys\.path\.insert\(0,\s*['\"]pipeline/manual['\"]\)",
               "sys.path.insert(0, str(_REPO / 'pipeline/manual'))", s)
    s = re.sub(r"sys\.path\.insert\(0,\s*['\"]pipeline['\"]\)",
               "sys.path.insert(0, str(_REPO / 'pipeline'))", s)
    # Path(__file__).parents[N]: in pipeline/manual, [1]=pipeline, [2]=repo.
    s = re.sub(r"Path\(__file__\)(?:\.resolve\(\))?\.parents\[2\]", "_REPO", s)
    s = re.sub(r"Path\(__file__\)(?:\.resolve\(\))?\.parents\[1\]",
               "(_REPO / 'pipeline')", s)
    s = re.sub(r"Path\(__file__\)(?:\.resolve\(\))?\.parents\[0\]",
               "(_REPO / 'pipeline/manual')", s)
    # Path(__file__).parent was pipeline/manual (helper imports, sibling
    # delegation like runpy.run_path(... / "72001083.py")).
    s = re.sub(r"Path\(__file__\)(?:\.resolve\(\))?\.parent(?=\s*(?:\)|/))",
               "(_REPO / 'pipeline/manual')", s)
    s = re.sub(r"\bHERE\.parents\[\d+\]", "_REPO", s)
    lines = s.splitlines(keepends=True)
    insert_at = 1 if lines and lines[0].startswith("#!") else 0
    try:
        tree = ast.parse(s)
        if (tree.body and isinstance(tree.body[0], ast.Expr)
                and isinstance(tree.body[0].value, ast.Constant)
                and isinstance(tree.body[0].value.value, str)):
            insert_at = max(insert_at, tree.body[0].end_lineno)
    except SyntaxError:
        pass
    lines.insert(insert_at, BOOTSTRAP)
    return "".join(lines)


def judge_summary(ref, web, meta, entry):
    parts = []
    review = ROOT / "pipeline/manual-review" / f"{ref}-REVIEW.md"
    if review.exists():
        verdicts = []
        for line in review.read_text(errors="ignore").splitlines():
            ls = line.strip().strip("*")
            if re.match(r"(?i)(final\s+)?verdict\s*[:\-]", ls) and len(ls) > 9:
                verdicts.append(trunc(ls, 300))
            if len(verdicts) >= 4:
                break
        if verdicts:
            parts.append("Review verdicts: " + " | ".join(verdicts))
    for src in (web, meta, entry):
        if not isinstance(src, dict):
            continue
        for key in ("judgeSelfCheck", "judge", "judgeSummary", "reviewNote",
                    "independentReviewNote"):
            v = src.get(key)
            if isinstance(v, dict) and v:
                parts.append(f"{key}: " + ", ".join(f"{k}={v[k]}" for k in sorted(v)))
            elif isinstance(v, str) and v.strip():
                parts.append(f"{key}: {trunc(v, 300)}")
        v = src.get("independentReview")
        if isinstance(v, str) and v.strip():
            parts.append(f"independentReview: {trunc(v, 300)}")
        elif v is True:
            parts.append("independentReview: recorded (separate agent)")
    seen, out = set(), []
    for p in parts:
        if p not in seen:
            seen.add(p)
            out.append(p)
    return trunc(" ".join(out), 1200) if out else None


def readme_for(state, county_slug, ref, entry, web, source_rel):
    meta = entry.get("metadata") if isinstance(entry.get("metadata"), dict) else {}
    def _d(k):
        v = meta.get(k)
        return v if isinstance(v, dict) else {}
    nrhp, model, best, match, anchor = (_d("nrhp"), _d("model"), _d("bestModel"),
                                        _d("match"), _d("anchor"))
    point = nrhp.get("point") or [None, None]
    name = first(web.get("name"), nrhp.get("name"), model.get("name"))
    city = first(web.get("city"), nrhp.get("city"), model.get("city"))
    address = first(web.get("address"), nrhp.get("address"), model.get("address"))
    county = first(entry.get("county"), web.get("county"), nrhp.get("county"))
    lon = first(web.get("lon"), model.get("lon"), anchor.get("lon"),
                match.get("lon"), point[0] if len(point) > 0 else None)
    lat = first(web.get("lat"), model.get("lat"), anchor.get("lat"),
                match.get("lat"), point[1] if len(point) > 1 else None)
    eave = first(web.get("eave"), model.get("eaveHeightM"), best.get("eaveHeightM"))
    total = first(web.get("total"), model.get("totalHeightM"),
                  best.get("totalHeightM"), match.get("heightM"))
    gaps = first(web.get("gaps"), meta.get("gaps"), best.get("gaps")) or []
    mismatch = first(web.get("footprintMismatch"), meta.get("footprintMismatch"),
                     best.get("footprintMismatch"))
    iterations = first(web.get("iterations"), meta.get("iterations"),
                       best.get("iterations"), entry.get("iterations"))
    review_rel = f"pipeline/manual-review/{ref}-REVIEW.md"
    has_review = (ROOT / review_rel).exists()
    fm = {
        "nrhp_ref": ref,
        "nrhp_refs_all": [norm_ref(r) for r in entry.get("nrhpRefs") or [ref]],
        "name": name,
        "state": state,
        "county": county,
        "county_slug": county_slug,
        "city": city,
        "address": address,
        "gers_id": entry.get("gersId"),
        "status": entry.get("status"),
        "publishable": entry.get("publishable"),
        "held_reason": entry.get("heldReason"),
        "lon": lon,
        "lat": lat,
        "eave_height_m": eave,
        "total_height_m": total,
        "materials": {
            "nomination_text": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{ref}.pdf",
            "nomination_photos": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{ref}.pdf",
            "nrhp_asset": f"https://npgallery.nps.gov/AssetDetail/NRIS/{ref}",
            **({"review": review_rel} if has_review else {}),
        },
        "quality": {
            "verdict": entry.get("status"),
            "held_reason": entry.get("heldReason"),
            "iterations": iterations,
            "confidence": first(web.get("confidence"), model.get("confidence")),
            "provisional": first(web.get("provisional"), model.get("provisional")),
            "footprint_mismatch": trunc(mismatch, 400),
            "gaps_count": len(gaps) if isinstance(gaps, list) else None,
            "judge_summary": judge_summary(ref, web, meta, entry),
        },
        "sculpt": "sculpt.py",
        "source_script": source_rel,
        "model_file": (f"models/{state}/{county_slug}/{entry['modelFile']}"
                       if entry.get("modelFile") else None),
        "index": f"models/{state}/{county_slug}/index.yaml",
    }
    body = [f"# {ref} — {name or 'NRHP building'}", ""]
    loc = ", ".join(x for x in [address, city, county and f"{county} County",
                                state.title()] if x)
    if loc:
        body += [loc + ".", ""]
    body += [
        f"Status **{entry.get('status')}**"
        + (f" — held: {entry['heldReason']}" if entry.get("heldReason") else "")
        + f". GERS `{entry.get('gersId')}`. The county `index.yaml` is "
          "authoritative for NRHP ref → GERS, status, and held reason; this "
          "README is generated from it by `pipeline/migrate_layout.py`.",
        "",
        f"`sculpt.py` is the bespoke hand-built model script (migrated from "
        f"`{source_rel}`, paths patched repo-root-relative). Running it "
        "rebuilds the model packet/render at the legacy output paths named "
        "in the script; it does not update `index.yaml` or `models-by-gers/`.",
        "",
    ]
    evidence = ((web.get("materials") or {}).get("evidence")
                if isinstance(web.get("materials"), dict) else None)
    if evidence:
        body += ["## Evidence (from index.yaml)", ""]
        body += [f"- {trunc(e, 300)}" for e in list(evidence)[:6]] + [""]
    if mismatch:
        body += ["## Footprint mismatch", "", str(mismatch), ""]
    if gaps:
        body += ["## Gaps", ""] + [f"- {g}" for g in gaps] + [""]
    js = fm["quality"]["judge_summary"]
    body += ["## Judge / review summary", "",
             js or "_No judge/review summary recorded in index.yaml"
                   + (f"; see `{review_rel}`._" if has_review else "._"), ""]
    return ("---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True,
                                     width=100)
            + "---\n\n" + "\n".join(body))


def migrate(states, apply=False, force=False):
    report = {}
    manual_dir = ROOT / "pipeline/manual"
    manual_refs = {p.stem for p in manual_dir.glob("[0-9]*.py")}
    mapped_refs = set()
    for state in states:
        c = collections.Counter()
        details = collections.defaultdict(list)
        seen_dests = {}
        mapped_in_county = collections.defaultdict(set)
        for idx_path in sorted((ROOT / "models" / state).glob("*/index.yaml")):
            county_slug = idx_path.parent.name
            data = yaml.load(idx_path.read_text(), Loader=Loader)
            c["counties"] += 1
            for _gers, entry in (data.get("models") or {}).items():
                c["entries"] += 1
                c[f"status:{entry.get('status')}"] += 1
                refs = [norm_ref(r) for r in entry.get("nrhpRefs") or []]
                web_by_ref = {norm_ref(w.get("ref")): w
                              for w in entry.get("web") or [] if isinstance(w, dict)}
                entry_has_script = any(
                    r in manual_refs
                    or (idx_path.parent / "sculpting" / r / "sculpt.py").exists()
                    or (idx_path.parent / r / "sculpt.py").exists()
                    for r in refs)
                for ref in refs:
                    c["refs"] += 1
                    mapped_refs.add(ref)
                    mapped_in_county[county_slug].add(ref)
                    sculpting = idx_path.parent / "sculpting" / ref / "sculpt.py"
                    manual = manual_dir / f"{ref}.py"
                    dest_dir = idx_path.parent / ref
                    dest = dest_dir / "sculpt.py"
                    source = None
                    if sculpting.exists() and (not manual.exists()
                                               or sculpting.stat().st_mtime
                                               >= manual.stat().st_mtime):
                        source = sculpting
                    elif manual.exists():
                        source = manual
                    elif sculpting.exists():
                        source = sculpting
                    if source is None:
                        if entry.get("status") in ("finished", "held"):
                            if entry_has_script:
                                kind = "no_script_shared_sibling"
                            elif not entry.get("gersId") and not entry.get("modelFile"):
                                # Held census entry, footprint not defensible:
                                # no sculpt exists by design.
                                kind = "no_script_held_unmatched"
                            else:
                                kind = "missing_script_finished_or_held"
                        else:
                            kind = f"no_script_{entry.get('status')}"
                        c[kind] += 1
                        details[kind].append(f"{county_slug}/{ref}")
                        continue
                    if str(dest_dir) in seen_dests:
                        # One ref, two index entries (e.g. Spieth Houses
                        # 87001838: one script, two GERS models). Keep one
                        # sculpt.py; note the second entry in the README.
                        c["duplicate_ref_merged"] += 1
                        details["duplicate_ref_merged"].append(
                            f"{county_slug}/{ref} gers={entry.get('gersId')}")
                        if apply:
                            rd = dest_dir / "README.md"
                            if rd.exists():
                                web2 = web_by_ref.get(ref, {})
                                with rd.open("a") as fh:
                                    fh.write(
                                        "\n## Additional index entry (same NRHP ref)\n\n"
                                        f"- {web2.get('name')}, {web2.get('address')}, "
                                        f"{web2.get('city')} — GERS "
                                        f"`{entry.get('gersId')}`, status "
                                        f"{entry.get('status')}, model "
                                        f"`{entry.get('modelPath')}`. Same "
                                        "`sculpt.py` builds both models; "
                                        "`index.yaml` is authoritative.\n")
                        continue
                    seen_dests[str(dest_dir)] = ref
                    source_rel = str(source.relative_to(ROOT))
                    from_sculpting = source == sculpting
                    if dest.exists() and from_sculpting:
                        c["migrated_preserved_sculpting"] += 1
                        if apply:
                            rd = dest_dir / "README.md"
                            if rd.exists():
                                t = rd.read_text(errors="ignore")
                                t2 = re.sub(r"(?m)^state: null$",
                                            f"state: {state}", t, count=1)
                                if t2 != t:
                                    rd.write_text(t2)
                                    c["readme_state_fixed"] += 1
                        continue
                    if dest.exists() and not force:
                        c["migrated_existing"] += 1
                        continue
                    dest_rel = f"models/{state}/{county_slug}/{ref}"
                    patched = patch_script(source.read_text(errors="ignore"),
                                           ref, dest_rel)
                    try:
                        compile(patched, str(dest), "exec")
                    except SyntaxError as e:
                        c["compile_error"] += 1
                        details["compile_error"].append(f"{dest_rel}: {e}")
                        continue
                    c["migrated_from_sculpting" if from_sculpting
                      else "migrated_from_manual"] += 1
                    if apply:
                        dest_dir.mkdir(parents=True, exist_ok=True)
                        dest.write_text(patched)
                        web = web_by_ref.get(ref, {})
                        (dest_dir / "README.md").write_text(
                            readme_for(state, county_slug, ref, entry, web,
                                       source_rel))
        # Pre-existing per-ref dirs whose ref is not in the county index
        # (e.g. Lewis and Clark sculpting rebuilds for refs since merged
        # out of the index): preserved on disk, flagged, not regenerated.
        for county_dir in sorted((ROOT / "models" / state).iterdir()):
            if not county_dir.is_dir():
                continue
            for d in sorted(county_dir.iterdir()):
                if (d.is_dir() and d.name.isdigit()
                        and (d / "sculpt.py").exists()
                        and d.name not in mapped_in_county.get(county_dir.name, set())):
                    c["existing_ref_dir_not_in_index"] += 1
                    details["existing_ref_dir_not_in_index"].append(
                        f"{county_dir.name}/{d.name}")
        report[state] = {"counts": dict(sorted(c.items())),
                         "details": {k: v for k, v in sorted(details.items())}}
    orphan = sorted(manual_refs - mapped_refs)
    report["_orphan_manual_scripts"] = {
        "count": len(orphan),
        "note": "pipeline/manual/<ref>.py with no county-index entry in any state",
        "refs": orphan,
    }
    return report


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--apply", action="store_true", help="write files (default dry run)")
    ap.add_argument("--force", action="store_true",
                    help="regenerate destinations that already exist")
    ap.add_argument("--states", nargs="+",
                    default=None, help="states under models/ (default: all)")
    ap.add_argument("--report", help="also write the JSON report to this path")
    a = ap.parse_args()
    if not a.states:
        a.states = sorted(d.name for d in (ROOT / 'models').iterdir() if d.is_dir())
    report = migrate(a.states, apply=a.apply, force=a.force)
    report["_mode"] = {"apply": a.apply, "force": a.force, "states": a.states}
    if a.report:
        Path(a.report).write_text(json.dumps(report, indent=1) + "\n")
    for state in a.states:
        print(state, json.dumps(report[state]["counts"], sort_keys=True))
    print("orphan_manual_scripts", report["_orphan_manual_scripts"]["count"],
          report["_orphan_manual_scripts"]["refs"][:20])
    print("apply" if a.apply else "dry-run (no files written)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
