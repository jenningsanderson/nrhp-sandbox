---
nrhp_ref: '14000297'
name: Griffin House
state: oklahoma
county: grady
city: Chickasha
address: 1402 W. Kansas Ave.
gers_id: 34aaceef-c70d-4bd2-bb8f-e06754c978e7
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.95070576
lat: 35.05019506
eave_height_m: 7.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000297.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000297.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000297
sculpt: sculpt.py
anchor:
  lon: -97.95070576
  lat: 35.05019506
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006efeba2ed77c58c09f0a13a16c864140097bc9b5d77c58c0c889c0a26c864140565d2cb1d77c58c0687517cd6f864140023ff4eed97c58c038f17ad56f864140491c68f4d97c58c075a50aeb6b864140bb7b2535d97c58c0b76686e86b8641401a9b6736d97c58c0a6e727e66a8641402d3d3f31d77c58c06a2b9bde6a8641406efeba2ed77c58c09f0a13a16c864140
  bbox:
  - -97.9508029
  - 35.0501364
  - -97.9506337
  - 35.0502879
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000297 — Griffin House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless flagged text-only)

1907 three-story Queen Anne wood clapboard house, basement+attic, south facade to W Kansas, central entry with sidelights, three-sided two-story SW bay, multi-pane-over-one windows, wrap-around porch south+east on five Doric columns, porte cochere, two gable dormers with Palladian windows, curved brackets, east two-story bow window. Text Section 7 read; Photos PDF is 1-page placeholder, photos embedded in text not separately viewed - text-only label.

## Match decision

Chosen GERS `34aaceef-c70d-4bd2-bb8f-e06754c978e7` v4, score 90.0, dist 0.0 m,
area 210.3 m², Overture height 4.566741466522217, sources ['Microsoft ML Buildings'].
score 90 point-in-footprint area 210.3, margin 80.4; 15.4x16.7m fits house (carriage house rear not modelled). Anchor = footprint ring vertex-mean (-97.95070576, 35.05019506), never the NRHP point [-97.95075099999997, 35.05020600000006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.4×16.7 m block (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signs as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): Palladian dormer lights, east bow window with paired lights, SW bay side windows, columned porte cochere east, eaves brackets. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 7.6 m / total 11.2 m from nomination/story count/photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos used, with text-only flags where Photos PDF was placeholder/not digitized.

## Judge reviews

# Judge — 14000297 Griffin House
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-5 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/2.5/3/3/4 = 3.10
Verdict: HELD
Largest discrepancy: text-only; two gable dormers with Palladian windows, SW three-sided bay, east bow window and porte cochere barely read, roof plain.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Three-story clapboard mass, wraparound porch on Doric columns and central entry present; footprint confident. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: dormers weak/absent in render; porch columns regular, no spurious turret; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3/3.5/3/4 = 3.30
Verdict: HELD
Largest discrepancy: text-only evidence; Palladian dormers/bow/bay/porte-cochere now read, mean below pass bar.
footprintProblem: none
