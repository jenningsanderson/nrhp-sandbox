---
nrhp_ref: '75001578'
name: Dewey Hotel
state: oklahoma
county: washington
city: Dewey
address: Delaware and Don Tyler Ave.
gers_id: 5a34d914-9ecb-464c-bd72-5ce0f3ac3cde
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held footprint too-big
lon: -95.93857212
lat: 36.79936855
eave_height_m: 7.8
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001578.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001578.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001578
sculpt: sculpt.py
anchor:
  lon: -95.93857212
  lat: 36.79936855
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000064ab70700efc57c0a25ef0694e66424010c41e7f0efc57c0ac3c81b053664240dbadc0eb0efc57c09affa1aa53664240042d6eed0efc57c0b19d94ee53664240fd07a23811fc57c0f35e10ec536642404bea043411fc57c0d0189c7752664240ba545ba013fc57c065aa6054526642402695849f13fc57c011082a9952664240d1a7fa3a15fc57c053c9a596526642407288b83915fc57c0956247e35066424038a4518113fc57c0e860a2e650664240af05627e13fc57c0e41f6c674e66424064ab70700efc57c0a25ef0694e664240
  bbox:
  - -95.9387958
  - 36.7992677
  - -95.9383813
  - 36.7994364
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held footprint too-big
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001578 — Dewey Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless flagged text-only)

1899-1900 Dewey Hotel: 35x85ft three-story Victorian frame, shallow NE extension 50ft Delaware frontage, double porches gingerbread posts/railings south+east first two floors, third-story dormers, pair small ornamental towers NE/SW, larger elaborate SE corner tower with weathervane over entrance. Photo viewed.

## Match decision

Chosen GERS `5a34d914-9ecb-464c-bd72-5ce0f3ac3cde` v2, score 19.0, dist 54.4 m,
area 496.8 m², Overture height 3.1457736492156982, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
chosen cand2 name 'Dewey Hotel Museum' score 19 dist 54.4m area 496.8 over nearer fragments - identity_held, footprint too-big/complex; model 26x11m documented size inside footprint. Anchor = footprint ring vertex-mean (-95.93857212, 36.79936855), never the NRHP point [-95.93777123799998, 36.79924713100007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.0×11.0 m block (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signs as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): gingerbread brackets + rails both porch levels, turned-post capitals, NE extension block with windows, third dormer, SE tower lights. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 7.8 m / total 11.8 m from nomination/story count/photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos used, with text-only flags where Photos PDF was placeholder/not digitized.

## Judge reviews

# Judge — 75001578 Dewey Hotel
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-5 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3.5/3/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity_held footprint too-big/complex (54m from point, name-matched); gingerbread porch detail and NE extension simplified.
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): 35x85ft three-story frame mass at documented size, double porches, dormers and SE corner tower with weathervane present. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: towers/weathervane silhouette present; porch posts regular; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity_held too-big/complex footprint unchanged; gingerbread porch/NE extension now present.
footprintProblem: too-big
