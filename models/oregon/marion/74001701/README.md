---
nrhp_ref: '74001701'
nrhp_refs_all:
- '75001591'
- '73001580'
- '74001701'
name: Pleasant Grove Presbyterian Church
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 1313 Mill St. SE
gers_id: b86785b9-b5d7-4f64-a8d1-ce2aaeaa4db1
status: held
publishable: false
held_reason: 'footprint-merged-or-wrong: 1140m2/51x40m vs church ~30ft square (~84m2)'
lon: -123.0270097
lat: 44.9344147
eave_height_m: 3.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001701.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001701.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001701
quality:
  verdict: held
  held_reason: 'footprint-merged-or-wrong: 1140m2/51x40m vs church ~30ft square (~84m2)'
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held independentReview: azimuth
    to porch front; held confirmed (1140m2 vs ~30ft-square meetinghouse)'
sculpt: sculpt.py
source_script: pipeline/manual/74001701.py
model_file: models/oregon/marion/models-by-gers/b86785b9-b5d7-4f64-a8d1-ce2aaeaa4db1.gltf
index: models/oregon/marion/index.yaml
---

# 74001701 — Pleasant Grove Presbyterian Church

1313 Mill St. SE, Salem, Marion County, Oregon.

Status **held** — held: footprint-merged-or-wrong: 1140m2/51x40m vs church ~30ft square (~84m2). GERS `b86785b9-b5d7-4f64-a8d1-ce2aaeaa4db1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001701.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: footprint-merged-or-wrong: 1140m2/51x40m vs church ~30ft square (~84m2)

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held independentReview: azimuth to porch front; held confirmed (1140m2 vs ~30ft-square meetinghouse)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001701 — Methodist Mission Parsonage (Salem)**

Verdict: Held for rematch
Held reason: Footprint 1140m2 merged Thomas Kay complex same GERS as Boon/Lee; nomination parsonage 24x32ft (71m2); needs footprint split/rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1841 Methodist Mission Parsonage 24x32ft 2st 24ft high horizontal plank walls lap siding, gable 6/12 molded cornice overhanging eaves, formal two doors flanked sash + four above, single-storey porch, eccentric chimney; photo white 2st porch house

Model: bespoke `pipeline/manual/74001701.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 1140 m2, GERS `b86785b9-b5d7-4f64-a8d1-ce2aaeaa4db1`).
Eave 6.0 m, total 8.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
foundation plinth; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD packet excluded from manifest by coordinator.

Files: script `pipeline/manual/74001701.py`; packet `models/oregon/by-gers/b86785b9-b5d7-4f64-a8d1-ce2aaeaa4db1/model.gltf` +
`metadata.json` (200459 bytes, sha256 3a66b64400d8…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/74001701-Text.pdf), nomination photos viewed (conflation/oregon/cache/74001701-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: held confirmed (shared Thomas Kay packet, packet owner); white-painted wall, single-storey porch narrowed. Regenerated bespoke script (no procedural generator), render3 saved: render3.

Shared packet care: Boon/Lee/Methodist Parsonage share one merged Thomas Kay GERS packet; each script regenerated to its own render3, Methodist Parsonage (74001701) regenerated last as packet owner, all three held with machine-readable held flag, no promotion.
