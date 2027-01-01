---
nrhp_ref: '84003065'
name: Jefferson County Courthouse
state: oklahoma
county: jefferson
city: Waurika
address: N. Main St.
gers_id: c391056c-2972-4630-8a46-5491a31fde48
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; below judge pass bar (mean 2.8, verdict HELD); ships with quality
  noted, iteration continues; identity_held: merged footprint, main square block modelled;
  awaiting judge'
lon: -98.00112439
lat: 34.16555187
eave_height_m: 15.0
total_height_m: 16.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003065
sculpt: sculpt.py
anchor:
  lon: -98.00112439
  lat: 34.16555187
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000a9177c9a138058c0a6cfb3fe3b154140ad1397e3158058c0764b17073c1541403ce58700168058c0828bba7b251541404a181758118058c07653ca6b25154140c2792755118058c04b862d8727154140b0879bf80f8058c0ce082582271541408d0dddec0f8058c094ff24993015414074c872b7108058c0e7fd7f9c30154140638b93b1108058c07aabae43351541409d2743fa128058c04a27124c3515414008686cf9128058c0fc1301f335154140af3374a2138058c0bb5285f535154140a9177c9a138058c0a6cfb3fe3b154140
  bbox:
  - -98.0013429
  - 34.1652045
  - -98.000972
  - 34.1658944
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; below judge pass bar (mean 2.8, verdict HELD); ships
    with quality noted, iteration continues; identity_held: merged footprint, main
    square block modelled; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003065 — Jefferson County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: identity_held: merged footprint, main square block modelled; awaiting judge. No judge scores claimed.

## Evidence

1931 four-story buff brick Art Deco courthouse, approximately square, flat roof, stair-stepped cornice highest centered over front entrance, stepped recessed entryway with inscription, dark-toned brick squares beneath windows, original wood double-sashed 4/4 windows. Photo viewed (corner view, regular grid, stepped parapet).

## Match decision

Chosen candidate 0 score 90 point-in-footprint but area 1984m2 merged footprint (square courthouse north + long south extension); modelled approximately-square main block only, merged flag, identity_held for footprint fit. Chosen GERS `c391056c-2972-4630-8a46-5491a31fde48` v4, score 90.0, dist 0.0 m, area 1984.0 m², sources Microsoft ML Buildings. Anchor = footprint ring vertex-mean (-98.00112439, 34.16555187), never the NRHP point (-98.00131262499997, 34.16570635200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (angle 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos as coded explicitly in `sculpt.py`.
3. Refinement: bands/cornices, chimneys, porch/steps, parapets/signage slabs as documented; lettering not modelled.

5. Fix (judge 3/3/2/4/2 HELD, merged): modelled south extension inside merged footprint as low flat-roof annex with regular windows, continuous stepped cornice E/N/S highest over entry, dark brick squares beneath windows on all floors. Merged flag unchanged.

Heights eave 15.0 m / total 16.4 m from story count and photo proportion. Palette wall [0.8, 0.7, 0.55, 1], roof [0.5, 0.47, 0.43, 1], accent [0.45, 0.35, 0.28, 1], texture brick. Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 84003065

Scores: 3/3/2/4/2 = 2.8
Verdict: HELD
Largest discrepancy: 1984m2 merged footprint: only square main block modelled, south extension omitted, and stepped cornice is fragmented strips on east face only
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3. Separate judge, not sculptor; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7/photos in cache-ok1-1 (wall texture renders washed in PNG; materials scored from sculpt palette/texture).

Four-storey buff-brick square block, regular 4/4-style grid and stepped entry inscription panel match corner photo in broad terms. Dark brick squares token (4), cornice stepping highest-over-entry not continuous. Regression/detail: windows regular all elevations (unseen sides inferred), no invented chimneys/dormers; flagpole in photo correctly absent.
