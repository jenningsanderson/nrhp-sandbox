---
nrhp_ref: '95000508'
name: Victor Railroad Depot
state: idaho
county: teton
city: Victor
address: 70 Depot St.
gers_id: b20df829-7ff8-4b1c-be9c-572e1ab5e5bc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.113241725
lat: 43.60373805
eave_height_m: 3.7
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000508.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000508.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000508
sculpt: sculpt.py
anchor:
  lon: -111.113241725
  lat: 43.60373805
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a5c6df513ec75bc03dc791184ecd45402063ee5a42c75bc0f02609d341cd4540e5396c6c40c75bc0c709b88c40cd45404007a74f3cc75bc0a93b05af4ccd4540a5c6df513ec75bc03dc791184ecd4540
  bbox:
  - -111.1134262084961
  - 43.60353088378906
  - -111.11305236816406
  - 43.603946685791016
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000508 — Victor Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive match, footprint wider than depot. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1913 frame combination depot expanded south 1928, rectangular 150x26 ft, north/south axis, east facade Depot St west facade tracks, six bays long one wide (freight north three, baggage/ticket fourth, waiting fifth, dressing sixth), two-story original with crew quarters upper, drop siding upper two-thirds first story and second story, vertical beaded siding bottom third, first-story hipped roof flared eaves boxed cornice wide 5ft overhang, second-story pyramidal hipped roof flared eaves, two interior brick chimneys corbeled caps, asphalt shingles, grouped 12/1 sash and 12-light casements. Photos east facade viewed.

## Match decision

Chosen GERS `b20df829-7ff8-4b1c-be9c-572e1ab5e5bc` v2, true dist 10.5 m,
area 495.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Nearest footprint 10.5 m, 495.5 m2, 41.7x10.4 m rotated; length/width vs stated 45.7x7.9 m depot (merged platform/width), assumptive nearest<=25 m on Depot St flagged. Depot modelled 8 m wide inset.
Note: supplied idaho-matches.json scores/distances contain a scaling bug
(scaled outline vs origin; point-in flags ~120 m east of NRHP points), so
distances/identity here were recomputed from Overture 2026-12-16.0 outlines
in the tranche cache against the NRHP point, name and nomination dimensions.
Anchor = footprint ring vertex-mean (-111.113241725, 43.603738050), never the NRHP point
(-111.11352820799999, 43.60363199200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.1×46.5 m envelope on footprint axes
   (u at -29°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.7 m / total 8.7 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (HELD round, tranche1-3)

Crew-quarters block shortened to original north portion with pyramidal flared-eave hip; 5 ft flared eaves and boxed cornices on both roofs; all openings moved onto u=+-4.0 m wall planes (were on footprint edges); east freight/baggage doors added per text, west freight/baggage, north sealed freight door; vertical-siding bottom-third band; upper fenestration per text. ASSUMPTIVE identity / merged-platform footprint cap remains.
`rounds/stage-5.gltf` = `candidate.gltf` (verified run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md and county index unchanged by this round.

## Stage 6 fix

Roof lightened; bottom-third band changed from dark accent to siding colour with vertical battens (vertical beaded siding) so walls are not compressed; boxed cornice raised clear of door heads; east/west/north freight and baggage doors enlarged with sliding-door rails; platform lightened. ASSUMPTIVE identity / merged-platform footprint cap remains.
`rounds/stage-6.gltf` = `candidate.gltf` (verified no-arg run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md unchanged by this round.

## Judge reviews

# Judge review — 95000508 Victor Railroad Depot

Independent critical judge (did not sculpt this model). Render of
`candidate.gltf` inspected against nomination Section 7 text and Photos
PDF sheets in the tranche cache; identity checked against `rematch.json`
true distances (recomputed from Overture outlines, not the scaled
idaho-matches.json). Regression/detail pass: window regularity, bay
rhythm and silhouette details checked against text+photos; unseen
elevations are undocumented, not credited as verified.

Scores: massing=3.5 openings=3.0 features=3.0 materials=3.0 footprint=3.0 mean=3.10
Verdict: HELD-QUALITY (shipped, noted)
Largest discrepancy: Two-storey crew-quarters block and its pyramidal hip roof sit as a long upper slab; flared eaves/wide 5 ft overhang and boxed cornice of both hipped roofs do not read, and freight doors are missing on the east (Depot St) facade.
footprintProblem: unsure-match

Identity: ASSUMPTIVE nearest match at 10.5 m, 495.5 m2, 41.7x10.4 m vs stated 150x26 ft (45.7x7.9 m) depot modelled 8 m wide inset; footprint wider (merged platform) - flagged.

Notes: Long low depot massing, six-bay rhythm, platform and two chimneys present; grouped 12/1 sash/12-light casements approximated as regular windows. Drop-siding/vertical-siding split is only a base band.

Fixes for next round: Flared eaves with wide overhang, correct upper-block extent, freight/baggage doors east, siding split.

Pass bar: mean >=3.5, no category <3, footprint >=3. Ship everything
with quality noted either way; a held verdict triggers another round,
not exclusion.

## Independent re-judge (stage-5, tranche1-3)
Render (4 azimuths, candidate.gltf = rounds/stage-5.gltf verified) vs Section 7 + nomination photos; stage-3 regression/orientation check done. Scores massing/openings/features/materials/footprint.
Final scores: 3.5/3.0/3.5/3.0/3.0 = 3.20
Verdict: HELD
Largest discrepancy: Shortened crew-quarters block, flared eaves/boxed cornices and east/west freight doors now present, but dark roofs and over-tall dark bottom band compress the walls and freight/baggage doors read small. ASSUMPTIVE identity/merged-platform footprint cap applies.
footprintProblem: unsure-match

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Freight doors enlarged, siding band and lighter roof fixed, but elongated merged-platform footprint and assumptive identity cap stand
footprintProblem: unsure-match
