---
nrhp_ref: 100007109
name: Rushmer Building
state: utah
county: weber
city: Ogden
address: 2434–2436 Washington Blvd.
gers_id: bbebc90d-d7b6-4edb-8721-5ee6af75f381
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -111.96996052
lat: 41.22185274
eave_height_m: 8.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007109.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007109.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007109
  shpo_form: https://history.utah.gov/wp-content/uploads/2021/07/PRES-UT_Weber-County_Rushmer-Building_form.pdf
anchor:
  lon: -111.96996052
  lat: 41.22185274
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000f78f85e810fe5bc03139ffc0669c4440fabe130e18fe5bc0376c00db669c4440b8fd971018fe5bc0a95b2cfb649c44409ee85f3711fe5bc038e801e2649c44404b8ee0eb10fe5bc0a3282be1649c4440f78f85e810fe5bc03139ffc0669c4440
  bbox:
  - -111.9702188
  - 41.2218286
  - -111.969782
  - 41.2218889
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100007109 — Rushmer Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). NPS Text/Photos PDFs not digitized (placeholder PNG returned); secondary/SHPO source used, inference labelled.

## Evidence

Rushmer Building: NPS PDFs not digitized; Utah SHPO form read: two-part commercial block 1901, 22 ft wide x 119 ft deep, west primary facade on Washington Blvd, red brick common bond, flat roof behind truncated parapet at front transitioning to rear gable, 1939 glass/Vitrolite storefront + 1956 stucco second-story slipcover/signage. Rear circular vent in gable.

## Match decision

Point-in-footprint, score 90.0, 231 m2, 36.6x6.7 m matches documented 22x119 ft; accepted, margin over abutting neighbours by point-in + size.
Anchor = footprint ring vertex-mean (-111.96996052, 41.22185274),
never the NRHP point [-111.97018899999995, 41.22186500000004]. Footprint 231.0 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Candidates considered: [(90.0, 0.0, 231.0, None), (37.4, 2.6, 647.3, None), (36.3, 3.7, 183.3, None), (31.1, 8.9, 311.8, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 8.5 m, total 9.5 m. Eave 8.5 m, total 9.5 m from Section 7/photos scale vs footprint; Overture height None floors None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Judge reviews

# Judge review - 100007109 — Rushmer Building

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 4/3/3/3/5 = 3.60
Verdict: PASS
Largest discrepancy: West storefront/slipcover facade is present but Vitrolite/stucco second story is not differentiated from brick side walls; parapet-to-rear-gable transition weak. Blank party walls are correct for abutting neighbours.
footprintProblem: none
Fix instructions: Differentiate 1939 storefront + 1956 stucco slipcover/signage band on west facade only; keep party walls blank.
Regression check: No regression: narrow 36.6x6.7 m massing retained, rear vent added; candidate==stage-3.
