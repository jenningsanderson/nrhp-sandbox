---
nrhp_ref: '07000516'
name: Flynt Building
state: oklahoma
county: lincoln
city: Chandler
address: 720 Manvel Ave.
gers_id: 87e2767d-313c-4d4f-9115-4e0a741eb536
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: shared merged west-Manvel
  block footprint with Crane 95000036; model is Flynt strip y-22.9..-14 within it,
  identity_held merged/shared GERS'
lon: -96.88037144
lat: 35.70307331
eave_height_m: 5.2
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000516.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000516.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000516
sculpt: sculpt.py
anchor:
  lon: -96.88037144
  lat: 35.70307331
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000007d3d5fb35c3858c0a86dc32808da4140adc1fbaa5c3858c0728a8ee4f2d94140b1df13eb543858c04206f2ecf2d94140999d45ef543858c034bc5983f7d941409ca4f9635a3858c034bc5983f7d941409ca4f9635a3858c039454772f9d94140815b77f3543858c039454772f9d94140815b77f3543858c0730f09dffbd941404f3bfc35593858c0730f09dffbd941404f3bfc35593858c0fa0e7ee200da41404f2157ea593858c0fa0e7ee200da41404f2157ea593858c0dbc1887d02da4140b1df13eb543858c0ab3dec8502da4140b1df13eb543858c06d6fb72407da4140984f560c573858c06d6fb72407da4140984f560c573858c079e9263108da41407d3d5fb35c3858c0a86dc32808da4140
  bbox:
  - -96.880658
  - 35.702725
  - -96.880183
  - 35.703375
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
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: shared
    merged west-Manvel block footprint with Crane 95000036; model is Flynt strip y-22.9..-14
    within it, identity_held merged/shared GERS'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000516 — Flynt Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1902 one-story red brick Commercial, flat roof stepped parapet stone coping, wooden storefront two large display windows, central inset double entry with tall divided transom, decorative brick recessed panels/dentils above (photos).

## Match decision

Chosen GERS `87e2767d-313c-4d4f-9115-4e0a741eb536` v2. shared merged west-Manvel block footprint with Crane 95000036; model is Flynt strip y-22.9..-14 within it, identity_held merged/shared GERS. Overture height 5.84913444519043.
Anchor = footprint ring vertex-mean (-96.88037144, 35.70307331), never the NRHP point
(-96.88034049099997, 35.70289076700004).
Frame u at 0.0deg, model rect u -13.0..17.0 v -22.9..-14.0, front E.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, flat roof, eave 5.2 m / total 5.8 m.
2. Openings/features: 3 front bays, 4 side bays, 1 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.58, 0.3, 0.24, 1] ROOF [0.4, 0.38, 0.36, 1] ACCENT [0.18, 0.22, 0.26, 1] texture brick.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: shared merged west-Manvel block footprint with Crane 95000036; model is Flynt strip y-22.9..-14 within it, identity_held merged/shared GERS") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 07000516 Flynt Building
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: shared merged west-Manvel block footprint with Crane 95000036; model is Flynt strip y-22.9..-14 within it, identity_held merged/shared GERS
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1902 one-story red brick Commercial, flat roof stepped parapet stone coping, wooden storefront two large display windows, central inset double entry with tall divided transom, decorative brick recessed panels/dentils above (photos). Model: 1. Massing: footprint-rooted block, flat roof, eave 5.2 m / total 5.8 m. 2. Openings/features: 3 front bays, 4 side bays, 1 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.58, 0.3, 0.24, 1] ROOF [0.4, 0.38, 0.36, 1] Match: Chosen GERS `87e2767d-313c-4d4f-9115-4e0a741eb536` v2. shared merged west-Manvel block footprint with Crane 95000036; model is Flynt strip y-22.9..-14 within it, identity_held merged/shared GERS. Overture height 5.84913444519043. Anchor = footprint ring vertex-mean (-96.88037144, 35.70307331), never Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (14 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: shared merged west-Manvel block footprint with Crane 95000036; model is Flynt strip y-22.9..-14 within it, identity_held merged/shared GERS
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
