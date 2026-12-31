---
nrhp_ref: '75001306'
name: Baldwin's Arcade
state: north-dakota
county: Steele
city: Hope
address: Steele Ave. and 3rd St.
gers_id: 25e4cc19-58b7-4516-85c9-391d40c008a8
status: finished
held_reason: null
lon: -97.72125700000001
lat: 47.32249645
eave_height_m: 7.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001306.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001306.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001306
quality:
  verdict: PASS
  score: 3.9
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 75f6c361-7ce7-446f-bfd8-cbd82f137011
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 4
  - 3.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.72125700000001
  lat: 47.32249645
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000075d7c864276e58c003e962d34aa94740f6a974c12a6e58c003e962d34aa94740f6a974c12a6e58c078ea364d44a9474075d7c864276e58c078ea364d44a9474075d7c864276e58c003e962d34aa94740
  bbox:
  - -97.7213596
  - 47.3223969
  - -97.7211544
  - 47.322596
publishable: true
---

# 75001306 — Baldwin's Arcade

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Baldwin's Arcade (1881), Steele Ave & 3rd St, Hope.
Evidence read/viewed: nomination Section 7 description + Photos PDF pp.1-3:
rectangular balloon-framed two-story, gabled roof, false front; south facade
48'3in, depth 71'2in; two storefronts flanking central double-doored entry to
second floor, recessed tapering entries between glass display windows, chevron
beveled-siding panels below; covered walkway/arcade REMOVED (not modelled);
false front clapboard 4in to weather, paired brackets, wood cornice, five
equidistant second-floor windows, semicircle + flanking consoles crowning;
sides clapboard (west later simulated-brick metal), equidistant double-hung
second-floor windows; present shingled roof single gable. Photo 1 SE corner:
stepped false front, storefronts, two chimneys on east roof slope.
Match: point-in-footprint, named 'Steele County Historical Society', 343.2m2.
Anchor = footprint ring vertex-mean. Frame u east, v north; front south (-v).

Chosen GERS `25e4cc19-58b7-4516-85c9-391d40c008a8` v2, score 90.0, 0.0m from
NRHP point, 343.2m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint, Overture name Steele County Historical Society, plan matches nomination dims.
Anchor = footprint ring vertex-mean (-97.72125700000001, 47.32249645), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.6m, total 10.2m. Eave 7.6m/false-front top 10.2m from 1974-75 photos + two-story form; Overture height 4.64m is a mean, not ridge. Plan 15.4x22.0m footprint vs nomination 48'3in x 71'2in.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
