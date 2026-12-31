---
nrhp_ref: 100006290
name: Federal Building and U.S. Courthouse
state: nevada
county: washoe
city: Reno
address: 300 Booth St.
gers_id: 03ea08e2-710d-4066-8be6-c640525e682e
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.82593514166666
lat: 39.518023858333336
eave_height_m: 17.5
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006290.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006290.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006290
sculpt: sculpt.py
anchor:
  lon: -119.82593514166666
  lat: 39.518023858333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 0103000000010000000d0000001cdb21b4d4f45dc040074c9649c24340f86063a8d4f45dc0a0d67e7c53c24340a367695dd9f45dc02f91668753c24340080264e8d8f45dc0a42b22d456c24340586f7951e0f45dc02de11ae956c243406a2222ebdff45dc0b7465f9c53c243401019a07ee1f45dc0a00491a053c2434033935e8ae1f45dc087fbc8ad49c243406a2222ebdff45dc09f3d97a949c24340c3c6ab62e0f45dc0779c476a46c24340080264e8d8f45dc0eee64e5546c24340fc6ab356d9f45dc09305a79949c243401cdb21b4d4f45dc040074c9649c24340
  bbox:
  - -119.8262659
  - 39.5177714
  - -119.8254796
  - 39.5182773
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 100006290 — Federal Building and U.S. Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

Substitute nomination summary (NPS PDF not digitized): 1965 5-story federal building+penthouse, rectangular main volume portico columns, trapezoidal side volumes curving E/W walls, flat roof overhanging coffered soffits, granite/marble/glazed brick, aluminium window bands blue porcelain spandrels, multicolour metal/porcelain grilles, facing west Booth St. Text-only substitute.

## Match decision

Top 03ea08e2 score90 point-in area3086m2 name C. Clifton Young Federal Building accepted.
Chosen GERS `03ea08e2-710d-4066-8be6-c640525e682e` v3, score 90.0, dist 0.0 m,
area 3085.9 m². Anchor = footprint ring vertex-mean (-119.82593514166666, 39.518023858333336),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -33..33 m, v -27..27 m
   at 0°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 3.10 (scores 3/3/2.5/3/4).
5. Fix round: Text-only substitute fixes: trapezoidal side volumes with curved (multi-point arc) outer walls replacing rectangular slabs, roof overhang split to the main volume with coffer strips under the front soffit, window density cut from 13 to 8 bays per floor on the main volume only with muted blue spandrels, and granite/marble/glazed-brick banding at base and floor lines.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.8, 0.76, 0.68, 1] (ashlar), roof [0.45, 0.44, 0.42, 1], accent [0.2, 0.35, 0.55, 1].
Eave 17.5 m, total 19.5 m (nomination/photo proportion;
Overture height 11.082826614379883).

## Gaps / judge

Stage-3 independent judge HELD (mean 3.10); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 100006290 Federal Building and U.S. Courthouse

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/2.5/3/4 = 3.10
Verdict: HELD
Largest discrepancy: Text-only substitute: trapezoidal curving side volumes absent; rectangular slab with oversize flat roof and overly dense blue windows.
footprintProblem: none

## Assessment
Five-story federal block, penthouse, portico, window bands/blue spandrels present on named point-in footprint.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Model trapezoidal/curving ends, coffered overhang and granite/marble/glazed-brick banding.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Text-only substitute fixes: trapezoidal side volumes with curved (multi-point arc) outer walls replacing rectangular slabs, roof overhang split to the main volume with coffer strips under the front soffit, window density cut from 13 to 8 bays per floor on the main volume only with muted blue spandrels, and granite/marble/glazed-brick banding at base and floor lines.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3.5/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: Text-only substitute: flat roof reads as a huge pyramid slab, portico/coffered soffit barely read, and trapezoidal curving side volumes are crude faceted wedges.
footprintProblem: none

Assessment: Reduced 8-bay window bands with muted blue spandrels, curved side volumes, main-volume roof overhang with coffer strips and granite/marble/glazed-brick banding follow the substitute summary; point-in name match.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
