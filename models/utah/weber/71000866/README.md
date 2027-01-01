---
nrhp_ref: 71000866
name: Goodyear, Miles, Cabin
state: utah
county: weber
city: Ogden
address: 2104 Lincoln Ave.
gers_id: 66c269f2-cd99-496c-a79e-798b1b83b0ab
overture_version: 3
status: finished
held_reason: null
identity_held: false
lon: -111.9754918
lat: 41.2287333
eave_height_m: 2.8
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000866.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000866.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000866
anchor:
  lon: -111.9754918
  lat: 41.2287333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008c3dc5bb6dfe5bc03a36a737489d44403206312b6ffe5bc0b7b3af3c489d444086048c2e6ffe5bc059cb530c469d4440e03b20bf6dfe5bc0dc4d4b07469d44408c3dc5bb6dfe5bc03a36a737489d4440
  bbox:
  - -111.975536
  - 41.2286996
  - -111.9754476
  - 41.228767
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000866 — Goodyear, Miles, Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

Miles Goodyear Cabin (1845): sawed cottonwood log cabin, dirt roof (not original), moved several times, now in Tabernacle Square. Photo p.1 viewed: small log cabin under open protective shelter pavilion on posts with broad flat/hip canopy.

## Match decision

Named 'Miles Goodyear Cabin', point-in, score 107.5; accepted. Trace 7.4x7.5 m includes shelter.
Anchor = footprint ring vertex-mean (-111.97549180, 41.22873330),
never the NRHP point [-111.97547899999995, 41.22873800000008]. Footprint 54.2 m2,
dist 0.0 m, score 107.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Miles Goodyear Cabin. Candidates considered: [(107.5, 0.0, 54.2, 'Miles Goodyear Cabin'), (32.2, 7.8, 349.9, 'Daughters of the Utah Pioneers Museum'), (30.1, 9.9, 13.9, None), (0.0, 77.6, 130.6, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wood wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 2.8 m, total 5.2 m. Eave 2.8 m, total 5.2 m from Section 7/photos scale vs footprint; Overture height 3.631878614425659 floors None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Judge reviews

# Judge review - 71000866 — Goodyear, Miles, Cabin

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Shelter canopy is a solid pyramid/hip, heavier and more pitched than the open flat-canopy pavilion in photo; cabin door/windows show X artifacts.
footprintProblem: none
Fix instructions: Flatten canopy, add shelter post rhythm from photo, regularize cabin openings.
Regression check: No regression: cabin-under-shelter massing and log texture retained stage1->3; candidate==stage-3.
