---
nrhp_ref: 02001548
name: Carpenter and Bean Block
state: new-hampshire
county: hillsborough
city: Manchester
address: 1382-1414 Elm St.
gers_id: 90652711-3097-4bfd-a9b9-13cb09fe0f17
overture_version: 1
status: finished
lon: -71.464240492
lat: 42.997937376
eave_height_m: 10.5
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001548.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001548.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001548
sculpt: sculpt.py
anchor:
  lon: -71.464240492
  lat: 42.997937376
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a0000006e313f37b4dd51c013286211c37f4540de6d837fb6dd51c04322c89cc27f454013640454b8dd51c02651d43ec27f4540193be125b8dd51c09e45ef54c07f454043c0c69ab6dd51c0d95da0a4c07f4540735b6ca4b6dd51c085e97b0dc17f454038b984e8b5dd51c0af963b33c17f45406d2b07c4b5dd51c0569929adbf7f4540f0a7c64bb7dd51c0b0404f5ebf7f454019cb4f05b7dd51c017b60b72bc7f454085faa765b5dd51c0a5cc17c5bc7f4540a946544db5dd51c0290d90c3bb7f45400835e8f0b5dd51c0e71d02a2bb7f4540d3382fa9b5dd51c0841c4aa3b87f454032891f08b5dd51c0304c01c4b87f454086425fd5b4dd51c0c659c7a7b67f4540a36f777bb5dd51c01a2a1087b67f45407302e495b5dd51c0729deba0b77f454096d28e76b7dd51c0968d7340b77f4540f508da89b7dd51c0c6257d10b87f4540bf620d17b9dd51c08a0dccc0b77f454066d58cb1b8dd51c08ca9aa86b37f454063e87d88b2dd51c0bbcbeac2b47f45401bc0b6d9b3dd51c0e447a1d1c27f45406e032d13b4dd51c04fe4ee18c37f45406e313f37b4dd51c013286211c37f4540
  bbox:
  - -71.464422
  - 42.9976662
  - -71.4640218
  - 42.9981414
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02001548 — Carpenter and Bean Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF photo 1 viewed)

1883 vernacular Italianate brick 3-story multi-family block, NW corner Elm/Dow, L-plan long elevation on Elm; original facade 16 bays in four 4-bay sections divided by brick strips, segmental-arch recessed entries, segmental-arch 1/1 windows with rowlock lintels linked by brick bands, granite sills, decorative brick+metal cornice; c.1892 4-story 7-bay addition north, windows grouped 2-3-2; Dow St south elevation 4 sections. Photo 1 viewed (Elm/Dow corner). Evidence quality: text+photos. Mapillary not used — NPS
text/photos sufficient. Heights eave 10.5 m / total 14.0 m
estimated from story count and photo proportion (no Overture height relied on).

## Match decision

Chosen GERS `90652711-3097-4bfd-a9b9-13cb09fe0f17` v1, score 90.0, dist 0.0 m,
area 933.6 m², sources OpenStreetMap. confident: point-in-footprint score 90, 933.6m2, 49m Elm frontage; adjacent Smith & Dow footprint north is separate ref 02001549. OSM outline courtyard/porch detail simplified to L massing, flagged.
Anchor = footprint ring vertex-mean (-71.4642405, 42.9979374), never the NRHP point
(-71.46431824399997, 42.99776047600005).

## Model / stages

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 97.9°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photo.
3. Refinement: bands/cornices, chimneys, porch/steps/bays as documented;
   lettering not modelled. Unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 02001548 Carpenter and Bean Block
Judge agent: separate judge
Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Restore original 16-bay Elm facade (model has 14) and 2-3-2 grouping on the 4-story addition without entry/window overlaps.
footprintProblem: none
L-plan massing with 3-story original and taller 4-story north addition, flat roofs and 49 m Elm frontage matches nomination/photo.
Segmental-arch windows and four recessed entries present, but original bay count is short, addition grouping is evened out, and entries collide with window positions.
Brick strips, linked bands and cornice band present; decorative brick/metal cornice and granite sills only simplified.
Red brick texture with pale accent bands/cornice is correct palette.
Point-in-footprint OSM match; courtyard/porch outline simplified to L massing as flagged, footprintProblem none.
