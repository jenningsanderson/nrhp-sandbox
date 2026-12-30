---
nrhp_ref: '91000055'
nrhp_refs_all:
- '91000055'
name: Erickson--Larsen Ensemble
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 3025--3027 Marine Dr.
gers_id: 2f9919e8-486c-4aff-b9f1-836d589e36e8
status: held
publishable: false
held_reason: Ensemble of two contributing buildings (1877 house + c1885 apartment); single 112m2 footprint
  is only one/fragment and identity ambiguous vs photo; needs split/rematch
lon: -123.8102391
lat: 46.190541
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000055.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000055.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000055
quality:
  verdict: held
  held_reason: Ensemble of two contributing buildings (1877 house + c1885 apartment); single 112m2 footprint
    is only one/fragment and identity ambiguous vs photo; needs split/rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/91000055.py
model_file: models/oregon/clatsop/models-by-gers/2f9919e8-486c-4aff-b9f1-836d589e36e8.gltf
index: models/oregon/clatsop/index.yaml
---

# 91000055 — Erickson--Larsen Ensemble

3025--3027 Marine Dr., Astoria, Clatsop County, Oregon.

Status **held** — held: Ensemble of two contributing buildings (1877 house + c1885 apartment); single 112m2 footprint is only one/fragment and identity ambiguous vs photo; needs split/rematch. GERS `2f9919e8-486c-4aff-b9f1-836d589e36e8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000055.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Ensemble of two contributing buildings (1877 house + c1885 apartment); single 112m2 footprint is only one/fragment and identity ambiguous vs photo; needs split/rematch

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000055 — Erickson--Larsen Ensemble (Astoria)**

Verdict: Held for rematch
Held reason: Ensemble of two contributing buildings (1877 house + c1885 apartment); single 112m2 footprint is only one/fragment and identity ambiguous vs photo; needs split/rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Erickson-Larsen ensemble: 1877 1.5st house gable roof wall gable N front small symmetrical porch + S kitchen T addition, and c1885 apartment house abutting Marine Dr, vernacular Italianate/Gothic weatherboard; photo house gable porch bay

Model: bespoke `pipeline/manual/91000055.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 112 m2, GERS `2f9919e8-486c-4aff-b9f1-836d589e36e8`).
Eave 5.6 m, total 8.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
brick chimney behind front gable; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD packet excluded from manifest by coordinator.

Files: script `pipeline/manual/91000055.py`; packet `models/oregon/by-gers/2f9919e8-486c-4aff-b9f1-836d589e36e8/model.gltf` +
`metadata.json` (95292 bytes, sha256 6b35cf76a957…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/91000055-Text.pdf), nomination photos viewed (conflation/oregon/cache/91000055-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: held confirmed (two-building ensemble, single footprint); porch/bay/wall-gable reduced to photo scale. Regenerated bespoke script (no procedural generator), render3 saved: render3.
