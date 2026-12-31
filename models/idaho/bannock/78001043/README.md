---
nrhp_ref: '78001043'
name: Hood, John, House
state: idaho
county: bannock
city: Pocatello
address: 554 S. 7th Ave.
gers_id: c3b2cd65-fb0f-4c50-ba61-bdd195b8e194
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.438937167
lat: 42.8659845
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001043.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001043.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001043
sculpt: sculpt.py
anchor:
  lon: -112.438937167
  lat: 42.8659845
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005f420587171c5cc026016a6ad96e4540fa62efc5171c5cc09c31cc09da6e454064cbf275191c5cc05c76887fd86e45408eacfc32181c5cc04b732b84d56e4540fbb0dea8151c5cc0444e5fcfd76e45404ef1b8a8161c5cc0ae9cbd33da6e45405f420587171c5cc026016a6ad96e4540
  bbox:
  - -112.439054
  - 42.865891
  - -112.438822
  - 42.866034
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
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

# 78001043 — Hood, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

1916 two-story brick+stucco Colonial/Federal Revival, one-story portico groups of three Doric columns, entablature triglyph/metope frieze denticulated cornice, bracketed hipped roof pair dormers, two-story east sun porch with planter boxes, French doors to balcony atop portico, shuttered 8/1 sash flanking balcony, other windows casement except dormers, brick lower / stucco upper in photo, tall chimney.

## Match decision

ASSUMPTIVE margin small: chosen c3b2cd65 v4 score38.4 dist1.6m area164m2 nearest footprint, irregular outline consistent house+porches. Rejected aea84601 (score36.4 dist3.6m 296m2 clean rectangle) as oversized/merged for documented house and likely neighboring parcel; flag for judge footprint check.
Anchor = footprint ring vertex-mean (-112.438937167, 42.865984500), never the NRHP point
(-112.43884138099997, 42.86593544500005). Overture 2026-12-16.0, GERS c3b2cd65-fb0f-4c50-ba61-bdd195b8e194 v4,
score 38.4, dist 1.6m, area 164.4m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 14.9x11.9 m frame u at 31.7° (see sculpt.py), roof/tower massing per nomination. Front -v; portico center, sun porch +u (east) end glazed two-story.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 7.0 m / total 10.4 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.72, 0.6, 0.5, 1], roof [0.34, 0.3, 0.28, 1], accent [0.9, 0.86, 0.78, 1], texture brick.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

Stage-5 fix (judge defects): plain dark sash/arch openings via local seated-box helpers (outward from historic block centre, no fan/X muntins); brick-lower/stucco-upper two-tone split modelled (brick accent lower storey, stucco wall upper, trim string course, dark roof-material sash); hip roof lowered/flattened (total 9.8m) with dormers reseated, shutters, s.cyl portico columns, sun-porch glazing band, west windows seated. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. FOOTPRINTS/anchor unchanged. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.
footprintProblem: unsure-match — assumptive, small margin over rejected 296m2 rectangle, dist 1.6m

## Judge reviews

# Independent judge — 78001043

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 3/3/3/2/3 = 2.80
Verdict: HELD
Largest discrepancy: Brick-lower/stucco-upper two-tone material split missing; uniform brown walls and oversized steep hip roof.
footprintProblem: unsure-match — assumptive, small margin over rejected 296m2 rectangle, dist 1.6m

Portico with triple columns, balcony, paired dormers, sun-porch windows and chimney present.

## Independent re-judge (stage-5)

Final scores: 3/3/4/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Near-black hip roof is still an oversized slab and upper sash are oversized; match remains assumptive.
footprintProblem: unsure-match
