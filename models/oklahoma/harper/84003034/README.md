---
nrhp_ref: '84003034'
name: Clover Hotel
state: oklahoma
county: harper
city: Laverne
address: Main St. and Oklahoma Ave.
gers_id: 3b1e62c6-3ec1-477a-ab2f-2549d993b2e6
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held L footprint partial vs nomination
  facades
lon: -99.89523652
lat: 36.70943943
eave_height_m: 6.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003034.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003034.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003034
sculpt: sculpt.py
anchor:
  lon: -99.89523652
  lat: 36.70943943
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b0eda3094af958c0a07df66dd25a42405699cef34cf958c017c8fd58d25a4240507dd6eb4cf958c001eec38bcf5a4240b63176c24bf958c0d1692794cf5a42409ed89eb44bf958c0989130c2ca5a42405dd83ff449f958c051cbc5ceca5a4240b0eda3094af958c0a07df66dd25a4240
  bbox:
  - -99.8953218
  - 36.7093127
  - -99.8951388
  - 36.7095468
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held L footprint partial vs nomination
    facades
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003034 — Clover Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1912 two-story L-plan Clover Hotel, 50 ft Main St facade and 100 ft Oklahoma Ave facade, stucco walls, Spanish clay tile hipped roofs joined at L corner, arcaded porch with wrought-iron balcony above, repeated double-hung sash, 4x5-light doors, courtyard with river-rock wall, one-story 40x25 ft keeper addition; photos show arched arcade, balcony, tile hip roof, corner tower-like sign structure.

## Match decision

Chosen GERS `3b1e62c6-3ec1-477a-ab2f-2549d993b2e6` v1, score 35.2, dist 4.8 m,
area 305.3 m², sources OpenStreetMap.
score 35.2 dist 4.8 m, L footprint 25.7x15.9 m area 305 m2 (one wing/partial vs L facades); identity_held footprint partial.
Anchor = footprint ring vertex-mean (-99.89523652, 36.70943943), never the NRHP point
(-99.89508620499998, 36.709374050000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.7×15.9 m block (centre offset -1.14,-0.53 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 6.4 m / total 8.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): arcaded porch piers, iron balcony, courtyard rock wall, corner sign. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 84003034 Clover Hotel
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/4/2 = 2.8
Verdict: HELD
Largest discrepancy: footprint is one wing/partial (25.7x15.9m, identity_held) vs L-plan 50ft+100ft facades; arcaded porch, wrought-iron balcony, courtyard wall and corner sign structure absent
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story stucco block with Spanish clay tile hipped roof and repeated sash matches one wing, but L corner joining, arcade/balcony and keeper addition are missing.
Regression/detail check: Sash regular, no spurious dormers/chimney; arcade/balcony silhouette missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/4/2 = 2.90
Verdict: HELD
Largest discrepancy: footprint is one wing/partial (25.7x15.9m, identity_held) vs L-plan 50ft+100ft facades; arcaded porch, wrought-iron balcony, courtyard wall and corner sign structure absent
footprintProblem: complex
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (arcaded porch piers, iron balcony, courtyard rock wall, corner sign). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
