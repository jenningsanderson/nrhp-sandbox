---
nrhp_ref: 74000579
name: Kauffman House
state: colorado
county: grand
city: Grand Lake
address: NW corner of Pitkin and Lake Ave.
gers_id: 0ff69a07-6d27-4588-83a9-bb6a97ffa75d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.81844478888888
lat: 40.250850066666665
eave_height_m: 6.8
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000579.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000579.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000579
sculpt: sculpt.py
anchor:
  lon: -105.81844478888888
  lat: 40.250850066666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000004cd8c8bf60745ac01b41cf0b1c204440284701a260745ac0df7e0a911d2044402d019dee61745ac026a199cc1d20444033349e0862745ac098480e7d1c20444045b6984462745ac02703f6871c204440dfbf797162745ac0aba5ca411a204440451559c661745ac0bdb497231a20444022fdf67560745ac0e1d231e719204440a551dc4c60745ac0928bd6f61b2044404cd8c8bf60745ac01b41cf0b1c204440
  bbox:
  - -105.8185085
  - 40.2507905
  - -105.8183777
  - 40.2509094
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000579 — Kauffman House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; log house, full porch. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

It was a square two-story affair to begin with. A large kitchen, a front addition for parlor and upstairs rooms, and a porch were added over the next couple of years. The lake provided ice harvests in the winter to be stored in sawdust for summer use. The house has a hipped and gabled roof, with plain eaves and cornices. There is quite a bit of lovely fishscale design work on the gabled ends of the facades however. The log ends at the corners of the buildin? are braced by vertical logs.

## Match decision

Chosen GERS `0ff69a07-6d27-4588-83a9-bb6a97ffa75d` v2, score 44.5, dist 15.5 m,
area 109 m², sources OpenStreetMap, Microsoft ML Buildings. score 44.5 dist 15.5m area 109m2 margin 17.5.
Anchor = footprint ring vertex-mean (-105.81844478888888, 40.250850066666665), never the NRHP point [-105.81844367999997, 40.25065499200008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.3×9.6 m block on footprint axes
   (u at 83.2°, front at +v), hip roof per nomination/photo.
2. Openings/features: 3 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney; log house, full porch.

Heights eave 6.8 m / total 9.7 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette log walls [0.42, 0.32, 0.24, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 74000579 Kauffman House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/3/2/2/4 = 2.80 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: full front porch, log walls and fishscale gables missing; pale hip block
footprintProblem: none
