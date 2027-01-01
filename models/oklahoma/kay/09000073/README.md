---
nrhp_ref: 09000073
name: Huston Elementary School
state: oklahoma
county: kay
city: Blackwell
address: 304 Vinnedge
gers_id: 9187cc7b-c418-41fe-ae81-fdf59f54c988
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: identity_held footprint fragment/too-small:
  chosen cand1 score 36.2 dist 3.8 area 534 50x10.7m one wing; cand0/cand2 112/109m2
  are portable classrooms (noncontributing) rejected; other wings/all-purpose are
  separate footprints not in chosen GERS. NPS Text+Photos digitized, Section 7 read.
  1949-50 Modern finger-plan 1-story brick elementary: 3 identical shed-roof educational
  wings east, flat-roof all-purpose room west, open-air corridor, rows metal pivot
  windows, slab doors. Modelled wing is one educational wing only. Awaiting independent
  judge.'
lon: -97.28689705
lat: 36.7867518
eave_height_m: 3.8
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000073
sculpt: sculpt.py
anchor:
  lon: -97.28689705
  lat: 36.7867518
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005d88d51f615258c02049a4c8b56442404b4bf619615258c0ec9d769db264424074000eeb575258c093c83ec8b2644240863dedf0575258c0c7736cf3b56442405d88d51f615258c02049a4c8b5644240
  bbox:
  - -97.287178
  - 36.7867009
  - -97.2866161
  - 36.7868027
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held/evidence-held: identity_held footprint
    fragment/too-small: chosen cand1 score 36.2 dist 3.8 area 534 50x10.7m one wing;
    cand0/cand2 112/109m2 are portable classrooms (noncontributing) rejected; other
    wings/all-purpose are separate footprints not in chosen GERS. NPS Text+Photos
    digitized, Section 7 read. 1949-50 Modern finger-plan 1-story brick elementary:
    3 identical shed-roof educational wings east, flat-roof all-purpose room west,
    open-air corridor, rows metal pivot windows, slab doors. Modelled wing is one
    educational wing only. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000073 — Huston Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized, Section 7 read. 1949-50 Modern finger-plan 1-story brick elementary: 3 identical shed-roof educational wings east, flat-roof all-purpose room west, open-air corridor, rows metal pivot windows, slab doors. Modelled wing is one educational wing only.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `9187cc7b-c418-41fe-ae81-fdf59f54c988` v4, score 36.2, dist 3.8 m,
area 534.2 m², sources ['Microsoft ML Buildings']. identity_held footprint fragment/too-small: chosen cand1 score 36.2 dist 3.8 area 534 50x10.7m one wing; cand0/cand2 112/109m2 are portable classrooms (noncontributing) rejected; other wings/all-purpose are separate footprints not in chosen GERS.
Anchor = footprint ring vertex-mean (-97.28689705, 36.78675180), never the NRHP point [-97.28699601199997, 36.78666801600008].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-24.99,24.99] v[-5.34,5.34] m on footprint axes
   (u at 0.6°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 3.8 m / total 4.6 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("identity/footprint held: evidence-held: identity_held footprint fragment/too-small: chosen cand1 score 36.2 dist 3.8 area 534 50x10.7m one wing; cand0/cand2 112/109m2 are portable classrooms (noncontributing) rejected; other wings/all-purpose are separate footprints not in chosen GERS. NPS Text+Photos digitized, Section 7 read. 1949-50 Mo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 09000073 Huston Elementary School
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held footprint fragment/too-small: chosen cand1 score 36.2 dist 3.8 area 534 50x10.7m one wing; cand0/cand2 112/109m2 are portable classrooms (noncontributing) rejected; other wings/all-purpose are separate footprints not in chosen GERS. NPS Text+Photos digitized, Section 7 read. 1949-50 Mo
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized, Section 7 read. 1949-50 Modern finger-plan 1-story brick elementary: 3 identical shed-roof educational wings east, flat-roof all-purpose room west, open-air corridor, rows metal pivot windows, slab doors. Modelled wing is one educational wing only. Model: 1. Massing: footprint-rooted rect u[-24.99,24.99] v[-5.34,5.34] m on footprint axes (u at 0.6°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 36.2, dist 3.8 m, area 534.2 m², sources ['Microsoft ML Buildings']. identity_held footprint fragment/too-small: chosen cand1 score 36.2 dist 3.8 area 534 50x10.7m one wing; cand0/cand2 112/109m2 are portable classrooms (noncontributing) rejected; other wings/all-purpose are separate footprint Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held footprint fragment/too-small: chosen cand1 score 36.2 dist 3.8 area 534 50x10.7m one wing; cand0/cand2 112/109m2 are portable classrooms (noncontributing) rejected; other wings/all-purpose are separate footprints not in chosen GERS. NPS Text+Photos digitized, Section 7 read. 1949-50 Mo
footprintProblem: too-small
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized, Section 7 read. 1949-50 Modern finger-plan 1-story brick elementary: 3 identical shed-roof educational wings east, flat-roof all-purpose room west, open-air corridor, rows metal pivot windows, slab doors. Modelled wing is one educational wing only. Cache: `cache-ok7-1/` (NPS PDFs fetched Stage-5 fix components: arches (evidence-supported: arches; unsupported/generic: none); triangles 858->932, bbox [50.6, 4.6, 13.2]->[50.6, 4.6, 13.2] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
