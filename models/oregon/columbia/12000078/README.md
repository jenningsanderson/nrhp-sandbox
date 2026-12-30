---
nrhp_ref: '12000078'
nrhp_refs_all:
- '12000078'
name: Clatskanie IOOF Hall
state: oregon
county: Columbia
county_slug: columbia
city: Clatskanie
address: 75 S. Nehalem St.
gers_id: fde94bee-0cfc-43c6-a8bd-03c92f18164a
status: finished
publishable: true
held_reason: null
lon: -123.20401204
lat: 46.10362554
eave_height_m: 8.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000078
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/12000078.py
model_file: models/oregon/columbia/models-by-gers/fde94bee-0cfc-43c6-a8bd-03c92f18164a.gltf
index: models/oregon/columbia/index.yaml
anchor:
  lon: -123.20401204
  lat: 46.10362554
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000986da7ad11cd5ec0e4e8e04f430d4740188dc6eb0bcd5ec021e527d53e0d47400dbaced009cd5ec0604c4409440d47408d9aaf920fcd5ec02250fd83480d4740986da7ad11cd5ec0e4e8e04f430d4740
  bbox:
  - -123.204204
  - 46.10348
  - -123.2037241
  - 46.1037755
  index_anchor_offset_m: 3.72
---

# 12000078 — Clatskanie IOOF Hall

75 S. Nehalem St., Clatskanie, Columbia County, Oregon.

Status **finished**. GERS `fde94bee-0cfc-43c6-a8bd-03c92f18164a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000078.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**12000078 — Clatskanie IOOF Hall (Clatskanie)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Photos embedded in Text PDF (Photos PDF is stub).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1926 IOOF Hall 2st reinforced concrete brick facade, eclectic two-part commercial 3 bays, theatre/retail ground + lodge/offices above, board-formed concrete secondary facades; embedded photos brick front + concrete side

Model: bespoke `pipeline/manual/12000078.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 630 m2, GERS `fde94bee-0cfc-43c6-a8bd-03c92f18164a`).
Eave 7.6 m, total 8.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
raised central parapet block; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/12000078.py`; packet `models/oregon/by-gers/fde94bee-0cfc-43c6-a8bd-03c92f18164a/model.gltf` +
`metadata.json` (159185 bytes, sha256 4ef1929d668e…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/12000078-Text.pdf), embedded exterior photos in Text PDF viewed (Photos PDF is stub), render2 compared, render3 saved.
Largest discrepancy fix: eave raised for tall theatre/lodge storeys, arched loggia + storefront added to brick front, parapet raised with eave. Regenerated bespoke script (no procedural generator), render3 saved: render3.
