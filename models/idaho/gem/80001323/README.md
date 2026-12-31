---
nrhp_ref: '80001323'
name: Catholic Church of the Sacred Heart
state: idaho
county: gem
city: Emmett
address: 1st St. at Hayes Ave.
gers_id: a40fd006-b0a9-48e0-8e65-fd2b32dc69ec
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.498330875
lat: 43.874310125
eave_height_m: 5.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001323.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001323.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001323
sculpt: sculpt.py
anchor:
  lon: -116.498330875
  lat: 43.874310125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000009529e620e81f5dc0f70489edeeef45407de71725e81f5dc0df8b2fdae3ef4540390b7bdae11f5dc00e10ccd1e3ef4540514d49d6e11f5dc05a1135d1e7ef45400e10ccd1e31f5dc05a1135d1e7ef454026529acde31f5dc04cfbe6feeaef45406150a6d1e41f5dc04cfbe6feeaef45406150a6d1e41f5dc0f70489edeeef45409529e620e81f5dc0f70489edeeef4540
  bbox:
  - -116.498544
  - 43.87414
  - -116.498159
  - 43.874479
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001323 — Catholic Church of the Sacred Heart

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; merged footprint (church+extension+parish hall), historic portion approximated within outline. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1928 Mission Revival stucco church (Tourtellotte & Hummel), front-gabled nave 35x50ft, baroque-curved bell tower in facade plane with round-arched bell opening (empty, cross gone), centered outset enclosed porch on north with round-arched double doors, semicircular steps, circular window above porch, round-arched side fenestration, 1977 shed-roofed east extension altering facade symmetry and rear parish-hall connection. Photo 1 (from southeast in caption; facade/porch/bell arch/round window/east addition visible) viewed.

## Match decision

Chosen named 'Sacred Heart Catholic Church' a40fd006, true dist 13.3m from NRHP point (recomputed from outline; idaho-matches score/distM not trusted, known offset bug), area 856.6m2 merged church+1977 extension+parish hall. REJECTED nearest d0638cd5 129.3m2 house 9.3m south - wrong building, too small/no name. Historic church modelled in north-west portion of merged footprint, additions lower east/south.
Chosen GERS `a40fd006-b0a9-48e0-8e65-fd2b32dc69ec` v2, true dist 13.3 m, area 856.6 m², Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-116.498330875, 43.874310125), never the NRHP point.
Note: idaho-matches.json score/distM have a known systematic offset bug and were
not trusted; distances above are recomputed from candidate outline vs NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.9×37.5 m u/v bounds (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/crosses only as documented; lettering not modelled.

Heights eave 5.5 m / total 9.5 m from nomination form, stated dimensions and
photo proportion. Palette wall [0.93, 0.89, 0.8, 1], roof [0.45, 0.32, 0.24, 1], accent [0.35, 0.3, 0.26, 1], texture stucco.
Gaps: unseen elevations follow documented rhythm; merged/assumptive portions flagged
in held_reason and match decision. Mapillary not used — NPS text/photos sufficient
(or, where photos not digitized, text dimensions used and flagged).

Stage-5 fix (2026-12-30): nave rescaled to documented 35x50 ft inset NW in merged footprint, 1977 extension/parish hall demoted low/plain with shed/flat caps; thick stepped baroque bell tower, enlarged 1.7 m disc, semicircular steps, regular arch rhythm. Merged-footprint identity cap remains. `rounds/stage-5.gltf` = candidate; sculpt.py verified run. Awaiting re-judge; no scores claimed.

Stage-6 fix (2026-12-30): baroque bell tower rebuilt as curved-profile slices in facade plane (concave shoulders, bell-stage swell, ogee taper); additions demoted further (lower, thin single-plane caps, sparse plain sash); plain arch/disc sash, no X/star mullions. Merged-footprint identity cap (2) remains honest. `rounds/stage-6.gltf` = candidate; sculpt.py verified run; render-checked for window regularity/silhouette/orientation. Awaiting re-judge; no scores claimed.

## Judge reviews

# Judge — 80001323 Catholic Church of the Sacred Heart (gem, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-4 (Ririe 100003924 photos not digitized, text only), plus corrected-candidates.json true distances. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color. Window regularity and silhouette details checked explicitly.

Scores: 3/3/2/4/2 = 2.8
Verdict: HELD
Largest discrepancy: Historic nave is overscaled within the 856.6 m2 merged footprint (13.3 m, named match) and the baroque-curved bell tower reads as a thin slab; circular window/porch are weak
footprintProblem: merged-footprint

Photo: stucco Mission Revival front gable, curved bell arch in facade plane, outset porch, round window, 1977 east extension. Model has gable, bell arch, porch/steps and lower additions, but nave proportions far exceed 35x50 ft and silhouette detail (curve, disc, semicircular steps) is lost. Fix: shrink nave to stated dims within outline, thicken/curve tower, enlarge disc.

## Independent re-judge (stage-5, 2026-12-30)

Final scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: nave now at documented 35x50 ft and porch/disc/steps read (no scale regression vs stage-3), but baroque-curved bell tower still reads as stepped slabs, not a curved facade-plane arch, and low additions dominate the merged outline
footprintProblem: merged-footprint — 856.6 m2 named outline (13.3 m) merges church+1977 extension+parish hall; historic extent inset, not outline-verified, capped at 2

## Independent re-judge (stage-6, 2026-12-30)

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: curved-profile bell tower now in facade plane with porch/disc/steps and no stage-5 regression, but tower still reads as stacked slices not smooth baroque curve and low addition slabs dominate the merged outline
footprintProblem: merged-footprint — 856.6 m2 named outline (13.3 m) merges church+1977 extension+parish hall; historic 35x50 ft extent inset, not outline-verified, capped at 2
