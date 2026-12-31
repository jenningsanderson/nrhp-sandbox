---
nrhp_ref: '95001081'
name: Swindall Tourist Inn
state: arizona
county: maricopa
city: Phoenix
address: 1021 E. Washington St.
gers_id: 8102d3e6-a3ce-4c4a-9d3d-44febabb836a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0592692
lat: 33.44795113
eave_height_m: 3.9
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001081.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001081.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001081
sculpt: sculpt.py
anchor:
  lon: -112.0592692
  lat: 33.44795113
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c0d65bb9cd035cc0821f306a52b940400be01c64c8035cc0bedbbc7152b94040bdfdb968c8035cc01f5503835ab9404073f4f8bdcd035cc04fd99f7a5ab94040c0d65bb9cd035cc0821f306a52b94040
  bbox:
  - -112.0594325
  - 33.4478276
  - -112.0591059
  - 33.4480747
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001081 — Swindall Tourist Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1913 Swindall Tourist Inn, 1-1/2-story Bungalow stuccoed brick, intersecting/cross gable asphalt roof roughly rectangular plan, front gable over full-width veranda porch, symmetric facade central entry flanked wide double-hung windows, gable dormer central tripartite window with decorative balcony, spatter-dash stucco, cast-stone urns/brackets, 1950 second-story rear expansion.

## Match decision

Chosen GERS `8102d3e6-a3ce-4c4a-9d3d-44febabb836a` v1, score 35.8, dist 4.2 m,
area 822.7 m². identity_held: footprint 823m2 merged/commercial, score 35.8; shrunk to documented house (cross-gable, front gable over veranda, rear 2-story addition) at north part near point within footprint
Anchor = footprint ring vertex-mean (-112.05926920, 33.44795113), never the NRHP point
(-112.05928707999999, 33.448112286000026). Model centre offset (-0.91, 5.81) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 13.0×11.0 m main range (u at 0°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.84, 0.76, 0.6, 1] texture `stucco` (documented material colour, encoded
via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`),
ROOF [0.3, 0.28, 0.26, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 3.9 m / total 7.4 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy; identity caps stand): front symmetric wide pair flanking central entry (1.05m), sides 3 regular, rear 2, secondary openings thinned; front gable over full-width veranda, central dormer tripartite window + decorative balcony, urns/brackets; merged identity cap stands.
   Sub-panels ≤1.1 m, no opening overlaps; wall colour retained via
   `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`.

## Judge reviews

# Judge — 95001081 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 3/2.5/2.5/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Front gable over full-width veranda, central dormer tripartite window/decorative balcony and urns/brackets not legible
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
Cross-gable stuccoed-brick mass and asphalt roof directionally match, rear 2-story expansion included. Footprint 823m2 merged/commercial score35.8, shrunk to house at north part. Symmetric facade/central entry/wide windows blurred by X panels.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.

## Re-judge (stage-5 candidate=rounds/stage-5.gltf vs cache-az8-13 NPS Section 7/Photos; wall colour encoded; regression vs stage-3)
Final scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Merged 823m2 footprint score35.8; front gable/veranda and dormer balcony/urns still not legible
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer.

Critique: Front symmetric wide pair + central entry, sides/rear regularized, secondary openings thinned vs stage-3; cross-gable stuccoed-brick/asphalt palette retained. Dormer tripartite/balcony and urns/brackets remain generic in render. Merged identity cap stands. Openings remain flat dark panels (X is render triangulation); judged on count/rhythm/regularity, not invented sash detail. No invented signage/statues/spires; silhouette details (porch/veranda, dormers, chimneys, turret/balcony/vigas/parapet as applicable) checked against NPS evidence.
