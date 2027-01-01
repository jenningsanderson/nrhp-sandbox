---
nrhp_ref: '97000197'
name: Lawton High School
state: oklahoma
county: comanche
city: Lawton
address: 809 C Ave.
gers_id: 496a16dd-e2c8-41a7-b043-53d3a94711fa
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.40088276666667
lat: 34.60588954666667
eave_height_m: 13.0
total_height_m: 21.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000197.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000197.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000197
sculpt: sculpt.py
anchor:
  lon: -98.40088276666667
  lat: 34.60588954666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001000000049ea4ec1ab9958c0a7c013c48a4d4140553948e3ab9958c0f8d79711834d41406e9e8fd7a89958c02e6123ff824d41407731282ea29958c08dc58036834d4140d14b7b39a29958c0a7c013c48a4d41407cce82f5a49958c0485cb68c8a4d4140ed139beaa49958c0a9030fc2924d41407731282ea29958c008686cf9924d41402a66ce44a29958c094dc6113994d4140fb1ef5d7ab9958c0ffee78ee984d4140a204a2ccab9958c0f744323f924d414025fd625bab9958c0eb686677924d414096b5a8aaab9958c081481a37904d414096b5a8aaab9958c0588d25ac8d4d41407f17b666ab9958c030d230218b4d414049ea4ec1ab9958c0a7c013c48a4d4140
  bbox:
  - -98.4011162
  - 34.6055602
  - -98.4005237
  - 34.606234
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000197 — Lawton High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Lawton High School 1909-10 + 1922-23 north addition + 1939 PWA annex, irregular c.250x300 ft four-story brick Classical Revival, massive Ionic columns, copper-covered dome on lipped circular base with crown finial+flagpole, concrete basement band, dentil cornice, false-front gable dormers, 80-ft front porch twin columns triangular pediment, east pediment entry Doric columns, rows of recessed windows. Section 7 read; Photos viewed (dome/portico). Now Lawton City Hall in Overture name.

## Match decision

score 103.2 point-in-footprint, named Lawton City Hall (same building), 3517.2m2, margin 103.2; identity confident, complex/additions flag.
Chosen GERS `496a16dd-e2c8-41a7-b043-53d3a94711fa` v2, score 103.2, dist 0.0 m,
area 3517.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.53 'Lawton City Hall'"].
Anchor = footprint ring vertex-mean (-98.40088276666667, 34.60588954666667), never the NRHP point [-98.40070019699999, 34.60590832300005].

## Model / stages / palette / heights

1. Massing: exact Overture footprint prism, 54.77×74.14 m on footprint axes (u at -179.5°,
   front at +v), documented roof form.
2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos.
3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs
   as documented; lettering not modelled.
5. Judge fix (stage 5): dome/cupola volume with drum, cone and finial; central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("additions merged in footprint; copper dome undersized and Ionic portico/columns weak in render") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 13.0 m / total 21.4 m from nomination form, story count and photo
proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or text-led where
labelled) were the evidence base.

## Judge reviews

# Judge — 97000197 Lawton High School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: additions merged in footprint; copper dome undersized and Ionic portico/columns weak in render
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Lawton High School 1909-10 + 1922-23 north addition + 1939 PWA annex, irregular c.250x300 ft four-story brick Classical Revival, massive Ionic columns, copper-covered dome on lipped circular base with crown finial+flagpole, concrete basement band, dentil cornice, false-front gable dormers, 80-ft front porch twin columns triangular pediment, east pediment entry Doric columns, rows of recessed windows. Section 7 read; Model: 1. Massing: exact Overture footprint prism, 54.77×74.14 m on footprint axes (u at -179.5°, front at +v), documented roof form. 2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos. 3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs as documented; letteri Match: score 103.2 point-in-footprint, named Lawton City Hall (same building), 3517.2m2, margin 103.2; identity confident, complex/additions flag. score 103.2, dist 0.0 m, area 3517.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.53 'Lawto Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (29 effective win calls, 9 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: additions merged in footprint; copper dome undersized and Ionic portico/columns weak in render
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds dome/cupola volume with drum, cone and finial; central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
