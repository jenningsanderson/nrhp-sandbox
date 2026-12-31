---
nrhp_ref: '82002508'
name: Nesbitt, Amanda, House
state: idaho
county: bonner
city: Sandpoint
address: 602 N. 4th Ave.
gers_id: 0ee6fb90-9ba7-4f71-9702-2cda532b8b60
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.551505
lat: 48.2784006
eave_height_m: 6.3
total_height_m: 10.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002508.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002508.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002508
sculpt: sculpt.py
anchor:
  lon: -116.551505
  lat: 48.2784006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000af264f594d235dc03112352ca12348409e23f25d4a235dc03112352ca12348409e23f25d4a235dc0a01dcb16a4234840af264f594d235dc0a01dcb16a4234840af264f594d235dc03112352ca1234840
  bbox:
  - -116.551596
  - 48.2783561
  - -116.551414
  - 48.2784451
footprint_problem: none
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002508 — Nesbitt, Amanda, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nesbitt/Tanner House 602 N 4th (nomination: Dan Tanner House): two-and-a-half stories, Colonial Revival with Queen Anne features, gable roof, narrow shiplap with corner posts/story dividers, southwest eight-sided corner tower with double-hung sash both floors in five sides, swooping eaves, tall finial, five-sided attic windows, porches wrapping three sides (front/west to tower, south wrap). Photo from west: tall gabled house, tower right with conical/swooped roof, wraparound porch, dormer in front gable.

## Match decision

Top candidate score 52.4, dist 3.9m, name 'Amanda Nesbitt House', area 132.7m2. Adjacent equal rectangle north (score 35.8) rejected as neighbouring house; name identity decides.
Match confidence: high (name match). Chosen GERS 0ee6fb90-9ba7-4f71-9702-2cda532b8b60 v2, score 52.4, dist 3.9m, area 132.7m2, evidence ['dist 3.9m', "name-sim 0.65 'Amanda Nesbitt House'"].
Anchor = footprint ring vertex-mean (-116.551505000, 48.278400600), never the NRHP point [-116.55140137399997, 48.278478936000056].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.5x9.8 m model on footprint axes (u at 0.0°, centre offset -0.0,0.0 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 6.3 m / total 9.8 m from nomination form, documented dimensions and photo proportion.
Wall [0.86, 0.82, 0.72, 1], roof [0.4, 0.36, 0.33, 1], accent [0.92, 0.9, 0.84, 1], texture clapboard.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. front gable with attic window, sash in five tower sides both floors plus attic, three-side wraparound porch on decks/columns, chimney seated through ridge. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (stage-5 rejudge HELD)

Porch roofs unified with corner infill slabs and continuous fascia at one height across front/east/west legs; tower five-sided attic windows and front-gable attic window enlarged; main/tower sash full-size. Plain sash/openings only (no X/star muntins), documented materials, floating elements seated, merged/complex models kept inset at documented scale, facade orientation as documented; FOOTPRINTS/anchor unchanged. Stage-6 = candidate, verified no-arg run; `rounds/stage-6.gltf` is the candidate copy.

## Judge reviews

# Judge review — 82002508 Nesbitt, Amanda, House

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 3/2/3/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Floating chimney, X-marked sash, and hipped main roof instead of front gable; eight-sided tower windows and three-side wraparound porch only partly read
footprintProblem: none

Corner tower with conical/swooped roof and finial is present, but tower fenestration (sash in five sides both floors), five-sided attic windows and porch wrap are fragmentary, and a chimney floats clear of the roof in rotations.

Final scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: Front gable, eight-sided tower sash both floors, three-side wraparound porch and seated chimney fix stage-3 hip/floating failures, but porch roofs fragmented slabs and five-sided attic windows/main sash weak
footprintProblem: none

Final scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: Tower, wraparound porch roofs more unified and sash larger vs stage-5, but five-sided attic windows tiny, main/side sash sparse and porch still slab-like
footprintProblem: none
