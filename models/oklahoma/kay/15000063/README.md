---
nrhp_ref: '15000063'
name: First Church of Christ, Scientist
state: oklahoma
county: kay
city: Ponca City
address: 300 N. 3rd St.
gers_id: 37eea60d-8605-4897-83c4-1d57883db4bc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.08078488
lat: 36.70592336
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000063
sculpt: sculpt.py
anchor:
  lon: -97.08078488
  lat: 36.70592336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000008bdf14562a4558c01dd3c9085e5a42408fbeee192e4558c0ca0281295e5a42403cd79c282e4558c037b176ca595a4240847291312d4558c0673513c2595a42405af3e32f2d4558c07e2f2a4e5a5a4240e4f967612a4558c0a27bd6355a5a4240bb7aba5f2a4558c04902c3a85a5a42408539e6e1294558c0614491a45a5a4240c1de69d7294558c0a6fe8bb15d5a4240209feb562a4558c08fbcbdb55d5a42408bdf14562a4558c01dd3c9085e5a4240
  bbox:
  - -97.0809423
  - 36.7058642
  - -97.0806788
  - 36.7059986
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000063 — First Church of Christ, Scientist

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized, Section 7 read, photos viewed. 1933 Colonial Revival First Church of Christ Scientist by John Duncan Forsyth rectangular ~76x37ft + east extension stone walls side-gable light roof small cupola/steeple front arched central entry fanlight arched side windows.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `37eea60d-8605-4897-83c4-1d57883db4bc` v2, score 90.0, dist 0.0 m,
area 302.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in area 302 name Pioneer Bible Church (later reuse); confident.
Anchor = footprint ring vertex-mean (-97.08078488, 36.70592336), never the NRHP point [-97.08082399999995, 36.70594200000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-13.91,9.32] v[-6.72,8.03] m on footprint axes
   (u at -1.2°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 5.6 m / total 8.6 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): dome/cupola volume with drum, cone and finial; tower/belfry arched opening and pyramidal cap centred on front; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 15000063 First Church of Christ, Scientist
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. 1933 Colonial Revival First Church of Christ Scientist by John Duncan Forsyth rectangular ~76x37ft + east extension stone walls side-gable light roof small cupola/steeple front arched central entry fanlight arched side windows. Model: 1. Massing: footprint-rooted rect u[-13.91,9.32] v[-6.72,8.03] m on footprint axes (u at -1.2°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 302.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in area 302 name Pioneer Bible Church (later reuse); confident. Anchor = footprint ring vertex-mean (-97.08078488, 36.70592336), never the NRHP point [-97.08082399999995, 36.70594200000005]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized, Section 7 read, photos viewed. 1933 Colonial Revival First Church of Christ Scientist by John Duncan Forsyth rectangular ~76x37ft + east extension stone walls side-gable light roof small cupola/steeple front arched central entry fanlight arched side windows. Cache: `cache-ok7-1/` (NPS PDFs Stage-5 fix components: dome, tower, arches, pilaster (evidence-supported: dome, tower, arches; unsupported/generic: pilaster); triangles 490->760, bbox [24.4, 11.6, 15.1]->[24.4, 11.6, 15.8] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
