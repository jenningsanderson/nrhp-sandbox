---
nrhp_ref: '89000860'
name: Mayer Apartments
state: arizona
county: yavapai
city: Mayer
address: Central Ave. SW of Ash St.
gers_id: b701eaa4-1de5-449f-94c9-d549b3ff29d5
overture_version: 1
status: held
held_reason: 'identity_held: two buildings in one footprint'
lon: -112.23428701666667
lat: 34.3983297
eave_height_m: 4.4
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000860.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000860.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000860
sculpt: sculpt.py
anchor:
  lon: -112.23428701666667
  lat: 34.3983297
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ef80a1fdfe0e5cc0d8bad408fd324140ad7a0acafe0e5cc0fb4800edfd3241404d277e31000f5cc0e31a9fc9fe32414000fd63c6000f5cc07fa31d37fc3241405580947dfc0e5cc00ff4ab94f9324140af10b11cfc0e5cc050dd0143fb324140ef80a1fdfe0e5cc0d8bad408fd324140
  bbox:
  - -112.2344223
  - 34.3982416
  - -112.2341377
  - 34.3984005
publishable: false
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: two buildings in one footprint'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000860 — Mayer Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c1902 Mayer Apartments: two identical separate 1-story red-brick buildings, each 38x27 ft with three apartments, three front entry doors each, side/rear exit doors, segmental-arch openings, 1/1 double-hung windows, transoms, decorative brick parapet trim, flat built-up roofs, stone rubble foundations, doors 30in above grade. Photo p.1 viewed.

## Match decision

Chosen GERS `b701eaa4-1de5-449f-94c9-d549b3ff29d5` v1, score 33.8, dist 6.2 m,
area 182.1 m², sources OpenStreetMap. nearest 33.8, 6.2m, 182m2 L outline = two 38x27ft buildings merged/stepped in one footprint; modelled as two stepped blocks inside outline.
Margin vs next listed candidate score: 4.5. Anchor = footprint ring
vertex-mean (-112.23428701666667, 34.3983297), never the NRHP point [-112.23446436499995, 34.39838838400004].
Identity flag: awaiting judge; identity_held: two buildings in one footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-block(s) on footprint axes (u at 160°),
   roof form per nomination; cross-gable/porch volumes kept as separate
   intersecting/attached volumes where documented, not collapsed to bbox.
2. Openings/features: bay rhythm, doors and windows on modelled walls only.
3. Refinement: parapets/bands, porches attached and legible, chimneys/dormers
   only where evidenced, signage band where documented (lettering not modelled).

Heights eave 4.4 m / total 5.1 m from nomination
stories/dimensions and photo proportion. Palette wall [0.54, 0.27, 0.2, 1], roof
[0.3, 0.28, 0.26, 1], accent [0.9, 0.85, 0.74, 1], texture brick — from documented
materials, not generic tan. Gaps/inference flagged in held_reason and match
decision; unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 89000860

Scores: 4/3.5/3/4/3 = 3.50
Verdict: PASS
Largest discrepancy: four roof chimneys are modelled without nomination/photo evidence, and front doors overlap arched window openings at the same bay centres
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Judge did not sculpt this building. Evidence: nomination Text Section 7 / README evidence summary and Photos PDF page image from cache-az5-3, compared with a fresh render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt geometry/opening placement. Front elevations on the far side of the isometric render were verified from geometry, not penalised for viewpoint.

Critique: Two stepped 1-storey red-brick blocks in the merged L footprint match the twin 38x27 ft buildings; three entries per block, segmental-arch rhythm, parapet band, raised steps and brick palette are present.

Regression/detail check: Bay rhythm is regular apart from door/arch overlap; invented chimneys are a silhouette-detail regression to remove. No signage/dormers added.
