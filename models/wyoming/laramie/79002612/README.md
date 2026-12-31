---
nrhp_ref: '79002612'
name: Crook House
state: wyoming
county: Laramie
city: Cheyenne
address: 314 E. 21st St.
gers_id: d953b898-8a57-43bf-bb28-0728967cc280
gers_ids:
- d953b898-8a57-43bf-bb28-0728967cc280
- e7d7875d-ae69-410c-80f5-d757c7454663
- 68fa2c2a-433b-4a7e-886f-fde24b046fc4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
footprint_evidence: top candidate d953b898-8a57-43bf-bb28-0728967cc280 v1 named 'Crook
  House' (OSM, dist 0.9 m, 387.4 m2, score 64.1), outline approx 15.6x24.9 m -- oversize
  for the house alone (too-big), so house + rear wing fill it; carriage house e7d7875d-ae69-410c-80f5-d757c7454663
  v2 (114.1 m2) and coal house 68fa2c2a-433b-4a7e-886f-fde24b046fc4 v1 (32.3 m2) modelled
  with it; Historic Governor's Mansion candidate excluded; 4th contributing building
  (chicken house/covered patio) has no defensible footprint and is unmodelled
lon: -104.8145588
lat: 41.1389403
eave_height_m: 6.8
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002612.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002612.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002612
sculpt: sculpt.py
anchor:
  lon: -104.8145588
  lat: 41.1389403
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 01030000000100000005000000cdc8c5bd1e345ac01a3c026ecc91444096a9937d21345ac01bb80375ca91444014758b651f345ac048c55ad7c3914440803452a51c345ac0dc0830d1c5914440cdc8c5bd1e345ac01a3c026ecc914440
  bbox:
  - -104.814751
  - 41.1387891
  - -104.8142484
  - 41.1390512
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002612 - Crook House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched paced to shared Wyoming NPS cache 2026-12-31; Section 7 read, photos viewed. Queen Anne facing south: projecting gabled bay, pedimented hip-roofed veranda, substantial square tower with pyramidal roof and ornate finial, blue-and-white clapboard, wood-shingle roofs, stylized fan in front-gable pediment and blind circular arch on tower, small-square-light window borders; two-story 1885 carriage house and small coal house among three outbuildings. Only one exterior nomination photo (south front); rest interior.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[79002612]: top candidate d953b898-8a57-43bf-bb28-0728967cc280 v1 named 'Crook House' (OSM, dist 0.9 m, 387.4 m2, score 64.1), outline approx 15.6x24.9 m -- oversize for the house alone (too-big), so house + rear wing fill it; carriage house e7d7875d-ae69-410c-80f5-d757c7454663 v2 (114.1 m2) and coal house 68fa2c2a-433b-4a7e-886f-fde24b046fc4 v1 (32.3 m2) modelled with it; Historic Governor's Mansion candidate excluded; 4th contributing building (chicken house/covered patio) has no defensible footprint and is unmodelled. footprintProblem: `one-of-several`. Anchor is the footprint ring vertex-mean of all modelled footprints, unverified.

## Stages

1 Massing: main block + rear wing, front gabled bay, square tower/pyramid/finial, hip veranda, carriage + coal houses. 2 Openings: bay/tower/side windows, entrance, veranda columns/rail, carriage stall doors/loft windows, chimneys. 3 Materials: white trim/foundation bands, fan and blind-arch discs, shingle gable bands, veranda pediment/brackets. Clapboard texture, blue wall colour.

## Palette / heights

Eave 6.8 m, total 12.8 m, estimated from nomination/photos (see sculpt.py NOTE); pending judge.

## Gaps / unmodelled complex members

PARTIAL complex: chicken house/covered patio unmodelled; main footprint oversize (too-big) -- rear wing extent inferred; side/rear elevations undocumented in photos, windows there are generic Queen Anne rhythm. No Mapillary needed; NPS photos sufficient.

## Stage-5 fix (2026-12-31, held pending re-judge)

Candidate now equals `rounds/stage-5.gltf` (stage 1-3 rounds unchanged; final `sculpt.py` builds stage 5 only). Rebuilt south front from photo 1: one-story canted projecting bay with hip cap and three tall windows in front of the set-back steep front-gable wing (with gable spire); one continuous pedimented hip veranda with frieze, brackets, turned-collar columns and side rail returns; squared tower cap with enlarged finial; fan/blind arch as low-relief trim surrounds with recessed fields (no dark discs); small-square-light borders on front windows; carriage house stall frames/rails, arched loft windows, hayloft door and eave brackets. Still PARTIAL `one-of-several`: chicken house/covered patio unmodelled (no defensible footprint, none invented); main footprint oversize/rear wing inferred. FOOTPRINTS/anchor unchanged. Render re-checked against south-front photo 1.

