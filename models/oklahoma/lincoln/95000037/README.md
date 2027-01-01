---
nrhp_ref: '95000037'
name: Hotel Lincoln
state: oklahoma
county: lincoln
city: Stroud
address: 323 Main St.
gers_id: 1aaad12e-7ef5-4993-b272-5d784a2df3a7
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: merged downtown
  block footprint; model is corner hotel strip x-47.1..-32.6, identity_held merged'
lon: -96.65700904
lat: 35.74945474
eave_height_m: 7.4
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000037.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000037.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000037
sculpt: sculpt.py
anchor:
  lon: -96.65700904
  lat: 35.74945474
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001500000049c4ef01152a58c0a875768df1df41406c27a5fb142a58c055eaa39de4df4140d4409880042a58c0de9f9cb2e4df414051bea085042a58c0cdfba47feedf414086b7bd93052a58c0a47cf77deedf41405c381092052a58c0d56828a4ebdf414049efc0a5082a58c0edaaf69febdf4140d28db0a8082a58c079c3c771f1df4140efce35270a2a58c04f441a70f1df41405a0f5f260a2a58c0af2479aeefdf4140dc4603780b2a58c085a5cbacefdf414048872c770b2a58c062314514eedf41404d9dec0b0d2a58c0a4f2c011eedf4140761c9a0d0d2a58c0aec21cf3f0df41402ef4d25e0e2a58c085436ff1f0df4140cfd4905d0e2a58c045bc75feeddf4140fd07a238112a58c05dfe43faeddf4140c8670d39112a58c0c14debdbeedf4140af95d05d122a58c02c8e14dbeedf41400eb5125f122a58c0fb73d190f1df414049c4ef01152a58c0a875768df1df4140
  bbox:
  - -96.6575322
  - 35.7491643
  - -96.6565248
  - 35.7495595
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
    noted, iteration continues; awaiting independent judge; identity_held: merged
    downtown block footprint; model is corner hotel strip x-47.1..-32.6, identity_held
    merged'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000037 — Hotel Lincoln

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1924 two-story brick Commercial Hotel Lincoln corner, canted entrance/storefront, wooden transom three panes, front two display windows clerestory row, three upper windows front, second story added over one-story drugstore, rear extension (photo).

## Match decision

Chosen GERS `1aaad12e-7ef5-4993-b272-5d784a2df3a7` v2. merged downtown block footprint; model is corner hotel strip x-47.1..-32.6, identity_held merged. Overture height 5.431369304656982.
Anchor = footprint ring vertex-mean (-96.65700904, 35.74945474), never the NRHP point
(-96.65740080299997, 35.74923916300003).
Frame u at 0.0deg, model rect u -47.1..-32.6 v -20.0..11.6, front N.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, flat roof, eave 7.4 m / total 8.1 m.
2. Openings/features: 3 front bays, 6 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.58, 0.34, 0.28, 1] ROOF [0.4, 0.38, 0.36, 1] ACCENT [0.84, 0.79, 0.68, 1] texture brick.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; ribbon/clerestory glazing band across front; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: merged downtown block footprint; model is corner hotel strip x-47.1..-32.6, identity_held merged") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 95000037 Hotel Lincoln
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: merged downtown block footprint; model is corner hotel strip x-47.1..-32.6, identity_held merged
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1924 two-story brick Commercial Hotel Lincoln corner, canted entrance/storefront, wooden transom three panes, front two display windows clerestory row, three upper windows front, second story added over one-story drugstore, rear extension (photo). Model: 1. Massing: footprint-rooted block, flat roof, eave 7.4 m / total 8.1 m. 2. Openings/features: 3 front bays, 6 side bays, 2 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.58, 0.34, 0.28, 1] ROOF [0.4, 0.38, 0.36, 1 Match: Chosen GERS `1aaad12e-7ef5-4993-b272-5d784a2df3a7` v2. merged downtown block footprint; model is corner hotel strip x-47.1..-32.6, identity_held merged. Overture height 5.431369304656982. Anchor = footprint ring vertex-mean (-96.65700904, 35.74945474), never the NRHP point (-96.65740080299997, 35.74 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (39 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: merged downtown block footprint; model is corner hotel strip x-47.1..-32.6, identity_held merged
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; ribbon/clerestory glazing band across front; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
