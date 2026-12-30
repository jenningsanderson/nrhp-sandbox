---
nrhp_ref: '100009187'
name: Morris House
state: wyoming
county: Sweetwater
city: Green River
address: 6 West 2nd North St.
gers_id: e996d234-e022-47c2-b5ed-3ef4ba43e383
status: held
lon: -109.46666157777777
lat: 41.53030985555555
eave_height_m: 5.8
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009187.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009187.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009187
quality:
  verdict: HELD
  score: 2.1
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 1.5
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.1, verdict HELD); ships with quality
    noted, iteration continues; provisional: nomination not digitized, Mapillary 0,
    elevation inferred'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -109.46666157777777
  lat: 41.53030985555555
  method: footprint-ring-vertex-mean (primary footprint)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000090000000c570740dc5d5bc063e64c24e2c34440116dc7d4dd5d5bc0684128efe3c34440cf1bddf7de5d5bc0fe20dcaee1c3444094ec2296de5d5bc03f582140e1c344404cb0ee0edf5d5bc08d0f0e51e0c344405fab4e18de5d5bc0f3dab639dfc34440dc87179fdd5d5bc01064f327e0c3444095658863dd5d5bc0f9c500e4dfc344400c570740dc5d5bc063e64c24e2c34440
  bbox:
  - -109.4667394
  - 41.5302498
  - -109.466568
  - 41.5303935
publishable: false
held_reason: 'below judge pass bar (mean 2.1, verdict HELD); ships with quality noted,
  iteration continues; provisional: nomination not digitized, Mapillary 0, elevation
  inferred'
---

# 100009187 - Morris House

Bespoke sculpt.py, no arguments, final = stage 5 exactly (clean standalone, no args). rounds/stage-1/2/3/5.gltf,
candidate = stage 5 (hash-identical to rounds/stage-5.gltf), render.png photo viewpoint. No generator/textures.
Index/county README/JUDGE not touched.

## Evidence

NPS Text/Photos NOT digitized. Substitute labelled: Rocket Miner + Alliance for Historic Wyoming: built 1888/late-1880s Edward Morris, best-preserved Victorian in Green River, former Purple House lilac/pink, listed 2023-07-27. No photo viewed; roof/openings/porch INFERRED Victorian from notched 121m2 footprint; Overture height 4.6 understates.

## Match decision / footprintProblem

e996d234 v2 point-in, 121m2 at address; identity strong, form provisional. footprintProblem: no digitized nomination; anchor unverified.
Chosen GERS: e996d234-e022-47c2-b5ed-3ef4ba43e383 v2.

## Stages

1 massing in footprint; 2 openings/features; 3 materials/refinement (=candidate).

## Palette / heights

Wall lilac [0.68, 0.55, 0.80, 1] roof/glazing [0.24, 0.23, 0.30, 1] accent pink [0.85, 0.52, 0.66, 1] texture clapboard;
eave 6.2m total 9.0m (documented where stated, else photo estimate).

## Gaps / unmodelled

Elevation detail inferred; lilac/pink may not be current. Anchor unverified, never NRHP point.

## Stage 5 fix round (HELD stage3 mean 1.90, PENDING-REJUDGE)

Judge largest discrepancy: entire elevation invented, no photographic/
nomination evidence. Better evidence sought 2026-12-30: Mapillary panorama
search at the address returned 0 images (cached
100009187-mapillary.json in NPS cache; no imagery, no attribution owed);
Alliance for Historic Wyoming substitute reports (2023/2024) confirm 1888
Edward Morris, best-preserved Victorian, former lilac/pink 'Fairy/Purple
House', stained glass, siding milled to match original, 22 windows/3 doors
repaired, concrete steps repaired, south-facing facade — but no usable
elevation photo was obtained, so identity/form certainty is NOT raised:
inferred/provisional flags remain explicit. Fixes within that limit: lilac
put on the walls (saturated, wall texture carries colour) with pink accent
band/door and dark glazing (was grey walls/pink windows); massing follows the
notched footprint exactly (main block + narrower rear wing); invented
full-width porch, columns, railing, dormer and chimney removed as
unevidenced complexity; documented concrete entry steps kept; regular
two-story window rhythm, one pink stained-glass light (documented feature,
inferred location); heights lowered to eave 5.8/total 8.4 m, still inferred
and unreconciled with Overture 4.6 m. Regression/detail check: openings
regular, silhouette plain hip/gable, no signage. footprintProblem:
unsure-match (no digitized nomination; anchor unverified). Gaps: roof form,
porch, openings, current colour all unverified pending nomination/SHPO/dated
photo.

## Judge reviews

# 100009187 — Morris House — Stage 3 Judge Review

