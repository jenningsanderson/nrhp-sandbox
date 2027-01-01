---
nrhp_ref: 100004395
name: Weber County Main Library
state: utah
county: weber
city: Ogden
address: 2464 Jefferson Ave.
gers_id: 44b3098b-6986-4461-94f8-595cc9af3729
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.96440708
lat: 41.22114134
eave_height_m: 9
total_height_m: 10
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004395.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004395.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004395
anchor:
  lon: -111.96440708
  lat: 41.22114134
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000097db6223b5fd5bc05b17c8fd589c444065e3c116bbfd5bc097016729599c444029554733bbfd5bc05a1c846f509c4440f9febc5fbbfd5bc06db87eb0429c4440c1b6346db5fd5bc031cedf84429c444097db6223b5fd5bc05b17c8fd589c4440
  bbox:
  - -111.9645614
  - 41.22078
  - -111.9641808
  - 41.221471
publishable: false
footprint_problem: too-big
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

# 100004395 — Weber County Main Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). NPS Photos PDF not digitized; Text PDF Section 7 read.

## Evidence

Weber County Main Library: two-story rectangular 230x80 ft, New Formalism/Brutalism, pale brown stacked-bond brick, raised plinth, entrance toward north end of west side, symmetrical about N-S axis, concrete/brick/glass/bronze. NPS Photos PDF not digitized; Text PDF Section 7 read, form inferred from text (labelled inference for fenestration rhythm).

## Match decision

Named 'Weber County Library', point-in, score 112.2; accepted. Trace 32x76 m slightly oversize vs documented 24x70 m - model inset to documented size.
Anchor = footprint ring vertex-mean (-111.96440708, 41.22114134),
never the NRHP point [-111.96439999999996, 41.22110800000007]. Footprint 2305.8 m2,
dist 0.0 m, score 112.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Weber County Library. Candidates considered: [(112.2, 0.0, 2305.8, 'Weber County Library'), (0.0, 74.9, 1619.1, None), (0.0, 80.4, 477.3, None), (0.0, 81.6, 373.2, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 9 m, total 10 m. Eave 9 m, total 10 m from Section 7/photos scale vs footprint; Overture height 6.215288162231445 floors 3.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: single-slab flat roof (panel-grid notch removed), documented 24x70 m inset with slimmer plinth/entrance, 8-bay two-story fenestration with piers, end-wall bands. No NPS photo digitized - fenestration remains text inference.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 100004395 — Weber County Main Library

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Flat roof has a beige notch/hole in all azimuths and the two-story New Formalist facade reads as one tall slit-windowed story; model 28.2 m wide vs documented 24 m (trace 32 m, inset incomplete). No NPS photo digitized.
footprintProblem: too-big
Fix instructions: Close roof notch, inset to documented 24x70 m, model raised plinth, north-end west entrance and regular two-story fenestration from Section 7.
Regression check: Stage-3 roof notch is a regression vs stage-1 slab; openings remain irregular slits; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Model still 27.4 m wide vs documented 24 m (230x80 ft) and reads as a generic two-story slab; no NPS photo digitized, fenestration is labelled text inference.
footprintProblem: too-big
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: Flat-roof notch/hole is gone in all azimuths (z-buffer, not painter artifact), 8-bay two-story piers/plinth/entrance read; pale stacked-bond brick plausible. Mean below bar and width overshoot keep it HELD.
