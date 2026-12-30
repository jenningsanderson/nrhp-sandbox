---
nrhp_ref: '81000364'
nrhp_refs_all:
- '81000364'
name: Trident School
state: montana
county: Gallatin
county_slug: gallatin
city: Trident
address: S of Trident
gers_id: 9efa0320-f513-4814-a681-ca7fe9061d3c
status: held
publishable: false
held_reason: Latest Overture splits double-length Trident School into 9efa0320 (65.8m2) + d6d00dec (39.8m2);
  sculpted fragment footprint-fit 2/5, held from manifest pending footprint merge/redraw.
lon: null
lat: null
eave_height_m: 3.7
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000364.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000364.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000364
quality:
  verdict: held-unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Held status with held_reason recorded; no judge verdict or rubric scores recorded, sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: Latest Overture splits double-length Trident School into 9efa0320 (65.8m2) + d6d00dec (39.8m2);
    sculpted fragment footprint-fit 2/5, held from manifest pending footprint merge/redraw.
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/81000364.py
model_file: models/montana/gallatin/models-by-gers/9efa0320-f513-4814-a681-ca7fe9061d3c.gltf
index: models/montana/gallatin/index.yaml
---

# 81000364 — Trident School

S of Trident, Trident, Gallatin County, Montana.

Status **held** — held: Latest Overture splits double-length Trident School into 9efa0320 (65.8m2) + d6d00dec (39.8m2); sculpted fragment footprint-fit 2/5, held from manifest pending footprint merge/redraw.. GERS `9efa0320-f513-4814-a681-ca7fe9061d3c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000364.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000364 Trident School — REVIEW (Tier C tranche 2 Gallatin 2026-12-28)**

Match: matched GERS 9efa0320-f513-4814-a681-ca7fe9061d3c assumptive=True tier C distanceM 51.8
Evidence: Nearest 9efa0320 (52m, 65.8m2) + d6d00dec (70m, 39.8m2 W) are ML split fragments of double-length school; neither roots whole form. Sculpted on 9efa, judge footprint-fit 2/5 HELD pending footprint merge/redraw; 380d8cb0/d122caa3 (>1100m2 S) rejected: Trident cement plant industrial scale

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000364.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000364.pdf (cache conflation/tierc-t2/cache/81000364-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: dormer/porch/vestibule/cupola/viewpoint)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: {'massingRoof': 3, 'openingsBays': 3, 'features': 3.5, 'materials': 3.5, 'footprintFit': 2} mean 3.0. Footprint-fit >=2.5 required to publish.

### Gaps
- HELD footprint-fit 2/5: split footprint, model is E fragment only
- Needs footprint merge of 9efa+d6d0 or redraw

Result: held — Latest Overture splits double-length Trident School into 9efa0320 (65.8m2) + d6d00dec (39.8m2); sculpted fragment footprint-fit 2/5, held from manifest pending footprint merge/redraw.
