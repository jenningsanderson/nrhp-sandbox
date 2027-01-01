---
nrhp_ref: '100004169'
name: First Presbyterian Church
state: oklahoma
county: kay
city: Ponca City
address: 1505 E. Grand Ave.
gers_id: 8ac59ff7-2263-47ec-9472-029b02d228bb
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.06572924
lat: 36.70395648
eave_height_m: 9.0
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004169.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004169.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004169
sculpt: sculpt.py
anchor:
  lon: -97.06572924
  lat: 36.70395648
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001500000035cc75bf2f4458c02fd2d567185a4240b7031a11314458c082d0306b185a4240346a1904314458c082b9cc9f255a42406f79f6a6334458c028b682a6255a424045fa48a5334458c0b6c65686275a4240e4727275364458c05dc30c8d275a42404fb39b74364458c05cd77965285a4240d20149d8374458c0b0d5d468285a4240a899a4e8374458c0b8a173c8175a4240a1d634ef384458c077e0f7ca175a424036960bf0384458c0e811a3e7165a42404e4ea37f384458c0bf92f5e5165a4240ae6de580384458c04edd4bd0155a424079019b18374458c0fbdef0cc155a42400dc17119374458c0fbf89518155a42402de68ccd334458c02b7d3210155a42408c05cfce334458c0f65503de135a42403ab187f6314458c079d8fad8135a4240db9145f5314458c043bf000c155a424088cad0c22f4458c031822106155a424035cc75bf2f4458c02fd2d567185a4240
  bbox:
  - -97.0659752
  - 36.7037307
  - -97.0654143
  - 36.7043582
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004169 — First Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text digitized (Photos placeholder; embedded photos), Section 7 read (OCR poor). Modern First Presbyterian ledgestone/stucco, flat roofs cast stone parapet + gabled terracotta tile roofs, south sanctuary tallest west front gable ledgestone bell tower centered about twice sanctuary height spire/cross narrow stained glass cast stone cap flat canopy porch; north smaller front-gable sanctuary, smaller side-gable north, flat connector corridor, quatrefoil stained glass.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `8ac59ff7-2263-47ec-9472-029b02d228bb` v4, score 90.0, dist 0.0 m,
area 2391.4 m², sources ['Microsoft ML Buildings']. score 90 point-in area 2391 merged/complex footprint; multi-sanctuary massing modelled inside rect. identity complex/merged flag.
Anchor = footprint ring vertex-mean (-97.06572924, 36.70395648), never the NRHP point [-97.06570699999997, 36.70400100000006].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-24.86,44.31] v[-28.17,21.86] m on footprint axes
   (u at 89.6°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 9.0 m / total 17.0 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band; tower/belfry arched opening and pyramidal cap centred on front; central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("footprint complex:") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100004169 First Presbyterian Church
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: footprint complex:
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read (OCR poor). Modern First Presbyterian ledgestone/stucco, flat roofs cast stone parapet + gabled terracotta tile roofs, south sanctuary tallest west front gable ledgestone bell tower centered about twice sanctuary height spire/cross narrow stained glass cast stone cap flat canopy porch; north smaller front-gable sanctuary, smaller side-gable nort Model: 1. Massing: footprint-rooted rect u[-24.86,44.31] v[-28.17,21.86] m on footprint axes (u at 89.6°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 2391.4 m², sources ['Microsoft ML Buildings']. score 90 point-in area 2391 merged/complex footprint; multi-sanctuary massing modelled inside rect. identity complex/merged flag. Anchor = footprint ring vertex-mean (-97.06572924, 36.70395648), never the NRHP point [-97.065 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex:
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read (OCR poor). Modern First Presbyterian ledgestone/stucco, flat roofs cast stone parapet + gabled terracotta tile roofs, south sanctuary tallest west front gable ledgestone bell tower centered about twice sanctuary height spire/cross narrow stained Stage-5 fix components: canopy, tower, porch_gable, parapet (evidence-supported: canopy, tower, porch_gable, parapet; unsupported/generic: none); triangles 678->1258, bbox [50.6, 20.0, 69.8]->[52.6, 20.0, 69.8] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
