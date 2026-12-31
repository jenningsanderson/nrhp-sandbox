---
nrhp_ref: 73001864
name: Episcopal Church of the Good Shepherd
state: utah
county: weber
city: Ogden
address: 2374 Grant Ave.
gers_id: a0d5bfd7-9b74-41b1-a213-c95bdd266b0b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.97271093
lat: 41.22311387
eave_height_m: 6.5
total_height_m: 16
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001864.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001864.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001864
anchor:
  lon: -111.97271093
  lat: 41.22311387
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002500000001028c1d43fe5bc0afc04648939c4440dc92663d46fe5bc07f3caa50939c4440faf02c4146fe5bc0ec5a3112909c44403682435e45fe5bc02d1cad0f909c4440a1c26c5d45fe5bc0a44c0faf909c4440fbcbeec943fe5bc0bc8eddaa909c44400d09cecf43fe5bc0bece97288c9c444088bf812447fe5bc0230ad2318c9c44403bdd1e2947fe5bc05510a8a3889c444085590d2e42fe5bc073576595889c4440263acb2c42fe5bc0193a7650899c44402c87719241fe5bc0efbac84e899c4440e4a9fd8c41fe5bc0ffffa4468d9c44408631337d40fe5bc0ac014a438d9c444050919e7d40fe5bc0057b5dd08c9c4440f2d3b8373ffe5bc01dbd2bcc8c9c444086938f383ffe5bc06bfe4e498c9c4440d40561133efe5bc01700f4458c9c44403f468a123efe5bc0ff756eda8c9c444082806bdd3cfe5bc017b83cd68c9c4440b72000dd3cfe5bc07045bd3b8d9c4440e865b9113bfe5bc0ca4807358d9c4440bee60b103bfe5bc06ab05f668e9c4440dc7580713afe5bc0ab71db638e9c44405ff8776c3afe5bc06ea9de75919c4440e745dc523dfe5bc068a4ef7f919c4440528605523dfe5bc0dfd4511f929c44408c7ed9e23ffe5bc0af50b527929c4440213eb0e33ffe5bc0442a3174919c444026e1421e41fe5bc02de86278919c4440f140ae1e41fe5bc092c77839919c4440f6871c1142fe5bc05006fd3b919c444002a9030f42fe5bc079ad84ee929c4440c61a892b42fe5bc079ad84ee929c444067fb462a42fe5bc06d8901b7939c44406d42b51c43fe5bc02bc885b9939c444001028c1d43fe5bc0afc04648939c4440
  bbox:
  - -111.9730933
  - 41.2229182
  - -111.9723159
  - 41.2232582
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: 9a4612c2-1b93-4c3b-9425-ecbdf297bae6
  rejudge_agent: 7e7e9718-b9dc-4118-88f6-640d788e127a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001864 — Episcopal Church of the Good Shepherd

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

Episcopal Church of the Good Shepherd: thick cut-stone walls (Mendon), granite buttresses, Tudor stained-glass windows (11), steep wood-shingle roof, cupola/bell tower on ridge with wrought-iron dove, red double doors. Photo p.1 viewed: stone parish hall foreground, church with spire behind left - trace merges church+hall.

## Match decision

Named candidate 3.0 m, score 62.0, margin 54.9; accepted but trace 1291 m2 / 65x38 m merges church and parish hall - model documented church nave + hall sub-volumes, not full trace fill; identity_held for merged trace.
Anchor = footprint ring vertex-mean (-111.97271093, 41.22311387),
never the NRHP point [-111.97272445299996, 41.22299150100008]. Footprint 1291.3 m2,
dist 3.0 m, score 62.0, sources ['OpenStreetMap'],
name Episcopal Church of the Good Shepherd. Candidates considered: [(62.0, 3.0, 1291.3, 'Episcopal Church of the Good Shepherd'), (7.1, 32.9, 9281.4, None), (1.1, 38.9, 1298.5, None), (0.0, 59.2, 885.8, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 6.5 m, total 16 m. Eave 6.5 m, total 16 m from Section 7/photos scale vs footprint; Overture height None floors None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: cupola seated on nave ridge centre with saddle (was floating at footprint centre), stepped buttresses, 11 Tudor gothic windows, church/link/hall sub-volumes on merged trace, finials capped.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 73001864 — Episcopal Church of the Good Shepherd

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Cupola/bell tower floats detached from the ridge in az90/az180; buttresses and 11 Tudor stained-glass windows absent; trace merges church + parish hall (1291 m2).
footprintProblem: merged
Fix instructions: Seat cupola on ridge with dove finial, add buttresses/Tudor windows/red doors; split church vs hall sub-volumes on merged trace.
Regression check: Floating cupola is a clear stage-3 geometry regression; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Trace merges church + parish hall (1,291 m2); buttresses barely read and end tower is a pyramidal cap vs photo spire, though cupola now sits on nave ridge.
footprintProblem: merged
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: Floating cupola fixed with saddle, 11 Tudor gothic windows, church/link/hall sub-volumes and stone palette read at all azimuths. Merged trace identity-held, stays HELD.
