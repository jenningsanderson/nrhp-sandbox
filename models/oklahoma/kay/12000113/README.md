---
nrhp_ref: '12000113'
name: Santa Fe Depot
state: oklahoma
county: kay
city: Ponca City
address: Near jct. of S. 1st & W. Oklahoma
gers_id: 82e03386-f1b9-4d58-8347-cea03d8e5ad2
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: identity_held: chosen cand2 dist
  37.5 score 2.5 area 1203 west of point depot-scale; cand0/cand1 1978/3421m2 east
  rejected as milling/industrial merged footprints. Size/road/track convergence only.
  NPS Text+Photos digitized, Section 7 read, photos viewed. 1911 Mission/Spanish Colonial
  Revival Santa Fe Depot stucco concrete foundation cruciform plan green tile cross-gabled
  roof narrow overhang shaped parapets arched openings front gabled projection flat
  porticos both sides boarded openings louvered gable vent overhead door stucco chimney
  flared base. Lettering not modelled. Awaiting independent judge.'
lon: -97.08571513
lat: 36.7034016
eave_height_m: 5.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000113.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000113.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000113
sculpt: sculpt.py
anchor:
  lon: -97.08571513
  lat: 36.7034016
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fba188fb7e4558c0f9646ab7025a4240156cc8e4794558c0523aa28c025a42400301d7ba794558c0468f29690f5a4240b39602d27e4558c0ecb9f1930f5a4240fba188fb7e4558c0f9646ab7025a4240
  bbox:
  - -97.0858754
  - 36.7032028
  - -97.0855548
  - 36.7036004
publishable: false
footprint_problem: merged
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
    noted, iteration continues; identity_held/evidence-held: identity_held: chosen
    cand2 dist 37.5 score 2.5 area 1203 west of point depot-scale; cand0/cand1 1978/3421m2
    east rejected as milling/industrial merged footprints. Size/road/track convergence
    only. NPS Text+Photos digitized, Section 7 read, photos viewed. 1911 Mission/Spanish
    Colonial Revival Santa Fe Depot stucco concrete foundation cruciform plan green
    tile cross-gabled roof narrow overhang shaped parapets arched openings front gabled
    projection flat porticos both sides boarded openings louvered gable vent overhead
    door stucco chimney flared base. Lettering not modelled. Awaiting independent
    judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12000113 — Santa Fe Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized, Section 7 read, photos viewed. 1911 Mission/Spanish Colonial Revival Santa Fe Depot stucco concrete foundation cruciform plan green tile cross-gabled roof narrow overhang shaped parapets arched openings front gabled projection flat porticos both sides boarded openings louvered gable vent overhead door stucco chimney flared base. Lettering not modelled.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `82e03386-f1b9-4d58-8347-cea03d8e5ad2` v2, score 2.5, dist 37.5 m,
area 1203.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. identity_held: chosen cand2 dist 37.5 score 2.5 area 1203 west of point depot-scale; cand0/cand1 1978/3421m2 east rejected as milling/industrial merged footprints. Size/road/track convergence only.
Anchor = footprint ring vertex-mean (-97.08571513, 36.70340160), never the NRHP point [-97.08513416399995, 36.70359658700005].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-21.7,21.7] v[-13.87,13.87] m on footprint axes
   (u at 88.8°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 5.2 m / total 8.2 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; sill band and central arched opening aligned on front face; sign/frieze band (lettering not modelled). Addresses judge's largest discrepancy ("identity/footprint held: evidence-held: identity_held: chosen cand2 dist 37.5 score 2.5 area 1203 west of point depot-scale; cand0/cand1 1978/3421m2 east rejected as milling/industrial merged footprints. Size/road/track convergence only. NPS Text+Photos digitized, Section 7 read, photos viewed. 1911 Mission/Spanish Colonial Revival Santa") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 12000113 Santa Fe Depot
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held: chosen cand2 dist 37.5 score 2.5 area 1203 west of point depot-scale; cand0/cand1 1978/3421m2 east rejected as milling/industrial merged footprints. Size/road/track convergence only. NPS Text+Photos digitized, Section 7 read, photos viewed. 1911 Mission/Spanish Colonial Revival Santa 
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. 1911 Mission/Spanish Colonial Revival Santa Fe Depot stucco concrete foundation cruciform plan green tile cross-gabled roof narrow overhang shaped parapets arched openings front gabled projection flat porticos both sides boarded openings louvered gable vent overhead door stucco chimney flared base. Lettering not modelled. Model: 1. Massing: footprint-rooted rect u[-21.7,21.7] v[-13.87,13.87] m on footprint axes (u at 88.8°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 2.5, dist 37.5 m, area 1203.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. identity_held: chosen cand2 dist 37.5 score 2.5 area 1203 west of point depot-scale; cand0/cand1 1978/3421m2 east rejected as milling/industrial merged footprints. Size/road/track convergence only. Anchor =  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held: chosen cand2 dist 37.5 score 2.5 area 1203 west of point depot-scale; cand0/cand1 1978/3421m2 east rejected as milling/industrial merged footprints. Size/road/track convergence only. NPS Text+Photos digitized, Section 7 read, photos viewed. 1911 Mission/Spanish Colonial Revival Santa
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized, Section 7 read, photos viewed. 1911 Mission/Spanish Colonial Revival Santa Fe Depot stucco concrete foundation cruciform plan green tile cross-gabled roof narrow overhang shaped parapets arched openings front gabled projection flat porticos both sides boarded openings louvered gable vent Stage-5 fix components: porch_gable, parapet, arch, sign (evidence-supported: porch_gable, parapet, arch, sign; unsupported/generic: none); triangles 794->844, bbox [28.3, 9.2, 35.9]->[30.4, 9.2, 43.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
