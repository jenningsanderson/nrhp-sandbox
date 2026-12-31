---
nrhp_ref: 100001318
name: Enfield Center Town House
state: new-hampshire
county: grafton
city: Enfield
address: 1044 NH 4A
gers_id: 3b975b27-a91e-4fcd-a132-ce5d1b0b98e2
overture_version: 1
status: finished
held_reason: null
lon: -72.1105714
lat: 43.590898075
eave_height_m: 4.3
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001318
sculpt: sculpt.py
anchor:
  lon: -72.1105714
  lat: 43.590898075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000062f88898120752c00481dfd0a5cb45408adef30d160752c0366d10f7a2cb45405b77989b140752c0ba432f489fcb454033912d26110752c0f4972721a2cb454062f88898120752c00481dfd0a5cb4540
  bbox:
  - -72.1107211
  - 43.5907984
  - -72.1104217
  - 43.5909978
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 5c6eafea-0f98-45cc-bfd3-f21c0d792ffb
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001318 — Enfield Center Town House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence

1845 Greek Revival 1.5-story front-gable town house 40x60 ft, clapboard, corrugated metal roof, pedimented facade E to NH 4A, corner pilasters/frieze/water table, central nine-panel door flanked 20/20 sash, two 12/12 attic windows, dark-green shutters, sides four 20/20 sash, rear 20x6 ft shed privy addition, brick chimney rear S slope. Text + facade drawing viewed; Photos PDF not digitized.

## Match decision

Confident: 3b975b27 score 53.5, 0.8 m, 279.5 m2, OSM name 'Town House'; footprint 19.8x14.4 m somewhat larger than 60x40 ft + rear shed, modelled inside it.
Chosen GERS `3b975b27-a91e-4fcd-a132-ce5d1b0b98e2` v1, score 53.5, dist 0.8 m,
area 279.5 m², sources ['OpenStreetMap'], name Town House.
Anchor = footprint ring vertex-mean (-72.1105714, 43.590898075), never the NRHP point
(-72.11049999999994, 43.591000000000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 29°),
   roof/tower massing per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, clocks/crosses
   as documented; lettering not modelled.

Heights eave 4.3 m / total 8.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge review — 100001318 Enfield Center Town House
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 3/4/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Main block is 14.4m wide versus documented 40ft (12.2m); narrow it inside the oversize footprint.
footprintProblem: too-big
Front-gable Greek Revival massing, pediment, pilasters, frieze and rear shed privy are correct in arrangement.
Central door, flanking 20/20 sash, attic 12/12 and four side sash follow the facade drawing; green shutters present.
White clapboard/metal roof palette fits; placard band is a reasonable lettering substitute.
Named Town House footprint is confident but larger than 60x40ft plus shed, hence too-big.
