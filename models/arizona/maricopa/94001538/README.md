---
nrhp_ref: '94001538'
name: House at 818 South 1st Avenue
state: arizona
county: maricopa
city: Phoenix
address: 818 S. 1st Ave.
gers_id: 12a238fd-b9c3-42e1-8f49-8ebf6721a050
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07537177
lat: 33.43952463
eave_height_m: 3.3
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001538.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001538.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001538
sculpt: sculpt.py
anchor:
  lon: -112.07537177
  lat: 33.43952463
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d6d86f37d2045cc0f525c05543b840408df22785d4045cc025aa5c4d43b840403af4cc81d4045cc003f456b840b840406b3c22f0d1045cc0682f91c140b84040f4da11f3d1045cc001d479f942b840400c790437d2045cc06d14a3f842b84040d6d86f37d2045cc0f525c05543b84040
  bbox:
  - -112.0754712
  - 33.4394751
  - -112.0753136
  - 33.4395549
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001538 — House at 818 South 1st Avenue

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

ca.1885 vernacular Victorian Gothic, rectangular 1-story wood frame 20x24ft, gable asphalt roof, wood foundation, wide shiplap siding, hip-roof veranda square posts, four principal-facade openings, off-center entry, boxed cornice/frieze, porthole gable ventilator, bracketed porch corbells, historic rear addition.

## Match decision

Chosen GERS `12a238fd-b9c3-42e1-8f49-8ebf6721a050` v2, score 20.5, dist 19.5 m,
area 125.0 m². identity_held: assumptive nearest 19.5m west of point (faces east), score 20.5; shrunk to documented 20x24ft + rear addition
Anchor = footprint ring vertex-mean (-112.07537177, 33.43952463), never the NRHP point
(-112.07510393399997, 33.43949810500004). Model centre offset (1.61, -0.60) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 6.1×7.3 m main range (u at -90°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.88, 0.85, 0.76, 1] texture `clapboard` (documented material colour, encoded
via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`),
ROOF [0.3, 0.28, 0.26, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 3.3 m / total 6.0 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy; identity caps stand): principal facade 3 windows + off-center entry (four openings, no overlap), sides/rear 2 each 0.85m; bracketed corbells/square posts emphasized; assumptive identity cap stands.
   Sub-panels ≤1.1 m, no opening overlaps; wall colour retained via
   `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`.

## Judge reviews

# Judge — 94001538 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 4/3/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity only assumptive nearest 19.5m score20.5 despite good form
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
Gable wood-frame mass, hip veranda on square posts, porthole ventilator and shiplap/clapboard palette closely match photo/Section 7. Four principal openings/off-center entry and bracketed corbells genericised into dense X panels. Shrunk from 125m2 footprint to 20x24ft+rear addition.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.

## Re-judge (stage-5 candidate=rounds/stage-5.gltf vs cache-az8-13 NPS Section 7/Photos; wall colour encoded; regression vs stage-3)
Final scores: 4/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Identity only assumptive nearest 19.5m score20.5 despite good form
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer.

Critique: Principal facade now four openings (3 windows + off-center entry), sides/rear pairs, corbells/square posts emphasized; gable mass, hip veranda, porthole ventilator and shiplap/clapboard palette match photo. No regression vs stage-3; footprint identity caps an otherwise passable form. Openings remain flat dark panels (X is render triangulation); judged on count/rhythm/regularity, not invented sash detail. No invented signage/statues/spires; silhouette details (porch/veranda, dormers, chimneys, turret/balcony/vigas/parapet as applicable) checked against NPS evidence.
