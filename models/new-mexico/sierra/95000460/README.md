---
nrhp_ref: '95000460'
name: Alert--Hatcher Building
state: new-mexico
county: sierra
city: Hillsboro
address: Jct. of Second Ave. and Main St., SE corner
gers_id: 8bf2784c-e403-4837-aa98-bc63058f98ad
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.56911435
lat: 32.92003016
eave_height_m: 3.9
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000460.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000460.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000460
sculpt: sculpt.py
anchor:
  lon: -107.56911435
  lat: 32.92003016
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000012000000be2c921b6ae45ac005268117c77540403befb5566ae45ac03a7bc26dc8754040ff4932616ae45ac03ad7e6b5c87540407fceeeda6fe45ac006402663c6754040d9a326b06fe45ac06c8198dfc47540405624cbee6ee45ac0a5283c0dbd75404045ed235c6de45ac00a1cbfa6bd7540405d5d047c6de45ac06f9978acbe754040c86c7f1d6ee45ac06f6b6688be7540406e9747486ee45ac0a3a60293c075404015c5abac6de45ac03ec7ecd1c0754040aaf7af076ee45ac06c6d2b07c4754040ed516e916ae45ac006fea666c5754040525f96766ae45ac007184cb2c4754040b86f5a9569e45ac0067470fac47540407192e68f69e45ac06b0bcf4bc5754040f98cfada69e45ac06a61bb20c7754040be2c921b6ae45ac005268117c7754040
  bbox:
  - -107.5693271
  - 32.9198319
  - -107.568943
  - 32.9201877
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
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000460 — Alert--Hatcher Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

Long basically L-shaped one-story adobe (rough stucco) along south side Main St and east side Second Ave, side-gable metal roof on Main wing, flat metal roof on Second Ave wing, varied fenestration: double door flanked by 2/2 windows west end, then 3/1 pair, 2/2 pair, second door, 2/2 and 4/1 windows east, cement apron at base, rear portal to courtyard. Photos 1-3 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `8bf2784c-e403-4837-aa98-bc63058f98ad` v1, score 38.8, dist 1.2 m,
area 525.5 m², name None, evidence ['dist 1.2m'].
REASSIGNED: point-in candidate (246.5m2) is contiguous eastern neighbor; chosen 525.5m2 L-shaped footprint dist1.2m score38.8 whose L matches documented Main/Second Ave plan exactly.
Anchor = footprint ring vertex-mean (-107.56911435, 32.92003016), never the NRHP point
(-107.56894439199999, 32.92012696300003).
Footprint problem: merged block-long facade; L prism includes courtyard portal edge.

## Model / stages / palette / heights

1. Massing: footprint-rooted 46.07×31.01 m plan on footprint axes
   (u at 44.4°, front at +v), flat roof, eave 3.9 m / total 5.2 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: gable over Main wing, cement apron band.

Heights: Eave 3.9/gable total 5.2m one-story from photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Worst shard roof eliminated: L split into side-gable Main St wing (panelized gable, ridge 5.2) + flat-roof Second Ave wing with parapet; documented door/window sequence legible on Main face, windows on courtyard and both wing faces, cement apron, rear courtyard portal.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Courtyard portal enlarged (deeper roof, beam, thicker posts, deck, door beneath) and courtyard fenestration filled; Second Ave wing demoted against the merged block footprint; Main St sequence as box openings; cement trim factor explicit.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
