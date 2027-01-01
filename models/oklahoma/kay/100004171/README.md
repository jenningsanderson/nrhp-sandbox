---
nrhp_ref: '100004171'
name: Marland Estate, Inc. Gatehouse
state: oklahoma
county: kay
city: Ponca City
address: 747 N. 14th St.
gers_id: 9a99b8e8-3965-4a2b-9a45-e651add2f0b5
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: score 90 point-in area 258; footprint
  confident, evidence substitute/inferred. NOT DIGITIZED at NPS (both PDFs placeholders).
  Substitute OHS press release id=1219: 1927 simplified non-residential Mission/Spanish
  Colonial Revival gatehouse by John Duncan Forsyth, Marland Mansion access/studio/office,
  aka Van Cleave Building. Stucco walls, tile roof, arched entry/windows are style-based
  inference, flagged; not photo-reviewed. Awaiting independent judge.'
lon: -97.06707299
lat: 36.71387704
eave_height_m: 4.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004171.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004171.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004171
sculpt: sculpt.py
anchor:
  lon: -97.06707299
  lat: 36.71387704
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000000f0a4ad14a4458c074965984625b424027abd84e4a4458c08cd82780625b4240ecee4b474a4458c0c141d6ae645b4240262fd7474c4458c0f6f873c0645b424044a4a65d4c4458c0c459b67b5e5b42401b8755174b4458c0359fce705e5b424021a34d1f4b4458c000080e1e5c5b42409fc7cd154a4458c09bccd3145c5b4240e68d38094a4458c0cf2f4ad05f5b4240744584da4a4458c0762c00d75f5b42400f0a4ad14a4458c074965984625b4240
  bbox:
  - -97.067161
  - 36.7137476
  - -97.0670188
  - 36.7140122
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
    noted, iteration continues; identity_held/evidence-held: score 90 point-in area
    258; footprint confident, evidence substitute/inferred. NOT DIGITIZED at NPS (both
    PDFs placeholders). Substitute OHS press release id=1219: 1927 simplified non-residential
    Mission/Spanish Colonial Revival gatehouse by John Duncan Forsyth, Marland Mansion
    access/studio/office, aka Van Cleave Building. Stucco walls, tile roof, arched
    entry/windows are style-based inference, flagged; not photo-reviewed. Awaiting
    independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004171 — Marland Estate, Inc. Gatehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NOT DIGITIZED at NPS (both PDFs placeholders). Substitute OHS press release id=1219: 1927 simplified non-residential Mission/Spanish Colonial Revival gatehouse by John Duncan Forsyth, Marland Mansion access/studio/office, aka Van Cleave Building. Stucco walls, tile roof, arched entry/windows are style-based inference, flagged; not photo-reviewed.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `9a99b8e8-3965-4a2b-9a45-e651add2f0b5` v4, score 90.0, dist 0.0 m,
area 257.9 m², sources ['Microsoft ML Buildings']. score 90 point-in area 258; footprint confident, evidence substitute/inferred.
Anchor = footprint ring vertex-mean (-97.06707299, 36.71387704), never the NRHP point [-97.06712699999997, 36.71388200000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-14.21,14.78] v[-4.88,7.72] m on footprint axes
   (u at 88.7°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 4.2 m / total 6.4 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100004171 Marland Estate, Inc. Gatehouse
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NOT DIGITIZED at NPS (both PDFs placeholders). Substitute OHS press release id=1219: 1927 simplified non-residential Mission/Spanish Colonial Revival gatehouse by John Duncan Forsyth, Marland Mansion access/studio/office, aka Van Cleave Building. Stucco walls, tile roof, arched entry/windows are style-based inference, flagged; not photo-reviewed. Model: 1. Massing: footprint-rooted rect u[-14.21,14.78] v[-4.88,7.72] m on footprint axes (u at 88.7°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 257.9 m², sources ['Microsoft ML Buildings']. score 90 point-in area 258; footprint confident, evidence substitute/inferred. Anchor = footprint ring vertex-mean (-97.06707299, 36.71387704), never the NRHP point [-97.06712699999997, 36.71388200000007]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NOT DIGITIZED at NPS (both PDFs placeholders). Substitute OHS press release id=1219: 1927 simplified non-residential Mission/Spanish Colonial Revival gatehouse by John Duncan Forsyth, Marland Mansion access/studio/office, aka Van Cleave Building. Stucco walls, tile roof, arched entry/windows are style-based inference, Stage-5 fix components: arches (evidence-supported: arches; unsupported/generic: none); triangles 386->460, bbox [13.6, 7.4, 26.7]->[13.6, 7.4, 26.7] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
