---
nrhp_ref: '81000464'
name: Poe, Bessie, Hall
state: oklahoma
county: johnston
city: Tishomingo
address: Murray State College campus
gers_id: 1ba2c7ea-2dd9-442a-a9a0-10dd3cf7d951
overture_version: 4
status: finished
held_reason: null
lon: -96.67825475
lat: 34.22472915
eave_height_m: 11.0
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000464.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000464.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000464
sculpt: sculpt.py
anchor:
  lon: -96.67825475
  lat: 34.22472915
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fa47dfa4692b58c02fb99bf1c71c4140004dce9a692b58c0cd3f55e0bf1c4140ad855968672b58c009fce1e7bf1c4140a7806a72672b58c06a7528f9c71c4140fa47dfa4692b58c02fb99bf1c71c4140
  bbox:
  - -96.678323
  - 34.2246056
  - -96.6781865
  - 34.2248527
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000464 — Poe, Bessie, Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix; stage 4 was judge gate, no file).
Status held: awaiting independent judge; front taken as east long facade per photo/footprint. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1917-19 Bessie Poe Hall dormitory, Murray State College: 4-story simplified Queen Anne, sand pebble stucco, red brick first story + window trim, half-timber in stucco on 4th floor, six gables with finials, eyebrow windows, skylight, two red brick chimneys, composition roof, front porch with red brick step banisters. Photo: symmetrical long facade, paired windows, two prominent cross-gables, half-timber band between, central porch/entry, chimneys at one end.

## Match decision

Chosen GERS `1ba2c7ea-2dd9-442a-a9a0-10dd3cf7d951` v4, score 90.0, dist 0.0 m,
area 335.9 m², sources Microsoft ML Buildings. score 90 point-in-footprint area 335.9m2; footprint 27.2m N-S x 12.4m, long facade east.
Anchor = footprint ring vertex-mean (-96.67825475, 34.22472915), never the NRHP point
(-96.67830411499995, 34.224668380000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-13.6,13.6] v[-6.2,6.2] m, u at -89.5°,
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

5. Judge fix (stage 5): six gables (2 front+2 rear+2 end) with finials, eyebrow windows, half-timber uprights, skylight. Awaiting independent re-judge; prior HELD scores in JUDGE.md unchanged.

Heights eave 11.0 m / total 14.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or placeholder
noted in evidence.

## Judge reviews

# Judge review — johnston/81000464 (independent judge, ok2-0/1 tranche)

Scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: six-gable roof with finials/eyebrow windows reduced to a plain hip with two dormers; half-timber fourth floor is a plain trim band
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 summary + NPS photos/sheets in cache-ok2-0/cache-ok2-1 (placeholder/text-only where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, and sculpt.py feature/palette specification (render ignores wall texture, so materials judged from WALL/TEXTURE values).

Four-story dormitory massing, paired-window rhythm, red-brick first story, stucco upper walls, central porch/steps and two red-brick chimneys are present and footprint fit is strong. Cross-gables read as dormers and skylight/finials are missing. Regression/detail: windows regular; roof silhouette is the regression risk, no invented signage.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Six gables/finials, eyebrow windows, half-timber uprights and skylight now read on correct footprint.
