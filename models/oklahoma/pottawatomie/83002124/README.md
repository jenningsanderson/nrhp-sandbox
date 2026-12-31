---
nrhp_ref: '83002124'
name: Nuckolls House
state: oklahoma
county: pottawatomie
city: Shawnee
address: 200 E. Federal St.
gers_id: 58284576-fded-46b3-a4a4-7e6bd164d687
overture_version: 4
status: finished
held_reason: null
lon: -96.9205006
lat: 35.35484306
eave_height_m: 7.5
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002124.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002124.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002124
sculpt: sculpt.py
anchor:
  lon: -96.9205006
  lat: 35.35484306
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b7d9b342ec3a58c04c8281316cad4140cf1b823eec3a58c06bd5ae0969ad4140a7ae7c96e73a58c0770d9f1969ad414066ed0099e73a58c06ab5d14a6bad4140a7abe05ce83a58c0ab764d486bad414065ea645fe83a58c00f64986e6dad41408e1ebfb7e93a58c027a6666a6dad4140659f11b6e93a58c01cfee4396cad4140b7d9b342ec3a58c04c8281316cad4140
  bbox:
  - -96.9206702
  - 35.354768
  - -96.920385
  - 35.3549021
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002124 — Nuckolls House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed in cache-ok4-4)

1929 two-story yellow-brick Mediterranean house ~90x55 ft, Spanish-tile roof, rounded-arch first-story windows keystones, Palladian windows E/W ends front/back and centre-back second, main entrance round+square columns broken pediment fanlight/sidelights, east porte-cochere decorative brick, front second paired-in-threes windows, triple E/W, two brick double-stack chimneys. Photo: south front, hip tile roof, central portico.

## Match decision

Chosen GERS `58284576-fded-46b3-a4a4-7e6bd164d687` v4, score 34.5, dist 5.5 m,
area 290.8 m², sources Microsoft ML Buildings. score34.5 dist5.5 area290.8, 25.8x14.7m vs nomination 27.4x16.8m (porte-cochere/porches outside).
Anchor = footprint ring vertex-mean (-96.92050060, 35.35484306), never the NRHP point
(-96.92051091099995, 35.35471908400007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.9×14.8 m block on footprint axes
   (u at 0°, centre offset -2.45,-0.9), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.5 m / total 10.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 83002124 Nuckolls House
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-4 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Palladian windows, keystones, broken pediment/fanlight and double-stack chimneys simplified; footprint excludes porte-cochere/porches
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story yellow-brick Mediterranean house with Spanish-tile hip roof, central portico columns, east porte-cochere and paired/triple windows matches photo; score 34.5 size close.
Regression/detail check: Windows regular paired/triple, chimneys present tiny, no spurious dormers/spire.
