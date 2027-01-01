---
nrhp_ref: '01000305'
name: Smith--Nelson Hotel
state: georgia
county: tattnall
city: Reidsville
address: 118 S. Main St.
gers_id: 033a559e-721c-4ce5-a6e7-6bafd2a6584e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.11664405
lat: 32.0857996
eave_height_m: 6.9
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000305.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000305.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000305
sculpt: sculpt.py
anchor:
  lon: -82.11664405
  lat: 32.0857996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000288705ad768754c0f88903e8f70a40406504aff1748754c01a828879fb0a4040c97b3084778754c08f78680eff0a40408cfe863f798754c06d80e37cfb0a4040288705ad768754c0f88903e8f70a4040
  bbox:
  - -82.1167754
  - 32.0856905
  - -82.1165127
  - 32.0859087
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 849eb630-3028-4036-9f0e-87c7120f58c4
  judge_agent: 8e7fc25d-0fe5-4061-ab78-e54f798aa0f0
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000305 — Smith--Nelson Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1908 two-story wood-frame weatherboard Georgian-type hotel, hipped roof with center gables, interior corbeled chimneys, two-story rear ell, single 2/2 double-hung windows, wrap-around porch (main+east) Folk Victorian turned posts/brackets/balusters; front central entry+sidelights flanked by windows, 2nd floor central double window flanked by two each side; east/rear/west window counts per Section 7; 1950s one-story kitchen ell. Photo 1 viewed.

## Match decision

Chosen GERS `033a559e-721c-4ce5-a6e7-6bafd2a6584e` v2, score 115.0, dist 0.0 m,
area 298.7 m², margin 97.7 over next candidate, evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Smith-Nelson Hotel'"],
candidate name Smith-Nelson Hotel. Anchor = footprint ring vertex-mean (-82.11664405, 32.08579960),
never the NRHP point [-82.11660106399995, 32.08571723700004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.2×15.6 m frame (u at 140.8°, front +v, scaled to footprint area), blocks/roof per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos as in sculpt.py.
3. Refinement: bands/porch/tower/chimneys/brackets as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): built upper porch tier (posts, balustrade rails, brackets, top slab front+east) for documented two-story wrap porch; main block inset so porch sits inside rectangle footprint; side/rear openings re-seated with Section 7 counts (west 4/floor, rear 2/floor, east doors+windows). Regression-checked vs stage-3; no added complexity without evidence.

Heights eave 6.9 m / total 9.8 m. Gaps/inference: Footprint is main rectangle (porch/ell inside it) so blocks scaled; porch side assumed east=+u; dormer stands for center gable.
Mapillary not used — NPS text/photos (or text-only where noted) were the evidence.

## Judge reviews

# Judge review - 01000305 Smith--Nelson Hotel (tattnall County, Georgia)

Separate independent judge (j-ga6), not the sculptor. Local only; sculpt.py not edited.
Evidence: Section 7 + Photo 1 viewed; render viewed.
Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Wrap-around porch is only one story in the model (upper slab unsupported, no upper posts/rail), where text and Photo 1 show a two-story porch.
footprintProblem: wrong-shape

## Critique

Massing/roof: two-story main block, hipped roof, rear ell and one-story kitchen ell are present; center gables are reduced to a single dormer. Openings/bays: front counts are right (central entry, two windows each side, central double window above), but side windows are placed on full-depth frame planes and float beside the narrower rear ell, and east/west/rear counts in Section 7 (east doors, west four per floor, rear two per floor) are not followed. Features: porch floor/roof slabs, lower columns, rail and brackets are attempted, but the defining two-story Folk Victorian porch lacks its upper tier of turned posts, balusters and brackets, leaving the upper slab floating; chimneys present, gable vents missing. Materials/color: light weatherboard spec and grey roof match the photo. Footprint fit: named, point-in, but the footprint is a simple 299 m2 rectangle; main block plus ell, kitchen ell and porch added beyond an area-scaled rectangle wrong-shapes it.

## Regression / detail check

Regression/detail: stages present, candidate = stage-3. Front window regularity good; porch silhouette is the failure. Fix first: build the upper porch tier, re-seat side openings on real walls with Section 7 counts, and fit blocks inside the rectangle footprint.

## Re-judge (rj-ga6, independent, stage-5)

Separate re-judge agent, not sculptor/fixer. Evidence: nomination Section 7 text + photos from cache-ga6 (text-only where Photos not digitized); candidate.gltf rendered via pipeline/render_gltf_png.py and verified identical to rounds/stage-5.gltf (md5), compared vs stage-3 render. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/4/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Simple rectangle footprint forces main block, wrap porch and ells to be compressed inside it; centre gables reduced to a dormer.
footprintProblem: wrong-shape

Critique: Two-story wrap porch now has upper tier (posts, balustrade, brackets, top slab front+east) matching text/Photo 1, main block inset so porch sits inside footprint, side/rear openings re-seated with Section 7 counts (west 4/floor, rear 2/floor, east doors). Hipped roof, chimneys, light weatherboard correct; turned-post/baluster detail generic, kitchen ell blank.

Regression/detail check: Regression vs stage-3: floating upper porch slab and floating side windows fixed; upper tier is documented, not added complexity. Front window regularity (centre entry/double window flanked) retained; dormer vs centre-gable silhouette remains wrong.
