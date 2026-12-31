---
nrhp_ref: 93000682
name: Olcovich--Meyers House
state: nevada
county: carson_city
city: Carson City
address: 214 W. King St.
gers_id: 11d56921-1d01-45cb-b01f-811288ac13ae
overture_version: 2
status: finished
held_reason: null
lon: -119.76848869999999
lat: 39.1641258
eave_height_m: 4.7
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000682.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000682.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000682
anchor:
  lon: -119.76848869999999
  lat: 39.1641258
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000036d5496c2df15dc051bea0850495434006a799492ff15dc063fb7f8b04954340c4e51d4c2ff15dc0e1c677730295434076e9150530f15dc00b462575029543405ea7470930f15dc0dd9fe63fff944340ddd1ff722df15dc0a1e35938ff94434036d5496c2df15dc051bea08504954340
  bbox:
  - -119.7685569
  - 39.1640387
  - -119.7683974
  - 39.1642012
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000682 — Olcovich--Meyers House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Olcovich-Meyers House, 214 W King (1874-75, Victorian details c.1886). NPS Text Section 7 + Photos viewed. 1.5-story wood frame T-shape faces S, rear brick addition 1948, intersecting gable roof, stone/scored concrete foundation, elaborately ornamented front porch spiral columns/spooled frieze/brackets/balustrade above, bay windows panels+brackets under roofs, delicate bargeboard front/side gables, segmental-arch double-hung (bay straight lintels), panelled front door textured glass. Carriage house NW separate, NOT modelled.

## Match decision

Top score 90, point-in-footprint, margin 60.1. Accepted; footprint 218 m2.
Anchor = footprint ring vertex-mean (-119.76848869999999, 39.1641258),
never the NRHP point [-119.76848075199996, 39.16412291100005]. Footprint 218.3 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.7 m, total 7.8 m. Eave 4.7 m / ridge 7.8 m 1.5-story intersecting gables photo proportion; Overture 5.63 m ML between.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 93000682 Olcovich--Meyers House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/4.5 = 3.70
Verdict: PASS
Largest discrepancy: Ornate porch spiral columns/spooled frieze/balustrade and bay panel brackets simplified; rear brick addition not distinct.
footprintProblem: none

## Assessment
1.5-story T frame, intersecting gables, front porch/bays and point-in 218 m2 footprint read vs S elevation photo.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Optional: detail porch frieze/balustrade, bargeboard and bay brackets; distinguish 1948 rear brick addition.
