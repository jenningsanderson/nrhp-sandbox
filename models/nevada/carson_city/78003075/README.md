---
nrhp_ref: 78003075
name: Meder, Lew M., House
state: nevada
county: carson_city
city: Carson City
address: 308 N. Nevada St.
gers_id: f6e152e8-bac2-41b0-bcfa-0159b2edac2b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.76890948
lat: 39.16540247
eave_height_m: 4.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003075.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003075.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003075
anchor:
  lon: -119.76890948
  lat: 39.16540247
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003de9e9c836f15dc0fb46cf882d9543400dd5def137f15dc024c67c8a2d954340cc1363f437f15dc09d92bdef299543407a97416b34f15dc02015b5ea29954340b037d66a34f15dc09745178a2a954340b581e09634f15dc09745178a2a95434021c2099634f15dc0ae2589ca2b95434085e39e5335f15dc043e55fcb2b95434026c45c5235f15dc09b6ca8bd2d9543403de9e9c836f15dc0c5eb55bf2d9543403de9e9c836f15dc0fb46cf882d954340
  bbox:
  - -119.7690402
  - 39.1653417
  - -119.7688243
  - 39.1654586
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003075 — Meder, Lew M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf` (stage 4 = judge gate on stage 3);
stage-5 = candidate, pending independent re-judge.

## Evidence

Lew M. Meder House, 308 N Nevada. NPS Text Section 7 + Photos viewed. Irregular plan, major axis E-W, front entry E, overall 60x28 ft, square bay S wall, similar bay E front, ashlar foundation, wood frame shiplap, false wood quoins, cornice frieze/double brackets/dentils, 2/2 double-hung, door transom + two round-headed fixed panels, hipped roof over centre, gabled over entry, shed roof + false front over rear (W) addition.

## Match decision

Top score 39.3 (>=34), dist 0.7 m, margin 4.4 over adjacent 15a6a2d6 to N (duplicate-adjacent flag). Accepted assumptive-adjacent.
Anchor = footprint ring vertex-mean (-119.76890948, 39.16540247),
never the NRHP point [-119.76888058199995, 39.165464788000065]. Footprint 201.4 m2,
dist 0.7 m, score 39.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.8 m, total 7.4 m. Eave 4.8 m / ridge 7.4 m 1.5-story photo proportion; Overture 4.58 m ML close to eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix (judge largest discrepancy first)

S/E bay cornices, brackets + dentil row, false-quoin blocks on bays, S bay sill; hipped-centre / gabled-entry (narrowed to entry) / shed-rear roofs separated, rear false front added. Adjacent-footprint flag unchanged.
Regression check: openings kept regular/paired with no new overlapping or
irregular bays; silhouette details checked against Section 7/photos in
JUDGE.md (chimneys/dormers/tower/porch as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and package rebuilt. Verdict remains
HELD pending independent re-judge; no score claimed here.

## Judge reviews

# Judge review — 78003075 Meder, Lew M., House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: Square S/E bays lack the ornate bracketed/dentilled bay detail in photo, and hipped-centre/gabled-entry/shed-rear roof breaks are smoothed.
footprintProblem: assumptive

## Assessment
Irregular E-W frame house, shiplap palette, bay/porch positions and 60x28 ft scale broadly present; adjacent duplicate footprint flag.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Model bay cornices/brackets/dentils and false quoins, separate roof forms, check adjacent footprint is not part of house.

## Independent re-judge (stage-5) — 2026-12-30

Independent re-judge (did not sculpt, judge, or fix this model). Compared
rounds/stage-5.gltf render (pipeline/render_gltf_png.py; candidate.gltf
verified byte-identical to stage-5, stage-5 differs from stage-3) against
nomination photos and Section 7 evidence in cache-tranche2-2 and README
match data. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no
category<3, footprint>=3.

Re-Judge scores: 3/3/3.5/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Bay cornices/brackets/dentils added, but false quoins read as oversized stacked boxes, bay glazing as black slabs vs ornate photo bay, and hipped/gabled/shed roof breaks remain smoothed; adjacent duplicate footprint flag stands.
footprintProblem: assumptive

Assessment: Irregular E-W frame house, S/E square bays, shiplap palette and 60x28 ft scale broadly present.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
