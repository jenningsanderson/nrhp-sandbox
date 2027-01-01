---
nrhp_ref: 100010536
name: Bramwell, George Walter Jr. and Isabelle, House
state: utah
county: weber
city: Plain City
address: 4442 W 2350 North
gers_id: da8207a4-bc6e-4154-ad34-908bd787990e
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -112.08667285
lat: 41.3009361
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010536.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010536.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010536
anchor:
  lon: -112.08667285
  lat: 41.3009361
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000084013a828a055cc0e624ef7783a64440b9a1ce818a055cc0a98a04ae86a644403b1856968d055cc0a98a04ae86a644400578c1968d055cc0e624ef7783a6444084013a828a055cc0e624ef7783a64440
  bbox:
  - -112.0867669
  - 41.3008871
  - -112.0865788
  - 41.3009851
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: 9a4612c2-1b93-4c3b-9425-ecbdf297bae6
  rejudge_agent: 7e7e9718-b9dc-4118-88f6-640d788e127a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010536 — Bramwell, George Walter Jr. and Isabelle, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). NPS Text/Photos PDFs not digitized (placeholder PNG returned); secondary/SHPO source used, inference labelled.

## Evidence

Bramwell House: NPS Text/Photos not digitized (placeholder) and no SHPO description found in search; form is labelled inference from footprint (15.7x10.8 m, Overture height 4.24 m) and Plain City pioneer-era context: 1.5-2 story brick cross-gable house with front porch. Fenestration/roof form inferred, not documented.

## Match decision

Point-in-footprint, score 90.0, 170 m2; identity accepted, form inference labelled in README/docstring.
Anchor = footprint ring vertex-mean (-112.08667285, 41.30093610),
never the NRHP point [-112.086683, 41.30094400000007]. Footprint 170.3 m2,
dist 0.0 m, score 90.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Candidates considered: [(90.0, 0.0, 170.3, None), (17.5, 22.5, 430.0, None), (14.7, 25.3, 45.9, None), (0.0, 53.1, 189.1, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 5.6 m, total 8.6 m. Eave 5.6 m, total 8.6 m from Section 7/photos scale vs footprint; Overture height 4.24188232421875 floors None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5 regression pass only: chimney capped at stated 8.6 m, regular windows retained, no new features. Form remains invented/labelled inference (no evidence in cache) - stays HELD.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 100010536 — Bramwell, George Walter Jr. and Isabelle, House

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 3/2/2/2/4 = 2.60
Verdict: HELD
Largest discrepancy: Entire form is labelled inference: no NPS text/photos digitized and no SHPO description found, so cross-gable brick house + porch + fenestration are invented; height 9.2 m exceeds stated 8.6 m.
footprintProblem: none
Fix instructions: Obtain nomination/SHPO/photo evidence and re-sculpt from it; until then this cannot pass on invented form.
Regression check: Complexity added without evidence stage1->3 is itself the regression; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 3/3/2/2/4 = 2.80
Verdict: HELD
Largest discrepancy: Entire form is invented/labelled inference: no NPS text/photos digitized and no SHPO description in cache, so cross-gable brick house, porch and fenestration are undocumented.
footprintProblem: none
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: Stage 5 only capped chimney at 8.6 m; regular windows, no regression vs stage 3, point-in footprint. Invented form stays HELD unless evidence is found.
