---
nrhp_ref: '82001700'
name: McNeil Homestead
state: vermont
county: Chittenden
city: Charlotte
address: Lake Champlain off VT F5
gers_id: 072a1b15-a828-4618-bf4e-f4bfe2126b86
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Gabled ell, paired
  chimneys and shuttered Federal front fix stage-3 long cream block, no regression; still held: Federal/Palladian
  door is a messy fragment, shutters merge into green X panels, inn/barn unmodelled, cluster identity
  uncertain.'
lon: -73.30124464000001
lat: 44.30353405
eave_height_m: 6.6
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001700.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001700.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001700
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Gabled ell, paired
    chimneys and shuttered Federal front fix stage-3 long cream block, no regression; still held: Federal/Palladian
    door is a messy fragment, shutters merge into green X panels, inn/barn unmodelled, cluster identity
    uncertain.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 3.5
  - 2.5
footprint_problem: assumptive nearest 20m in farm complex; modelled top footprint as homestead main mass,
  inn/barn identity in cluster flagged uncertain
sculpt: sculpt.py
anchor:
  lon: -73.30124464000001
  lat: 44.30353405
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000645930f1475352c02bbea1f0d926464040f67af7475352c0b4e32b26db26464070912001485352c0777d8bf3dc2646400551f701485352c04d2cf015dd2646400af4893c495352c0ad342905dd264640e146ca16495352c03fc571e0d5264640124da088455352c05130630ad62646409b02999d455352c09c31cc09da264640fa7a63ad465352c079b70dfed9264640520548d9475352c0c07d78f1d9264640645930f1475352c02bbea1f0d9264640
  bbox:
  - -73.301345
  - 44.303402
  - -73.301119
  - 44.303622
publishable: false
---

# 82001700 — McNeil Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- McNeil Homestead, Georgian-plan farmhouse Federal door east, gabled ell north, 2 interior chimneys, clapboard; inn 150ft east 2.5-story 3x7-bay Greek Revival and barn are separate contributing buildings.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 072a1b15 score 20.4, dist 19.6m, area 299m2; evidence ['dist 19.6m']. Rejected neighbours: 7f8019ff (6, 34m), c5ada77c (0, 298m). Anchor = footprint ring vertex-mean (-73.30124464000001, 44.30353405), never
the NRHP point ([-73.30087639099997, 44.30337653600003]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest 20m in farm complex; modelled top footprint as homestead main mass, inn/barn identity in cluster flagged uncertain.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 92°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 3 side bays, window bands [(1.0, 2.9), (4.1, 6.0)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.25, 0.25, 0.27];
   eave 6.6 m, roof ridge 10.0 m, overall 10.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.6/5** (massing_roof 3, openings_bays 2, features 2, materials_color 3.5, footprint_fit 2.5). Identity: assumptive-nearest (score 20.4, 19.6m, 299.1m2).
Largest discrepancy: Long cream gable block with tiny windows: shutters, Palladian/Federal door, gabled ell and paired chimneys (green dots) do not read; inn/barn separate buildings absent, cluster identity uncertain.

Stage-5 changes, addressing that discrepancy first: shutters, Federal fanlight/sidelight door, gabled ell and paired chimneys now read; regular dark sash. Inn/barn remain separate unmodelled buildings, flagged. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 1ce577f15adc25981fd1507a7173c1f2) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
