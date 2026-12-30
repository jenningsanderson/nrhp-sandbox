---
nrhp_ref: 76002242
name: Governor's Mansion
state: nevada
county: carson_city
city: Carson City
address: 606 Mountain St.
gers_id: 923cd61c-f871-4c00-9ef6-52dee2413b90
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.77348286666667
lat: 39.167769299999996
eave_height_m: 8.6
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76002242.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76002242.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76002242
anchor:
  lon: -119.77348286666667
  lat: 39.167769299999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005a7cafc67ef15dc00f7b46c77a95434030fd01c57ef15dc09744acb47b95434052c7743282f15dc0507e41c17b9543405ee85b3082f15dc02bd0381e7d954340453ef90585f15dc0ba8a20297d95434069b8b71185f15dc0edb60bcd75954340949ff94182f15dc0f3bbfac275954340d560753f82f15dc04cb90c49779543405a7cafc67ef15dc0ffbfa03b77954340fb5c6dc57ef15dc08d8ef51e7895434067e8e96d7df15dc07b511619789543407e2ab8697df15dc0fd3d67c17a9543405a7cafc67ef15dc00f7b46c77a954340
  bbox:
  - -119.7737469
  - 39.1676563
  - -119.7732796
  - 39.1678821
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76002242 — Governor's Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf` (stage 4 = judge gate on stage 3);
stage-5 = candidate, pending independent re-judge.

## Evidence

Governor's Mansion, 606 Mountain (1908-09, Ferris; restored 1967-68). NPS Text Section 7 + Photos pp.1-3 viewed (head-on W view, i.e. E front). 16-room two-story white frame neo-Classical/Georgian rectangle, massive Jeffersonian portico E with full pediment on six Ionic columns grouped in 3s at corners, smaller Ionic columns support upper/lower galleries wrapping front (E), south and rear, stone base/full basement, slate low-pitch roof, wide classical eaves, corner Ionic pilasters, stone fireplace rear W. Carriage house/bungalow/garage separate, NOT modelled.

## Match decision

Assumptive flagged: top score 27.2, dist 12.8 m (<=25 m), margin only 2.4 over overlapping ML polygon 6ff6471f (573 m2, S) - duplicate/overlap flag; chosen 712 m2 polygon covers mansion+galleries. Anchor unverified.
Anchor = footprint ring vertex-mean (-119.77348286666667, 39.167769299999996),
never the NRHP point [-119.773134847, 39.167705942000055]. Footprint 711.5 m2,
dist 12.8 m, score 27.2, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 13.4 m. Eave 8.6 m, portico pediment total 13.4 m from photo (two stories + galleries + pediment); Overture 4.26 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix (judge largest discrepancy first)

Solid gallery slabs replaced by perimeter wrap-gallery decks (lower/upper/roof) fixing roof warp; six Ionic portico columns thickened/grouped in 3s with bases/capitals + entablature/pediment; lower/west/east gallery railings added. Overlapping-footprint/anchor flag unchanged.
Regression check: openings kept regular/paired with no new overlapping or
irregular bays; silhouette details checked against Section 7/photos in
JUDGE.md (chimneys/dormers/tower/porch as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and package rebuilt. Verdict remains
HELD pending independent re-judge; no score claimed here.

## Judge reviews

# Judge review — 76002242 Governor's Mansion

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/3/3/4/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Massive Jeffersonian portico/galleries do not read: roof plane is warped/overhanging, six Ionic columns grouped in 3s and wrap galleries/railings are thin/absent.
footprintProblem: too-big

## Assessment
White two-story neo-Classical rectangle, slate low roof and stone base palette correct; chosen 712 m2 ML polygon overlaps neighbour, margin 2.4, anchor unverified.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Rebuild portico pediment on grouped Ionic columns, add upper/lower wrap galleries with railings, fix roof warp, resolve overlapping footprint/anchor.

## Independent re-judge (stage-5) — 2026-12-30

Independent re-judge (did not sculpt, judge, or fix this model). Compared
rounds/stage-5.gltf render (pipeline/render_gltf_png.py; candidate.gltf
verified byte-identical to stage-5, stage-5 differs from stage-3) against
nomination photos and Section 7 evidence in cache-tranche2-2 and README
match data. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no
category<3, footprint>=3.

Re-Judge scores: 3/3/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Grouped Ionic portico columns and wrap galleries added, but pediment merges into oversize low hip/slate roof and gallery railings remain thin; 712 m2 ML footprint overlaps neighbour (margin 2.4), anchor unverified.
footprintProblem: too-big

Assessment: White two-story neo-Classical rectangle, stone base, portico and upper/lower galleries read against photo.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
