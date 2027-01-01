---
nrhp_ref: 86000167
name: US Post Office and Federal Building--Canon City Main
state: colorado
county: fremont
city: Canon City
address: Fifth St. and Macon Ave.
gers_id: 6c1ccad7-24b5-4fce-9d61-66c41e642154
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.24121350833333
lat: 38.441713541666665
eave_height_m: 3.6
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000167.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000167.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000167
sculpt: sculpt.py
anchor:
  lon: -105.24121350833333
  lat: 38.441713541666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000004e588748724f5ac06db4d25a8738434097975709714f5ac01c94d51984384340cf328b506c4f5ac0795c548b88384340ec2ef5986d4f5ac01271cee38b384340628d695c6e4f5ac02acd412b8b384340c769e3e36e4f5ac0eedc6a8c8c38434085bcd4be6f4f5ac07d83e5be8b3843409195044d704f5ac0764aac318d38434073ecea9f714f5ac089e9e7f28b384340de74cb0e714f5ac0bfa6bd778a3843405b0641ec714f5ac0900eb4a789384340e4ece75e714f5ac0c0c69a36883843404e588748724f5ac06db4d25a87384340
  bbox:
  - -105.2413503
  - 38.4415314
  - -105.240986
  - 38.4418089
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000167 — US Post Office and Federal Building--Canon City Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; arched windows, tile hip. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

DESCRIBE THE PRESENT AND ORIGINAL (IF KNOWN) PHYSICAL APPEARANCE The Canon City Main Post Office is a rectangular box with Renaissance Revival detailing. The one and one-half story building is constructed of reinforced concrete and hollow tile with a facing of terracotta. The floor plan is roughly rectangular with its main entrance and lobby facing to the south. Features of note include: the front arched windows and entrance with simple pilasters, medallions between the arches, large bases with a balustrade, and oversized keystones, oversize iron lanterns flanking the main entrance, large windows with molded sills supported by corbels and triangular pedimented heads, a wide cornice with dentils, and a tile roof. In plan and elevation, the structure represents the Supervising Architect's classical box: a one and one-half story section in front and a one story section in the rear.

## Match decision

Chosen GERS `6c1ccad7-24b5-4fce-9d61-66c41e642154` v2, score 33.2, dist 6.8 m,
area 535 m², sources OpenStreetMap, Microsoft ML Buildings. score 33.2 dist 6.8m area 535m2 margin 17.2.
Anchor = footprint ring vertex-mean (-105.24121350833333, 38.441713541666665), never the NRHP point [-105.24129084799995, 38.44147134600007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.4×21.1 m block on footprint axes
   (u at 30.8°, front at +v), hip roof per nomination/photo.
2. Openings/features: 7 front bays × 1 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands; arched windows, tile hip.

Heights eave 3.6 m / total 9.9 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick/terra cotta walls [0.72, 0.6, 0.46, 1], roof [0.5, 0.28, 0.2, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 86000167 US Post Office and Federal Building--Canon City Main

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/2.5/2.5/3.5/4 = 3.10 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: tile hip oversized over low walls; arched arcade, pilasters, medallions and dentil cornice missing
footprintProblem: none
