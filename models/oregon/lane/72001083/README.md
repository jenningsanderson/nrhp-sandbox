---
nrhp_ref: '72001083'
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
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001083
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
  judge_summary: 'Review verdicts: Verdict: **HELD**.'
sculpt: sculpt.py
source_script: pipeline/manual/72001083.py
model_file: models/oregon/lane/models-by-gers/9edd8339-ccb2-4241-a01b-77e80563aee3.gltf
index: models/oregon/lane/index.yaml
---

# 72001083 — Villard Hall

University of Oregon, Eugene, Lane County, Oregon.

Status **held** — held: Latest Overture footprint 9edd8339 2740m2 merges Villard Hall (115x69ft) with University Theatre west, duplicate GERS for 72001083/72001082 combined listing; east block not delineated to Villard depth, footprint-fit 2/5, held pending split/rematch.. GERS `9edd8339-ccb2-4241-a01b-77e80563aee3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/72001083.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint merged/oversize + duplicate GERS; see heldReason

## Gaps

- HELD duplicate + merged footprint: 78.7x44.6m/2740m2 vs nomination 35x21m; theatre/additions merged, historic block placed at east envelope only
- Render1: mansard read as hip, tower caps squat - mansard steepened/inset, caps raised, porch enlarged

## Judge / review summary

Review verdicts: Verdict: **HELD**.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**72001083 Villard Hall — REVIEW**

Status: **HELD**

Evidence: Text+Photos read/viewed. 115x69ft brick/concrete, 2 stories+basement, corner mansard towers, 1-3-1 windows, central salient/porches. Sculpted at east envelope.

Iteration (render1 -> render2, vs photo): Render1 mansard read as hip/towers squat; steepened mansard, raised caps, enlarged porch.

Gaps/held: HELD: duplicate GERS with 72001082 + merged footprint 78.7x44.6m vs 35x21m (University Theatre joined west). Not publishable as sited; needs rematch/split.

Script: `pipeline/manual/72001083.py` · Renders: render1, render2

### Independent review (render3, 2026-12-27)

Reviewer did not sculpt the original. Cache nomination text read and
photos viewed (substitute sources labelled where NPS not digitized);
render2 compared against photos.

Largest defect: Dark pointed pyramid tower caps and dark hip vs photo pale truncated mansard troncs over dark stone walls.

Fix: Truncated pale mansard frustums with flat caps, oeil-de-boeuf in mansard, pale main mansard, darkened walls; HELD unchanged (duplicate GERS + merged footprint). Reran `python3 pipeline/manual/72001083.py 3` -> render3,
viewed render3. Metadata iterations=3 with `independentReview` record.

Verdict: **HELD**.