Independent judge: this review was written by a separate critical judge who did not sculpt this model, scoring stage 3 unchanged against the cached nomination Section 7 text and photos (or labelled substitute evidence where noted). `candidate.gltf` was verified byte-identical to `rounds/stage-3.gltf` (md5 match) before scoring. Ship-everything / honest-quality rules apply: a HELD verdict records quality, it does not withhold the model.

## Evidence summary

NPS Text and Photos PDFs are both not digitized in cache; substitute evidence is labelled as such in the README (Rocket Miner + Alliance for Historic Wyoming: built 1888/late-1880s for Edward Morris, described as Green River's best-preserved Victorian, formerly the lilac/pink 'Purple House', listed 2023-07-27). No nomination photo was viewed by the sculptor or is available to this judge. Roof form, openings, porch and dormer are inferred generic Victorian from the notched 121 m2 footprint at 6 West 2nd North St.; identity at the address is plausible, form is unverified.

Identity flag: provisional

footprintProblem: unsure-match

## Scores

| Category | Score |
|---|---|
| Massing | 2.0 |
| Openings | 1.5 |
| Features | 1.5 |
| Materials | 2.0 |
| Footprint | 2.5 |
| Mean | 1.90 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 1.90 is below the 3.5 pass bar; categories below 3 and/or footprint fit below 3 are noted in the table above (pass bar requires mean >= 3.5, no category < 3, footprint >= 3).

## Largest discrepancy

The entire elevation is invented: a generic two-story Victorian box with hip/gable roof, full-width porch, central dormer and chimney for which there is no photographic or nomination evidence — an inferred form cannot pass, however tidy it renders.

## Other discrepancies

- Walls render grey, not the lilac/pink of the substitute evidence; pink is confined to windows/door, inverting the documented colour scheme (and current colour is itself unconfirmed).
- Porch columns, railing, steps, dormer and window rhythm are stock Victorian dressing with no source; the notched footprint's actual bay/wing arrangement is not expressed.
- Heights (eave 6.2 m, total 9.0 m) contradict the Overture height of 4.6 m with no evidence either way; anchor is unverified.

## Fixes

1. Obtain real evidence before any pass: digitized nomination when available, Wyoming SHPO file, or dated photographs of 6 West 2nd North St.; label every inferred element until then.
2. Re-sculpt massing/openings/porch from that evidence, expressing the notched plan's actual wings and bays.
3. Confirm current wall colour from a dated photo; if lilac/pink survives, put it on the walls, not the glazing.
4. Verify footprint identity and anchor on the ground/aerial before raising the footprint score.

## Re-judge (stage 5)

Independent critical re-judge (not the sculptor/fixer), scoring stage 5 unchanged against the labelled substitute evidence only; NPS Text/Photos remain not digitized and cached Mapillary search returned 0 images. Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (md5 ad4231d1578bec878b22136fbbe71738).

Identity flag: provisional — address/footprint identity plausible, elevation form inferred with no nomination or photographic evidence.

footprintProblem: unsure-match

| Category | Score |
|---|---|
| Massing | 2.0 |
| Openings | 2.0 |
| Features | 1.5 |
| Materials | 2.5 |
| Footprint | 2.5 |
| Mean | 2.10 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 2.10 < 3.5, categories below 3, footprint 2.5 <3 (bar: mean ≥3.5, no category <3, footprint ≥3). An inferred/provisional form must not pass on tidy component appearance.

## Largest remaining discrepancy

The entire elevation remains invented: hip/gable roof forms, two-story window rhythm, door/stained-glass placement and lilac/pink scheme have no photographic or nomination confirmation, heights (eave 5.8 m/total 8.4 m) remain unreconciled with Overture 4.6 m, and the anchor is unverified. Removing invented detail makes the model more honest, not more evidenced.

Improved/regressed vs stage 3 (1.90 → 2.10, improved in honesty/colour, no regression): lilac walls with pink accent/dark glazing — corrects the inverted grey-wall/pink-window scheme, though current colour is still unconfirmed; removal of invented porch/columns/railing/dormer/chimney — genuine de-invention, credited under openings/materials rather than features; notched-footprint main block + rear wing — better plan fidelity, front render still reads as a plain symmetric box; documented concrete steps and one stained-glass light — steps kept, stained-glass location admittedly inferred; evidence search (Mapillary 0 images, substitute reports) — properly labelled, certainty correctly not raised. Note sculpt.py SPEC note still says eave 6.2/total 9.0 m while constants/README say 5.8/8.4 m — stale metadata to fix.

Regression/detail check: openings regular, silhouette plain with no invented dormer/chimney/signage — appropriate for unevidenced form; no complexity added without evidence.

Next fixes if HELD: (1) obtain real evidence — digitized nomination, Wyoming SHPO file, or dated photographs of 6 West 2nd North St. — before any pass; (2) re-sculpt roof/porch/openings/colour from that evidence; (3) verify footprint identity, anchor and heights against aerial/ground evidence; (4) correct the stale 6.2/9.0 m SPEC note in sculpt.py.
