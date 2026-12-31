---
nrhp_ref: 07001095
name: Billado Block
state: vermont
county: Franklin
city: Enosburg
address: 371 Main St.
gers_id: 3e637668-80e3-427e-8260-6b3683712628
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix lands: red
  stretcher-bond brick, stepped quoins, corbelled cornice and belt course, cast-iron storefront projection
  with plate glass. Remaining: storefront small against east facade with Doric columns/recessed entries
  unreadable, upper windows read about three bays not 4x6, hood moldings weak. Photos placeholder, Section
  7 only. No regression.'
lon: -72.8044709625
lat: 44.9099837125
eave_height_m: 10.4
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001095.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001095.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001095
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix lands: red
    stretcher-bond brick, stepped quoins, corbelled cornice and belt course, cast-iron storefront projection
    with plate glass. Remaining: storefront small against east facade with Doric columns/recessed entries
    unreadable, upper windows read about three bays not 4x6, hood moldings weak. Photos placeholder, Section
    7 only. No regression.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3.5
  - 3
footprint_problem: 'merged: footprint includes front projection/attached one-story store; main block +
  projection modelled'
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.8044709625
  lat: 44.9099837125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000067c00fbd7b3352c00299428c7c744640498a236a7d3352c03d3b2a487d7446402569ed6c7e3352c0934b2da578744640439fd9bf7c3352c057a945e977744640ea28626c7c3352c0e02af46679744640c7b13f9a7b3352c0ecd8ad0a797446408b8285387b3352c06279a1ca7a7446407959130b7c3352c0c10b11267b74464067c00fbd7b3352c00299428c7c744640
  bbox:
  - -72.8045914
  - 44.9099094
  - -72.8043958
  - 44.9100733
publishable: false
---

# 07001095 — Billado Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.50); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- Italianate flat-roof three-story 4x6-bay brick commercial block c.1885, granite foundation, stretcher-bond red brick (Section 7).
- Segmental 2/2 upper windows with hood moldings/keystones, stepped quoins, corbelled cornice and belt course.
- East cast-iron storefront with plate glass, recessed entries and Doric columns; Photos PDF placeholder.

## Match decision

confident: footprint 5.3m, plan front projection matches storefront/attached store. Chosen 3e637668-80e3-427e-8260-6b3683712628 score 34.7, dist 5.3m,
area 164.9m2, Overture height 8.2, name None,
evidence ['dist 5.3m']. Anchor = footprint ring vertex-mean
(-72.8044709625, 44.9099837125), never the NRHP point [-72.80465185799994, 44.909954508000055].
Footprint problem: merged: footprint includes front projection/attached one-story store; main block + projection modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 10.4m/flat 10.9m three stories; Overture height 8.2m under-reads.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): East cast-iron storefront with plate glass, recessed entries and Doric columns is a blank one-story projection; stepped quoins, corbelled cornice, belt course and hood moldings/keystones are absent, and red stretcher-bond brick renders beige. Photos placeholder, judged on Section 7.

Fix applied: cast-iron storefront with plate glass, Doric columns and recessed entries, stepped quoins, corbelled cornice, belt course, hood moldings. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
