---
nrhp_ref: '80003318'
nrhp_refs_all:
- '80003318'
name: Eddings-Provost House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 364 Vista St.
gers_id: 0a9db3f9-dae5-43cb-840f-34bbc4d85732
status: finished
publishable: true
held_reason: null
lon: -122.7111145893534
lat: 42.19298654070275
eave_height_m: 6.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003318
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held independentReviewNote: same-agent
    critical judge second/third pass (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/80003318.py
model_file: models/oregon/jackson/models-by-gers/0a9db3f9-dae5-43cb-840f-34bbc4d85732.gltf
index: models/oregon/jackson/index.yaml
---

# 80003318 — Eddings-Provost House

364 Vista St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `0a9db3f9-dae5-43cb-840f-34bbc4d85732`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003318.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Polygon oversize merges veranda/rear mass

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003318 — Eddings-Provost House (Ashland)**

Verdict: Held for rematch
Held reason: Footprint only 45m2 7x7m vs nomination 36x32ft house plus west bay (107m2+); partial/wrong footprint needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Queen Anne/Eastlake Eddings-Provost 36x32ft + west 2.5st polygonal bay, steep gables imbricated shingles, wraparound veranda tapered columns, stone foundation; photo north front

Model: bespoke `pipeline/manual/80003318.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 45 m2, GERS `e28b832c-195c-4e74-b04d-c49ccc66b238`).
Eave 7.0 m, total 10.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
veranda/bay/gablet added; undersize held flag retained. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/80003318.py`; packet `models/oregon/by-gers/e28b832c-195c-4e74-b04d-c49ccc66b238/model.gltf` +
`metadata.json` (90141 bytes, sha256 ea448b106d32…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/80003318-Text.pdf`), nomination photos viewed (`80003318-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed; veranda narrowed/wrap, polygonal bay raised to 2.5-story, gable enlarged. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held confirmed: Footprint only 45m2 7x7m vs nomination 36x32ft house plus west bay (107m2+); partial/wrong footprint needs rematch
