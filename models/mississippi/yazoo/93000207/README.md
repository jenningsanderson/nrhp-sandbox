---
nrhp_ref: '93000207'
name: Augustus J. Oakes House
state: mississippi
county: yazoo
city: Yazoo City
address: 308 Monroe St.
gers_id: fa2e1469-7dec-4e9f-8f96-873505dbd2a4
overture_version: 3
status: finished
held_reason: null
lon: -90.41368192
lat: 32.84393779
eave_height_m: 7.3
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000207.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000207.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000207
sculpt: sculpt.py
anchor:
  lon: -90.41368192
  lat: 32.84393779
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000007a8d5da27a9a56c0723a24100a6c4040d35ff93d7b9a56c0baec212b096c4040cd0182397a9a56c038e62b37076c4040af6f719e7b9a56c0456c0b2a056c4040ebcfd95d7b9a56c039aae4ad046c40403ee53d737b9a56c0213a048e046c4040c7b4dbd37a9a56c081d2ab5c036c4040034356b77a9a56c0933d9d86036c40400979f30a7a9a56c0eda2433b026c4040c2e33675799a56c0c3239639026c404046274bad779a56c0b07e2205056c404028c984a9779a56c0c1cf6ee3056c40406f5e413f789a56c097c05202076c4040754c2723789a56c0a92b442c076c40408d5d47c1789a56c08b54185b086c404045aee5df789a56c0baaaa22e086c404075a5af31799a56c0739c80cb086c4040274d83a2799a56c0ea2e3f26086c40407a8d5da27a9a56c0723a24100a6c4040
  bbox:
  - -90.4137951
  - 32.8438179
  - -90.4135536
  - 32.8440571
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000207 — Augustus J. Oakes House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Two-story wood-frame Queen Anne/Colonial Revival free-classical house, weatherboard, low pyramidal hipped roof, southeast semi-octagonal tower/bay through both stories with steep octagonal roof, two-story veranda enveloping south facade and wrapping east/west on paired Tuscan columns, brick pier/infill foundation, concrete front steps with brick flank walls, tin cresting ornaments.

## Match decision

Chosen GERS `fa2e1469-7dec-4e9f-8f96-873505dbd2a4` v3, score 34.5, dist 5.5 m,
area 328.5 m², sources OpenStreetMap, Microsoft ML Buildings. Score 34.5, dist 5.5m, 328.5m2, named 'Oakes African American Culture Museum' in Overture; strong name/size match.
Anchor = footprint ring vertex-mean (-90.41368192, 32.84393779), never the NRHP point
(-90.41385229199994, 32.84389364800006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.2×20.2 m frame (u at 180°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 7.3 m / total 10.6 m from nomination/photo
proportion. Held/identity flags: none beyond unjudged. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Main roof shrunk to the documented low pyramidal hip and the SE semi-octagonal tower raised with a steep octagonal roof and finial clear of it; two-story veranda wrapped east/west with floors, pitched roofs, columns and both-level rails; tin cresting along the ridge and brick pier foundation added. Regression/detail: opening rhythm retained, roof-scale relationship corrected (total now the tower, 11.6 m). Footprint fit was 4.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Oakes, Augustus J., House (93000207)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 3
- Features: 3
- Materials/colour: 4
- Footprint fit: 4

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
footprintProblem: none

Largest discrepancy: SE semi-octagonal tower's steep octagonal roof is swallowed by the oversize pyramid main roof, and two-story veranda is flat slabs; tin cresting absent.

## Evidence comparison

Two-story Queen Anne/Colonial Revival, low pyramidal hip, SE tower through both stories, veranda wrapping south/east/west on paired Tuscan columns; model has tower, veranda tiers, paired columns and palette, footprint acceptable.

## Specific fix instructions

1. Shrink main pyramid to documented low hip and raise tower cone clear of it.
2. Wrap veranda floors/rails around east/west, add cresting and brick pier foundation.

## Regression / detail pass

Openings regular; roof-scale relationship is the silhouette error.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Main roof shrunk to the low pyramidal hip and SE semi-octagonal tower raised clear with steep octagonal roof and finial; two-story veranda wrapped east/west with floors, roofs, columns and rails; tin cresting and brick pier foundation added. Roof-scale relationship corrected, opening rhythm regular.

Scores (footprint/massing/openings/materials/detail): 4/4/3/4/4. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Openings remain comparatively plain against the Queen Anne/Colonial Revival facade.
footprintProblem: none
