---
nrhp_ref: '78001098'
name: Murray Courthouse
state: idaho
county: shoshone
city: Murray
address: Main St.
gers_id: d8b241b3-36ca-4df4-8f73-416a297fb883
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.85659896
lat: 47.62693798
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001098.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001098.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001098
sculpt: sculpt.py
anchor:
  lon: -115.85659896
  lat: 47.62693798
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cae83697d1f65cc0c737cab040d047405ed0e748d3f65cc04a720a3c41d047409f60b5e8d3f65cc09ff29eb93dd0474077b92d36d2f65cc087f8872d3dd04740cae83697d1f65cc0c737cab040d04740
  bbox:
  - -115.8566839
  - 47.626867
  - -115.8565424
  - 47.6269908
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001098 — Murray Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, Stage-5 fix).
Status held: Stage-5 fix applied, awaiting independent re-judge. JUDGE.md unchanged.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story clapboard courthouse, gable roof of corrugated galvanized iron, Italianate pedimented frames on facade second-story openings, bracketed cornice between stories, first-story storefront imitating cast iron in wood, second-story doorway (balcony removed before 1900), 2x2 double-hung sash, boarded side doorways, small one-story board-and-batten rear addition, brick vault on east side, front porch removed. Photo: narrow gable front with storefront, long side with regular sash both floors, weathered horizontal siding.

## Match decision

Chosen nearest candidate score 30.8, dist 9.2 m, area 97.2 m2, 12.2x8.0 m, consistent with two-story rectangular courthouse; assumptive (score below 34, Main St. address). Rejected larger 298.5 m2 and Spragpole 440.4 m2 blocks as wrong/merged neighbours.
Anchor = footprint ring vertex-mean (-115.85659896, 47.62693798), never the NRHP point
(-115.85669919999998, 47.62706531200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.2x8.0 m form on footprint axes
   (u at 76°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/features
   as documented; lettering not modelled.

Heights eave 6.2 m / total 8.8 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.52, 0.44, 0.36, 1], roof [0.6, 0.6, 0.58, 1], accent [0.8, 0.76, 0.68, 1], texture wood.
Gaps: Rear addition and east vault extents text-only, modelled demoted; front orientation taken as -u gable end from footprint axis. Mapillary not used — NPS/SHPO text and photos were sufficient.

## Stage-5 fix (2026-12-30)

Stage-5 fix: Main block inset so rear board-and-batten addition (with battens) and east brick vault both sit inside the 12.2x8.0 m outline, vault in brick accent with slab cap; Italianate pedimented frames added over facade second-story openings only; five side upper sash and boarded side doorways; plain dark sash. Unsure-match cap stands. FOOTPRINTS/anchor unchanged. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-5.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Independent judge — 78001098 — Murray Courthouse

Independent critical judge (did not sculpt this model). Rendered stage-3
(`rounds/stage-3.gltf`) from four rotations (azimuth 45/135/225/315) and
compared against Section 7 text and nomination photos in
`cache-tranche2-4` (Idaho SHPO form/photos for 100007007, whose NPS PDFs are
not digitized), plus the match record in README/sculpt.py. Painter ordering
and untextured wall base colour in the render obscure some openings/materials,
so opening counts and WALL/ROOF/ACCENT/TEXTURE were also read from sculpt.py
geometry. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3;
merged/assumptive footprints capped at footprint<=2.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Assumptive nearest match (Main St. only) plus rear board-and-batten addition and east brick vault protruding beyond the 12.2x8.0m outline, vault in cream accent rather than brick; Italianate pedimented facade frames are absent.
footprintProblem: unsure-match — score 30.8 (<34) at 9.2m, 97.2m2; assumptive cap footprint<=2

Two-story clapboard gable, storefront + second-story door front, bracketed inter-story band and galvanized roof read correctly; side upper windows are four vs five in the SW photo, lower/boarded side doorways sparse/absent, clapboard texture plain.

## Final (stage-5 independent re-judge, 2026-12-30)

Independent re-judge (did not sculpt): rendered `rounds/stage-5.gltf` from
four rotations (azimuth 45/135/225/315) and compared against Section 7 /
SHPO text and nomination photos in `cache-tranche2-4`, plus README/sculpt.py
match record; painter ordering/untextured wall colour obscure some
openings, so counts/materials also read from sculpt.py geometry.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. PASS = mean>=3.5, none<3, footprint>=3;
merged/unsure/too-small footprints capped at footprint<=2.

Final scores: 3/4/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Rear board-and-batten addition and east brick vault now sit inside the outline (vault in brick accent) with Italianate pedimented facade frames, five side upper sash and boarded side doorways; match remains assumptive (Main St. only) and the red vault/battens and plain clapboard/galvanized materials are crude against the photo.
footprintProblem: unsure-match — score 30.8 (<34) at 9.2 m, 97.2 m2 / 12.2x8.0 m; unsure cap footprint<=2
Regression: No regression vs stage-3 (3/3/3/3/2): openings/features improved, unsure cap unchanged.
