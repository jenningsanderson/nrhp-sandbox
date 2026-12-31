---
nrhp_ref: '79003679'
name: Ferdinand Lafrentz House
state: wyoming
county: Laramie
city: Cheyenne
address: 2015 Warren Ave.
gers_id: 7f4e622d-47f7-4393-b8f6-fcd484025660
gers_ids:
- 7f4e622d-47f7-4393-b8f6-fcd484025660
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: wrong-building
footprint_evidence: top candidate a2118e2b-c23f-4698-b47a-f724ce69f1f0 v3 (471.9 m2,
  dist 1.5 m) REJECTED as wrong-building/too-big against documented 47x37 ft (approx
  162 m2); named candidate 7f4e622d-47f7-4393-b8f6-fcd484025660 v2 named 'Ferdinand
  Lafrentz House' (OSM+Microsoft ML, dist 21.6 m, 175.7 m2, height 5.17 m, score 34.0),
  outline approx 12.1x15.0 m, modelled
lon: -104.8154565
lat: 41.1377802
eave_height_m: 5.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003679.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003679.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003679
sculpt: sculpt.py
anchor:
  lon: -104.8154565
  lat: 41.1377802
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000500000059edabbc2e345ac07e95d7a5a1914440dc24500e30345ac0e1aafc7ca5914440dabf571932345ac088adeaf6a39144400bbd59de30345ac0b4249b06a091444059edabbc2e345ac07e95d7a5a1914440
  bbox:
  - -104.8155578
  - 41.1376961
  - -104.8153526
  - 41.1378628
publishable: false
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003679 - Ferdinand Lafrentz House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched paced to shared Wyoming NPS cache 2026-12-31; Section 7 read, photos viewed. Early-1880s gray two-story cottage 47x37 ft fronting west: Queen Anne clapboard/square/scalloped shingle siding changes, steep black composition gable roof, quasi-mansard east/north, west two gable dormers + frame veranda with balustrade/columns/brackets, seven elongated west windows (three in bay with standing-seam fascia), stained-glass vestibule; south dormer wall + 4 elongated + 1 small; east 3 elongated + small + triangular window, three shallow mansard dormers, rear door and newer face-brick chimney, corbelled ridge chimney; north gable wall blank.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[79003679]: top candidate a2118e2b-c23f-4698-b47a-f724ce69f1f0 v3 (471.9 m2, dist 1.5 m) REJECTED as wrong-building/too-big against documented 47x37 ft (approx 162 m2); named candidate 7f4e622d-47f7-4393-b8f6-fcd484025660 v2 named 'Ferdinand Lafrentz House' (OSM+Microsoft ML, dist 21.6 m, 175.7 m2, height 5.17 m, score 34.0), outline approx 12.1x15.0 m, modelled. footprintProblem: `wrong-building`. Anchor is the footprint ring vertex-mean of all modelled footprints, unverified.

## Stages

1 Massing: steep-gabled cottage, west bay, west veranda, two west dormers, ridge/east chimneys. 2 Openings: seven elongated west windows, south/east/north windows per nomination, doors, veranda columns/rail. 3 Materials: shingle frieze/eave bands, scalloped south gable panel, bay fascia, east mansard dormers, brackets. Clapboard texture, gray wall colour.

## Palette / heights

Eave 5.6 m, total 9.0 m, estimated from nomination/photos (see sculpt.py NOTE); pending judge.

## Gaps / unmodelled complex members

Frame garage behind house not modelled (contributing count is 1); quasi-mansard abstracted as dormers on gable slope; siding-change zones abstracted as bands. No Mapillary needed; NPS photos sufficient.

## Stage-5 fix (2026-12-31, held pending re-judge)

Candidate now equals `rounds/stage-5.gltf` (stage 1-3 rounds unchanged; final `sculpt.py` builds stage 5 only). Massing rebuilt cross-gabled within the same footprint: gable-front wing over the west bay intersecting the side-gable range; quasi-mansard steep east/north slopes modelled as roof form with three shallow east dormers set into the slope; wall colour lightened to the photos' light gray; siding zones differentiated (clapboard shadow lines, square-shingle band, scalloped cross/south gables); veranda roof steepened with frieze, brackets, turned columns and denser balustrade; dark metal bay fascia with brackets; stained-glass vestibule surround; triangular east window surround; north gable blank (stage-3 north window removed). `wrong-building` still refers only to the rejected top candidate; modelled named footprint unchanged, FOOTPRINTS/anchor unchanged. Renders re-checked against west-front photos 1-3.

