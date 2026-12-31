---
nrhp_ref: 85002407
name: Leport-Toupin House
state: nevada
county: carson_city
city: Carson City
address: 503 E. Telegraph St.
gers_id: 5d7881d7-95ca-4db4-b23d-a42064e8bcc0
overture_version: 4
status: finished
held_reason: null
lon: -119.76258949999999
lat: 39.1660596
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002407.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002407.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002407
anchor:
  lon: -119.76258949999999
  lat: 39.1660596
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f61acc70cdf05dc0f525c055439543406083cf20cff05dc0fb2aaf4b43954340fb479517cff05dc0df09078c3f95434091df9167cdf05dc0da0418963f954340f61acc70cdf05dc0f525c05543954340
  bbox:
  - -119.7626421
  - 39.1660018
  - -119.7625369
  - 39.1661174
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002407 — Leport-Toupin House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Leport-Toupin House, 503 E Telegraph (1879). NPS Text Section 7 + Photos viewed. Second Empire symmetrical two-story frame, oriented N, rubble/coursed sandstone foundation, mansard roof red cedar shingles, hipped-roof dormers, narrow shiplap painted yellow, cornerboards/board cornice, 1/1 double-hung board surrounds, first-story deeply projecting window cornices, central N entrance splayed reveal, sidelights/transom, open 6x12 ft hipped porch square posts panelled bases. Rear solarium 1907 + rear classroom building non-contributing, NOT modelled.

## Match decision

Assumptive flagged: top score 26.8, dist 13.2 m (<=25 m), margin 4.9 over 8f571e37 S (rear classroom/solarium mass, rejected); chosen N footprint 113 m2 at Telegraph frontage. Anchor unverified.
Anchor = footprint ring vertex-mean (-119.76258949999999, 39.1660596),
never the NRHP point [-119.76264768399994, 39.16588311400005]. Footprint 113.1 m2,
dist 13.2 m, score 26.8, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.6 m. Eave 6.4 m / mansard total 9.6 m photo proportion; Overture 4.59 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 85002407 Leport-Toupin House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3.5/3.5/4/3 = 3.50
Verdict: PASS
Largest discrepancy: Mansard/dormers read well but central N porch with splayed reveal/sidelights is weak and yellow shiplap/red shingle contrast is stronger than photo.
footprintProblem: assumptive

## Assessment
Second Empire two-story frame, mansard hipped dormers, projecting window cornices and palette broadly correct; ML footprint 113 m2, margin 4.9.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Build 6x12 ft hipped porch/square posts, tone palette, verify N footprint vs rear classroom mass.
