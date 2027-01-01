---
nrhp_ref: '85002087'
name: Towns County Jail
state: georgia
county: towns
city: Hiawassee
address: Courthouse Square
gers_id: 2fa577d7-e6e4-4096-b8ec-08c1ec734091
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; reassigned 34m score6
lon: -83.75700395
lat: 34.94675222
eave_height_m: 6.3
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002087
sculpt: sculpt.py
anchor:
  lon: -83.75700395
  lat: 34.94675222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ef66576b72f054c0f277efa83179414077723c5574f054c00046860b2f794140fb6d991d73f054c07eb559ab2c794140fce99a2471f054c0292158552f794140ef66576b72f054c0f277efa831794140
  bbox:
  - -83.7571004
  - 34.9466757
  - -83.7569057
  - 34.946828
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues; reassigned 34m score6
  sculptor_agent: fe2303c2-e522-4ce7-9a6d-01b1a276a40a
  judge_agent: f566b2a0-7fb2-4759-91ef-fd833796fd4a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002087 — Towns County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge. No final scores claimed.

## Evidence (NPS Text+Photos PDFs viewed (Photo 1 front))

1935-36 FERA two-story rock (stone) jail with raised mortar, one-story Craftsman porch across front facade with square rock columns and exposed rafter ends, end chimney + two interior chimneys, 6/6 first-floor windows, barred 4/4 second-floor windows, central hall, three entrances from porch, hipped asphalt-shingle roof, one-story concrete-block rear addition (fire truck). Photo 1 viewed (front facing south camera, stone chimneys, porch). Adjacent to 1970s courthouse.

## Match decision

Chosen GERS `2fa577d7-e6e4-4096-b8ec-08c1ec734091` v1, score 6.0, dist 34.0 m,
area 147.7 m², sources OpenStreetMap.
REJECTED nearest 1068.1m2 at 22.4m (1970s courthouse, too large), library 833.6m2 named, and 553.5m2 at 29.6m (too large for jail); chosen candidate 3: 147.7m2, 10.9x14.2m, 34.0m - only footprint fitting two-story stone jail+porch/rear addition by size/form. Score 6.0, identity_held reassignment by size convergence.
Anchor = footprint ring vertex-mean (-83.75700395, 34.94675222), never the NRHP point
(-83.75728497299997, 34.946454352000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -49°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dome, signs as documented;
   lettering not modelled.

Two-story raised-mortar stone jail, hipped asphalt roof, Craftsman stone-column front porch with rafter ends, three porch doors, barred upper windows (bars not modelled), three stone chimneys, rear concrete-block fire-truck addition.

Heights eave 6.3 m / total 8.4 m from nomination stories/form
and photo proportion; Overture height None checked. Palette wall
[0.52, 0.47, 0.42, 1], roof [0.3, 0.29, 0.28, 1], accent [0.38, 0.34, 0.3, 1], texture ashlar.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used.

## Stage 5 fix (f-ga4, addressing judge largest discrepancy)

Added legible vertical jail bars to all second-floor barred 4/4 windows (front and sides) and enlarged them. Identity remains unverified reassigned candidate — leaveOffMap/unsure-match in JUDGE.md unchanged; geometry cannot confirm identity.
Regression check vs stage-3: regular window/bay rhythm retained, no complexity added without nomination/photo evidence; identity/footprint flags in JUDGE.md unchanged where geometry cannot resolve them.

## Judge reviews

# Judge review — georgia/towns/85002087

Independent judge agent: j-ga4 (session f566b2a0-7fb2-4759-91ef-fd833796fd4a), separate from sculptor. LOCAL ONLY.
Method: read nomination Section 7/description and photo 1 front viewed from cache-ga4, rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: identity is a reassigned candidate at 34.0 m with score 6.0 after rejecting nearer larger buildings; barred 4/4 upper windows are not modelled and porch/rear-addition orientation cannot be verified from the footprint alone
footprintProblem: unsure-match
leaveOffMap: "identity unverified — reassigned 34.0 m candidate (score 6.0, no name/address convergence); do not publish until identity is confirmed"

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: Section 7 + photo 1. Two-story raised-mortar rock jail, hipped asphalt roof, one-story Craftsman front porch with square rock columns/exposed rafter ends, three porch entrances, end+two interior stone chimneys and rear concrete-block addition match the photo in form/materials. Nearest 1068.1 m2 courthouse, 833.6 m2 library and 553.5 m2 candidate rejected by size; chosen 147.7 m2 / 10.9x14.2 m fits by size only, hence footprint fit 2. Regression/detail: window rhythm regular; bars/rafter detail simplified, no spurious features.

## Re-judge (rj-ga4, separate agent, LOCAL ONLY)

Independent re-judge agent: rj-ga4 (session 734c0290-4534-4f0a-93ec-2e0e5a14a9b7), separate from sculptor, stage-4 judge and stage-5 fixer. Method: re-read nomination Section 7/description from cache-ga4 and viewed exterior photos where digitized (text-only labelled where Photos PDF is a placeholder), rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) with pipeline/render_gltf_png.py and compared vs evidence and stage 3; materials judged from sculpt palette/spec as wall texture renders beige in that renderer. No sculpt.py edits.

Final scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: identity is unverified — reassigned candidate at 34.0 m with score 6.0 after rejecting nearer larger buildings; porch/rear-addition orientation cannot be verified from the footprint alone
footprintProblem: unsure-match
leaveOffMap: "identity unverified — reassigned 34.0 m candidate (score 6.0, no name/address convergence); do not publish until identity is confirmed"

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Two-story raised-mortar rock jail, hipped roof, Craftsman front porch with square rock columns, three porch entrances, stone chimneys and rear concrete-block addition match Section 7/photos 1/3/5; stage-5 vertical bars on enlarged second-floor 4/4 windows now read. Held solely on footprint fit/identity despite mean above bar. Regression/detail: window rhythm regular, bars present, no spurious features.
