---
nrhp_ref: '72001082'
nrhp_refs_all:
- '72001083'
- '72001082'
name: Villard Hall
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: University of Oregon
gers_id: 9edd8339-ccb2-4241-a01b-77e80563aee3
status: held
publishable: false
held_reason: Latest Overture footprint 9edd8339 2740m2 merges Villard Hall (115x69ft) with University
  Theatre west, duplicate GERS for 72001083/72001082 combined listing; east block not delineated to Villard
  depth, footprint-fit 2/5, held pending split/rematch.
lon: -123.0767808
lat: 44.0471371
eave_height_m: 11.0
total_height_m: 17.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001082
quality:
  verdict: held
  held_reason: Latest Overture footprint 9edd8339 2740m2 merges Villard Hall (115x69ft) with University
    Theatre west, duplicate GERS for 72001083/72001082 combined listing; east block not delineated to
    Villard depth, footprint-fit 2/5, held pending split/rematch.
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint merged/oversize + duplicate GERS; see heldReason
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **HELD (duplicate)**.'
sculpt: sculpt.py
source_script: pipeline/manual/72001082.py
model_file: models/oregon/lane/models-by-gers/9edd8339-ccb2-4241-a01b-77e80563aee3.gltf
index: models/oregon/lane/index.yaml
---

# 72001082 — Villard Hall

University of Oregon, Eugene, Lane County, Oregon.

Status **held** — held: Latest Overture footprint 9edd8339 2740m2 merges Villard Hall (115x69ft) with University Theatre west, duplicate GERS for 72001083/72001082 combined listing; east block not delineated to Villard depth, footprint-fit 2/5, held pending split/rematch.. GERS `9edd8339-ccb2-4241-a01b-77e80563aee3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/72001082.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint merged/oversize + duplicate GERS; see heldReason

## Gaps

- HELD duplicate + merged footprint: 78.7x44.6m/2740m2 vs nomination 35x21m; theatre/additions merged, historic block placed at east envelope only
- Render1: mansard read as hip, tower caps squat - mansard steepened/inset, caps raised, porch enlarged

## Judge / review summary

Review verdicts: Verdict: **HELD (duplicate)**.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**72001082 Deady and Villard Halls, University of Oregon — REVIEW**

Status: **HELD (duplicate)**

Evidence: Text+Photos read/viewed: Deady and Villard are separate buildings. Same GERS 9edd8339-ccb2-4241-a01b-77e80563aee3 and identical footprint as 72001083 - modelled once in 72001083.py, both refs in packet metadata, renders copied.

Iteration (render1 -> render2, vs photo): Same render1->2 fixes as 72001083.

Gaps/held: HELD duplicate + merged footprint; Deady Hall not in this footprint. Needs own footprint/rematch.

Script: `pipeline/manual/72001082.py` · Renders: render1, render2

### Independent review (render3, 2026-12-27)

Reviewer did not sculpt the original. Cache nomination text read and
photos viewed (substitute sources labelled where NPS not digitized);
render2 compared against photos.

Largest defect: Same model as 72001083: dark pointed caps vs pale truncated mansards; Deady Hall separate building not in footprint.

Fix: Same mansard fix via delegated 72001083.py; HELD duplicate unchanged, needs own footprint/rematch. Reran `python3 pipeline/manual/72001082.py 3` -> render3,
viewed render3. Metadata iterations=3 with `independentReview` record.

Verdict: **HELD (duplicate)**.
