---
nrhp_ref: 82002304
name: First United Presbyterian Church
state: colorado
county: logan
city: Sterling
address: 130 S. 4th St.
gers_id: 795c607e-4e16-4171-9243-e46b1c45b476
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.21113771111112
lat: 40.623682233333334
eave_height_m: 9.0
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002304.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002304.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002304
sculpt: sculpt.py
anchor:
  lon: -103.21113771111112
  lat: 40.623682233333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007dc2233b80cd59c0d2f99573ce4f44406c8e18e27dcd59c0f88e75ccd44f444028fd738783cd59c07328e89bd94f44400a29e4ef83cd59c01ab50c82d84f44408c01c8bf85cd59c085effd0dda4f44404407133587cd59c01ba7d71cd64f4440d40fea2285cd59c0bd48b258d44f44404b123a9e85cd59c0586fd40ad34f44407dc2233b80cd59c0d2f99573ce4f4440
  bbox:
  - -103.2113774
  - 40.6234879
  - -103.2108083
  - 40.623842
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002304 — First United Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; merged church+manse footprint 981m2; modelled church only. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Buff brick limestone-trim church 2.5 stories, brick drum metal dome, symmetrical facade colossal 2-story portico 4 fluted Ionic columns pediment, 3 doors, large segmental-arch stained-glass side windows. Photo1 viewed. Footprint includes manse/annex.

## Match decision

Chosen GERS `795c607e-4e16-4171-9243-e46b1c45b476` v2, candidate #0, score 58.6, dist 3.3 m,
area 981.3 m², name First Presbyterian Church, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 3.3m', "name-sim 0.88 'First Presbyterian Church'"].
Footprint problem: merged church+manse footprint 981m2; modelled church only.
Anchor = footprint ring vertex-mean (-103.21113771111112, 40.623682233333334), never the NRHP point [-103.21086963399995, 40.623741884000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted 26×20 m block on footprint axes (u at 149.0°,
   front at +v), flat roof, eave 9.0 m / total 13.0 m.
2. Openings/features: 3 front bays, 2 floor(s), rect windows, central door;
   features: dome,portico,steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.8, 0.7, 0.55, 1] roof [0.4, 0.45, 0.48, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 82002304 First United Presbyterian Church

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3, openings/bays 3, features 2.5, materials/color 3.5, footprint fit 2.5 (mean 2.90)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: colossal 2-story Ionic portico/pediment and drum dome barely legible at block edge; footprint merged with manse/annex
footprintProblem: too-big
