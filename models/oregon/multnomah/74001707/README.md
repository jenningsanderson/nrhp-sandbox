---
nrhp_ref: '74001707'
nrhp_refs_all:
- '74001707'
name: First National Bank
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 401 SW 5th Ave.
gers_id: 48f0acf4-6662-49bb-8a68-d297b4bf2763
status: finished
publishable: true
held_reason: null
lon: -122.6769673
lat: 45.520725719999994
eave_height_m: 15.8
total_height_m: 18.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001707.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001707.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001707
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
source_script: pipeline/manual/74001707.py
model_file: models/oregon/multnomah/models-by-gers/48f0acf4-6662-49bb-8a68-d297b4bf2763.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6769673
  lat: 45.520725719999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000010ff55ec54ab5ec0ae3c92dcabc2464003d59a4157ab5ec0ac414e4ea3c246403cbb213251ab5ec084a0fe0ea0c2464049e5dcdc4eab5ec0869b429da8c2464010ff55ec54ab5ec0ae3c92dcabc24640
  bbox:
  - -122.6772007
  - 45.5205096
  - -122.6766884
  - 45.5208698
  index_anchor_offset_m: 4.36
---

# 74001707 — First National Bank

401 SW 5th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `48f0acf4-6662-49bb-8a68-d297b4bf2763`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001707.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001707 — First National Bank (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1916 First National Bank Neo-Classical Greek Doric marble 100x100ft square 2 storeys+basement, pediment on 4 columns 5th Ave, entablature/cornice anthemion lion masks Stark piers, triglyph frieze, set-back attic skylight storey flat roof; photo colonnade pediment marble block

Model: bespoke `pipeline/manual/74001707.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 960 m2, GERS `48f0acf4-6662-49bb-8a68-d297b4bf2763`).
Eave 15.8 m, total 18.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
broad pediment over 5th Ave colonnade was absent; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/74001707.py`; packet `models/oregon/by-gers/48f0acf4-6662-49bb-8a68-d297b4bf2763/model.gltf` +
`metadata.json` (195061 bytes, sha256 eec9c6f1e08a…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/74001707-Text.pdf), nomination photos viewed (conflation/oregon/cache/74001707-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: pediment widened/lowered to colonnade scale (tiny in render2), columns raised to entablature, attic skylight storey reduced. Regenerated bespoke script (no procedural generator), render3 saved: render3.
