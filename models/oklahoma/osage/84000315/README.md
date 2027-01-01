---
nrhp_ref: '84000315'
name: Osage Bank of Fairfax
state: oklahoma
county: osage
city: Fairfax
address: 250 N. Main St.
gers_id: 55fbb2e7-2c7d-4872-885b-2bd5946f3ade
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held merged footprint
lon: -96.70383428
lat: 36.5704883
eave_height_m: 7.4
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000315.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000315.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000315
sculpt: sculpt.py
anchor:
  lon: -96.70383428
  lat: 36.5704883
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d87b968c082d58c061c1fd80074942405de5643d102d58c014c8917307494240d446753a102d58c0226e4e25034942404fdda689082d58c06f67ba3203494240d87b968c082d58c061c1fd8007494240
  bbox:
  - -96.7041162
  - 36.5704085
  - -96.7036461
  - 36.5705415
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held merged footprint
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000315 — Osage Bank of Fairfax

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: Osage Bank of Fairfax two-story native sandstone coursed ashlar ~35x55ft flat roof 3ft parapet, adjoined east one-story + south two-story, west facade display windows + cutaway entry, second floor three recessed 1/1 near entry + band of four smaller, north side six recessed 1/1 second floor, deeply set openings.

## Match decision

Chosen GERS `55fbb2e7-2c7d-4872-885b-2bd5946f3ade` v2, score 90.0, dist 0.0 m,
area 609.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint but 609.6m2 extents 42x14.5m merged commercial row; modelled nomination block 16.8x10.7m only, footprintProblem merged, identity_held placement.
Anchor = footprint ring vertex-mean (-96.70383428, 36.57048830), never the NRHP point
(-96.70379180299994, 36.57045074100006). Identity: identity_held merged footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.8×10.7 m block on footprint axes
   (u at -179.8°, front at -v), roof form per evidence (flat).
2. Openings/features: bay rhythm (4 front / 6 side bays,
   2 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.62, 0.55, 0.45, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.2, 0.2, 0.22, 1] texture ashlar.
Heights eave 7.4 m / total 8.3 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: merged footprint") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84000315 Osage Bank of Fairfax
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: merged footprint
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: Osage Bank of Fairfax two-story native sandstone coursed ashlar ~35x55ft flat roof 3ft parapet, adjoined east one-story + south two-story, west facade display windows + cutaway entry, second floor three recessed 1/1 near entry + band of four smaller, north side six recessed 1/1 second floor, deeply set openings. Model: 1. Massing: footprint-rooted 16.8×10.7 m block on footprint axes (u at -179.8°, front at -v), roof form per evidence (flat). 2. Openings/features: bay rhythm (4 front / 6 side bays, 2 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in scul Match: score 90.0, dist 0.0 m, area 609.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint but 609.6m2 extents 42x14.5m merged commercial row; modelled nomination block 16.8x10.7m only, footprintProblem merged, identity_held placement. Anchor = footprint ring vertex-mean Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: merged footprint
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
