---
nrhp_ref: '79003313'
name: Johnson School
state: delaware
county: sussex
city: Millsboro
address: Rt. 24 between CR 309 and 310
gers_id: 822d8f51-5202-4e61-8641-0b4e41e9613c
overture_version: 4
status: finished
lon: -75.230177175
lat: 38.6038267
eave_height_m: 3.9
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003313.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003313.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003313
anchor:
  lon: -75.230177175
  lat: 38.6038267
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006ab46675bcce52c0f1a54b5a4c4d434088fb2367bcce52c04c1762f5474d43400c70e6fcb9ce52c0ac4dad08484d434024c9bd0abace52c050dc966d4c4d43406ab46675bcce52c0f1a54b5a4c4d4340
  bbox:
  - -75.2302526
  - 38.6037585
  - -75.2301018
  - 38.6038949
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 29907a9d-62ce-437f-a64f-efed83edde55
  judge_agent: a8b2750a-467a-411f-8e49-3453b373564c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003313 — Johnson School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge. Status held (unjudged).

## Evidence

Text Sec.7 (item 7, Johnson School / Warwick No.203): early-1920s Colonial Revival school, 'frame structure is covered with wood shingles and features a gable roof with composition shingles, box cornice, and returns. The three-bay facade displays 6/6 double-hung sashes and a pedimented entrance portico supported by doric columns and plain pilasters.' North side of Rt.24 (facade south gable end). Photos PDF not digitized; photo embedded in Text PDF p.5 (view to northwest) viewed: dark wood-shingle walls, white trim, south gable facade with portico, three side windows, brick chimney at far (north) end, louvered gable vent.

## Match decision

Top candidate chosen: point-in-footprint, score 90.0, dist 0.0 m, area 189.4 m2, unnamed ML footprint 13.2x15.0 m; next candidate score 7.7 at 32 m. Rectangle fits three-bay gable facade + three side bays in photo.
Chosen GERS 822d8f51-5202-4e61-8641-0b4e41e9613c v4, score 90.0, dist 0.0 m, area 189.4 m2, Overture height 2.157431125640869, name None, evidence ['point-in-footprint', 'dist 0.0m']. NRHP point [-75.23023824199998, 38.60382764000008] (never the anchor). Anchor = footprint ring vertex-mean (-75.230177175, 38.6038267), unverified. No Mapillary used; NPS text/photo sufficient.

## Model / stages / heights

Wood-shingle one-story block eave 3.9/ridge 6.8 (ridge N-S), south three-bay gable facade with pedimented Doric-column portico and pilasters, 6/6 sash (3 per side, 2 rear), box cornice band, brick chimney at north end to 8.0, gable vent.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photo.
3. Materials/refinement: palette/texture (shingle-wall), trim bands, cornices/chimneys/dormers/porch as documented; lettering not modelled.

Heights: eave 3.9 m, total 8.0 m. Eave 3.9/ridge 6.8 m, chimney 8.0 m from Text p.5 photo proportions; Overture height 2.16 m rejected.

## Uncertainties

Rear windows inferred; portico protrudes slightly south of footprint (photo) — footprint may not include it; chimney position from photo far end, not in text.

## Judge reviews

# Judge review — 79003313

Final scores: 3.5/3.5/3.5/3.0/4.0 = 3.5
Verdict: PASS
Largest discrepancy: Wall colour too pale/taupe versus the dark wood-shingle walls in the Text p.5 photo; portico is undersized.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps). Pass bar: mean >=3.5, none <3, footprint >=3. Independent judge (did not sculpt); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination text/photos in cache-S2*.

Massing/roof: one-story gable block, ridge N-S, box cornice and north-end chimney match text/photo, though block reads squarer than photo perspective suggests. Openings: three-bay south facade with centre door, flanking 6/6 sash, three side windows and gable vent; rear/west inferred regularly. Features: pedimented Doric portico with pilasters present but small/thin-columned. Materials: shingle texture named but palette too light, chimney dark not brick-red. Footprint: point-in-footprint 13.2x15.0m rectangle, portico protrudes slightly south.

Identity: confident — point-in-footprint score 90, next candidate 7.7 at 32m; rectangle fits three-bay gable facade and three side bays.
