---
nrhp_ref: 15000452
name: Ogden Union Stockyard Exchange Building
state: utah
county: weber
city: Ogden
address: 600 W. Exchange Rd.
gers_id: 9541fc9b-6725-4ea6-89f3-9b0e4a9cfd30
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.9917449
lat: 41.22560707
eave_height_m: 8
total_height_m: 9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000452.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000452.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000452
anchor:
  lon: -111.9917449
  lat: 41.22560707
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000c91d3d773ff5bc053454ce4dd9c444038afa01f7cff5bc07e1b62bce69c4440ba2b60a77dff5bc0eb39e97de39c44408e0d935f75ff5bc05523aaa6da9c44400c91d3d773ff5bc053454ce4dd9c4440
  bbox:
  - -111.9920443
  - 41.2254227
  - -111.9914455
  - 41.2257915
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

# 15000452 — Ogden Union Stockyard Exchange Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). NPS Photos PDF not digitized; Text PDF Section 7 read.

## Evidence

Ogden Union Stockyard Exchange Building: 9,588 sq ft, two-story central block with two projecting wings, horizontal massing/vertical divisions, brick veneer/cast concrete/terra-cotta Art Deco, fluted capitals over pilasters, cast livestock-head figures, 6-over-6 windows, two-story arched entry. Photos PDF not digitized; Section 7 read. Frame rotated to diagonal footprint axis.

## Match decision

Named 'Union Stock Yards Exchange Building', point-in, score 112.3; accepted. Trace is rotated rectangle; ANG=-38 aligns frame to long axis.
Anchor = footprint ring vertex-mean (-111.99174490, 41.22560707),
never the NRHP point [-111.99172699999997, 41.225610000000074]. Footprint 696.1 m2,
dist 0.0 m, score 112.3, sources ['OpenStreetMap'],
name Union Stock Yards Exchange Building. Candidates considered: [(112.3, 0.0, 696.1, 'Union Stock Yards Exchange Building'), (0.0, 53.2, 5218.3, None), (0.0, 79.5, 111.1, None), (0.0, 72.2, 183.8, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 8 m, total 9 m. Eave 8 m, total 9 m from Section 7/photos scale vs footprint; Overture height None floors 2.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: central block + projecting wings, two-story arched entry, trim pilasters/capitals + livestock-head discs, single-slab roofs (triangular hole removed), end-wall openings, regular 6-over-6 bays.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 15000452 — Ogden Union Stockyard Exchange Building

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Central block/projecting wings/two-story arched entry and Art Deco pilasters/livestock heads do not read; roof shows a beige triangular hole artifact in az0/az180 and end walls are blank.
footprintProblem: none
Fix instructions: Rebuild central-block-plus-wings massing with arched entry and pilasters; fix roof geometry hole; add end-wall openings.
Regression check: Roof triangle artifact is a stage-3 regression; regular 6-over-6 bays are the one improvement; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Central block/projecting wings and Art Deco pilasters/livestock heads still read weakly under a dominant flat roof slab; long bar massing vs documented 9,588 sq ft exchange building.
footprintProblem: none
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: Two-story arched entry, pilasters, end-wall openings and regular 6-over-6 bays now present; triangular roof hole gone in z-buffer renders (was painter artifact). Named point-in match, but identity detail below pass bar.
