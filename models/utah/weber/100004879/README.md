---
nrhp_ref: 100004879
name: Ogden Fire Station No. 2
state: utah
county: weber
city: Ogden
address: 1585 25th St.
gers_id: 3ec036d8-6db7-48b0-9484-66062f0671f8
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.93754014
lat: 41.21996345
eave_height_m: 3.8
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004879.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004879.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004879
  shpo_form: https://history.utah.gov/wp-content/uploads/2019/09/PRES-UT_Weber-County_Ogden-Fire-Station-No-2.pdf
anchor:
  lon: -111.93754014
  lat: 41.21996345
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000477eb38300fc5bc0e5a0df52299c44403a57941202fc5bc08c9d9559299c44408234081802fc5bc01c64ed4a269c44404d9aab8b00fc5bc075673744269c4440e259828c00fc5bc0bda36bcb259c4440d7df1280fffb5bc0d5e539c7259c44406583f178fffb5bc0b57867a3299c44407d1e488300fc5bc09d3699a7299c4440477eb38300fc5bc0e5a0df52299c4440
  bbox:
  - -111.9376278
  - 41.2199029
  - -111.9374678
  - 41.2200212
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: 9a4612c2-1b93-4c3b-9425-ecbdf297bae6
  rejudge_agent: 7e7e9718-b9dc-4118-88f6-640d788e127a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004879 — Ogden Fire Station No. 2

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). NPS Text/Photos PDFs not digitized (placeholder PNG returned); secondary/SHPO source used, inference labelled.

## Evidence

Ogden Fire Station No.2 (1928): NPS Text/Photos not digitized (placeholder); Utah SHPO nomination form read instead: one-story striated-brick clipped-gable Period Revival bungalow, taller attached garage/service bay on east end with gable facing north street, 11-ft garage door with concrete quoins/trim and 'O.F.D. 2' marker, stepped gable over door, broad north facade, 9-over-6 front windows, awning over entrance. Fenestration from SHPO text.

## Match decision

Nearest candidate 22.9 m, score 17.1, 151 m2; no candidate <=25 m with name/address proof in candidate set and trace larger than documented 800 sq ft - assumptive identity, sculpted identity_held, model inset to documented scale.
Anchor = footprint ring vertex-mean (-111.93754014, 41.21996345),
never the NRHP point [-111.93756399999995, 41.220226000000025]. Footprint 151.4 m2,
dist 22.9 m, score 17.1, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Candidates considered: [(17.1, 22.9, 151.4, None), (5.9, 34.1, 104.0, None), (0.0, 50.6, 109.9, None), (0.0, 41.3, 166.5, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 3.8 m, total 6.6 m. Eave 3.8 m, total 6.6 m from Section 7/photos scale vs footprint; Overture height 3.504549264907837 floors None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: rescaled to ~11x7.6 m documented sub-volume inside trace, regular 9-over-6 windows, clipped-gable (gambrel) profile, stepped garage gable + quoins + panelled 11-ft door. Identity still assumptive.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 100004879 — Ogden Fire Station No. 2

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Model bbox 13.1x13.3 m far exceeds documented ~800 sq ft building despite 'inset' claim; windows render as irregular X/triangular shapes, clipped-gable profile weak; identity assumptive (22.9 m, score 17.1).
footprintProblem: unsure-match
Fix instructions: Prove identity; rescale to documented footprint, regular 9-over-6 windows, clipped gables, stepped garage gable with quoins.
Regression check: Openings added stage 2 are irregular/overlapping - window-regularity regression; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity assumptive (22.9 m, score 17.1, no name/address proof); bbox 11.8x9.0 m still exceeds documented ~800 sq ft building.
footprintProblem: unsure-match
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: Rescale, regular 9-over-6 windows, clipped-gable profile, stepped garage gable with quoins and panelled 11-ft door all read at az135/225; prior X-window shapes were renderer artifact, geometry is regular. Identity unproven, stays HELD.
