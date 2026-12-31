---
nrhp_ref: '86003060'
name: Ritchie Block
state: vermont
county: Bennington
city: Bennington
address: 465--473 Main St.
gers_id: 2c74aa5c-74c3-4dd0-8a1d-9cf35b63ba79
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; 1-story ell-plan
  rear extension with open notch, heavy entablature/modillions, storefront cornice/pillars and segmental-arched
  side/rear openings fix the stage-3 rear-slab discrepancy with the 13x4-bay flat-roof massing retained;
  still held because the documented yellow-glazed front vs red-brick other elevations is not modelled
  (single wall material, flagged in README), arched openings render garbled/occluded, and rear ell walls
  are blank.
lon: -73.19507415714286
lat: 42.877869371428574
eave_height_m: 12.0
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003060
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; 1-story ell-plan
    rear extension with open notch, heavy entablature/modillions, storefront cornice/pillars and segmental-arched
    side/rear openings fix the stage-3 rear-slab discrepancy with the 13x4-bay flat-roof massing retained;
    still held because the documented yellow-glazed front vs red-brick other elevations is not modelled
    (single wall material, flagged in README), arched openings render garbled/occluded, and rear ell walls
    are blank.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  - 3.0
footprint_problem: footprint merges main block and 1-story rear extension
sculpt: sculpt.py
anchor:
  lon: -73.19507415714286
  lat: 42.877869371428574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000087b7184d784c52c05016630564704540a2fdfe837e4c52c05501adaf647045401e053ef57e4c52c0d72c3cd45b7045407e3b89087f4c52c013ef004f5a704540088ac4a97b4c52c01f9dbaf2597045403efc46857b4c52c0e8ab9ad65c70454004a84eac784c52c0d71297885c70454087b7184d784c52c05016630564704540
  bbox:
  - -73.1952535
  - 42.877745
  - -73.1948426
  - 42.8780727
publishable: false
---

# 86003060 — Ritchie Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 8782607c536695d1a26360160f8a4e71), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- 1895-96 Classical Revival block: 3-story flat-roofed main block 13 bays (103ft) x 4 bays (53ft), yellow glazed brick granite-trimmed north facade, four storefronts, heavy stamped-tin entablature (Sec.7).
- Other elevations red brick with segmental-arched openings; contemporary 1-story rear extension south of ell plan.

## Match decision

matched score 35.4, nearest 4.6m, 465-473 Main St. Footprint problem: footprint merges main block and 1-story rear extension.
Anchor = footprint ring vertex-mean (-73.19507415714286, 42.877869371428574), never the NRHP point.
Eave 12.0m, total 14.0m; Overture height 14.0.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.00/5** (massing_roof 3.5,
openings_bays 3.0, features 2.5, materials_color 3.0,
footprint_fit 3.0). Largest discrepancy: Rear extension is a full-depth 4.6m slab rather than the 1-story ell-plan extension; all elevations are yellow brick where non-main elevations are red brick with segmental-arched openings, and the heavy stamped-tin entablature/storefront pillars are plain bands/rectangles.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Rear extension rebuilt from a full-depth slab into the documented 1-story ell plan (long leg + shorter return, notch left open), heavy stamped-tin entablature with modillion brackets and a storefront cornice on granite-trim pillars added to the yellow-brick front, and segmental-arched openings with trim arch bands added on the non-main (red-brick) elevations; wall colour itself remains the single wall material, so the yellow/red split is read through the arched openings and is flagged.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 8782607c536695d1a26360160f8a4e71). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