## Judge reviews

# JUDGE — 79002612 Crook House (stage 3)

Independent judge (did not sculpt). Read SKILL.md/README, building README/render, nomination Section 7 and photos from Wyoming NPS cache (only one exterior photo: south front; rest interior). Candidate == stage-3 verified: sha256 `5c12ba4dd528c5775870b1ce8e1379b4afe6a4c3290f374803aa43bac91d1884` for both files.

## Identity / footprintProblem
Identity of main house confirmed as Queen Anne south front (projecting gabled bay, pedimented hip veranda, square tower/pyramidal roof/finial). footprintProblem: `one-of-several` — PARTIAL complex, 4 contributing buildings: house + carriage house + coal house modelled, chicken house/covered patio unmodelled (no defensible footprint). Main footprint 387.4 m2 is oversize/too-big for house alone; rear-wing extent inferred. Partial cannot pass on component quality alone.

## Scores (0-5)
- Massing/roof: 3.0 — gabled bay, tower pyramid, carriage house present; veranda fragmented into two small hip caps instead of one continuous pedimented hip-roofed veranda; tower reads conical/steep, finial near-invisible; carriage house blank slab in render.
- Openings/bays: 3.0 — bay/tower/side windows in rhythm, but projecting bay is flat-fronted two-story wall, not the photo's one-story projecting bay with own hip roof and three tall windows; small-square-light borders absent.
- Features: 2.5 — fan/blind-arch discs present but read as round windows; ornate finial, veranda pediment/brackets/columns, gingerbread largely missing; carriage stall doors/loft not legible.
- Materials/color: 3.5 — blue clapboard + white trim + dark wood-shingle roofs match nomination's blue-and-white description.
- Footprint fit: 2.5 — named main candidate but oversize with inferred rear wing; 3 of 4 contributing buildings only.

Mean: 2.90. Verdict: **HELD** — below pass bar (mean >=3.5, no category <3, footprint >=3) and partial complex.

## Largest discrepancy
South front composition: photo shows one-story projecting bay (left) + continuous ornate veranda (centre/right) under tower; model gives a flat two-story bay wall and a broken two-cap veranda, losing the Queen Anne front the nomination singles out.

## Stage-5 fixes
1. Rebuild south front from photo 1: one-story projecting bay with hip cap, continuous pedimented hip veranda with columns/brackets/rail.
2. Square the tower, enlarge ornate finial (and gable spire visible in photo), make fan/blind-arch low-relief not dark discs.
3. Give carriage house legible stall doors/loft windows; document/attempt chicken-house/patio footprint or keep explicit partial flag — do not claim complete.
4. Add small-square-light window borders; re-render south-front viewpoint matching photo 1.

## Stage-5 re-judge (independent, did not sculpt/fix)
Candidate==stage-5 verified md5 `6a19ad3c676ac9d2b621d44eea62a840` (stage-3 differs). Completeness audit first: PARTIAL 3 of 4 contributing buildings; chicken house/covered patio unmodelled, no footprint invented.
Identity/footprintProblem: Crook House south front confirmed; `one-of-several`, main footprint oversize/too-big, rear wing inferred.
- Massing/roof: 3.5 — one-story canted bay + set-back front gable/spire, continuous pedimented hip veranda, squared tower pyramid now read vs photo 1; overall still squat/wide, carriage house slab-like behind.
- Openings/bays: 3.5 — three tall bay windows, veranda entry, regular upper rhythm, small-light borders claimed/legible at scale.
- Features: 3.0 — veranda columns/rail/frieze, fan/blind-arch low relief (no dark discs), finial present but small; gingerbread/carriage stall detail weak in render.
- Materials/color: 3.5 — blue clapboard, white/pale trim, dark shingle roofs.
- Footprint fit: 2.5 — named main + carriage + coal, but oversize main/inferred rear and missing 4th building.
Mean: 3.20. Verdict: **HELD** — bar mean>=3.5, no category<3, footprint>=3; partial cannot pass on component quality alone.
Largest discrepancy: incompleteness/oversize footprint, then squat proportions and weak carriage-house legibility vs Queen Anne front.
Regression check: no regression vs stage 3 — fragmented veranda/flat two-story bay/dark discs fixed; windows regular, no added complexity without evidence.
