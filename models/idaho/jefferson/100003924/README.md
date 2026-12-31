---
nrhp_ref: '100003924'
name: Ririe Community Hall
state: idaho
county: jefferson
city: Ririe
address: 455 Main St.
gers_id: e55a004c-9da5-4dd6-b568-7a105fb80a13
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.773953213
lat: 43.630876131
eave_height_m: 6.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003924.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003924.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003924
sculpt: sculpt.py
anchor:
  lon: -111.773953213
  lat: 43.630876131
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000503f034587f15bc0c94f4fc4c7d0454030a41efd8af15bc029869ad7c7d0454000378b178bf15bc0870f913fbdd04540e9afa1e58af15bc0f34fba3ebdd0454048cfe3e68af15bc07c4d6ac3bcd0454066ba7c908af15bc052cebcc1bcd0454024f900938af15bc0ff8de2c1bbd045408524b37a87f15bc05e961bb1bbd04540d306167687f15bc040a54a94bdd04540d981ceff86f15bc08166c691bdd045409dc541f886f15bc056ad9685c0d0454003322a5f86f15bc003af3b82c0d04540bb54b65986f15bc0fc896fcdc2d04540cd60e70187f15bc04f88cad0c2d04540c744eff986f15bc047776bf4c5d04540025da04987f15bc071f618f6c5d04540503f034587f15bc0c94f4fc4c7d04540
  bbox:
  - -111.7741145
  - 43.6307279
  - -111.7738251
  - 43.6310987
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003924 — Ririe Community Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive nearest, no nomination photos digitized. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1933-35 Rustic log community hall/gymnasium, one-story side-gabled roughly rectangular, central gym 90x60ft ridge 27ft, north and south wings 20x40ft ridge 23ft (stage/music room), sandstone foundation 3ft above grade, horizontal peeled pine logs saddle-notched, vertical/scalloped pine siding in gable ends, exposed rafter tails, east facade symmetrical with prominent sandstone projecting entry bay, double wood doors with small square windows, open gable roof over entry, sign/date above (lettering not modelled), twin 1/1 double-hung windows each side of entry and on wings, west twin windows flanking centered exterior stone fireplace chimney, 1985 utility addition west of north wing. Photos PDF is placeholder PNG (not digitized); Section 7 text read in full.

## Match decision

Chosen e55a004c 803.0m2 true dist 17.7m south, assumptive <=25m flagged, 23x41m outline matching gym+wings N-S with east entry projection; no competing large candidate (next 234m2 NW). Original polygon-overlap score/distM not trusted (offset bug); true distance recomputed.
Chosen GERS `e55a004c-9da5-4dd6-b568-7a105fb80a13` v2, true dist 17.7 m, area 803.0 m², Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.773953213, 43.630876131), never the NRHP point.
Note: idaho-matches.json score/distM have a known systematic offset bug and were
not trusted; distances above are recomputed from candidate outline vs NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.3×41.0 m u/v bounds (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/crosses only as documented; lettering not modelled.

Heights eave 6.2 m / total 8.2 m from nomination form, stated dimensions and
photo proportion. Palette wall [0.55, 0.42, 0.3, 1], roof [0.34, 0.31, 0.29, 1], accent [0.72, 0.66, 0.55, 1], texture clapboard.
Gaps: unseen elevations follow documented rhythm; merged/assumptive portions flagged
in held_reason and match decision. Mapillary not used — NPS text/photos sufficient
(or, where photos not digitized, text dimensions used and flagged).

Stage-5 fix (2026-12-30): side-gabled roofs per text - gym 90x60 ft ridge 27 ft with ridge parallel to east facade and clear N/S gable triangles, wings 20x40 ft ridge 23 ft gabled; sandstone projecting entry, log-course bands, symmetrical twin windows. Text-only evidence (photos not digitized) and assumptive 17.7 m match caps remain. `rounds/stage-5.gltf` = candidate; sculpt.py verified run. Awaiting re-judge; no scores claimed.

Stage-6 fix (2026-12-30): roof/entry overhangs thinned (no heavy slabs), thin sign panel; peeled-pine tone + frequent log-course shadow lines on gym/wings; plain 1/1 sash. Text-only evidence + assumptive-match caps remain. `rounds/stage-6.gltf` = candidate; sculpt.py verified run; render-checked for window regularity/silhouette/orientation. Awaiting re-judge; no scores claimed.

## Judge reviews

# Judge — 100003924 Ririe Community Hall (jefferson, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-4 (Ririe 100003924 photos not digitized, text only), plus corrected-candidates.json true distances. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color. Window regularity and silhouette details checked explicitly.

Scores: 3/3/2/3/3 = 2.8
Verdict: HELD
Largest discrepancy: Text-only evidence (photos not digitized) and roofs read hipped rather than side-gabled gym/wings; log/sandstone entry identity is weak; assumptive 17.7 m match
footprintProblem: unsure-match

Section 7: side-gabled log hall, 90x60 ft gym ridge 27 ft, N/S wings, symmetrical east facade with projecting sandstone entry, west stone chimney. Model (803.0 m2) has gym/wings/entry/chimney massing but silhouette and materials (clapboard texture for logs) fall short. Re-judge against photos when digitized.

## Independent re-judge (stage-5, 2026-12-30)

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: text-only: side-gabled gym/wings at documented ridge heights, sandstone entry, log bands, twin windows and west chimney improved vs stage-3, but roof/entry slabs are heavy, 1/1 sash carry X mullions and log texture reads clapboard-brown
footprintProblem: unsure-match — assumptive 17.7 m, but 23x41 m outline shape matches gym+wings+east entry projection; text-only evidence (photos not digitized)

## Independent re-judge (stage-6, 2026-12-30)

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: text-only: side-gabled gym/wings at documented ridge heights, sandstone east entry, log-course bands, twin windows and west chimney, thinner overhangs and plain sash with no regression; roof mass still heavy and orientation/details cannot be photo-verified
footprintProblem: unsure-match — assumptive 17.7 m, but 23x41 m outline shape matches gym+wings+east entry projection; text-only evidence (photos not digitized)
