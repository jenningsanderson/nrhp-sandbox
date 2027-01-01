---
nrhp_ref: 73001863
name: Browning, John Moses, House
state: utah
county: weber
city: Ogden
address: 505 27th St.
gers_id: 3e7e0057-2d1e-4bf8-8889-30bd30ac17b3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.96737039
lat: 41.21610486
eave_height_m: 6.2
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001863.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001863.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001863
anchor:
  lon: -111.96737039
  lat: 41.21610486
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000956e0157e8fd5bc0d88d2dbaab9b444000af2a56e8fd5bc0f5300ff4ab9b4440d6cd2099e9fd5bc084ebf6feab9b44406b8df799e9fd5bc0674815c5ab9b444005f060d5eafd5bc0f502fdcfab9b4440f9ce79d7eafd5bc02bd43f2dab9b44400b0c59ddeafd5bc0c093162eab9b4440edc49bebeafd5bc045f46beba79b444094ade419eafd5bc0757808e3a79b4440296dbb1aeafd5bc02d5679a7a79b44404d744ccce9fd5bc0da571ea4a79b4440d6123ccfe9fd5bc051eadcfea69b4440ee2994e0e8fd5bc0ecaea2f5a69b44408f0a52dfe8fd5bc06f8dbe38a79b44403078e283e8fd5bc01c8f6335a79b444006f93482e8fd5bc08c5eb296a79b4440dd065a26e8fd5bc039605793a79b444024cdc419e8fd5bc05b728170aa9b444012ec095ce8fd5bc01ab10573aa9b4440956e0157e8fd5bc0d88d2dbaab9b4440
  bbox:
  - -111.9674634
  - 41.2160327
  - -111.9672913
  - 41.2161864
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: 9a4612c2-1b93-4c3b-9425-ecbdf297bae6
  rejudge_agent: 7e7e9718-b9dc-4118-88f6-640d788e127a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001863 — Browning, John Moses, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

John Moses Browning House: sandstone blocks + smooth/ripple red brick front, beveled clear-glass windows, front porch (covered WWII). Photo p.1 viewed: 2.5-story cross-gabled house, very tall brick chimney on side elevation, steep gables, enclosed porch wing.

## Match decision

Nearest 0.8 m, score 39.2, margin 12.1, 206 m2; accepted.
Anchor = footprint ring vertex-mean (-111.96737039, 41.21610486),
never the NRHP point [-111.96744453999997, 41.21605476900004]. Footprint 206.3 m2,
dist 0.8 m, score 39.2, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Candidates considered: [(39.2, 0.8, 206.3, None), (27.1, 12.9, 251.2, None), (7.7, 32.3, 17.8, None), (6.4, 33.6, 148.5, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 6.2 m, total 10.5 m. Eave 6.2 m, total 10.5 m from Section 7/photos scale vs footprint; Overture height 6.005316734313965 floors 2.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: cross gables both axes, bay window, enclosed porch wing windows, per-floor regular windows, sandstone-lower/red-brick-upper zones, chimney capped at 10.5 m.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 73001863 — Browning, John Moses, House

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 2/2/2/3/4 = 2.60
Verdict: HELD
Largest discrepancy: Model is a plain gabled box with tall slit windows; photo shows 2.5-story cross-gabled house with enclosed porch wing, bays and sandstone/brick differentiation - only the tall chimney reads.
footprintProblem: none
Fix instructions: Re-sculpt cross-gable massing, porch wing, regular windows, sandstone vs red-brick zones from photo/Section 7.
Regression check: Stage1->3 added slits/chimney only; silhouette never approached photo - no improvement, candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Roof mass dominates and cross-gables are muddled; enclosed porch wing and bay read weakly vs photo's 2.5-story cross-gabled house, sandstone/brick zoning is a crude horizontal split.
footprintProblem: none
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: Tall chimney, per-floor regular windows, bay and two-material walls improved over stage-3 plain box; nearest-footprint match 0.8 m. Below pass mean.
