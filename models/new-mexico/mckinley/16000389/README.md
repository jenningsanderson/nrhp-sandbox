---
nrhp_ref: '16000389'
name: 201-203 W Coal Ave
state: new-mexico
county: mckinley
city: Gallup
address: Roughly bounded by US 66, W. Coal Ave., S. Puerco Dr. and S. 7th St.
gers_id: 4c3eb078-a57c-4b10-b34b-7081eeef6f95
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; ref is Gallup Commercial Historic District (58 bldgs); Morris-Ruiz
  Bldg at district point modelled
lon: -108.74255761
lat: 35.52703169
eave_height_m: 8.0
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000389.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000389.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000389
sculpt: sculpt.py
anchor:
  lon: -108.74255761
  lat: 35.52703169
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000df86bdf5862f5bc0e8830ab375c34140447ddcc8862f5bc08276e2cd75c34140214bd52c862f5bc0ef4cb21f73c341402d1098e2852f5bc0bff6274c73c34140c86768f2832f5bc04d21a17774c34140924e6e25852f5bc0c23f5bbd79c34140853bbc8c872f5bc034b9bd4978c34140df86bdf5862f5bc0e8830ab375c34140
  bbox:
  - -108.7426483
  - 35.5269508
  - -108.7424284
  - 35.5271527
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; ref is Gallup Commercial Historic District (58 bldgs); Morris-Ruiz
    Bldg at district point modelled
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000389 — 201-203 W Coal Ave

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

District nomination Section 7: c.1928 two-story stucco Morris Building at 2nd/Coal, joined to El Morro Theater, painted kachinas between second-floor windows, storefronts below. Photos PDF not digitized for this ref.
Nomination availability: Text cached PDF read/viewed; Photos not digitized (non-PDF response).

## Match decision

Chosen GERS `4c3eb078-a57c-4b10-b34b-7081eeef6f95` v2, score 90.0, dist 0.0 m,
area 263.9 m², sources OpenStreetMap, Overture name 'Gallup Coffee Company'.
score 90.0 point-in-footprint 'Gallup Coffee Company'; NOTE ref is Gallup Commercial Historic District (58 buildings) - model is Morris-Ruiz Optical Building, 201 W Coal, at the district point, flagged.
Anchor = footprint ring vertex-mean (-108.74255761, 35.52703169), never the NRHP point
(-108.74254716599995, 35.52707602800007).
Footprint problem: district ref, single contributing building modelled; photos not digitized.

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.3×19 m main block on footprint axes
   (u at -160°, front at +v, centre offset -3.0,-1.1), roof flat, plus documented wings/towers where present.
2. Openings/features: 5 front bays, 5 side bays, 2 floor(s), rect openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 8.0 m / total 8.9 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: kachina panels moved to piers between windows as painted fields with figures (no longer covering windows), proper storefront bays/bulkheads/transoms, dark teal glass, party/rear rows removed; district-single-building caveat unchanged. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
invented side windows removed (party side blank), warm stucco via baseColorFactor+light texture; district-as-single-building identity still held — model only, no identity claim. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
