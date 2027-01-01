---
nrhp_ref: 71000865
name: Bertha Eccles Community Art Center
state: utah
county: weber
city: Ogden
address: 2580 Jefferson Ave.
gers_id: 28a4856e-3f82-42b5-8f15-b4b553c16cd6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.9644766
lat: 41.2187798
eave_height_m: 8.5
total_height_m: 14
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000865.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000865.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000865
anchor:
  lon: -111.9644766
  lat: 41.2187798
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000fbdc1a22b8fd5bc0b1e6b633029c444054e0641bb8fd5bc0ce273cb2039c4440069ca564b9fd5bc0c9224dbc039c4440d1fb1065b9fd5bc099709ea0039c44404d2b2a87bbfd5bc0ce273cb2039c444029c8748dbbfd5bc07c0107fe019c4440ff17192ebcfd5bc0f97e0f03029c4440e7d54a32bcfd5bc0c457e0d0009c4440b27d6da2bbfd5bc0dc99aecc009c4440f95ae1a7bbfd5bc0a7e8482eff9b4440d00ce203bbfd5bc02a6b4029ff9b44403b4d0b03bbfd5bc0a7165b52ff9b4440592437d4b9fd5bc042db2049ff9b44404e0350d6b9fd5bc0b368f0adfe9b444066344d33b8fd5bc0666f84a0fe9b4440a8f5c830b8fd5bc0185c7347ff9b444037548cf3b7fd5bc05a1def44ff9b44403d597be9b7fd5bc088670932029c4440fbdc1a22b8fd5bc0b1e6b633029c4440
  bbox:
  - -111.9646116
  - 41.2187081
  - -111.9643501
  - 41.218864
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: 9a4612c2-1b93-4c3b-9425-ecbdf297bae6
  rejudge_agent: 7e7e9718-b9dc-4118-88f6-640d788e127a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000865 — Bertha Eccles Community Art Center

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

Bertha Eccles Community Art Center (1893): Victorian red brick/red sandstone, steep metal-shingle roofs, turrets with finials, large porch from west front around north side, leaded-glass windows. Photo p.1 viewed: round corner tower with conical cap, smaller turret, steep cross gables, wraparound porch.

## Match decision

Named 'Eccles Community Art Center' 21.1 m, score 41.0, margin 36.1; accepted (point offset, name+size convergence).
Anchor = footprint ring vertex-mean (-111.96447660, 41.21877980),
never the NRHP point [-111.96466597299997, 41.218555199000036]. Footprint 303.6 m2,
dist 21.1 m, score 41.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Eccles Community Art Center. Candidates considered: [(41.0, 21.1, 303.6, 'Eccles Community Art Center'), (4.9, 35.1, 360.8, None), (0.0, 54.1, 130.7, None), (0.0, 55.8, 58.3, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 8.5 m, total 14 m. Eave 8.5 m, total 14 m from Section 7/photos scale vs footprint; Overture height 4.8250250816345215 floors None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: per-floor regular windows (arch upper), wraparound porch posts/rails/pitched roofs pulled inside footprint, finials capped at 14 m, sandstone corner trim.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 71000865 — Bertha Eccles Community Art Center

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 4/2/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Windows are two-story tall narrow slits, not leaded-glass Victorian openings; wraparound porch is a flat slab and cross-gable/turret finials are weak vs photo; porch pushes bbox to 24.3x18.3 m.
footprintProblem: none
Fix instructions: Regularize windows to documented sizes per floor, porch posts/rail and roof pitch, turret finials, sandstone trim differentiation.
Regression check: Tower/porch massing retained, but stage-2 openings regressed to irregular slits; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Main mass is a boxy two-story block: steep cross-gables, turret finials and leaded-glass density of the photo are weak, windows sparse, wraparound porch roof is a flat slab.
footprintProblem: none
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: Per-floor regular arched-upper windows, porch posts/rails pulled inside footprint (bbox 24.3x18.3 to 23.7x17.6 m), corner turret and sandstone trim read. Named match, but Victorian identity below bar.
