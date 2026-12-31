---
nrhp_ref: '92000473'
name: US Post Office--Hebron
state: nebraska
county: thayer
city: Hebron
address: 145 N. 15th St.
gers_id: 4c6f28cc-daa4-4f04-b0e8-ed1d5443ddff
overture_version: 4
status: finished
held_reason: null
lon: -97.58912427
lat: 40.16747983
eave_height_m: 4.6
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000473.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000473.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000473
sculpt: sculpt.py
anchor:
  lon: -97.58912427
  lat: 40.16747983
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007302e495b56558c098bd6c3b6d154440aa381fe8b26558c0a4c74a276d154440758181d6b26558c096bf31ba7215444008abb184b56558c0f5f57ccd721544407302e495b56558c098bd6c3b6d154440
  bbox:
  - -97.5892081
  - 40.1673936
  - -97.5890404
  - 40.167566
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
  sculptor_agent: a4c4f479-d114-4831-94ff-11531fc3cd57
  judge_agent: 83dfc71f-0236-4fa3-b4ce-aeb8d8f1d7e1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000473 — US Post Office--Hebron

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1930s one-story red-brick Moderne post office, five-bay symmetrical front, approx 63x48 ft, raised central entrance, tall windows flanking, stone beltcourse + sills, flat tar-and-gravel roof, parapet. Photo 1 viewed: west front 5 bays, north side 4 tall windows.

## Match decision

Chosen 4c6f28cc score39.4 dist0.6m area263.0 bbox14.3x19.1m vs nomination 48x63ft (14.6x19.2m) exact; margin 11.7 over 41m2 neighbour. Front west (long N-S facade).
Chosen GERS `4c6f28cc-daa4-4f04-b0e8-ed1d5443ddff` v4, score 39.4, dist 0.6 m,
area 263.0 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-97.58912427, 40.16747983), never the NRHP point
(-97.58911818699994, 40.16757051400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.3×19.1 m frame (u east, v north), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, dormers/chimneys/porch/signage as documented; lettering not modelled.

Heights eave 4.6 m / total 5.0 m from nomination form, story count and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.52, 0.28, 0.22, 1], ROOF [0.35, 0.34, 0.34, 1],
ACCENT [0.2, 0.24, 0.28, 1], texture brick, from evidence/photo tones.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, for 09000904, photos embedded in the Text PDF; Photos PDF not digitized).

## Judge reviews

# Judge — 92000473 US Post Office--Hebron (independent judge ne1-1, did not sculpt)

Scores: 4/4/3/4/4 = 3.8
Verdict: PASS
Largest discrepancy: entrance detail is simplified — the glass-enclosed bulletin boards flanking the raised central entrance and any signage/flagpole are missing, and the entry steps/platform are plain.
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Evidence compared: nomination Section 7 (one-story red-brick Moderne post office, approx. 63x48 ft, raised central entrance, stone beltcourse/sills, flat roof) and Photos PDF Photo 1 (north/east facades) from cache-ne1-1, against a fresh render of candidate.gltf and the sculpt specification. The render's tan walls are the renderer's texture-default; the sculpt palette/texture is red brick with stone trim, scored as such.

Critique: Massing is right: single story, flat tar-and-gravel roof behind a parapet with coping, raised base. The five-bay symmetrical west front (tall windows flanking a central door), four tall windows on each side elevation, stone beltcourse, front piers, and entry steps/platform all match the documented rhythm; the render viewpoint shows the plainer east/south sides, which are correspondingly simpler. Footprint 14.3x19.1 m matches the nomination 48x63 ft almost exactly, score 39.4 at 0.6 m with margin over the neighbour — the strongest match in this tranche. Features lose a point for the missing bulletin boards/signage and a generic roof chimney.

Regression/detail check: window bays are regular and evenly spaced with no irregular/overlapping shapes; parapet/coping silhouette correct, no invented dormers or spires; chimney is minor and plausible for the roof plant.
