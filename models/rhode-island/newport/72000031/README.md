---
nrhp_ref: '72000031'
name: Rogers, Joseph, House
state: rhode-island
county: Newport
city: Newport
address: 37 Touro St.
gers_id: e7691daf-319c-42bc-bc22-a27add0aba58
overture_version: 3
status: held
lon: -71.3141512
lat: 41.4897104
eave_height_m: 9.6
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000031.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000031.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000031
sculpt: sculpt.py
anchor:
  lon: -71.3141512
  lat: 41.4897104
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f98ac97619d451c011c248d4b0be4440218bd9371cd451c040fe2d5cb1be444009d341a81cd451c0f486fbc8adbe444004d48a251bd451c0a12c7c7dadbe4440e059cc191bd451c0fab9fce2adbe4440a5e892bb19d451c0e31b0a9fadbe4440f98ac97619d451c011c248d4b0be4440
  bbox:
  - -71.3142491
  - 41.4896695
  - -71.3140542
  - 41.4897876
publishable: false
held_reason: provisional reassignment, published coords inside footprint, top candidate
  wrong/merged; identity provisional
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: provisional reassignment, published coords inside footprint, top candidate
    wrong/merged; identity provisional
  sculptor_agent: a753997f-7b9e-46a4-9582-151a08daebc6
  judge_agent: 2321ecea-901f-442d-87a0-90d776601296
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000031 — Rogers, Joseph, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified standalone (see report). Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- c.1790 three-story five-bay clapboarded house on stone foundation, hipped roof, abuts Touro St sidewalk facing Washington Square north; 12/12 sash first/second stories, shorter 8/8 third floor just below main cornice; carved central doorway, six-panel door between fluted composite half-columns supporting dentilled pediment with leaded fanlight; basically square plan, internal-wall chimneys (removed); shallow two-story rear ell part gable-capped. Photo 1: dark clapboard, white doorway surround, five-bay north facade.

## Match decision

Top candidate d1907ab0 JPT Film & Events Center 25.9/14.1m area530 rejected as wrong/merged named theatre building. Reassigned e7691daf v3 (stored score 16.5/23.5m from NRHP point, area166m2): published coordinates 41.48972,-71.31417 fall inside this footprint, 14x12m square plan matches documented square plan, north facade on Touro St. Provisional reassignment flagged.
Chosen GERS e7691daf-319c-42bc-bc22-a27add0aba58 (Overture version 3).
Anchor = footprint ring vertex-mean (-71.31415120, 41.48971035), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented palette/texture in `sculpt.py`,
   panelized walls/roofs, openings proud; eave 9.6m / total 12.0m
   from documented storeys/form.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Judge reviews

# Judge review — 72000031 Rogers, Joseph, House

Independent critical judge (Newport tranche N6; did not sculpt these).
Scored against nomination Section 7 + Photos in cache-newport-6 and own
facade-facing z-buffer renders (cache-newport-6/judge/72000031-sheet.png (own z-buffer renders: from +z/-z/+x/-x facade-facing, two isometrics, top; +z=south, -z=north, +x=east, -x=west)), not the
sculptor's isometric rear-biased render. Candidate hash verified equal to
rounds/stage-3.gltf (sha256 match) before scoring; geometry unchanged.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 4/4/3.5/3.5/3 = 3.60
Verdict: PASS
Largest discrepancy: hipped roof is too steep/tall and the carved doorway renders dark where the photo shows a white door and surround; rear elevation is comparatively blank
footprintProblem: unsure-match

## Identity / match assessment

Provisional reassignment accepted as the best available identity, not
confirmed: top candidate JPT Film & Events Center (named theatre, 530 m2)
was correctly rejected as a wrong/merged building. I verified the
published coordinates 41.48972,-71.31417 fall inside the chosen
e7691daf footprint (168 m2 by WKB, ~16.3x13.1 m bbox), the near-square
plan matches Section 7's "basically square in plan", and the modelled
five-bay facade faces north to Touro St as documented. That convergence
(coordinates-inside + square plan + street facade) is real evidence, but
with no name/address match on the footprint itself it stays
provisional/unsure-match and the anchor unverified.

## Per-category justification

- Massing/roof 4/5: three-storey near-square block, hipped roof and
  shallow two-storey rear gable ell match Section 7/photo 1. Roof rise
  reads steeper than the shallow hip in the photo.
- Openings/bays 4/5: north facade is correctly five bays, tall 12/12-type
  sash on floors 1-2 and shorter third-floor windows just below the
  cornice; side elevations three bays. Rear is sparse (one window plus
  ell windows) — plausible but unverified.
- Features 3.5/5: central pedimented doorway with half-columns and
  fanlight present; two small internal chimney caps (Section 7 says
  internal-wall chimneys, removed — caps are a reasonable trace, not
  invented stacks). Door leaf renders near-black vs white in photo.
- Materials/color 3.5/5: dark clapboard with light cornice/door surround
  matches the dark facade in the B&W photo; window trim is lighter than
  photographed and the roof is brown-grey rather than weathered shingle.
- Footprint fit 3/5: model fills the reassigned footprint with the ell
  to the rear; capped at 3 because identity is provisional (above), not
  because of plan mismatch.

## Fix list (next round, largest first)

1. Flatten the hip to the photographed shallow pitch.
2. Make door leaf and surround white; darken window trim.
3. Fenestrate the rear elevation on the documented rhythm or label it
   inferred; confirm identity against a named/address source before
   clearing unsure-match.
