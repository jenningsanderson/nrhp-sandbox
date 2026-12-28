"""Oregon finish(): adapted from Montana 90001204.py finish().
Packet models/oregon/by-gers/<gers>/metadata.json+model.gltf; preserves
existing metadata nrhp/provenance fields merged; bestModel manual;
materials/evidence/gaps/iterations=2; held flag machine-readable."""
import json, sys, shutil
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from _oregon_builder import record, render, ROOT

def finish(b, eave, total, evidence, gaps, materials=None, held=False,
           held_reason=None, extra_refs=None, mismatch=None, az=35,
           height_note=None):
    REF = b.ref; rec = record(REF); gers = rec["gers"]
    out = ROOT / "models/oregon/by-gers" / gers
    out.mkdir(parents=True, exist_ok=True)
    meta_path = out / "metadata.json"
    meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}
    res = b.write(out / "model.gltf")
    refs = [REF] + list(extra_refs or [])
    renders = [f"pipeline/manual-review/{r}-render{n}.png" for r in refs for n in (1, 2)]
    mats = materials or [
        {"kind": "nominationText", "url": rec["nominationTextUrl"],
         "cache": f"conflation/oregon/cache/{REF}-Text.pdf"},
        {"kind": "nominationPhotos", "url": rec["nominationPhotosUrl"],
         "cache": f"conflation/oregon/cache/{REF}-Photos.pdf"},
        {"kind": "nrhpAsset", "url": rec["nrhpUrl"]}]
    for r in (extra_refs or []):
        er = record(r)
        mats += [{"kind": "nominationText", "ref": r, "url": er["nominationTextUrl"],
                  "cache": f"conflation/oregon/cache/{r}-Text.pdf"},
                 {"kind": "nominationPhotos", "ref": r, "url": er["nominationPhotosUrl"],
                  "cache": f"conflation/oregon/cache/{r}-Photos.pdf"}]
    # preserve nrhp/provenance/state/gersId; merge model + bestModel
    meta["gersId"] = gers
    meta.setdefault("state", "oregon")
    nrhp = meta.get("nrhp") or {"ref": REF, "name": rec["name"], "city": rec["city"],
                                "county": rec["county"], "address": rec.get("address")}
    if extra_refs:
        nrhp["alsoListedAs"] = [{"ref": r, "name": record(r)["name"],
                                 "note": "same GERS packet; duplicate listing, modelled once"}
                                for r in extra_refs]
    meta["nrhp"] = nrhp
    meta["nrhpRefs"] = refs
    model = dict(meta.get("model") or {})
    model.update({"slug": REF, "name": rec["name"], "nrhpRef": REF,
                  "nrhpRefs": refs, "buildingId": gers,
                  "eaveHeightM": eave, "totalHeightM": total,
                  "bytes": res["bytes"], "triangles": res["triangles"],
                  "path": f"models/oregon/by-gers/{gers}/model.gltf",
                  "held": held,
                  "applied": {"manual": True, "method": "manual-bespoke-sculpted",
                              "script": f"pipeline/manual/{REF}.py",
                              "review": f"pipeline/manual-review/{REF}-REVIEW.md"}})
    if height_note: model["heightNote"] = height_note
    meta["model"] = model
    meta["bestModel"] = {"kind": "manual", "path": "model.gltf",
                         "script": f"pipeline/manual/{REF}.py",
                         "review": f"pipeline/manual-review/{REF}-REVIEW.md",
                         "iterations": 2, "renders": renders,
                         "eaveHeightM": eave, "totalHeightM": total,
                         "bytes": res["bytes"], "triangles": res["triangles"],
                         "held": held, "heldReason": held_reason,
                         "footprintMismatch": mismatch,
                         "materials": mats, "evidence": evidence, "gaps": gaps,
                         "method": "MANUAL bespoke from NRHP nomination text read + photos viewed "
                                   "(substitute sources labelled where nomination not digitized), "
                                   "render-vs-photo iteration x2; Overture footprint/GERS roots it; "
                                   "no generic generator, no photo textures"}
    prov = dict(meta.get("provenance") or {})
    prov.update({"method": meta["bestModel"]["method"],
                 "nominationTextUrl": rec["nominationTextUrl"],
                 "nominationPhotosUrl": rec["nominationPhotosUrl"],
                 "nrhpUrl": rec["nrhpUrl"], "materials": mats,
                 "evidence": evidence, "gaps": gaps, "iterations": 2,
                 "renders": renders, "footprintMismatch": mismatch,
                 "matchEvidence": rec.get("evidence"),
                 "queueScore": rec.get("score"), "confidence": rec.get("confidence")})
    meta["provenance"] = prov
    meta["held"] = held
    meta["heldReason"] = held_reason
    meta_path.write_text(json.dumps(meta, indent=1))
    n = sys.argv[1] if len(sys.argv) > 1 else "2"
    render(out / "model.gltf", ROOT / f"pipeline/manual-review/{REF}-render{n}.png", az=az)
    for r in (extra_refs or []):
        shutil.copy(ROOT / f"pipeline/manual-review/{REF}-render{n}.png",
                    ROOT / f"pipeline/manual-review/{r}-render{n}.png")
    print(REF, gers, res, "held" if held else "publishable")
