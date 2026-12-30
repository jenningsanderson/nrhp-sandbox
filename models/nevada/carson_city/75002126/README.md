---
nrhp_ref: 75002126
name: Nevada State Capitol
state: nevada
county: carson_city
city: Carson City
address: 101 N. Carson St.
gers_id: 00d333ca-e5c0-4c7f-b08e-e1af62df1ef0
overture_version: 1
status: finished
held_reason: null
lon: -119.76614906666667
lat: 39.163903041666664
eave_height_m: 12.0
total_height_m: 36.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75002126.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75002126.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75002126
anchor:
  lon: -119.76614906666667
  lat: 39.163903041666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000020031ebd06f15dc04b9f0c44059543405a547a5c0af15dc0c81c1549059543404212ac600af15dc00d10165ffe94434024c852350bf15dc0a2cfec5ffe9443400c8684390bf15dc058daf346f79443400ca029850af15dc0c31a1d46f7944340f55d5b890af15dc02c2cb81ff094434002bc60cb06f15dc0afaeaf1af09443401afe2ec706f15dc0757dd580f79443400391eae005f15dc0e1bdfe7ff7944340e53224dd05f15dc0f571231bfe9443403e61e4c006f15dc01ff1d01cfe94434020031ebd06f15dc04b9f0c4405954340
  bbox:
  - -119.7663101
  - 39.1635774
  - -119.7659829
  - 39.1642238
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
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75002126 — Nevada State Capitol

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Nevada State Capitol (1871, ext. 1906 E, 1913 N/S). NPS Text Section 7 + Photos pp.1-3 viewed (west entrance). Two-story Grecian-cross plan 148x98 ft orig., native sandstone, rusticated quoins, classical portico with fluted Doric colonnade + pediment west, dominant entablature/cornice on corbels, roof balustrade, eight-sided windowed cupola 30 ft dia. and 120 ft above ground with dome + flagpole pinnacle, double-arched sash, light earthen-brown stone / antique-white trim.

## Match decision

Top candidate, score 115, point-in-footprint, name-sim 1.00 'Nevada State Capitol'; margin 98. Accepted.
Anchor = footprint ring vertex-mean (-119.76614906666667, 39.163903041666664),
never the NRHP point [-119.76603867399996, 39.16382057800007]. Footprint 1597.1 m2,
dist 0.0 m, score 115.0, sources ['OpenStreetMap'],
name 'Nevada State Capitol'. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 12.0 m, total 36.6 m. Eave 12 m two tall stories from photo; total 36.6 m = nomination cupola 120 ft (Overture height 34 m close).
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 75002126 Nevada State Capitol

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3.5/3.5/4/5 = 3.90
Verdict: PASS
Largest discrepancy: Cupola is a pointed pyramid on a small drum rather than the documented eight-sided windowed cupola with dome, and the west Doric portico/pediment and roof balustrade are simplified.
footprintProblem: none

## Assessment
Grecian-cross two-story sandstone massing, arched sash rhythm, entablature and 36.6 m cupola height read against the west-entrance photo; point-in-footprint named match 1597 m2.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Optional: round/octagonalize cupola with windowed drum and dome, strengthen portico columns/pediment and balustrade.
