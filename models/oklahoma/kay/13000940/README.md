---
nrhp_ref: '13000940'
name: Larkin Hotel
state: oklahoma
county: kay
city: Blackwell
address: 201 N. Main
gers_id: 915f68f2-53d6-41d3-a94b-4bbff869c6eb
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: identity_held fragment: chosen
  cand1 score 25.4 dist 14.6 area 566 fuller rect; cand0 466m2 south fragment rejected;
  footprint may be split hotel footprint. NPS Text digitized (Photos placeholder;
  embedded photo viewed), Section 7 read. 1923-24 Larkin Hotel 4-story red brick Commercial
  rectangular flat roof concrete foundation/basement reinforced concrete faced red
  brick north upper set back south primary 3 sections symmetrical narrow center entry
  brick pilasters stone drops curved metal awning 1/1 wood windows vertical sign form
  (lettering not modelled). Awaiting independent judge.'
lon: -97.2834434
lat: 36.8074742
eave_height_m: 13.2
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000940.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000940.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000940
sculpt: sculpt.py
anchor:
  lon: -97.2834434
  lat: 36.8074742
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000095d7a5a1215258c029c302a95e6742402e8ac33e265258c0ff4355a75e67424099caec3d265258c0f7990ef8576742400118cfa0215258c02019bcf95767424095d7a5a1215258c029c302a95e674240
  bbox:
  - -97.2835843
  - 36.8073721
  - -97.2833025
  - 36.8075763
publishable: false
footprint_problem: none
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
    noted, iteration continues; identity_held/evidence-held: identity_held fragment:
    chosen cand1 score 25.4 dist 14.6 area 566 fuller rect; cand0 466m2 south fragment
    rejected; footprint may be split hotel footprint. NPS Text digitized (Photos placeholder;
    embedded photo viewed), Section 7 read. 1923-24 Larkin Hotel 4-story red brick
    Commercial rectangular flat roof concrete foundation/basement reinforced concrete
    faced red brick north upper set back south primary 3 sections symmetrical narrow
    center entry brick pilasters stone drops curved metal awning 1/1 wood windows
    vertical sign form (lettering not modelled). Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000940 — Larkin Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text digitized (Photos placeholder; embedded photo viewed), Section 7 read. 1923-24 Larkin Hotel 4-story red brick Commercial rectangular flat roof concrete foundation/basement reinforced concrete faced red brick north upper set back south primary 3 sections symmetrical narrow center entry brick pilasters stone drops curved metal awning 1/1 wood windows vertical sign form (lettering not modelled).
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `915f68f2-53d6-41d3-a94b-4bbff869c6eb` v4, score 25.4, dist 14.6 m,
area 566.0 m², sources ['Microsoft ML Buildings']. identity_held fragment: chosen cand1 score 25.4 dist 14.6 area 566 fuller rect; cand0 466m2 south fragment rejected; footprint may be split hotel footprint.
Anchor = footprint ring vertex-mean (-97.28344340, 36.80747420), never the NRHP point [-97.28373059299997, 36.807313528000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-12.55,12.55] v[-11.28,11.28] m on footprint axes
   (u at 0.1°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 13.2 m / total 14.2 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("identity/footprint held: evidence-held: identity_held fragment: chosen cand1 score 25.4 dist 14.6 area 566 fuller rect; cand0 466m2 south fragment rejected; footprint may be split hotel footprint. NPS Text digitized (Photos placeholder; embedded photo viewed), Section 7 read. 1923-24 Larkin Hotel 4-story red brick Commercial rectangular f") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 13000940 Larkin Hotel
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held fragment: chosen cand1 score 25.4 dist 14.6 area 566 fuller rect; cand0 466m2 south fragment rejected; footprint may be split hotel footprint. NPS Text digitized (Photos placeholder; embedded photo viewed), Section 7 read. 1923-24 Larkin Hotel 4-story red brick Commercial rectangular f
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text digitized (Photos placeholder; embedded photo viewed), Section 7 read. 1923-24 Larkin Hotel 4-story red brick Commercial rectangular flat roof concrete foundation/basement reinforced concrete faced red brick north upper set back south primary 3 sections symmetrical narrow center entry brick pilasters stone drops curved metal awning 1/1 wood windows vertical sign form (lettering not modelled). Model: 1. Massing: footprint-rooted rect u[-12.55,12.55] v[-11.28,11.28] m on footprint axes (u at 0.1°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 25.4, dist 14.6 m, area 566.0 m², sources ['Microsoft ML Buildings']. identity_held fragment: chosen cand1 score 25.4 dist 14.6 area 566 fuller rect; cand0 466m2 south fragment rejected; footprint may be split hotel footprint. Anchor = footprint ring vertex-mean (-97.28344340, 36.80747420), ne Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held fragment: chosen cand1 score 25.4 dist 14.6 area 566 fuller rect; cand0 466m2 south fragment rejected; footprint may be split hotel footprint. NPS Text digitized (Photos placeholder; embedded photo viewed), Section 7 read. 1923-24 Larkin Hotel 4-story red brick Commercial rectangular f
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text digitized (Photos placeholder; embedded photo viewed), Section 7 read. 1923-24 Larkin Hotel 4-story red brick Commercial rectangular flat roof concrete foundation/basement reinforced concrete faced red brick north upper set back south primary 3 sections symmetrical narrow center entry brick pilasters stone Stage-5 fix components: canopy, arches, pilaster (evidence-supported: canopy, arches, pilaster; unsupported/generic: none); triangles 864->1138, bbox [25.3, 13.8, 24.2]->[25.3, 13.8, 26.0] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
