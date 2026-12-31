---
nrhp_ref: 100009944
name: Leroy and Carrie Christensen House
state: nevada
county: clark
city: Las Vegas
address: 500 W. Van Buren Street
gers_id: b57b48ae-0efb-4216-8581-f68dcb59853e
overture_version: 2
status: finished
held_reason: null
lon: -115.14866876666667
lat: 36.187288716666664
eave_height_m: 5.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009944.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009944.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009944
  substitute_source_1: https://lasvegas.primegov.com/meeting/attachment/69854.pdf?name=Final
    Christensen House NRHP Nomination
  substitute_source_2: https://dcnr.nv.gov/news/historic-westside-house-listed-in-the-national-register-of-historic-places
anchor:
  lon: -115.14866876666667
  lat: 36.187288716666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000aa79330f85c95cc097d17e5afb17424075c295fd84c95cc0e1bdfe7ff717424028428fbd83c95cc0c376418ef71742407b40eac083c95cc0ecdb4944f817424005583f9182c95cc03ad5b551f8174240e710829f82c95cc05c430477fb174240aa79330f85c95cc097d17e5afb174240
  bbox:
  - -115.1487463
  - 36.1872406
  - -115.1485942
  - 36.1873616
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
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

# 100009944 — Leroy and Carrie Christensen House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Leroy and Carrie Christensen House (1938), 500 W Van Buren St. NPS Text/Photos PDFs not yet digitized (placeholder PDFs in cache); substitute source: City of Las Vegas nomination form summary + Nevada SHPO release (URLs in README) and Mapillary panorama search (no coverage within 300 m). Two-story French Eclectic wood-frame, concrete foundation/basement, steep cross-gabled roof, front gable extension on western portion of south facade making modest L, rock-face concrete block/stone/stucco walls, distinctive round stone-rubble tower on south facade near entrance with conical roof, substantial stone chimney. Labelled substitute-source, NOT photo-reviewed from NPS photos.

## Match decision

ACCEPT top: score 120.0, point-in-footprint + polygon overlap, 159 m2, margin 90.6. Footprint 13.4x13.0 m fits two-story L house.
Anchor = footprint ring vertex-mean (-115.14866876666667, 36.187288716666664),
never the NRHP point [-115.14867642921911, 36.18725475716707]. Footprint 159.0 m2,
dist 0.0 m, score 120.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.6 m, total 8.4 m. Eave 5.6 m (two stories), ridge/tower cone 8.4 m from style/photo proportion in substitute sources; Overture height 4.72 m rejected as ML underestimate for steep roof.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

## Judge reviews

# Judge review — 100009944 Leroy and Carrie Christensen House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3.5/3.5/4.5 = 3.60
Verdict: PASS
Largest discrepancy: Substitute-source only (NPS not digitized, no Mapillary): round stone tower/conical roof present but openings, stone/stucco mix and front L gable are inferred, not photo-verified.
footprintProblem: none

## Assessment
Two-story French Eclectic cross-gable, tower near entrance, substantial chimney and point-in 159 m2 footprint match substitute summary.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Obtain photos when digitized and re-judge openings/materials; until then keep substitute-source label in README/index.
