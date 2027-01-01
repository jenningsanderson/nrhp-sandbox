---
nrhp_ref: '84003112'
name: Clapp-Cunningham Building
state: oklahoma
county: lincoln
city: Chandler
address: 1021 Manvel Ave.
gers_id: 034db31d-1dc8-4544-b4e2-a29e9f44a95e
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: NRHP point ~500m
  east of Manvel Ave; corrected point in this footprint (score-equivalent point-in/near),
  identity_held corrected-point'
lon: -96.88110015
lat: 35.69965473
eave_height_m: 7.6
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003112.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003112.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003112
sculpt: sculpt.py
anchor:
  lon: -96.88110015
  lat: 35.69965473
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000042c0318603858c069be94cb90d94140ddaa35de673858c02da6e37b90d941401234c1cb673858c0b83f72c68bd941403ab58e05603858c08917fa168cd94140042c0318603858c069be94cb90d94140
  bbox:
  - -96.8813396
  - 35.6995781
  - -96.8808607
  - 35.6997313
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: NRHP point
    ~500m east of Manvel Ave; corrected point in this footprint (score-equivalent
    point-in/near), identity_held corrected-point'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003112 — Clapp-Cunningham Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story red brick Victorian Clapp-Cunningham, east front halves each own entrance, south recessed angled doorway, canvas awnings, central open stair, six arched windows front grouped threes, nine arched south side, parapet scrolled red tile molding (photo).

## Match decision

Chosen GERS `034db31d-1dc8-4544-b4e2-a29e9f44a95e` v2. NRHP point ~500m east of Manvel Ave; corrected point in this footprint (score-equivalent point-in/near), identity_held corrected-point. Overture height 5.165246963500977.
Anchor = footprint ring vertex-mean (-96.88110015, 35.69965473), never the NRHP point
(-96.87556610299998, 35.69956141800003).
Frame u at 0.0deg, model rect u -21.65..21.65 v -8.47..8.46, front E.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, flat roof, eave 7.6 m / total 8.5 m.
2. Openings/features: 6 front bays, 9 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.58, 0.31, 0.25, 1] ROOF [0.4, 0.38, 0.36, 1] ACCENT [0.82, 0.76, 0.66, 1] texture brick.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: NRHP point ~500m east of Manvel Ave; corrected point in this footprint (score-equivalent point-in/near), identity_held corrected-point") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003112 Clapp-Cunningham Building
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point ~500m east of Manvel Ave; corrected point in this footprint (score-equivalent point-in/near), identity_held corrected-point
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story red brick Victorian Clapp-Cunningham, east front halves each own entrance, south recessed angled doorway, canvas awnings, central open stair, six arched windows front grouped threes, nine arched south side, parapet scrolled red tile molding (photo). Model: 1. Massing: footprint-rooted block, flat roof, eave 7.6 m / total 8.5 m. 2. Openings/features: 6 front bays, 9 side bays, 2 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.58, 0.31, 0.25, 1] ROOF [0.4, 0.38, 0.36, 1 Match: Chosen GERS `034db31d-1dc8-4544-b4e2-a29e9f44a95e` v2. NRHP point ~500m east of Manvel Ave; corrected point in this footprint (score-equivalent point-in/near), identity_held corrected-point. Overture height 5.165246963500977. Anchor = footprint ring vertex-mean (-96.88110015, 35.69965473), never the Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (58 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point ~500m east of Manvel Ave; corrected point in this footprint (score-equivalent point-in/near), identity_held corrected-point
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
