---
nrhp_ref: '95001076'
name: Phoenix Elementary School District No. 1 Administration Building
state: arizona
county: maricopa
city: Phoenix
address: 331 N. First Ave.
gers_id: ce344164-a40d-41e8-8968-ed45a3d155a2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07430043
lat: 33.4519102
eave_height_m: 8.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001076.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001076.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001076
sculpt: sculpt.py
anchor:
  lon: -112.07430043
  lat: 33.4519102
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fa4fedc2c5045cc0eb950dc6e3b940408921dedfc5045cc02cd505bcccb940403aba00eabc045cc01465259cccb9404076487bcdbc045cc0fda4daa7e3b94040fa4fedc2c5045cc0eb950dc6e3b94040
  bbox:
  - -112.0745773
  - 33.4515567
  - -112.0740236
  - 33.4522636
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001076 — Phoenix Elementary School District No. 1 Administration Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1917 Neo-Classical Revival Board of Education Building, 2-story rectangular brick main body ~40x75ft, hard-faced yellow-ochre clay brick facade/sides, red brick rear, hip roof behind blocking course over metal enclosed cornice, 1-story rear storeroom extended with loading dock/garage under parapet/gabled roof, central entry up three semicircular steps, paired double casements symmetric each side both floors, 8-lite wood casements, 2nd-floor double doors in semicircular arch.

## Match decision

Chosen GERS `ce344164-a40d-41e8-8968-ed45a3d155a2` v2, score 34.4, dist 5.6 m,
area 3948.3 m². identity_held: nearest footprint is 3948m2/113.6m The Maeve Central Station tower (replacement/merged), score 34.4; shrunk to documented 40x75ft 2-story block + 1-story rear storeroom/garage within footprint, offset toward NRHP point
Anchor = footprint ring vertex-mean (-112.07430043, 33.45191020), never the NRHP point
(-112.07429376599998, 33.45231235000006). Model centre offset (24.45, 1.54) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 12.2×22.9 m main range (u at 90°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.72, 0.54, 0.3, 1] texture `brick` (documented material colour, encoded
via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`),
ROOF [0.3, 0.28, 0.26, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 8.0 m / total 10.4 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy; identity caps stand): sides 10->5 regular bays/floor, front paired casements symmetric both floors (0.80m), rear 3/floor; blocking-course parapet + metal cornice raised to hide hip eave, central semicircular arch doors and semicircular steps; merged/replacement identity cap stands.
   Sub-panels ≤1.1 m, no opening overlaps; wall colour retained via
   `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`.

## Judge reviews

# Judge — 95001076 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 3/3/2.5/4/2 = 2.90
Verdict: HELD
Largest discrepancy: Hip roof exposed instead of behind blocking course/metal cornice; central semicircular steps/arch and paired casements weak
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
Yellow-ochre brick palette is excellent and 2-story block plus rear storeroom/garage present. Nearest footprint is 3948m2 Maeve tower replacement/merged score34.4, shrunk to 40x75ft. Neo-Classical entry/cornice identity under-modelled; openings dense X grid.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.

## Re-judge (stage-5 candidate=rounds/stage-5.gltf vs cache-az8-13 NPS Section 7/Photos; wall colour encoded; regression vs stage-3)
Final scores: 3.5/3.5/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Nearest footprint is 3948m2 Maeve tower replacement/merged score34.4, shrunk to 40x75ft
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer.

Critique: Sides thinned 10->5 bays/floor, paired casements symmetric, blocking-course parapet/metal cornice raised and semicircular arch/steps added; yellow-ochre brick palette excellent and retained. Hip roof still reads exposed above parapet in iso. Merged/replacement identity cap stands. Openings remain flat dark panels (X is render triangulation); judged on count/rhythm/regularity, not invented sash detail. No invented signage/statues/spires; silhouette details (porch/veranda, dormers, chimneys, turret/balcony/vigas/parapet as applicable) checked against NPS evidence.
