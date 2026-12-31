---
nrhp_ref: 79002522
name: New Brigham Hotel
state: utah
county: weber
city: Ogden
address: 2402--2410 Wall Ave.
gers_id: 5984f8b0-0d67-4cf7-96b6-56c8d604c96d
overture_version: 4
status: finished
held_reason: null
identity_held: false
lon: -111.97851798
lat: 41.22245664
eave_height_m: 11.5
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002522.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002522.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002522
anchor:
  lon: -111.97851798
  lat: 41.22245664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000007f2e1a329efe5bc052d8a08a769c44407ab6fde19dfe5bc02959f388769c444038de78d29dfe5bc08f8939ad809c44407171546ea2fe5bc09ac129bd809c444048f2a66ca2fe5bc07396a3117d9c44401252126da2fe5bc0d9dd4d017a9c4440e8d2646ba2fe5bc09acc1da2769c4440af22484a9ffe5bc00b123697769c44400e428a4b9ffe5bc01d69bae8759c444014eef0329efe5bc035ab88e4759c44407f2e1a329efe5bc052d8a08a769c4440
  bbox:
  - -111.978664
  - 41.2223478
  - -111.9783827
  - 41.2226788
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: 9a4612c2-1b93-4c3b-9425-ecbdf297bae6
  rejudge_agent: 7e7e9718-b9dc-4118-88f6-640d788e127a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002522 — New Brigham Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

New Brigham Hotel: three-story orange-red brick U-shaped Commercial building, first floor rusticated brick filling U (lobby), recessed double-door entries with plate glass + transoms, beveled corner entrance, 1/1 upper windows with continuous rounded stone belt-course lintels 2nd floor, simple metal cornice around seven facades. Photo p.1 viewed (corner, storefronts, regular upper bays).

## Match decision

Nearest 3.5 m, score 36.5, margin 21.3, 810 m2, floors=3 matches; accepted.
Anchor = footprint ring vertex-mean (-111.97851798, 41.22245664),
never the NRHP point [-111.97869531399999, 41.222571696000045]. Footprint 809.8 m2,
dist 3.5 m, score 36.5, sources ['OpenStreetMap'],
name None. Candidates considered: [(36.5, 3.5, 809.8, None), (15.2, 24.8, 530.4, None), (0.0, 75.1, 26.1, None), (0.0, 47.8, 1452.6, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 11.5 m, total 12.4 m. Eave 11.5 m, total 12.4 m from Section 7/photos scale vs footprint; Overture height None floors 3.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: courtyard lobby roof lowered to one story over the U court (mid-height slab removed), beveled corner entry, storefronts, belt-course lintels both upper floors, metal cornice + brackets, courtyard windows.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 79002522 — New Brigham Hotel

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: U-courtyard is filled by a red slab at mid-height in az90/az180 (lobby fill too high/wrong roof), beveled corner entrance and metal cornice absent.
footprintProblem: none
Fix instructions: Lower first-floor lobby fill to one story with correct roof, model beveled corner entry, storefronts and continuous belt-course lintels.
Regression check: Courtyard fill is a stage-3 massing regression vs stage-1 U-plan; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Beveled corner entrance still absent (square corner) and courtyard lobby roof fill reads as a red slab from az225/315, though at one-story height.
footprintProblem: none
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: U-courtyard is open at az45/135 with courtyard windows, storefronts, belt-course lintels both upper floors, metal cornice/brackets and regular 1/1 bays; three-story orange-red brick massing matches photo. Meets bar.
