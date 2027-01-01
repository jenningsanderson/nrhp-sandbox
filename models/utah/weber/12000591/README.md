---
nrhp_ref: 12000591
name: Ben Lomond Hotel Garage
state: utah
county: weber
city: Ogden
address: 455 25th St.
gers_id: b0d1e4f6-7d29-48c8-abed-e695d7f24d4a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.96919992
lat: 41.22237592
eave_height_m: 10
total_height_m: 11
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000591.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000591.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000591
anchor:
  lon: -111.96919992
  lat: 41.22237592
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e0000007a23a93b05fe5bc01f98480e7d9c444070a1e1830dfe5bc0ea3ccf447d9c4440529f3fc80dfe5bc0997bed3e6c9c4440bf4a992f0afe5bc0b18fa9166c9c4440f57a9c0e09fe5bc075d31c0f6c9c4440964451fb08fe5bc0ee320dd4739c44400d33349e08fe5bc0483657cd739c4440611a868f08fe5bc0234097ba759c444028e906af02fe5bc011a7936c759c4440f31a608b02fe5bc001518b1c7d9c444046a055c103fe5bc001518b1c7d9c44401605b0b703fe5bc096ae05627e9c44404b88033205fe5bc07262597a7e9c44407a23a93b05fe5bc01f98480e7d9c4440
  bbox:
  - -111.9695912
  - 41.2220477
  - -111.9689053
  - 41.2226098
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: 9a4612c2-1b93-4c3b-9425-ecbdf297bae6
  rejudge_agent: 7e7e9718-b9dc-4118-88f6-640d788e127a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12000591 — Ben Lomond Hotel Garage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). NPS Photos PDF not digitized; Text PDF Section 7 read.

## Evidence

Ben Lomond Hotel Garage (1929): 148 ft on 25th St x 264 ft on Ogden Ave; north 25th St facade + part west single-story Spanish Colonial Revival cast concrete, flat roofs, highly ornamented; remainder west 2-3 story Commercial brick with ornamented concrete beam, flat-and-bow roofs, wood-framed roof monitors. Photos PDF not digitized; Section 7 read.

## Match decision

Point-in-footprint, score 90.0, 2241 m2 L-shaped trace; accepted, model follows L trace sub-volumes, not filled rectangle.
Anchor = footprint ring vertex-mean (-111.96919992, 41.22237592),
never the NRHP point [-111.96957707399997, 41.22234857800004]. Footprint 2240.8 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Candidates considered: [(90.0, 0.0, 2240.8, None), (22.6, 17.4, 601.2, None), (17.8, 22.2, 632.0, 'First Security Bank building'), (2.5, 37.5, 647.3, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 10 m, total 11 m. Eave 10 m, total 11 m from Section 7/photos scale vs footprint; Overture height None floors None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: cast-concrete (trim) Spanish Revival north front with piers/medallions/stepped parapets vs brick 3-story west (bow roof) and 2-story east sections, larger roof monitors with windows.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 12000591 — Ben Lomond Hotel Garage

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Spanish Colonial Revival ornament, bow roofs and roof monitors are absent/tiny; single-story cast-concrete vs 2-3 story brick sections are not differentiated (uniform tan, flat slabs).
footprintProblem: none
Fix instructions: Model ornamented north/west concrete facades, bow-roof monitors, and height/material split between sections per Section 7.
Regression check: L-plan retained stage1->3, no massing regression; feature detail never arrived; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 3/3/3/2/4 = 3.00
Verdict: HELD
Largest discrepancy: Single-story cast-concrete Spanish Colonial Revival front vs 2-3 story brick sections still not differentiated in palette (uniform tan); ornament/medallions tiny, bow roof barely reads.
footprintProblem: none
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: L-plan sub-volumes, arched north front, larger roof monitors and section height differences are present; point-in footprint. Materials/ornament weakness keeps mean below bar.
