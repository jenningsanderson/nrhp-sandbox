---
nrhp_ref: '94001532'
name: Hidden, George, House
state: arizona
county: maricopa
city: Phoenix
address: 763 E. Moreland St.
gers_id: 0df34923-054c-40fd-a896-b9279b61c258
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.06404017
lat: 33.46103067
eave_height_m: 3.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001532.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001532.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001532
sculpt: sculpt.py
anchor:
  lon: -112.06404017
  lat: 33.46103067
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004ce2ac881a045cc00fb56d1805bb40404ce2ac881a045cc0ac8bdb6800bb4040827170e918045cc0ac8bdb6800bb4040827170e918045cc0406d54a703bb40403bc5aa4118045cc0406d54a703bb40403bc5aa4118045cc00fb56d1805bb40404ce2ac881a045cc00fb56d1805bb4040
  bbox:
  - -112.0641195
  - 33.46095
  - -112.0639805
  - 33.461093
publishable: false
footprint_problem: too-big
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

# 94001532 — Hidden, George, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1896 Colonial Revival/Queen Anne Cottage, square 1-story brick ~30x30ft, steep truncated hip roof wood shingles with gable dormers, stone foundation, shed-roof veranda turned posts, 1/1 double-hung segmental-arch windows, decorative shingles/round-arch gable ventilators, brick corbelling, chimneys.

## Match decision

Chosen GERS `0df34923-054c-40fd-a896-b9279b61c258` v1, score 23.7, dist 16.3 m,
area 163.4 m². identity_held: assumptive nearest 16.3m south of point (faces north), score 23.7; footprint 163m2 > documented 30x30ft, shrunk to documented dims
Anchor = footprint ring vertex-mean (-112.06404017, 33.46103067), never the NRHP point
(-112.06396622599999, 33.461240203000045). Model centre offset (0.64, -0.01) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 9.1×9.1 m main range (u at 0°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.52, 0.26, 0.18, 1] texture `brick` (documented material colour, encoded
via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`),
ROOF [0.44, 0.33, 0.23, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 3.6 m / total 7.2 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy; identity caps stand): facade two fixed windows, sides/rear 2 discrete segmental-arch 1/1 each (0.85m); principal dormer enlarged/forward with spindle brackets + round-arch ventilator, dormers on remaining truncated-hip planes, turned-post shed veranda emphasized; assumptive identity cap stands.
   Sub-panels ≤1.1 m, no opening overlaps; wall colour retained via
   `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`.

## Judge reviews

# Judge — 94001532 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 3/2.5/2.5/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Principal gable dormer with jig-cut/spindle detail and shed veranda essentially missing; full hip instead of truncated hip with dormers each plane
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
Square brick mass and wood-shingle-brown roof/chimneys plausible, but identity is assumptive nearest 16.3m score23.7 and 163m2 footprint exceeds documented 30x30ft. Segmental-arch 1/1 windows, decorative shingles/round-arch ventilators and turned-post veranda not legibly modelled; openings are dense X panels.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.

## Re-judge (stage-5 candidate=rounds/stage-5.gltf vs cache-az8-13 NPS Section 7/Photos; wall colour encoded; regression vs stage-3)
Final scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Assumptive identity (16.3m, score23.7, 163m2 > 30x30ft) and veranda/dormers still not legible as documented
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer.

Critique: Openings sparser/regular vs stage-3 and brick/wood-shingle palette retained, but enlarged dormers render as red triangular blobs breaking the truncated hip planes — a silhouette regression/complexity without legibility. Turned-post shed veranda still fragmentary. Identity cap stands. Openings remain flat dark panels (X is render triangulation); judged on count/rhythm/regularity, not invented sash detail. No invented signage/statues/spires; silhouette details (porch/veranda, dormers, chimneys, turret/balcony/vigas/parapet as applicable) checked against NPS evidence.
