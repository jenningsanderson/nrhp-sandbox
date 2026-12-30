---
nrhp_ref: 91001652
name: Hunt, Parley, House
state: nevada
county: clark
city: Bunkerville
address: Canal St. near jct. with Virgin St.
gers_id: 7aa789e1-8609-48e5-a459-41a059bc332a
overture_version: 4
status: finished
held_reason: null
lon: -114.117263925
lat: 36.775446325000004
eave_height_m: 3.3
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001652.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001652.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001652
anchor:
  lon: -114.117263925
  lat: 36.775446325000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f9c6c67281875cc072d1da7e4363424076583c5082875cc01aa6b6d44163424035f91c0e81875cc0033c0e284063424083c7123180875cc0c7a75bd141634240f9c6c67281875cc072d1da7e43634240
  bbox:
  - -114.1173287
  - 36.7753954
  - -114.1171992
  - 36.7754973
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 808a2be1-2c0c-4130-9719-e91c2f1bf4d4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001652 — Hunt, Parley, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Hunt, Parley, House (1907, Bunkerville). NPS Text Section 7 + Photos 1-2 viewed: L-shaped uncoursed rubble stone, 1.5 stories, crossed gable roof, shingled gable ends flaring at base with rake moldings, window centred in each of three gable ends, composition roof, modern aluminum windows, inside corner infilled frame addition, two chimneys (fireplace + stove). Non-contributing small dwelling east not modelled.

## Match decision

ACCEPT top: score 120.0, point-in + polygon overlap, 65.4 m2, margin 71.2. Small footprint = main stone house only.
Anchor = footprint ring vertex-mean (-114.117263925, 36.775446325000004),
never the NRHP point [-114.11727214520435, 36.77546532847207]. Footprint 65.4 m2,
dist 0.0 m, score 120.0, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.3 m, total 6.0 m. Eave 3.3 m, cross-gable ridge 6.0 m from photos (1.5 story, steep gables); Overture height 2.70 m rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

## Judge reviews

# Judge review — 91001652 Hunt, Parley, House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3/3.5/4.5 = 3.50
Verdict: PASS
Largest discrepancy: Cross-gable stone house steepness exaggerated and shingled gable flare/rake, gable windows and infilled inside corner simplified.
footprintProblem: none

## Assessment
1.5-story L rubble stone, crossed gables, two chimneys and point-in 65 m2 main-house footprint correct.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Tone roof pitch, add shingled gable ends/flare and centred gable windows.
