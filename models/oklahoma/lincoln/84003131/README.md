---
nrhp_ref: '84003131'
name: St. Cloud Hotel
state: oklahoma
county: lincoln
city: Chandler
address: 1216 Manvel Ave.
gers_id: 70d0b8c9-2598-4d2b-b6df-3100fa85fdfb
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: NRHP point ~500m
  east of Manvel Ave; corrected point in merged block footprint, identity_held merged/corrected-point'
lon: -96.8811536
lat: 35.698182
eave_height_m: 7.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003131
sculpt: sculpt.py
anchor:
  lon: -96.8811536
  lat: 35.698182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000063450da6613858c0aad72d0263d941407d5a457f683858c0aad72d0263d941407d5a457f683858c01e4fcb0f5cd94140b9a64066673858c01e4fcb0f5cd94140d1e80e62673858c0029eb47059d94140c0b167cf653858c0029eb47059d94140c0b167cf653858c0603e59315cd9414069368fc3603858c0603e59315cd9414069368fc3603858c099a0866f61d941407b87dba1613858c099a0866f61d9414063450da6613858c0aad72d0263d94140
  bbox:
  - -96.881378
  - 35.698042
  - -96.880906
  - 35.698334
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
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: NRHP point
    ~500m east of Manvel Ave; corrected point in merged block footprint, identity_held
    merged/corrected-point'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003131 — St. Cloud Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1903-04/1929 two-story St Cloud Hotel, native sandstone side/back arched windows, red brick+pressed tin front, thirteen pairs cast-iron Corinthian engaged columns separating front windows, ornate parapet/cornice (photo).

## Match decision

Chosen GERS `70d0b8c9-2598-4d2b-b6df-3100fa85fdfb` v2. NRHP point ~500m east of Manvel Ave; corrected point in merged block footprint, identity_held merged/corrected-point. Overture height 4.811779975891113.
Anchor = footprint ring vertex-mean (-96.88115360, 35.69818200), never the NRHP point
(-96.87593811599999, 35.698035513000036).
Frame u at 0.0deg, model rect u -20.2..22.3 v -6.2..16.8, front E.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, flat roof, eave 7.8 m / total 8.8 m.
2. Openings/features: 8 front bays, 8 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.58, 0.34, 0.28, 1] ROOF [0.4, 0.38, 0.36, 1] ACCENT [0.78, 0.7, 0.58, 1] texture brick.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): documented arched openings aligned on the front face; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: NRHP point ~500m east of Manvel Ave; corrected point in merged block footprint, identity_held merged/corrected-point") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003131 St. Cloud Hotel
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point ~500m east of Manvel Ave; corrected point in merged block footprint, identity_held merged/corrected-point
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1903-04/1929 two-story St Cloud Hotel, native sandstone side/back arched windows, red brick+pressed tin front, thirteen pairs cast-iron Corinthian engaged columns separating front windows, ornate parapet/cornice (photo). Model: 1. Massing: footprint-rooted block, flat roof, eave 7.8 m / total 8.8 m. 2. Openings/features: 8 front bays, 8 side bays, 2 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.58, 0.34, 0.28, 1] ROOF [0.4, 0.38, 0.36, 1 Match: Chosen GERS `70d0b8c9-2598-4d2b-b6df-3100fa85fdfb` v2. NRHP point ~500m east of Manvel Ave; corrected point in merged block footprint, identity_held merged/corrected-point. Overture height 4.811779975891113. Anchor = footprint ring vertex-mean (-96.88115360, 35.69818200), never the NRHP point (-96.8 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (51 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point ~500m east of Manvel Ave; corrected point in merged block footprint, identity_held merged/corrected-point
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds documented arched openings aligned on the front face; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
