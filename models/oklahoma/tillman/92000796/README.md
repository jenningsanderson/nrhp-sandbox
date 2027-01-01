---
nrhp_ref: '92000796'
name: Tillman County Bank of Grandfield
state: oklahoma
county: tillman
city: Grandfield
address: 123 W. 2nd St.
gers_id: 87e96483-cb6d-46eb-b7a0-93dc9e238f06
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.68454392
lat: 34.23055945
eave_height_m: 8.3
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000796.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000796.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000796
sculpt: sculpt.py
anchor:
  lon: -98.68454392
  lat: 34.23055945
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006d4892d6ceab58c0a329f16f861d41402a6ad553d0ab58c0bb6bbf6b861d4140244edd4bd0ab58c0005fc0817f1d4140318c05cfceab58c0e81cf2857f1d41406d4892d6ceab58c0a329f16f861d4140
  bbox:
  - -98.6845903
  - 34.2304537
  - -98.6844976
  - 34.2306652
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000796 — Tillman County Bank of Grandfield

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: stage-3 judge 3.5/2.5/2.5/3/4 = 3.10 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence

c.1910 two-story red-brick Italian Renaissance bank, 25ft lot ~75ft deep, two bays wide five long, limestone cornice on brackets, brick parapet, segmental-arch upper windows, limestone belt/base bands, entry west bay front + west side entry, marble disc. Photos viewed.

## Match decision

Chosen GERS `87e96483-cb6d-46eb-b7a0-93dc9e238f06` v1, score 57.6, dist 0.7 m,
area 195.0 m², sources ['OpenStreetMap'], evidence ['dist 0.7m', "name-sim 0.73 'Tillman County Bank'"]. named candidate score57.6 dist0.7 margin29; margin 29.0 over next candidate score 28.6.
Anchor = footprint ring vertex-mean (-98.68454392, 34.23055945), never the NRHP point [-98.68459684099997, 34.23055637300007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.4×23.3 m block on footprint axes (u at 0.4°, front at +v, centre offset 0.0,0.0), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/columns, chimneys/dormers/sign panels as documented; lettering not modelled.

4. Judge gate (stage 4): 3.5/2.5/2.5/3/4 = 3.10 HELD — largest discrepancy: two-bay front with segmental-arch upper windows, bracketed limestone cornice and marble disc do not read; long side is a blank slab with slit bands.
5. Fix round (stage 5): five segmental-arch bays on both long sides (east blank slab fixed), front pilasters/arch trim/entry surround, larger marble disc, bracketed limestone cornice with brick parapet above, thicker belt/base bands, quoins. Regression check vs
   stage 3: openings regular/on wall planes, no complexity without evidence;
   identity/footprint flags above unchanged unless stated.

Heights eave 8.3 m / total 9.1 m from story count, nomination dimensions and
photo proportion. Palette wall [0.52, 0.28, 0.22, 1], roof [0.4, 0.38, 0.36, 1], accent [0.8, 0.76, 0.68, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos used as labelled above.

## Judge reviews

# Judge — 92000796 Tillman County Bank of Grandfield
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-1 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/2.5/3/4 = 3.10
Verdict: HELD
Largest discrepancy: two-bay front with segmental-arch upper windows, bracketed limestone cornice and marble disc do not read; long side is a blank slab with slit bands.
footprintProblem: none
Critique: Named footprint (57.6, 0.7 m), two-story 25x75 ft proportions, parapet and red-brick/limestone palette fit; entry bays and belt/base bands weak in render.
Regression/detail check: Openings regular where coded; no spurious dormers/chimney.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: segmental-arch bays/cornice/disc now read; marble/lettering detail simplified, mean below pass bar.
footprintProblem: none
