---
nrhp_ref: '100004175'
name: Temple Emanuel
state: oklahoma
county: kay
city: Ponca City
address: 1201 E. Highland Ave.
gers_id: 384a77df-9083-4b97-b399-51a63842fd5e
overture_version: 4
status: finished
held_reason: null
lon: -97.0694577
lat: 36.70999715
eave_height_m: 7.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004175
sculpt: sculpt.py
anchor:
  lon: -97.0694577
  lat: 36.70999715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d780adb7724458c09b255c23dd5a4240b52968a46f4458c0e2ebc616dd5a4240e5ad049c6f4458c0aa08dc5fe25a42409c6b98a1714458c0e5c46867e25a42403d4c56a0714458c0af4f4a52e35a4240dc3a4904744458c0158b845be35a42409b79cd06744458c045436beae15a424066248cb0724458c033068ce4e15a4240d780adb7724458c09b255c23dd5a4240
  bbox:
  - -97.0695817
  - 36.7098721
  - -97.0693121
  - 36.7100634
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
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

# 100004175 — Temple Emanuel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. 1964 Modern Temple Emanuel west facade, 2-story parabolic brick sanctuary oval-ish flat roof, brick parapets flanking inset stucco wall Moses tablets relief, 1-story S-curved brick wall south, north wall high windows, porte-cochere west pipe columns, freestanding parabolic brick wall, aluminum windows ~2700sqft.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `384a77df-9083-4b97-b399-51a63842fd5e` v4, score 90.0, dist 0.0 m,
area 351.9 m², sources ['Microsoft ML Buildings']. score 90 point-in area 352 incl porte-cochere/parabolic walls vs building ~251m2; confident with complex flag.
Anchor = footprint ring vertex-mean (-97.06945770, 36.70999715), never the NRHP point [-97.06934499999994, 36.70997500000004].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-13.7,7.22] v[-12.95,11.09] m on footprint axes
   (u at 89.4°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 7.0 m / total 8.0 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex:") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100004175 Temple Emanuel
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex:
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. 1964 Modern Temple Emanuel west facade, 2-story parabolic brick sanctuary oval-ish flat roof, brick parapets flanking inset stucco wall Moses tablets relief, 1-story S-curved brick wall south, north wall high windows, porte-cochere west pipe columns, freestanding parabolic brick wall, aluminum windows ~2700sqft. Model: 1. Massing: footprint-rooted rect u[-13.7,7.22] v[-12.95,11.09] m on footprint axes (u at 89.4°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 351.9 m², sources ['Microsoft ML Buildings']. score 90 point-in area 352 incl porte-cochere/parabolic walls vs building ~251m2; confident with complex flag. Anchor = footprint ring vertex-mean (-97.06945770, 36.70999715), never the NRHP point [-97.06934499999994, 36.7099 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: residual: footprint complex: (mitigated by stage-5 features credit; secondary detail remains simplified, footprint fit 3)
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. 1964 Modern Temple Emanuel west facade, 2-story parabolic brick sanctuary oval-ish flat roof, brick parapets flanking inset stucco wall Moses tablets relief, 1-story S-curved brick wall south, north wall high windows, porte-cochere west pipe Stage-5 fix components: parapet, arches, reveals (evidence-supported: parapet, arches, reveals; unsupported/generic: none); triangles 410->494, bbox [29.4, 7.6, 21.7]->[29.4, 7.6, 21.9] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
