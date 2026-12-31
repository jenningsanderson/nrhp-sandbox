---
nrhp_ref: 75001835
name: Nielson, Hans Peter, Gristmill
state: utah
county: wayne
city: Bicknell
address: 3 mi. SE of Bicknell
gers_id: 2f2d5cf1-12da-45e6-8707-4597062ccd15
overture_version: 2
status: held
lon: -111.51104312
lat: 38.30810246
eave_height_m: 6.9
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001835.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001835.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001835
anchor:
  lon: -111.51104312
  lat: 38.30810246
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000459b8823b4e05bc0ae354a4d71274340081edfdeb5e05bc019d29794712743406d9e341eb6e05bc0c2f462cd6d274340aa1bde62b4e05bc0c2983e856d274340459b8823b4e05bc0ae354a4d71274340
  bbox:
  - -111.5111156
  - 38.3080298
  - -111.5109948
  - 38.3081537
publishable: false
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
  sculptor_agent: 780bb1bf-f2c7-4a12-bff1-fbeb60102309
  judge_agent: 35796838-de68-470f-9dfa-60fd43e0add4
  fix_agent: 2408df0a-deaa-46d9-b5c0-7fc39eb3ced5
  rejudge_agent: 583e1246-d275-4ed0-8d73-d15036cc7028
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 75001835 — Nielson, Hans Peter, Gristmill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Hans Peter Nielson Gristmill (Bicknell Gristmill), SE of Bicknell. Section 7 + Photo p.1 viewed. Two-story rectangular frame box gabled roof, tall sandstone foundation/crawl space, post-and-beam, wood plank/clapboard siding unpainted, boxed cornice slight return, 6/6 double-hung windows, diagonal-siding doors, wooden loading platform two sides, two shed-roof rear wings, wood shingle roofs, brick chimney, plain corner/window boards.

## Match decision

Top candidate score 38.4 (>=34, margin 38.4), name 'Nielson Grist Mill' sim 0.74, 20.1m, 119m2 10.6x13.7m converging mill+rear wings.
Anchor = footprint ring vertex-mean (-111.51104312, 38.30810246), never the NRHP
point [-111.51129693699994, 38.308033977000036]. Footprint 119.0 m2, dist 20.1 m,
score 38.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Nielson Grist Mill'.
Duplicate-GERS check within tranche UT-4: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   brackets/columns/chimneys/signage panels as documented; lettering not modelled.

Heights: eave 7.2 m, total 10.0 m. Eave 7.2 (incl. tall foundation)/ridge 10.0m photo proportion; Overture 4.49m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (HELD judge round, largest discrepancy first): Both shed-roof rear wings modelled side by side inside trace; railed decks removed, plain loading platforms kept at wall line inside trace; irregular sparse 6/6 bays replacing 3x2 side grid, diagonal-board front door, boxed cornice/corner boards, weathered darker siding/roof, coursed sandstone foundation bands, eave 6.9/ridge 9.5 m. Regression/detail: two-story gabled mill massing retained. Saved `rounds/stage-5.gltf` = candidate; rendered and viewed. Pending independent re-judge (stage-6 gate); quality scores in JUDGE.md are the stage-3 scores, not updated.

## Judge reviews

# Judge review — 75001835 Nielson, Hans Peter, Gristmill (Utah, wayne)

Independent judge (did not sculpt this model), UT-4 tranche. Rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared against nomination Section 7 text and photos in the UT-4 evidence cache, plus the building README match/evidence notes. Very critical pass; renderer painter-sort diagonal artifacts were not scored as geometry. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

## Scores (/5)

- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 3/5
- Footprint-fit: 3/5

Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Only one of the two documented shed-roof rear wings is modelled, while invented railed loading decks project beyond the footprint on two sides.
footprintProblem: none

## Critique

- Two-story frame box, tall foundation and gable roof are broadly right, but eave 7.2 m/ridge 10.0 m on this plan reads squat-tall and the main block/wing junction is crude in render.
- Openings are a regular invented 3-bay x 2-story grid on both sides plus a gable window; diagonal-siding doors and the mill's irregular 6/6 fenestration from the photo are not captured.
- Loading platforms became modern railed decks (rail on one side, slabs outside the trace); boxed cornice return and plain corner/window boards are only token bands.
- Unpainted weathered plank/clapboard and wood-shingle roof render as flat pale tan/brown; tall sandstone foundation is a solid brown slab.

## Fix instructions (next round)

- Model both shed-roof rear wings at documented scale/position and remove deck rails; keep platforms as plain wooden loading platforms within/against the trace.
- Replace the regular side grid with photo/Section 7 bay positions, add diagonal-board doors, and check eave/ridge heights against photo proportion.
- Weather the siding/roof colours and give the foundation a sandstone course rather than a solid slab.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model), UT-4 HELD tranche. Rendered `candidate.gltf` (verified identical to `rounds/stage-5.gltf`) and `rounds/stage-3.gltf` from two azimuths with a z-buffer renderer, and compared against the cache-ut4 nomination Section 7 text/photos, the building README, and the prior JUDGE.md above. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Categories: massing/roof, openings/bays, features, materials/color, footprint-fit.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Front (gable) fenestration is still a regular 3-over-3 grid plus gable window, where the photo shows a sparser irregular arrangement (gable opening, two upper, door + one lower), and the loading platform projects on posts in front of it.
footprintProblem: none

- Both shed-roof rear wings are now present and railed decks are gone, but the wings are blank boxes under a blank upper rear wall and sit on an over-prominent pale coursed slab foundation.
- Walls/roof are flat weathered brown with no plank/clapboard or wood-shingle read; boxed cornice/corner boards are token pale strips; diagonal-board door is not legible as such.

Regression check: Stage-3 to stage-5: improvement (second wing added, rails removed, colours weathered, side grid thinned) with no silhouette regression; the projecting post platform is a residual/new legibility defect, not a regularity regression.
