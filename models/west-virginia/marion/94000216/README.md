---
nrhp_ref: '94000216'
name: Fairmont Normal School Administration Building
state: west-virginia
county: marion
city: Fairmont
address: Jct. of Locust Ave. and Bryant St.
gers_id: ef0c6d53-a7ff-4b3a-81bd-a7eba37699cf
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.16020552222223
lat: 39.48283498888889
eave_height_m: 13.5
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000216.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000216.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000216
anchor:
  lon: -80.16020552222223
  lat: 39.48283498888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000090b3fa34380a54c000581d39d2bd43403325485b4b0a54c023707f89d3bd43402d4e6b894b0a54c0af0f4647cdbd43405a304c01440a54c0d3d1bbc2ccbd4340ae5cb928440a54c064b8f072c7bd4340b0ca85ca3f0a54c0e8dec325c7bd43409e5f94a03f0a54c0af850fdbccbd4340013e2e60380a54c050c58d5bccbd434090b3fa34380a54c000581d39d2bd4340
  bbox:
  - -80.1608604
  - 39.48264
  - -80.1596806
  - 39.4830181
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000216 — Fairmont Normal School Administration Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, held pending judge).

## Evidence

Section7: Fairmont Normal Administration (Hardway Hall) large three-story Neo-Classical, light brick limestone/terra-cotta, symmetrical facade eight Ionic fluted Indiana limestone columns, ornamented cornices/lintels granite steps, east wing original west wing 1927 matching, auditorium. Footprint 2485m2 100x39m merged campus/additions - flag merged/oversize; model central block + east/west wings + column portico inside footprint, partial trace.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/94000216-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 35.4, dist 4.6m, area 2485.2m2, name Hardway Hall, evidence ['dist 4.6m']; flag: merged campus footprint; Hardway Hall current name.
Anchor = footprint ring vertex-mean (-80.16020552222223, 39.48283498888889), never the NRHP point [-80.16017779399994, 39.48303713200005].
Footprint 2485.2 m2, dist 4.6 m, score 35.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Hardway Hall.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (brick), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 13.5 m, total 15.0 m. 3 monumental stories; Overture h6.67 implausibly low, not used.
No Mapillary used. No self-judge; held pending independent judge.

## Stage-5 fix (held, awaiting re-judge)

Rebuilt with regularised wings (lower/shallower than central block, eight bays x three floors front and rear, four-bay ends, cornices, lintels, watertables) instead of near-blank slabs; central block with flanking fenestration, eight Ionic columns with capitals/bases, entablature/attic, granite steps and rear auditorium volume with arched windows. Merged campus footprint remains partial trace.

`rounds/stage-5.gltf` is identical to `candidate.gltf`; `sculpt.py` is the clean final script (no arguments, writes candidate). Render regenerated and viewed. Status remains HELD pending independent re-judge; fix agent did not judge. JUDGE.md and county index unchanged.

## Stage-6 fix (held, awaiting re-judge)

Flat roofs made legible: pale long-strip flat caps on central block, both wings and auditorium (single diagonal caps removed) with raised parapet coping bands; sash meeting rails on wing and central fronts. Merged campus footprint remains partial trace.

`rounds/stage-6.gltf` is identical to `candidate.gltf`; `sculpt.py` is the clean final script (no arguments, writes candidate). Render regenerated and viewed. Status remains HELD pending independent re-judge; fix agent did not judge. JUDGE.md and county index unchanged.

## Judge reviews

# Judge review — 94000216 Fairmont Normal School Administration Building

Independent judge (did not sculpt this model). Render, README and sculpt.py
compared against cache-wv8 nomination Text/Photos (Section 7 and photo sheet).
Regression/detail pass included: window regularity, bay rhythm, and silhouette
details checked against NPS text/images; no complexity credited without evidence.

Scores: massing/roof 3.0, openings/bays 2.0, features 3.0, materials/color 3.0, footprint fit 2.0 (mean 2.60)

Final scores: massing/roof 3.0, openings/bays 2.0, features 3.0, materials/color 3.0, footprint fit 2.0 (mean 2.60)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean >=3.5, no category <3, footprint >=3)

## Findings

Central block, flanking wings and eight-column Ionic portico capture the headline composition and light-brick palette. Wings in render are oversized near-blank slabs with sparse tiny windows versus photo/Section 7 regular fenestration, ornamented cornices/lintels and granite steps; symmetry/window rhythm is weak. Footprint is merged campus/additions at 2485.2 m2, model only partially traces it, so footprint fit fails despite Hardway Hall name match.

**Largest fix:** Reduce/regularise wing massing to documented building, add full window rhythm/cornices/steps, and resolve merged-campus footprint to the Administration Building.

Final scores: 3.0/2.0/3.0/3.0/2.0 = 2.60
Verdict: HELD
Largest discrepancy: see judge findings above.
footprintProblem: merged

## Re-judge — stage 5 (independent, did not sculpt/fix)

Regularised eight-bay wings, eight-column Ionic portico, entablature, granite steps and light-brick/limestone palette now match the Neo-Classical composition; roof form and merged-campus footprint fit hold it back. Candidate verified identical to `rounds/stage-5.gltf`; render compared with cache-wv8 nomination Text/Photos and README evidence. Pass bar: mean >=3.5, no category <3, footprint >=3 (massing/openings/features/materials/footprint).

Final scores: 3.0/3.5/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: merged campus footprint (2485.2 m2) remains a partial trace, and large dark hip roofs over central block/wings dominate where the photo shows a low/flat roofline.
footprintProblem: merged

## Re-judge — stage 6 (independent, did not sculpt/fix)

Flat/low roofs replacing the stage-5 hips, regularised wing fenestration, eight-column Ionic portico with entablature, granite steps and light-brick/limestone palette now match the Neo-Classical composition in photo/Section 7; merged campus footprint (2485.2 m2) remains a partial trace and caps the verdict. Candidate verified identical to `rounds/stage-6.gltf`; render compared with cache-wv8 nomination Text/Photos and README evidence. Regression/detail pass: window regularity, bay rhythm and silhouette details checked; no complexity credited without evidence. Pass bar: mean >=3.5, no category <3, footprint >=3 (massing/openings/features/materials/footprint).

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: merged campus/additions footprint (2485.2 m2) is only partially traced by the Administration Building model.
footprintProblem: merged
