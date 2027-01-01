---
nrhp_ref: 77001328
name: Warner, Andrew J., House
state: utah
county: weber
city: Ogden
address: 726 25th St.
gers_id: 0b4fd9e3-ac29-4533-9cb2-a22cfe23c211
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.96107125
lat: 41.2208216
eave_height_m: 6.4
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001328.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001328.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001328
anchor:
  lon: -111.96107125
  lat: 41.2208216
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000004dae186481fd5bc00bb842b3469c4440a5f0452083fd5bc0dc33a6bb469c4440164d672783fd5bc00791b17f439c44408d695cee82fd5bc0dd11047e439c44404ca8e0f082fd5bc091d61874429c444022e417b982fd5bc0fc164273429c4440d501b5bd82fd5bc0eb556474409c4440297c11c880fd5bc0861a2a6b409c4440a6e210bb80fd5bc0b22ac24d469c4440e26def6481fd5bc006291d51469c44404dae186481fd5bc00bb842b3469c4440
  bbox:
  - -111.96113
  - 41.2207159
  - -111.9609821
  - 41.2209086
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: 9a4612c2-1b93-4c3b-9425-ecbdf297bae6
  rejudge_agent: 7e7e9718-b9dc-4118-88f6-640d788e127a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77001328 — Warner, Andrew J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

Andrew J. Warner House: stone foundation, first floor rich red brick with sandstone sills/lintels, modified bay left flanked by sandstone columns, turned-post veranda, second floor patterned shingles, open sunporch over porch, Queen Anne tower housing circular stair. Photo p.1 viewed: white shingled upper, round tower with conical cap right, gabled bay left, wraparound porch. Wall colour in model is shingle tone; brick first floor noted (single wall material).

## Match decision

Nearest 1.2 m, score 38.8, margin only 4.3 over similar neighbour west; point at NW corner of chosen trace, address/size convergence - accepted identity_held for small margin.
Anchor = footprint ring vertex-mean (-111.96107125, 41.22082160),
never the NRHP point [-111.96113358699995, 41.22091771500004]. Footprint 235.8 m2,
dist 1.2 m, score 38.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Candidates considered: [(38.8, 1.2, 235.8, None), (34.5, 5.5, 187.0, None), (25.7, 14.3, 10.1, None), (15.8, 24.2, 294.7, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wood wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 6.4 m, total 11.5 m. Eave 6.4 m, total 11.5 m from Section 7/photos scale vs footprint; Overture height 4.213330268859863 floors None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: two-material walls (red-brick first floor, cream shingle upper incl. tower/bay), sandstone bay columns, veranda posts/rail, sunporch over porch, per-floor windows, finial capped at 11.5 m.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 77001328 — Warner, Andrew J., House

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 2/2/2/2/2 = 2.00
Verdict: HELD
Largest discrepancy: Cream box with slit windows: round tower/conical cap, gabled bay, turned-post veranda, sunporch and red-brick first floor (single wall material admitted) all missing vs photo; margin over neighbour only 4.3.
footprintProblem: unsure-match
Fix instructions: Prove identity vs western neighbour; rebuild tower/bay/veranda/sunporch and two-material wall (brick below, shingle above).
Regression check: Stage1->3 complexity does not converge on photo silhouette; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 3/3/4/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity held for 4.3 margin over similar neighbour; model is elongated (12.0x23.1 m) and gabled bay/turned-post detail weak vs photo.
footprintProblem: unsure-match
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: Round tower with conical cap, red-brick first floor vs cream shingle upper, veranda posts/rail and sunporch now read — major improvement over stage-3 cream box. Identity unproven in cache, stays HELD.
