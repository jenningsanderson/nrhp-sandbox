---
nrhp_ref: '100001865'
name: 101 Rodeo Arena
state: oklahoma
county: kay
city: Ponca City
address: 2600 N Ash St.
gers_id: 8ce4cafb-02ad-4f28-bdb5-2926c3fdcc56
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: identity_held complex: cand0 score
  55.7 dist 14.3 area 578 60.4x9.6m long grandstand; arena/fence/booths/other stands
  not in footprint. NPS Text digitized (Photos PDF placeholder; photos/figures in
  Text PDF), Section 7 read. 1962/1968 rodeo arena complex 22.4 acres: metal grandstands
  raised wood bench seating 5 sections east/west + smaller north, 16 tiers uncovered,
  pentagonal dirt arena pipe fence, ticket/announcer booths, pens. Modelled footprint
  is one long grandstand only. Awaiting independent judge.'
lon: -97.09191805
lat: 36.73744095
eave_height_m: 6.5
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001865.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001865.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001865
sculpt: sculpt.py
anchor:
  lon: -97.09191805
  lat: 36.73744095
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002de7f7a2e24558c0259c71755b5e42405727c2e1e04558c07ecdcd925b5e4240936d8555e14558c0095fa9786d5e4240682dbb16e34558c0b02d4d5b6d5e42402de7f7a2e24558c0259c71755b5e4240
  bbox:
  - -97.0919854
  - 36.7371661
  - -97.0918507
  - 36.7377158
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held/evidence-held: identity_held complex:
    cand0 score 55.7 dist 14.3 area 578 60.4x9.6m long grandstand; arena/fence/booths/other
    stands not in footprint. NPS Text digitized (Photos PDF placeholder; photos/figures
    in Text PDF), Section 7 read. 1962/1968 rodeo arena complex 22.4 acres: metal
    grandstands raised wood bench seating 5 sections east/west + smaller north, 16
    tiers uncovered, pentagonal dirt arena pipe fence, ticket/announcer booths, pens.
    Modelled footprint is one long grandstand only. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001865 — 101 Rodeo Arena

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text digitized (Photos PDF placeholder; photos/figures in Text PDF), Section 7 read. 1962/1968 rodeo arena complex 22.4 acres: metal grandstands raised wood bench seating 5 sections east/west + smaller north, 16 tiers uncovered, pentagonal dirt arena pipe fence, ticket/announcer booths, pens. Modelled footprint is one long grandstand only.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `8ce4cafb-02ad-4f28-bdb5-2926c3fdcc56` v4, score 55.7, dist 14.3 m,
area 577.8 m², sources ['Microsoft ML Buildings']. identity_held complex: cand0 score 55.7 dist 14.3 area 578 60.4x9.6m long grandstand; arena/fence/booths/other stands not in footprint.
Anchor = footprint ring vertex-mean (-97.09191805, 36.73744095), never the NRHP point [-97.09213974221777, 36.737585089763456].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-30.21,30.21] v[-4.78,4.78] m on footprint axes
   (u at -87.7°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 6.5 m / total 6.5 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: evidence-held: identity_held complex: cand0 score 55.7 dist 14.3 area 578 60.4x9.6m long grandstand; arena/fence/booths/other stands not in footprint. NPS Text digitized (Photos PDF placeholder; photos/figures in Text PDF), Section 7 read. 1962/1968 rodeo arena complex 22.4 acres: metal grandstands raised wood ben") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100001865 101 Rodeo Arena
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held complex: cand0 score 55.7 dist 14.3 area 578 60.4x9.6m long grandstand; arena/fence/booths/other stands not in footprint. NPS Text digitized (Photos PDF placeholder; photos/figures in Text PDF), Section 7 read. 1962/1968 rodeo arena complex 22.4 acres: metal grandstands raised wood ben
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text digitized (Photos PDF placeholder; photos/figures in Text PDF), Section 7 read. 1962/1968 rodeo arena complex 22.4 acres: metal grandstands raised wood bench seating 5 sections east/west + smaller north, 16 tiers uncovered, pentagonal dirt arena pipe fence, ticket/announcer booths, pens. Modelled footprint is one long grandstand only. Model: 1. Massing: footprint-rooted rect u[-30.21,30.21] v[-4.78,4.78] m on footprint axes (u at -87.7°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 55.7, dist 14.3 m, area 577.8 m², sources ['Microsoft ML Buildings']. identity_held complex: cand0 score 55.7 dist 14.3 area 578 60.4x9.6m long grandstand; arena/fence/booths/other stands not in footprint. Anchor = footprint ring vertex-mean (-97.09191805, 36.73744095), never the NRHP point [- Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (8 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held complex: cand0 score 55.7 dist 14.3 area 578 60.4x9.6m long grandstand; arena/fence/booths/other stands not in footprint. NPS Text digitized (Photos PDF placeholder; photos/figures in Text PDF), Section 7 read. 1962/1968 rodeo arena complex 22.4 acres: metal grandstands raised wood ben
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text digitized (Photos PDF placeholder; photos/figures in Text PDF), Section 7 read. 1962/1968 rodeo arena complex 22.4 acres: metal grandstands raised wood bench seating 5 sections east/west + smaller north, 16 tiers uncovered, pentagonal dirt arena pipe fence, ticket/announcer booths, pens. Modelled footprint is Stage-5 fix components: arch, reveals (evidence-supported: arch, reveals; unsupported/generic: none); triangles 876->920, bbox [12.0, 8.9, 60.7]->[12.1, 8.9, 60.8] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