## Judge reviews

# JUDGE — 79003679 Ferdinand Lafrentz House (stage 3)

Independent judge (did not sculpt). Read SKILL.md/README, building README/render, nomination Section 7 and photos from Wyoming NPS cache. Candidate == stage-3 verified: sha256 `8ade6256222abe1346d4dce829ee83542b65be644f65dc16efa00f55f6cdf453` for both files.

## Identity / footprintProblem
footprintProblem: `wrong-building` refers to rejected top candidate a2118e2b-c23f-4698-b47a-f724ce69f1f0 (471.9 m2 vs documented 47x37 ft); modelled named candidate 7f4e622d-47f7-4393-b8f6-fcd484025660 (175.7 m2, ~12.1x15.0 m) is size-consistent with 47x37 ft, so identity is plausible, not proven wrong. Anchor unverified, 21.6 m offset noted.

## Scores (0-5)
- Massing/roof: 2.5 — single long side-gable block; photos show cross-gabled composition: gable-front wing over west bay plus side-gable range with two dormers/veranda, quasi-mansard east/north. Model's bay is a flat-roofed one-story projection with no gable above it.
- Openings/bays: 3.5 — seven elongated west windows (3 bay + veranda wall) count correct; dormers present but small; south/east/north counts per nomination claimed, not visible in render.
- Features: 3.0 — veranda columns/rail, bay fascia, brackets, chimneys present; veranda roof too flat/long, ornamental balustrade/brackets weak, stained-glass vestibule not legible, mansard dormers abstracted.
- Materials/color: 3.0 — gray walls + black composition roof per nomination, but render gray is much darker than photos' light gray; clapboard/square/scalloped shingle siding changes only as bands.
- Footprint fit: 3.0 — named footprint, area/dimensions converge with documented size; wrong-building top candidate correctly rejected.

Mean: 3.00. Verdict: **HELD** — below pass bar (mean >=3.5, no category <3, footprint >=3); massing <3.

## Largest discrepancy
Missing west cross-gable: photo 1's dominant feature is the steep gable-front wing above the bay; model replaces it with a continuous side-gable roof, changing the house's silhouette/identity from Warren Ave.

## Stage-5 fixes
1. Rebuild massing as cross-gabled: gable-front wing over bay intersecting side-gable range; keep footprint outline.
2. Model quasi-mansard east/north slopes with three shallow east dormers as roof form, not dormers on a plain gable slope.
3. Lighten gray siding, differentiate clapboard/square/scalloped zones; raise veranda roof pitch/detail (balustrade, columns, brackets).
4. Verify south/east/north window counts (incl. triangular east window, blank north gable) in renders from photo viewpoints.

## Stage-5 re-judge (independent, did not sculpt/fix)
Candidate==stage-5 verified md5 `9ce807f785b4b9b0a582153ba7bde14f` (stage-3 differs). Completeness audit first: single contributing house modelled; frame garage unmodelled (contributing count 1).
Identity/footprintProblem: `wrong-building` = rejected 471.9 m2 top candidate only; modelled named 175.7 m2 footprint size-consistent with documented 47x37 ft, identity plausible.
- Massing/roof: 3.0 — cross-gable over west bay now present with side-gable range/dormers, but block reads tall two-story with oversized dark roof vs photos' 1.5-story cottage; quasi-mansard east/north not legible in render.
- Openings/bays: 3.5 — bay three elongated windows, veranda windows, two dormers, gable window; veranda glazing partly obscured by dense columns.
- Features: 3.0 — steeper veranda, columns/balustrade, dark bay fascia, vestibule/triangular surrounds claimed; ornament still coarse.
- Materials/color: 3.0 — light gray walls/black roof closer to photos; horizontal siding bands read as stripes, shingle-zone differentiation weak.
- Footprint fit: 3.0 — named footprint, dimensions converge; anchor unverified/21.6 m offset.
Mean: 3.10. Verdict: **HELD** — bar mean>=3.5, no category<3, footprint>=3.
Largest discrepancy: height/roof bulk — cottage proportions lost under large dark roof despite correct cross-gable.
Regression check: no identity regression — missing cross-gable/dark-gray/north-window fixed, blank north gable; siding striping is added complexity with weak evidence, watch next round.
