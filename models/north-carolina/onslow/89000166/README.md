---
nrhp_ref: '89000166'
name: Mattocks, William Edward, House
state: north-carolina
county: onslow
city: Swansboro
address: 109 Front St.
gers_id: 4d4261f2-4a4b-4f9b-b283-ee3b51061137
overture_version: 1
status: finished
held_reason: null
lon: -77.117826225
lat: 34.6875494
eave_height_m: 4.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000166.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000166.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000166
sculpt: sculpt.py
anchor:
  lon: -77.117826225
  lat: 34.6875494
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c5387f138a4753c00a40ed0104584140950acff08b4753c0ed743117025841408f954eda8a4753c06022de3aff5741408a236afd884753c07ced992501584140c5387f138a4753c00a40ed0104584140
  bbox:
  - -77.1179163
  - 34.6874765
  - -77.1177362
  - 34.6876223
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8fbb0c44-13e6-4248-b549-72bc8d9f96ff ncD2
  judge_agent: 9a8ff4e0-6d29-4971-95e7-76c0ebfe3479 J2 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000166 — Mattocks, William Edward, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Cache-shared NPS Text/Photos PDFs are identical not-digitized placeholders (same md5 for all ncD refs). Substitute evidence: NC HPO Swansboro Historic District nomination extract (entry #109: board-and-batten three-bay double-pile center-hall plan on full basement, decorative two-tier back porch, gabled dormers, 1901-1910s) and web summaries of the individual nomination (1.5-story Colonial Revival frame, steeply pitched gable with dormers, two-tier engaged porch; similar c.1931 cafe house also on property, separate footprint not modelled). No photos viewed; colours, chimney and side/back opening counts are inference. Substitute: https://www.hpo.nc.gov/nr-nominations/on0812/open

## Match decision

Chosen GERS score 36.5 (>=34), dist 3.5 m, area 140.7 m2, margin 9.8 over next candidate (26.7, 42.9 m2, 13.3 m). Identity check: footprint is named 'Pogies Fishing Center' in Overture/OSM. Pogie's Fishing Center was listed at 107 Front Street in the 2019 Swansboro chamber directory, and the Mattocks House (107/109 Front St) location 34.687548, -77.117829 is essentially this footprint's centroid (-77.1178262, 34.6875494). The OSM name is a former occupant of the same house; identity accepted, not a wrong-building match. The 61.5 m2 'Lighthouse Boutique' footprint 19.9 m away is consistent with the smaller c.1931 cafe house and was rejected for the main house.
Anchor = footprint ring vertex-mean (-77.117826225, 34.6875494), never the NRHP point
(-77.11785154699999, 34.68744528900004).

## Model / stages / palette / heights

1. Massing: 12.3x11.4 m footprint block (u at 32 deg), main walls to v=4.2 with two-tier porch zone to v=5.7, steep gable ridge along u, basement plinth.
2. Openings: three-bay SE front (door + sash, upper row), two bays per gable side, back doors to porch tiers.
3. Refinement: porch columns/rail, two gabled front dormers, eave cornice, front steps, inferred chimney.

Eave 4.8m, ridge 7.8m inferred from documented 1.5 stories on full basement + steeply pitched gable; Overture height null. Palette wall [0.92, 0.9, 0.84, 1], roof [0.32, 0.34, 0.36, 1], accent [0.16, 0.22, 0.24, 1]
(inferred where noted above). Gaps/inference flagged in held_reason and above; unseen
elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review - 89000166 Mattocks, William Edward, House

Scores: 4/3/4/3/4 = 3.6
Verdict: PASS
Largest discrepancy: upper front sash row plus two gabled dormers may double-count the 1.5-storey front openings; colours and chimney are inferred with no photos
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category <3, footprint>=3.

## Critique
Massing: 1.5-storey double-pile block on full-basement plinth, steep gable, porch zone reserved within footprint - coherent. Openings: three-bay SE front with centre door as documented; side/back counts inferred and upper row+dormers is the main uncertainty, but rhythm is regular with no overlaps. Features: two-tier back porch with columns/rail/decks and two gabled front dormers - the documented signature features - present; inferred interior chimney flagged. Materials: board-and-batten texture correct, cream/dark palette inferred. Footprint/identity: score 36.5/3.5m and the Pogies former-occupant check (107 Front St, centroid essentially identical) convincingly resolves the OSM name; smaller cafe-house footprint correctly rejected.

## Regression / detail check
Stage-3 candidate judged as-is (rounds stage-1/2/3 present; no prior judge round, so no inter-round regression to score). Window/opening regularity checked in sculpt.py and render: bays are evenly spaced with no irregular overlapping shapes except where noted above. Silhouette details checked against text: chimneys, dormers, porch/portico, steeple/spire/cross, signage (none documented/modelled) and ornament as noted above; no statue-vs-spire confusion. Rendered candidate.gltf with pipeline/render_gltf_png.py and viewed it; diagonal wall triangulation/bowtie window shading in that renderer was not counted against the model where sculpt.py shows regular openings.

## Evidence quality
HPO district extract + nomination summaries; NPS placeholders, no photos viewed - text-only judging. NPS nomination PDFs were not-digitized placeholders per README; substitute HPO/summary text in README + sculpt.py docstring was the evidence base. No Mapillary used.

## Independence
Independent judge J2: did not sculpt this building, did not edit sculpt.py or README.md. Local only, no GitHub.
