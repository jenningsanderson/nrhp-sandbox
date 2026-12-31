---
nrhp_ref: '74000742'
name: Rathdrum State Bank
state: idaho
county: kootenai
city: Rathdrum
address: 1st and Mills Sts.
gers_id: 22135917-279b-4b80-b201-b995fba98093
overture_version: 1
status: finished
held_reason: null
footprintProblem: none
identity_confidence: medium-high
lon: -116.896434575
lat: 47.8116171
eave_height_m: 7.4
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000742.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000742.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000742
sculpt: sculpt.py
anchor:
  lon: -116.896434575
  lat: 47.8116171
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000029da0bbb5e395dc01c9ce337e0e74740472701205d395dc063e64c24e2e74740342669a35f395dc0bac381ebe5e747404b79083e61395dc0747918ffe3e7474029da0bbb5e395dc01c9ce337e0e74740
  bbox:
  - -116.8965602
  - 47.8115301
  - -116.8963089
  - 47.8117041
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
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

# 74000742 — Rathdrum State Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

box-like two-story bank 30x60ft, raised basement steps to round-arched entrance with leaded fan tympanum, flanking narrow leaded panels, matching large window with fan on narrow face, other windows double-hung sash, concrete blocks imitating rusticated stone, smooth bands above basement and below second story, smooth lintels connected by raised band first story, keystone lintels second, stepped cornice bands flat roof, 1908 date stone corner. Photo narrow front + long side.

## Match decision

Rathdrum Food Bank candidate area167.7m2 = documented 30x60ft (167m2), sides ~9.7x17.2m; NRHP point 59m SW locator offset; nearer State Farm outline 15.0x10.7m contradicts documented ratio, rejected.
Anchor = footprint ring vertex-mean (-116.896434575, 47.811617100), never the NRHP point
(-116.89711577299994, 47.81125934700003). Overture 2026-12-16.0, GERS 22135917-279b-4b80-b201-b995fba98093 v1,
score 18.9, dist 59.4m, area 167.7m2.
footprintProblem: none. Identity confidence: medium-high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 45deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 7.4 m / total 8.1 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.63, 0.61, 0.57, 1], roof [0.34, 0.32, 0.3, 1], accent [0.10, 0.14, 0.18, 1], texture ashlar.
Gaps: identity by exact dimensions/name reuse, not point proximity; fan glazing plain arch. Mapillary not used — nomination text/photos were sufficient.

## Judge reviews

Scores: 4/4/3.5/3.5/4 = 3.80
Verdict: PASS
Largest discrepancy: Leaded fan glazing plain; identity rests on exact 30x60ft dimensions, NRHP point 59m off
footprintProblem: none
