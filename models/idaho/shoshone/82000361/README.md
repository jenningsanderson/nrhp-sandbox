---
nrhp_ref: '82000361'
name: Pine Creek Baptist Church
state: idaho
county: shoshone
city: Pinehurst
address: Main and S. 3rd Sts.
gers_id: aaf43574-894e-4fb4-9e67-434ff777ed7d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.236951
lat: 47.53935615
eave_height_m: 3.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000361.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000361.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000361
sculpt: sculpt.py
anchor:
  lon: -116.236951
  lat: 47.53935615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008a1ef8182c0f5dc0c594a35b0ac54740c196b2672a0f5dc0c744eff906c5474009c21550280f5dc0ba90fde208c54740d3495b012a0f5dc0b8e0b1440cc547408a1ef8182c0f5dc0c594a35b0ac54740
  bbox:
  - -116.2370665
  - 47.5392754
  - -116.2368355
  - 47.5394369
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000361 — Pine Creek Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge. No judge scores claimed.
Match confidence: medium (assumptive, merged/oversize footprint).

## Evidence (Section 7 read; Photos PDF viewed)

1932 log church, body 25x40 ft (7.6x12.2 m), solid log walls dovetail corners, front/rear additions matching materials, shallow enclosed gabled porch center front over concrete stoop with lateral steps, hip-roofed basement entry offset right front, small square pyramidal belfry straddling ridge near front gable, shingled gables, louvered belfry; nave windows small square, rear multi-light casements. Photo view from south.

## Match decision

Chosen aaf43574 v4 (score 22.4, 17.6 m, 11.6x13.8 m rotated 34deg) as nearest footprint whose length matches the documented 40 ft body; width is oversize vs 25 ft, so historic body is inset at documented 7.6 m width and side/rear addition mass demoted low (merged footprint flagged). Rejected 11bf3e95 (5.5x8.3 m, too small for nave), d51fe350 (13.2x30.9 m, 408 m2, far oversize modern block SE), 11bfbc46 L-block west (no nave proportion). Assumptive: no candidate >=34.
Anchor = footprint ring vertex-mean (-116.236951, 47.53935615), never the NRHP point
(-116.23697820799998, 47.53911689200004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.2x7.6 m model on footprint axes (u at 34°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.6 m / total 7.0 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.32, 0.22, 0.14, 1], roof [0.25, 0.2, 0.16, 1], accent [0.85, 0.8, 0.7, 1], texture wood.
Gaps: Addition extents inferred from oversize footprint only; belfry height from photo proportion. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so documented wall colour reads without texture, floating elements seated, merged/complex/unsure models kept inset at documented scale; FOOTPRINTS/anchor unchanged. Merged cap honest: documented log body inset, full-length south shed removed for centred outset rear addition with multi-light casements, hip-roofed basement entry added at right front, porch narrowed/centred with lateral stoop steps, nave windows sparse small-square (not invented 4+4), shingled gables in roof tone, belfry seated on ridge topping at 7.0m total. Stage-5 = candidate, verified no-arg run; `rounds/stage-5.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Independent judge — 82000361

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged/oversize footprint: documented 7.6x12.2m log body inset in 11.6x13.8m outline with full-length south shed addition, while text rear addition is centred/outset and hip-roofed basement entry at right front is missing; belfry rises to 9.0m vs 7.0m total.
footprintProblem: merged

Gabled log nave, enclosed front porch and pyramidal belfry read, but nave windows are an invented 4+4 rhythm, lateral stoop steps and rear multi-light casements are absent, and shingled gables are not distinct from log walls.

## Final independent re-judge — stage-5

Independent critical judge (did not sculpt this model). Rendered
rounds/stage-5.gltf in 4 rotations (az0/90/180/270) and compared against
nomination Section 7 text and Photos sheet in cache-tranche2-5, plus the
match record in README.md; regression-checked against the stage-3 scores
above. Painter ordering in the renderer clips some openings, so openings
were cross-checked against geometry calls and materials against sculpt.py
palette/material assignments. Pass bar: mean>=3.5, no category<3,
footprint>=3; merged/complex/unsure/identity footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 4/3/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Merged/oversize footprint remains: documented 7.6x12.2m log body is inset in the 11.6x13.8m outline, so footprint fit is capped despite the corrected centred rear addition, hip-roofed basement entry and 7.0m belfry.
footprintProblem: too-big

Regression check vs stage-3 (3.00): improved, no regression. Lateral stoop steps, sparse small-square nave windows, rear multi-light casements and shingled gables now read; openings remain sparse and log texture is colour-only.
