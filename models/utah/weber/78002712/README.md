---
nrhp_ref: 78002712
name: Farr, Valasco, House
state: utah
county: weber
city: Ogden
address: 700 Canyon Rd.
gers_id: e1506387-6f2f-43dc-b884-6884485f80e0
overture_version: 3
status: finished
held_reason: null
identity_held: false
lon: -111.96187231
lat: 41.23805914
eave_height_m: 3.7
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002712.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002712.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002712
anchor:
  lon: -111.96187231
  lat: 41.23805914
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001cb1bbe58ffd5bc08ce4e1f3799e4440bced9d2c90fd5bc0626534f2799e444057c96c3590fd5bc065d30094759e4440ed04453d8efd5bc07c15cf8f759e4440ff2a1b318efd5bc0daf7f24c799e444040e9faf48efd5bc0b078454b799e4440d5a8d1f58efd5bc07ad514127a9e4440e61027e68ffd5bc07ad514127a9e44401cb1bbe58ffd5bc08ce4e1f3799e4440
  bbox:
  - -111.9619268
  - 41.2379627
  - -111.9618037
  - 41.2381003
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: 9a4612c2-1b93-4c3b-9425-ecbdf297bae6
  rejudge_agent: 7e7e9718-b9dc-4118-88f6-640d788e127a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002712 — Farr, Valasco, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

Valasco Farr House (1887): one-story Queen Anne brick cottage, three porches, coloured-glass window insets, turned posts/cornice trim, white shutters. Photo p.1 viewed: front gable with shingled gablet, bay window right, open porch left with turned posts/rail.

## Match decision

Nearest 1.8 m, score 38.2, 143 m2; second candidate 42 m2 is outbuilding by size - house-size convergence, accepted.
Anchor = footprint ring vertex-mean (-111.96187231, 41.23805914),
never the NRHP point [-111.96186260199994, 41.23811667600006]. Footprint 142.8 m2,
dist 1.8 m, score 38.2, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Candidates considered: [(38.2, 1.8, 142.8, None), (35.9, 4.1, 42.5, None), (28.6, 11.4, 210.1, None), (20.5, 19.5, 13.6, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 3.7 m, total 7.2 m. Eave 3.7 m, total 7.2 m from Section 7/photos scale vs footprint; Overture height 3.044884443283081 floors 2.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: turned-post porch + rail, bay window, shingled gablet + coloured-glass disc, white shutters, porch/bay pulled inside footprint, chimney capped at 7.2 m.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 78002712 — Farr, Valasco, House

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Porch/bay/gablet read only weakly, white shutters and coloured-glass insets absent, windows sparse; bbox 13x15 m overshoots 143 m2 footprint.
footprintProblem: too-big
Fix instructions: Add turned-post porch with rail, bay window, shingled gablet, shutters; pull porch/roof inside footprint.
Regression check: No major regression; openings sparse but regular; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Bbox 11.5x14.7 m still overshoots 143 m2 footprint and only one of three documented porches is modelled; turned-post/coloured-glass detail small.
footprintProblem: too-big
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: One-story Queen Anne cottage reads clearly: front gable with shingled gablet and coloured-glass disc, bay window with white shutters, turned-post porch with rail, regular windows, brick palette; porch/bay pulled in from stage 3. Meets bar despite footprint overshoot scored 3.
