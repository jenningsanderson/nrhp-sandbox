---
nrhp_ref: 86003255
name: Smith--Mason Farm
state: new-hampshire
county: cheshire
city: Harrisville
address: NW of Meadow and Old Roxbury Rds. intersection
gers_id: c419a1c4-1024-4f5f-b435-22ace714a88d
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-12): ASSUMPTIVE identity_held: chosen
  c419a1c4 125.5m2 dist26.3m score13.7, nearest footprint, west of the large complex
  = cottage west of main house per text. REJECTED 308d20e0 496.9m2 dist62.4m merged
  L-shaped main-house/barn blob (>50m, no defensible... footprint fit 2 (JUDGE, mean
  3.2 HELD)'
lon: -72.156471
lat: 42.9314934
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003255.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003255.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003255
sculpt: sculpt.py
anchor:
  lon: -72.156471
  lat: 42.9314934
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000034f3e49a020a52c0ad50a4fb3977454034f3e49a020a52c0bd5301f73c774540c8ee0225050a52c0bd5301f73c774540c8ee0225050a52c0ad50a4fb3977454034f3e49a020a52c0ad50a4fb39774540
  bbox:
  - -72.156564
  - 42.931457
  - -72.156409
  - 42.931548
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-12): ASSUMPTIVE identity_held:
    chosen c419a1c4 125.5m2 dist26.3m score13.7, nearest footprint, west of the large
    complex = cottage west of main house per text. REJECTED 308d20e0 496.9m2 dist62.4m
    merged L-shaped main-house/barn blob (>50m, no defensible... footprint fit 2 (JUDGE,
    mean 3.2 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003255 — Smith--Mason Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: assumptive cottage footprint; main farmhouse+barn merged candidate rejected, complex partial; awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Evidence read/viewed: NPS Text Section 7 + Photos (guest-house south front, barn, east side of main+barn). Farm complex: 1.5-story white clapboard farmhouse, older east ell, south porches, 3 large south gabled dormers, 1904 fieldstone chimney west gable, shed to large red 3-story barn with square cupola; small white cottage west of main house, two 1.5-story gabled sections at right angles, covered entry porch. Modelled building is the west cottage/guest house in Photo 1 (white, pedimented porch, two chimneys), the only defensible single footprint; main house+barn not modelled.

## Match decision

ASSUMPTIVE identity_held: chosen c419a1c4 125.5m2 dist26.3m score13.7, nearest footprint, west of the large complex = cottage west of main house per text. REJECTED 308d20e0 496.9m2 dist62.4m merged L-shaped main-house/barn blob (>50m, no defensible single-building outline); de230f46 209m dist209m freestanding barn across road. Complex partial: principal farmhouse+barn unmodelled.
Chosen GERS `c419a1c4-1024-4f5f-b435-22ace714a88d` v2, score 13.7, dist 26.3 m, area 125.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.156471, 42.9314934), never the NRHP point (-72.15653285299999, 42.93121884000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.
5. Fix round (stage-5): cottage east section turned to right angle with main section, undocumented cottage dormers removed, brick-red chimneys; principal farmhouse (3 south gabled dormers, south porch, fieldstone west chimney, east ell), shed and large red barn with square cupola modelled east/north of cottage per text (beyond cottage footprint, placement inferred). Judge 3/3/3/4/2=3.0 HELD, footprintProblem complex — complex placement remains inferential, not a fuller footprint.

Heights eave 3.6 m / total 6.2 m from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 86003255 Smith--Mason Farm
Judge agent: 319c4a5d-81fa-4754-8bf3-9c615fc16828
Final scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: Principal farmhouse, shed and red barn are omitted; model complex or explicitly retain as cottage-only partial.
footprintProblem: complex
Modelled white cottage with pedimented entry porch and two chimneys resembles guest-house photo, but it is not the principal farmhouse.
Documented farmhouse with dormers/fieldstone chimney, attached shed and large red barn with cupola are absent.
Cottage sections are both gabled east-west, whereas text describes two 1.5-story sections at right angles; dormers are not clearly documented for cottage.
Assumptive cottage footprint west of rejected merged complex makes this a complex partial, footprint fit 2.

## Re-judge after stage 5
Re-judge scores: 3/3/4/4/2 = 3.2
Verdict: HELD
Largest discrepancy: Root the farmhouse/shed/barn in the actual complex footprint and verify placement and barn orientation against the gable-front barn photo.
footprintProblem: complex
Cottage sections now at right angles with undocumented dormers removed; farmhouse with 3 south dormers, south porch, fieldstone chimney, shed and red barn with square cupola are now present, regular openings, no stage-3 regression.
Complex placement east/north of the cottage footprint is schematic/inferred and barn door/ridge orientation is questionable, so improvement is 3.0 to 3.2, held on footprint fit 2.
