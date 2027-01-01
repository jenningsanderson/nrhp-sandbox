---
nrhp_ref: '85001743'
name: Mason, A. J., Building
state: oklahoma
county: wagoner
city: Tullahassee
address: Lincoln St.
gers_id: 189da1d2-af3c-4bef-b184-2d0aae969870
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.438637
lat: 35.838966
eave_height_m: 5.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001743.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001743.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001743
sculpt: sculpt.py
anchor:
  lon: -95.438637
  lat: 35.838966
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ae6186c613dc57c09738f24064eb4140ae6186c613dc57c0f1b73d4162eb41409e44847f11dc57c0f1b73d4162eb41409e44847f11dc57c09738f24064eb4140ae6186c613dc57c09738f24064eb4140
  bbox:
  - -95.438707
  - 35.838936
  - -95.438568
  - 35.838997
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001743 — Mason, A. J., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text+photo: single-story rectangular commercial, red brick east facade running bond, native stone side/rear walls, flat roof front parapet two brick pilasters ashlar bases/capitals, ashlar parapet/frieze stepped brick dentils, central entrance iron grille, display windows either side filled concrete block, seven transom lights above. Photo viewed.

## Match decision

Chosen GERS `189da1d2-af3c-4bef-b184-2d0aae969870` v4, score 37.7, dist 2.3 m,
area 85 m², sources Microsoft ML Buildings, evidence ['dist 2.3m'].
score37.7 dist2.3m area85m2. Anchor = footprint ring vertex-mean (-95.438637, 35.838966), never the NRHP point
(-95.43854211599995, 35.838954304000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.5×6.7 m block at frame centre (0.0, 0.0), u at 0°,
   front E, roof flat, eave 5.6 m / total 6.4 m.
2. Openings: 3 front bays, 3 side bays, floors [0], window (1.6, 2.2) m
   kind rect with storefronts, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.55, 0.32, 0.26, 1] roof [0.25, 0.24, 0.23, 1] accent [0.82, 0.78, 0.68, 1],
   texture brick.

Gaps/inference: filled display windows shown as storefront openings; sign lettering omitted. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): filled display windows shown as infill panels with sign/frieze band; pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("filled display windows shown as storefront openings") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

## Judge reviews

# Judge — 85001743 Mason, A. J., Building
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: filled display windows shown as storefront openings
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Text+photo: single-story rectangular commercial, red brick east facade running bond, native stone side/rear walls, flat roof front parapet two brick pilasters ashlar bases/capitals, ashlar parapet/frieze stepped brick dentils, central entrance iron grille, display windows either side filled concrete block, seven transom lights above. Photo viewed. Model: 1. Massing: footprint-rooted 12.5×6.7 m block at frame centre (0.0, 0.0), u at 0°, front E, roof flat, eave 5.6 m / total 6.4 m. 2. Openings: 3 front bays, 3 side bays, floors [0], window (1.6, 2.2) m kind rect with storefronts, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signa Match: score 37.7, dist 2.3 m, area 85 m², sources Microsoft ML Buildings, evidence ['dist 2.3m']. score37.7 dist2.3m area85m2. Anchor = footprint ring vertex-mean (-95.438637, 35.838966), never the NRHP point (-95.43854211599995, 35.838954304000026). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: filled display windows shown as storefront openings
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds filled display windows shown as infill panels with sign/frieze band; pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet; entry transom light and continuous sill band. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
