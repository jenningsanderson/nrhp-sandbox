---
nrhp_ref: '100006625'
name: Miller, George and Margaret, House
state: oklahoma
county: kay
city: Ponca City
address: 1300 South 8th St.
gers_id: ca893a1e-8f78-41f2-aad8-a7fb5c11b636
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: score 39.0 dist 1.0 area 168 elongated
  21.4x8.3m; footprint accepted, evidence substitute/inferred. NOT DIGITIZED at NPS.
  Substitute OHS release id=1418: French Eclectic Miller House, excellent local example.
  Steep roof/dormers/arched entry/stucco are type inference, heavily flagged; not
  photo-reviewed. Awaiting independent judge.'
lon: -97.0754251
lat: 36.69072685
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006625.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006625.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006625
sculpt: sculpt.py
anchor:
  lon: -97.0754251
  lat: 36.69072685
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000029d42e01d34458c0dca4fd6a69584240b25eb12bd24458c041e0377469584240ee1a3e33d24458c076bfaf366b584240cec47421d64458c0cf94e70b6b5842400a6af816d64458c006103e9468584240a0353ffed24458c0dcbea2b66858424029d42e01d34458c0dca4fd6a69584240
  bbox:
  - -97.0755695
  - 36.6906915
  - -97.0753278
  - 36.6907719
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held/evidence-held: score 39.0 dist 1.0 area
    168 elongated 21.4x8.3m; footprint accepted, evidence substitute/inferred. NOT
    DIGITIZED at NPS. Substitute OHS release id=1418: French Eclectic Miller House,
    excellent local example. Steep roof/dormers/arched entry/stucco are type inference,
    heavily flagged; not photo-reviewed. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006625 — Miller, George and Margaret, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NOT DIGITIZED at NPS. Substitute OHS release id=1418: French Eclectic Miller House, excellent local example. Steep roof/dormers/arched entry/stucco are type inference, heavily flagged; not photo-reviewed.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `ca893a1e-8f78-41f2-aad8-a7fb5c11b636` v4, score 39.0, dist 1.0 m,
area 167.5 m², sources ['Microsoft ML Buildings']. score 39.0 dist 1.0 area 168 elongated 21.4x8.3m; footprint accepted, evidence substitute/inferred.
Anchor = footprint ring vertex-mean (-97.07542510, 36.69072685), never the NRHP point [-97.07546199999996, 36.69077800000008].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-12.77,8.66] v[-3.57,4.75] m on footprint axes
   (u at 1.5°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 6.4 m / total 9.4 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face; dormer/gable window on front. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100006625 Miller, George and Margaret, House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NOT DIGITIZED at NPS. Substitute OHS release id=1418: French Eclectic Miller House, excellent local example. Steep roof/dormers/arched entry/stucco are type inference, heavily flagged; not photo-reviewed. Model: 1. Massing: footprint-rooted rect u[-12.77,8.66] v[-3.57,4.75] m on footprint axes (u at 1.5°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 39.0, dist 1.0 m, area 167.5 m², sources ['Microsoft ML Buildings']. score 39.0 dist 1.0 area 168 elongated 21.4x8.3m; footprint accepted, evidence substitute/inferred. Anchor = footprint ring vertex-mean (-97.07542510, 36.69072685), never the NRHP point [-97.07546199999996, 36.69077800000008] Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NOT DIGITIZED at NPS. Substitute OHS release id=1418: French Eclectic Miller House, excellent local example. Steep roof/dormers/arched entry/stucco are type inference, heavily flagged; not photo-reviewed. Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429). Mapillary searched around Ponca City Stage-5 fix components: arch, dormer (evidence-supported: arch, dormer; unsupported/generic: none); triangles 390->444, bbox [20.0, 10.4, 8.9]->[20.0, 10.4, 9.0] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
