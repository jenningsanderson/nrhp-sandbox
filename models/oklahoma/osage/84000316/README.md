---
nrhp_ref: '84000316'
name: Bank of Hominy
state: oklahoma
county: osage
city: Hominy
address: 102 W. Main St.
gers_id: 4e6945b5-5dac-4caa-881c-95fea405af2a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held merged footprint
lon: -96.39436277
lat: 36.41523843
eave_height_m: 7.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000316.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000316.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000316
sculpt: sculpt.py
anchor:
  lon: -96.39436277
  lat: 36.41523843
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000017ea55093b1958c037db81df2b35424027a25f5b3f1958c01f99b3e32b354240687ae46a3f1958c06b0da5f622354240c899266c3f1958c0ccd9965c2035424059d9e32a3b1958c0b469b63c2035424017ea55093b1958c037db81df2b354240
  bbox:
  - -96.394496
  - 36.4150463
  - -96.3942283
  - 36.4154019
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
    iteration continues; awaiting independent judge; identity_held merged footprint
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000316 — Bank of Hominy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: Bank of Hominy 1906 two-story native sandstone coursed ashlar flat roof 2ft parapet ~25x40ft, adjoined west/south two-story commercial, north facade large display window + entry, transom with 32 small lights, second floor paired + single 1/1, east side seven second-story 1/1, cutaway entry, 'Bank of Hominy' inscription between floors, cornice brackets.

## Match decision

Chosen GERS `4e6945b5-5dac-4caa-881c-95fea405af2a` v1, score 35.7, dist 4.3 m,
area 917.1 m², sources ['OpenStreetMap']. score 35.7 dist 4.3m but 917.1m2 extents 39.3x23.6m merged block; modelled nomination block 12.2x7.6m only, footprintProblem merged, identity_held placement.
Anchor = footprint ring vertex-mean (-96.39436277, 36.41523843), never the NRHP point
(-96.39418338599995, 36.41525799200008). Identity: identity_held merged footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.2×7.6 m block on footprint axes
   (u at 89.0°, front at -v), roof form per evidence (flat).
2. Openings/features: bay rhythm (3 front / 7 side bays,
   2 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.62, 0.55, 0.45, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.2, 0.2, 0.22, 1] texture ashlar.
Heights eave 7.4 m / total 8.0 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: merged footprint") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84000316 Bank of Hominy
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: merged footprint
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: Bank of Hominy 1906 two-story native sandstone coursed ashlar flat roof 2ft parapet ~25x40ft, adjoined west/south two-story commercial, north facade large display window + entry, transom with 32 small lights, second floor paired + single 1/1, east side seven second-story 1/1, cutaway entry, 'Bank of Hominy' inscription between floors, cornice brackets. Model: 1. Massing: footprint-rooted 12.2×7.6 m block on footprint axes (u at 89.0°, front at -v), roof form per evidence (flat). 2. Openings/features: bay rhythm (3 front / 7 side bays, 2 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in sculpt. Match: score 35.7, dist 4.3 m, area 917.1 m², sources ['OpenStreetMap']. score 35.7 dist 4.3m but 917.1m2 extents 39.3x23.6m merged block; modelled nomination block 12.2x7.6m only, footprintProblem merged, identity_held placement. Anchor = footprint ring vertex-mean (-96.39436277, 36.41523843), never the N Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: merged footprint
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
