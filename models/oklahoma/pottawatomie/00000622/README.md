---
nrhp_ref: '00000622'
name: Aldridge Hotel
state: oklahoma
county: pottawatomie
city: Shawnee
address: 20-24 E. 9th St.
gers_id: c88d61cc-681c-4346-8025-29a139cc5e0e
overture_version: 3
status: finished
held_reason: null
lon: -96.9225726
lat: 35.32894147
eave_height_m: 32.0
total_height_m: 34.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000622.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000622.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000622
sculpt: sculpt.py
anchor:
  lon: -96.9225726
  lat: 35.32894147
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000ac8b80af0d3b58c06b6688be16aa4140614b34ed073b58c00c8c61f316aa414085dcfb0a083b58c0973c9e961faa41409b85877a0b3b58c0148c94771faa414018ec866d0b3b58c03f3157ab1baa41404c8347c00d3b58c0b67b5e961baa4140a06a99b10d3b58c006e3964517aa4140ac8b80af0d3b58c06b6688be16aa4140
  bbox:
  - -96.9227143
  - 35.3288191
  - -96.9223588
  - 35.329089
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 00000622 — Aldridge Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed in cache-ok4-4)

Ten-story (9 + setback penthouse) Commercial Style/Neo-Classical Aldridge Hotel, yellow-brown brick, limestone stringcourses/sills/cornice/portico, tripartite base2/shaft6/crown, flat roof; rectangular lower, L-plan above 2nd with NW corner open, south side100 ft east110 ft; eight bays each street elevation (south/east), arcaded 2-story lower openings round-arched mezzanine, south limestone portico paired Tuscan columns over central 2 bays, arched canopy entry. Photo viewed.

## Match decision

Chosen GERS `c88d61cc-681c-4346-8025-29a139cc5e0e` v3, score 90.0, dist 0.0 m,
area 765.8 m², sources OpenStreetMap, Microsoft ML Buildings. score90 point-in-footprint area765.8, 32.3x29.8m bounds, height15.97 in Overture not used (10 stories modelled).
Anchor = footprint ring vertex-mean (-96.92257260, 35.32894147), never the NRHP point
(-96.92238079199996, 35.32896832800003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.3×29.8 m block on footprint axes
   (u at 0°, centre offset 3.25,1.4), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 32.0 m / total 34.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 00000622 Aldridge Hotel
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-4 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/4/3/3/4 = 3.6
Verdict: PASS
Largest discrepancy: limestone portico with paired Tuscan columns, arcaded lower openings and stringcourses/cornice simplified; yellow-brown brick pale, NW L-plan opening only suggested
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Ten-storey tripartite hotel mass with setback penthouse, eight-bay street elevations, regular shaft windows and arched base matches photo; point-in footprint score 90.
Regression/detail check: Windows regular grid, penthouse present, no spurious dormers/chimney; portico detail simplified.
