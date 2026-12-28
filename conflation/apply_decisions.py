#!/usr/bin/env python3
"""Apply exported NRHP match-review decisions to the matching.

Input: match-decisions.json exported from the Montana NRHP Models Space
(schema: conflation/match-decisions.schema.json). Each decision:
  {nrhp_ref, decision: accept|reject|skip, accepted_gers, candidate_rank,
   candidate_score, reviewer, timestamp, notes}

Effects (idempotent; --dry-run to preview):
  - appends/merges decisions into conflation/match-decisions.json (canonical log,
    latest decision per nrhp_ref wins)
  - for accepts: creates a queued entry in models/montana/<county>/index.yaml (see models/INDEX_SCHEMA.md)
    (bestModel: none, manualNeeded: true) if absent, and adds/updates a
    manifest-web.json entry flagged matchSource=manual-review, manual=false
    so the sculpt queue can pick it up
  - for rejects of questionable matches: flags manifest entry reviewRejected
  - prints summary incl. manual sculpt queue (accepted, no manual model yet)

Usage: python3 conflation/apply_decisions.py decisions-export.json [--dry-run]
Run from repo root (nrhp-sandbox-restructured/ locally).
"""
import argparse, json, pathlib, re, sys, datetime
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent

def load(p, default):
    return json.load(open(p)) if p.exists() else default

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("decisions")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    incoming = load(pathlib.Path(args.decisions), {})
    decs = incoming.get("decisions", incoming if isinstance(incoming, list) else [])
    queue = {i["ref"]: i for i in load(ROOT/"conflation/montana-review-queue.json", {"items":[]})["items"]}
    log_path = ROOT/"conflation/match-decisions.json"
    log = load(log_path, {"schema":"match-decisions/v1","decisions":[]})
    by_ref = {d["nrhp_ref"]: d for d in log["decisions"]}
    for d in decs:
        if d.get("decision") in ("accept","reject"):
            by_ref[d["nrhp_ref"]] = d
    log["decisions"] = sorted(by_ref.values(), key=lambda d: d["nrhp_ref"])
    log["updated"] = datetime.datetime.now(datetime.timezone.utc).isoformat()

    mw_path = ROOT/"models/montana/manifest-web.json"
    mw = load(mw_path, {"models":[]}); models = mw.get("models", mw)
    by_ref_m = {m.get("ref") or m.get("nrhpRef"): m for m in models}
    sculpt, created, rejected = [], [], []
    for d in log["decisions"]:
        ref, item = d["nrhp_ref"], queue.get(d["nrhp_ref"], {})
        if d["decision"] == "accept" and d.get("accepted_gers"):
            gers = d["accepted_gers"]
            county = item.get("county") or "Unknown"
            cslug = re.sub(r"[^a-z0-9]+","_",county.lower()).strip("_") or "unknown"
            idx_path = ROOT/f"models/montana/{cslug}/index.yaml"
            index = yaml.safe_load(open(idx_path)) if idx_path.exists() else {
                "schema":"nrhp-county-index/v1","state":"montana","county":county,
                "countySlug":cslug,"counts":{},"models":{}}
            if gers not in index["models"]:
                created.append(gers)
                if not args.dry_run:
                    index["models"][gers] = {
                        "gersId": gers, "nrhpRefs": [ref], "status": "queued",
                        "publishable": False, "held": False, "heldReason": None,
                        "heldRefs": [], "county": county, "countySlug": cslug,
                        "alsoInCounties": [], "modelFile": None, "modelPath": None,
                        "bytes": None, "sha256": None, "web": [],
                        "metadata": {"gersId": gers, "nrhpRef": ref, "name": item.get("name"),
                            "city": item.get("city"), "county": county,
                            "address": item.get("address"), "lon": item.get("lon"), "lat": item.get("lat"),
                            "bestModel": None, "manualNeeded": True,
                            "match": {"source":"manual-review","reviewer":d.get("reviewer"),
                                      "timestamp":d.get("timestamp"),"candidateRank":d.get("candidate_rank"),
                                      "candidateScore":d.get("candidate_score"),"notes":d.get("notes")},
                            "materials": {"nominationText": item.get("nominationTextUrl"),
                                          "nominationPhotos": item.get("nominationPhotosUrl"),
                                          "nrhpAsset": item.get("nrhpUrl")}}}
                    idx_path.parent.mkdir(parents=True, exist_ok=True)
                    yaml.safe_dump(index, open(idx_path,"w"), sort_keys=False, allow_unicode=True)
            if ref not in by_ref_m:
                entry = {"ref": ref, "name": item.get("name"), "city": item.get("city"),
                         "lon": item.get("lon"), "lat": item.get("lat"), "gersId": gers,
                         "manual": False, "manualNeeded": True, "matchSource": "manual-review",
                         "modelPath": None}
                models.append(entry); by_ref_m[ref] = entry
            if not by_ref_m[ref].get("manual"):
                sculpt.append(ref)
        elif d["decision"] == "reject":
            rejected.append(ref)
            if ref in by_ref_m:
                by_ref_m[ref]["reviewRejected"] = True
    if not args.dry_run:
        json.dump(log, open(log_path,"w"), indent=1)
        if isinstance(mw, dict): mw["models"] = models
        json.dump(mw, open(mw_path,"w"))
    print(json.dumps({"decisions":len(log["decisions"]),
        "accepts":sum(1 for d in log["decisions"] if d["decision"]=="accept"),
        "rejects":len(rejected),"countyIndexEntriesCreated":created,
        "manualSculptQueue":sorted(set(sculpt)),"dryRun":args.dry_run}, indent=1))

if __name__ == "__main__":
    main()
