---
nrhp_ref: '97001610'
name: Jacobsen, N.A., House
state: idaho
county: payette
city: Payette
address: 1115 First Ave. N
gers_id: 55d410b1-e918-4cb3-81ae-6768440a72fe
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.92994075
lat: 44.0763275
eave_height_m: 6.4
total_height_m: 11.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001610.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001610.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001610
sculpt: sculpt.py
anchor:
  lon: -116.92994075
  lat: 44.0763275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003a579412823b5dc0357c0bebc609464080812040863b5dc0948444dac6094640af05bd37863b5dc0decce847c30946405299620e823b5dc07ec4af58c30946403a579412823b5dc0357c0bebc6094640
  bbox:
  - -116.930069
  - 44.076272
  - -116.929813
  - 44.076383
footprint_problem: none
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001610 — Jacobsen, N.A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1908 Colonial Revival frame house, two stories, clapboard with shingled gable ends, steeply pitched pyramidal roof with flared eaves and metal crest, projecting two-story gabled bays north/west/south (west/south angled), two-story kitchen ell east, wide hipped veranda wrapping west+south with curved corner, large fixed/picture windows in bays both levels, one-over-one sash elsewhere, brick chimney near ell junction. Photo viewed from southwest: veranda, pyramidal roof, gabled bay.

## Match decision

Top candidate score 36.9 (>=34, large margin), dist 3.1m, area 245.3m2, 20.4x12.0m including ell/veranda. Rejected distant small candidates.
Match confidence: high. Chosen GERS 55d410b1-e918-4cb3-81ae-6768440a72fe v2, score 36.9, dist 3.1m, area 245.3m2, evidence ['dist 3.1m'].
Anchor = footprint ring vertex-mean (-116.929940750, 44.076327500), never the NRHP point [-116.93005827899998, 44.07624440400008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.4x12.1 m model on footprint axes (u at 0.6°, centre offset 0.0,-0.0 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 6.4 m / total 10.6 m from nomination form, documented dimensions and photo proportion.
Wall [0.88, 0.84, 0.74, 1], roof [0.35, 0.32, 0.3, 1], accent [0.92, 0.9, 0.84, 1], texture clapboard.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. plain picture windows in angled two-story south/west bays, one-over-one sash, Chicago window, curved-corner wrap veranda on arc columns, flared eave skirt/crest, chimney seated. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (stage-5 rejudge HELD)

Pyramidal roof taller/narrower with deep flared eave skirt and legible crest finial; angled bays project further with larger picture windows both levels; veranda made one continuous wrap (corner deck/roof infill, same roof heights, larger arc columns); Chicago window full width. Plain sash/openings only (no X/star muntins), documented materials, floating elements seated, merged/complex models kept inset at documented scale, facade orientation as documented; FOOTPRINTS/anchor unchanged. Stage-6 = candidate, verified no-arg run; `rounds/stage-6.gltf` is the candidate copy.

## Judge reviews

# Judge review — 97001610 Jacobsen, N.A., House

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 3/2/3/3/4 = 3.0
Verdict: HELD
Largest discrepancy: X/star windows throughout instead of large fixed picture windows in two-story bays and one-over-one sash; projecting angled bays and curved wrap veranda barely read
footprintProblem: none

Pyramidal roof, chimney and a veranda are present and footprint is a confident single-house match, but walls are boxy beige planes, bay rhythm is lost, and every opening carries the X-muntin defect. Flared eaves, crest, shingled gable ends and Chicago window not legible.

Final scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: Plain picture windows/veranda/chimney improved vs stage-3, but pyramidal roof too low/broad, angled bays and curved wrap veranda read as fragmented flat slabs, flared eaves/crest/Chicago window weak
footprintProblem: none

Final scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: Taller pyramidal roof/crest and larger bay picture windows vs stage-5, but veranda still fragmented slabs, angled bays/flared eaves/Chicago window weak, side faces sparse
footprintProblem: none
