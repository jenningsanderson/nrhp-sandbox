---
nrhp_ref: 02000819
name: LDS Moapa Stake Office Building
state: nevada
county: clark
city: Overton
address: 161 W. Virginia St.
gers_id: 10d92500-4a2e-4844-9803-7691292213e4
overture_version: 2
status: finished
held_reason: null
lon: -114.444352925
lat: 36.54031165
eave_height_m: 3.4
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000819.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000819.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000819
anchor:
  lon: -114.444352925
  lat: 36.54031165
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000003999d456f9c5cc097bbe01d2a4542403dd92846719c5cc0a9f8bf232a454240c6771849719c5cc03faa61bf27454240c1d721486f9c5cc02d6d82b92745424003999d456f9c5cc097bbe01d2a454240
  bbox:
  - -114.4444144
  - 36.5402748
  - -114.4442915
  - 36.5403485
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 808a2be1-2c0c-4130-9719-e91c2f1bf4d4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000819 — LDS Moapa Stake Office Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

LDS Moapa Stake Office Building / Virmoa Maternity Hospital (1917-19). NPS Text Section 7 + Photos 1-3 viewed: rectangular symmetrical 36x24 ft, cobble/cement foundation, low-pitched side-gabled composition-shingle roof, gable ends rise above roofline as shallow capped parapets, chimneys centred on each gable wall, split-face cement block painted white, front facade four 1/1 double-hung windows two each side of entry with sidelights/transom, east/west elevations two windows either side of chimney, rear three windows + back door.

## Match decision

ACCEPT top: score 90.0, point-in-footprint, 88.7 m2 (11x8 m) converges with documented 36x24 ft; margin 66.3 over next. Name in Overture is the current Daughters of Utah Pioneers Museum use.
Anchor = footprint ring vertex-mean (-114.444352925, 36.54031165),
never the NRHP point [-114.44439219099996, 36.54029974400004]. Footprint 88.7 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Muddy River Camp Daughters of Utah Pioneers Museum'. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.4 m, total 4.6 m. Eave 3.4 m, parapet/chimney top 4.6 m from photo proportion (one story, gable parapets); Overture height 3.23 m consistent.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

## Judge reviews

# Judge review — 02000819 LDS Moapa Stake Office Building

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3.5/3.5/4/5 = 3.90
Verdict: PASS
Largest discrepancy: Gable parapets/chimneys present but split-face block texture and sidelight/transom entry simplified; roof overhang heavier than photo.
footprintProblem: none

## Assessment
36x24 ft white block rectangle, low side gable, four front windows flanking entry and point-in 88.7 m2 footprint converge.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Optional: lighten eaves, detail block courses and entry sidelights/transom.
