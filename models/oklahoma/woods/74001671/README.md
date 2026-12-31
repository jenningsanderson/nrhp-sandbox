---
nrhp_ref: '74001671'
name: Waynoka Sante Fe Depot and Harvey House
state: oklahoma
county: woods
city: Waynoka
address: Sante Fe Tracks
gers_id: 17f37dcc-8a27-49e9-a02c-20a539517bb1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held two-building complex, depot secondary
  mass offset inferred
lon: -98.8833194
lat: 36.58313065
eave_height_m: 7.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001671.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001671.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001671
sculpt: sculpt.py
anchor:
  lon: -98.8833194
  lat: 36.58313065
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008566327788b858c06b80d250a34a4240f79d150786b858c03673486aa14a42405ddf878384b858c0bd72bd6da64a4240ba5f4f8589b858c09700fc53aa4a424035eb8cef8bb858c000fe2955a24a42406633e25d89b858c0c6bd9e54a04a42408566327788b858c06b80d250a34a4240
  bbox:
  - -98.883541
  - 36.5830179
  - -98.883088
  - 36.583323
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held two-building complex, depot
    secondary mass offset inferred
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74001671 — Waynoka Sante Fe Depot and Harvey House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): Harvey House upper windows over arched porch, leaded transoms, shaped Mission parapet caps, side/rear windows, depot rear/freight/end openings, deepened brick + dark glass; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 3/2/2/2/3 = 2.4, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed (Harvey House from west, depot+Harvey from SW). 1910 substantial brick Santa Fe depot + Harvey House side by side east of tracks: Harvey House roughly H-shaped two-storey 95ft N-S x 100ft E-W, 15ft porch facing tracks full width with arched openings, shaped/Mission parapet gables, hipped tile roof, leaded transoms; depot long narrow one-storey 84x22ft parallel to tracks, bayed centre offices, waiting/freight north, equipment south. Both modelled: Harvey on chosen footprint, depot as secondary mass NE on its own footprint (listed in FOOTPRINTS), complex flagged.

## Match decision

Chosen GERS `17f37dcc-8a27-49e9-a02c-20a539517bb1` v2, score 34.4, dist 5.6 m,
area 744.8 m², sources OpenStreetMap, Microsoft ML Buildings. Harvey cand1 score 34.4 dist 5.6m area 745m2; depot cand0 score 34.8 dist 5.2m area 360m2 long narrow NE of Harvey; two-building complex, identity_held for depot offset.
Anchor = footprint ring vertex-mean (-98.88331940, 36.58313065), never the NRHP point
(-98.88342591899999, 36.583365997000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 55°,
   u -14.5..14.5 m, v -13.0..13.0 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 7.0 m / total 10.0 m from nomination form and photo
proportion. Palette WALL [0.48, 0.27, 0.19, 1] (deepened stage-5) / ROOF [0.35, 0.28, 0.24, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 74001671 Waynoka Sante Fe Depot and Harvey House
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3, img nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/2/3 = 2.4
Verdict: HELD
Largest discrepancy: Harvey House arched full-width porch, shaped Mission parapet gables and leaded transoms absent; both buildings render as plain brown-roof masses, brick pale
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Complex correctly models Harvey House plus depot secondary mass on own footprint, H/long-narrow proportions suggested, score 34.4. Signature porch/parapet hierarchy lost.
Regression/detail check: Openings sparse regular, chimneys present, no spurious dormers/spire; arched porch silhouette missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/2.5/3/3 = 2.90
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: Harvey House arched full-width porch, shaped Mission parapet gables and leaded transoms absent; both buildings render as plain brown-roof masses, brick pale
footprintProblem: complex
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (Stage 5 (fix round): Harvey House upper windows over arched porch, leaded transoms, shaped Mission parapet caps, side/rear windows, depot rear/freight/end openings, deepened brick + dark glass; addres…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
