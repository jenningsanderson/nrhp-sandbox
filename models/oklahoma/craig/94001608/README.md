---
nrhp_ref: '94001608'
name: Hotel Vinita
state: oklahoma
county: craig
city: Vinita
address: Jct. of Canadian and Wilson Sts., SW corner
gers_id: 10260b20-7aef-4b84-989b-60db0a8551e9
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.15595995
lat: 36.63687717
eave_height_m: 17.5
total_height_m: 18.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001608.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001608.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001608
sculpt: sculpt.py
anchor:
  lon: -95.15595995
  lat: 36.63687717
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000010e03ebcf8c957c0880e8123815142404c4343b5f7c957c01b4c1eaa845142407e9de5c3fdc957c0d245f9388951424084fb5cc8fec957c0cdc243bd8551424010e03ebcf8c957c0880e812381514240
  bbox:
  - -95.1561757
  - 36.6367535
  - -95.1557439
  - 36.6370002
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001608 — Hotel Vinita

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Stage 5 (fix round): accent corrected to dark glass, Solomonic surround columns at triplet end bays, floor bands, arch keystones, enlarged canopy/brackets, cornice brackets, sloped visor (identity held unchanged); addressing the independent judge's largest discrepancy. Prior HELD scores in JUDGE.md unchanged; no new scores claimed.
Status held: awaiting independent re-judge after stage-5 fix; prior verdict/scores in JUDGE.md unchanged.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok3-0)

Five-story Spanish Eclectic buff-brick hotel, central bay + two end bays, six central window bays, full-length arched ground windows, segmental-arch multi-pane upper windows, triplet end windows with Solomonic-column limestone surrounds, limestone cornice, red clay-tile visor roof over central parapet, entry canopy, Wilson St side three bays. Photos 1-2 viewed.

## Match decision

Rejected point-in eea8d741 (score90, 1378m2, 44.9x30.7m block behind hotel). Chosen named 'Vinita Hotel' 10260b20 score26.6 dist13.4m area476.2m2, 36.4x13.1m = facade x depth in photos (10 bays x 3-bay side), sharing the 36.4m edge with rejected block. Name+size convergence over point-in trap.
Chosen GERS `10260b20-7aef-4b84-989b-60db0a8551e9` v1, score 26.6, dist 13.4 m,
area 476.2 m², Overture height None, sources ['OpenStreetMap'].
Anchor = footprint ring vertex-mean (-95.15595995, 36.63687717), never the NRHP point
(-95.15591653799999, 36.63666147300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u -18.2..18.2 m at -25°, v -6.6..6.5 m; roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage forms as documented; lettering not modelled.
5. Judge fix (stage 5): accent corrected to dark glass, Solomonic surround columns at triplet end bays, floor bands, arch keystones, enlarged canopy/brackets, cornice brackets, sloped visor (identity held unchanged).

Heights eave 17.5 m / total 18.6 m from nomination stories and photo
proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge — 94001608 Hotel Vinita
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-0 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: identity rests on name+size rejection of point-in block, and arched ground floor/triplet end windows/Solomonic surrounds are not legible; only red visor strip reads.
footprintProblem: complex
Critique: Five-story 36.4x13.1 m slab matches photo facade/depth and 10-bay/3-bay proportions; segmental-arch rhythm coded but sparse in render, buff brick/limestone contrast weak, canopy thin.
Regression/detail check: Windows regular stacked bays; visor roof present, no spurious spire/dormers.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 4/3.5/3.5/3/3 = 3.40
Verdict: HELD
Largest discrepancy: identity by name/size rejection unchanged; arched/triplet/Solomonic detail improved, mean below pass bar.
footprintProblem: complex
