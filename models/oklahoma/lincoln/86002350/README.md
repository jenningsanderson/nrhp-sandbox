---
nrhp_ref: '86002350'
name: Bon Ton House
state: oklahoma
county: lincoln
city: Stroud
address: 404 N. Fourth St.
gers_id: 093b8bfe-d6c8-4fd1-81d1-e99266735230
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: assumptive nearest
  19.2m score20.8, identity_held'
lon: -96.6579597
lat: 35.75093705
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002350.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002350.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002350
sculpt: sculpt.py
anchor:
  lon: -96.6579597
  lat: 35.75093705
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000097481261d2a58c0bc7a15191de0414028f224e91a2a58c01b834e081de04140f8567fdf1a2a58c013a0015020e04140d9d8db1c1d2a58c0b497c86020e04140097481261d2a58c0bc7a15191de04140
  bbox:
  - -96.6580292
  - 35.750886
  - -96.6578902
  - 35.7509881
publishable: false
footprint_problem: none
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
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: assumptive
    nearest 19.2m score20.8, identity_held'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002350 — Bon Ton House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story Bon Ton House approx 32x36ft mansard roof shiplap weatherboard, veranda across east front and 15ft north, pedimented dormers two per side, bay window, chimney (photo).

## Match decision

Chosen GERS `093b8bfe-d6c8-4fd1-81d1-e99266735230` v4. assumptive nearest 19.2m score20.8, identity_held. Overture height 4.60597038269043.
Anchor = footprint ring vertex-mean (-96.65795970, 35.75093705), never the NRHP point
(-96.65768534399996, 35.750849207000044).
Frame u at 0.0deg, model rect u -6.28..6.28 v -5.64..5.64, front E.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, mansard roof, eave 6.2 m / total 9.6 m.
2. Openings/features: 3 front bays, 3 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.86, 0.82, 0.74, 1] ROOF [0.34, 0.32, 0.3, 1] ACCENT [0.34, 0.4, 0.44, 1] texture clapboard.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): balcony/veranda/screen railing rhythm with head band. Addresses judge's largest discrepancy ("identity/footprint held: assumptive nearest 19.2m score20.8, identity_held") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 86002350 Bon Ton House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest 19.2m score20.8, identity_held
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story Bon Ton House approx 32x36ft mansard roof shiplap weatherboard, veranda across east front and 15ft north, pedimented dormers two per side, bay window, chimney (photo). Model: 1. Massing: footprint-rooted block, mansard roof, eave 6.2 m / total 9.6 m. 2. Openings/features: 3 front bays, 3 side bays, 2 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.86, 0.82, 0.74, 1] ROOF [0.34, 0.32, 0.3 Match: Chosen GERS `093b8bfe-d6c8-4fd1-81d1-e99266735230` v4. assumptive nearest 19.2m score20.8, identity_held. Overture height 4.60597038269043. Anchor = footprint ring vertex-mean (-96.65795970, 35.75093705), never the NRHP point (-96.65768534399996, 35.750849207000044). Frame u at 0.0deg, model rect u  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (19 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest 19.2m score20.8, identity_held
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds balcony/veranda/screen railing rhythm with head band. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
