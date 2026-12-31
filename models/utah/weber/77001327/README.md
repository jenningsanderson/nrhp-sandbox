---
nrhp_ref: 77001327
name: Becker, Gustav, House
state: utah
county: weber
city: Ogden
address: 2408 Van Buren Ave.
gers_id: 265c0378-2864-4705-a10a-03287a5f54b7
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.95053058
lat: 41.22218774
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001327.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001327.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001327
anchor:
  lon: -111.95053058
  lat: 41.22218774
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000e091c206d5fc5bc0e975d54d739c444016325706d5fc5bc02a937593739c44401becf252d6fc5bc0e9d1f995739c44401becf252d6fc5bc0d1330752739c4440f7fb6ab3d6fc5bc066f3dd52739c4440c25bd6b3d6fc5bc030b209d5729c444092054ce0d6fc5bc030b209d5729c4440e503a7e3d6fc5bc0eb877da76e9c4440fd2e6ccdd6fc5bc0eb877da76e9c4440c88ed7cdd6fc5bc0bc4b981f6e9c44405ddb8074d6fc5bc0278cc11e6e9c4440273bec74d6fc5bc00feeceda6d9c444004238a24d5fc5bc051af4ad86d9c44403ac31e24d5fc5bc0d48d661b6e9c44403a50f1c9d4fc5bc03fce8f1a6e9c44406ff085c9d4fc5bc0d94a9ea16e9c4440e1f08288d4fc5bc0448bc7a06e9c4440ab50ee88d4fc5bc0563e703a6e9c4440f37519fed3fc5bc0c27e99396e9c44409f77befad3fc5bc0372dc25e729c444058699c97d4fc5bc060ac6f60729c444058699c97d4fc5bc0b939f0c5729c44400a9e42aed4fc5bc0b939f0c5729c4440403ed7add4fc5bc0e975d54d739c4440e091c206d5fc5bc0e975d54d739c4440
  bbox:
  - -111.9506158
  - 41.2221022
  - -111.9504382
  - 41.2222774
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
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

# 77001327 — Becker, Gustav, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

Gustav Becker House: Wright 'Fireproof House' adaptation, burnt-plum brick with indented off-white mortar, concrete string course/lintels/caps, red clay pantile roof, perforated eaves/trellises, entrance under brick arch with porte-cochere/trellis, leaded glass, freestanding trellises to garage/south. Photo p.1 viewed: low broad hip roof, deep perforated eaves, brick piers + pergola front.

## Match decision

Nearest 11.1 m, score 28.9, 255 m2, margin 24.1; assumptive identity - sculpted identity_held.
Anchor = footprint ring vertex-mean (-111.95053058, 41.22218774),
never the NRHP point [-111.95065599299994, 41.22235567900003]. Footprint 255.4 m2,
dist 11.1 m, score 28.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Candidates considered: [(28.9, 11.1, 255.4, None), (4.8, 35.2, 156.1, None), (4.7, 35.3, 160.3, None), (1.0, 39.0, 43.5, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 6.4 m, total 8.8 m. Eave 6.4 m, total 8.8 m from Section 7/photos scale vs footprint; Overture height 6.4491705894470215 floors None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: perforated eave band + discs, porte-cochere brick piers with two-way pergola slats, south trellis, grouped leaded bays per floor, chimney capped. Identity still assumptive.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 77001327 — Becker, Gustav, House

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 3/2/2/4/2 = 2.60
Verdict: HELD
Largest discrepancy: Perforated eaves/trellises, brick piers, porte-cochere and entrance arch - the Wright 'Fireproof House' identity - are absent; windows are tall slits; identity assumptive (11.1 m, score 28.9).
footprintProblem: unsure-match
Fix instructions: Prove identity; add perforated eave/trellis system, piers, porte-cochere, leaded-glass bays; keep plum brick/pantile palette (correct).
Regression check: Palette improved stage 3, features did not; slit openings regress regularity; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity assumptive (11.1 m, score 28.9); perforated eaves/trellis detail does not read and massing is a two-story box under an oversized pantile hip vs low broad Wright Fireproof House photo.
footprintProblem: unsure-match
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: Porte-cochere brick piers with pergola slats, south trellis, grouped leaded bays and burnt-plum brick/red pantile palette now present; bbox shrank vs stage 3. Identity unproven, stays HELD.
