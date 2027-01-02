---
nrhp_ref: '86002879'
name: Mount Lebanon Chapel and Cemetery
state: north-carolina
county: new_hanover
city: Wrightsville Beach
address: SR 1411
gers_id: cada7c91-ef9e-4826-b055-8c270e36c319
overture_version: 1
status: held
held_reason: 'identity_held: score<34 nearest<=25m size match; similar footprint south
  rejected'
lon: -77.82600825
lat: 34.21398075
eave_height_m: 4.3
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002879.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002879.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002879
  substitute_source: https://files.nc.gov/historic-preservation/nr/NH0582.pdf
sculpt: sculpt.py
anchor:
  lon: -77.82600825
  lat: 34.21398075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000095b0db0cdc7453c0ea645f68641b414089168f41dd7453c0aea29aed651b41405e4c8e96de7453c050d4e308631b41406be6da61dd7453c08d96a883611b414095b0db0cdc7453c0ea645f68641b4140
  bbox:
  - -77.8260857
  - 34.2139134
  - -77.8259308
  - 34.2140481
publishable: false
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: score<34 nearest<=25m size match; similar footprint
    south rejected'
  sculptor_agent: 8c962bbc-4428-466e-94c7-b24c8625f7f5 S5
  judge_agent: 8852b1a1-a136-4222-8e6b-2f0130fe5da2 J5 independent (did not sculpt)
  fix_agent: cbe3c195-d8e2-49ac-89f8-336634efa8ba F4
  rejudge_agent: 5f984d42-1e68-470d-830c-0070d81bf465 RJ4 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002879 — Mount Lebanon Chapel and Cemetery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS PDFs not-digitized placeholders. NC HPO nomination extract (NH0582): c.1835 restored one-story gable-roofed rectangular chapel 26x37 ft, three bays wide by three deep, weatherboarded frame on brick piers, five wooden steps across entire front (north, +v), central double door flanked by diamond-quarrel casements, flush siding + pediment, east/west elevations each three pointed-arch openings with transoms, five-step cornice around building repeated in pediment and corbelled belfry rising through ridge. Cemetery not modelled.

NPS Text and Photos PDFs were fetched cache-first and are not-digitized
placeholders for this record; no NPS photos were viewed and none are claimed.
Mapillary was not used.

## Match decision

Chosen candidate 0: score 25.8, dist 14.2 m, area 105.1 m2, extent 8.5x12.4 m vs documented 7.9x11.3 m. A similar 101 m2 footprint 57.6 m south was rejected as a different Airlie Gardens structure; nearest+size convergence, identity held.
Anchor = footprint ring vertex-mean (-77.82600825, 34.21398075), never the NRHP point
(-77.82609823299998, 34.21414925300007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.5x12.4 m form on footprint axes
   (u at -37.5 degrees), roof/tower massing per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: cornice/bands, porch/portico/belfry/steps and other documented
   features as specified in `sculpt.py`; lettering/signage not modelled.
5. Fix round (stage 5): Front casements are now rectangular diamond-quarrel casements (not Gothic; side pointed arches kept), with a flush-sided pediment panel/entablature, five stepped cornice bands repeated at the pediment base and belfry corbelling with belfry openings; invented rear Gothic window removed and piers added on all sides. Judge stage-3 largest discrepancy addressed; awaiting re-judge.

Heights eave 4.3 m / total 9.0 m. Palette wall [0.93, 0.91, 0.85, 1],
roof [0.36, 0.35, 0.34, 1], accent [0.28, 0.32, 0.36, 1], texture weatherboard.
Gaps/inference are flagged in the evidence and match sections; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — 86002879 (NC tranche-3, independent judge J5)

Scores: 4.0/3.5/3.0/3.5/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Front diamond-quarrel casements are modelled as pointed Gothic windows and the flush-sided pediment/five-step cornice are reduced to plain wall/band
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Evidence: NPS Text/Photos PDFs in sculptor cache-t3-s5 are 22,151-byte
not-digitized placeholders for this record; judged against the substitute
extract and match evidence in README.md plus inspection of sculpt.py /
candidate.gltf dimensions. No NPS photos were viewed.

## Critique

One-storey 3x3-bay gabled chapel on piers, central double door, full-width five front steps, three pointed-arch side openings per side and a ridge belfry with pyramidal cap match the NC HPO extract well; white weatherboard and dark roof are plausible. Model is about 10% oversize in each plan dimension versus documented 26x37 ft because it fills the 8.5x12.4 m footprint, rear pointed window is invented, piers are chunky front/rear only, and belfry corbelling/openings are absent. Nearest-plus-size match is defensible despite the similar structure to the south.

## Regression / detail check

Windows regular; side pointed arches correct, front casement shape wrong. Silhouette: belfry-through-ridge and steps read correctly; no spire/statue confusion.

## Re-judge — stage 5 (NC tranche-3, independent re-judge RJ4)

Final scores: 4.0/3.5/3.5/3.5/3.0 = 3.5
Verdict: PASS
Largest discrepancy: Model fills the 8.5x12.4 m footprint, about 10% oversize in each plan dimension versus the documented 26x37 ft chapel, and the match identity remains held against the similar structure to the south; the diamond-quarrel motif is a crude overlay and belfry openings appear on front/rear faces only
footprintProblem: unsure-match

Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Evidence: README substitute NC HPO extract (NPS PDFs not-digitized placeholders, no NPS photos viewed), sculpt.py inspection, candidate.gltf bounds, and a render of candidate.gltf. Stage-5 fixes verified in code: front casements are rectangular with a diamond motif (side pointed arches kept), flush pediment panel/entablature added, five stepped cornice bands repeated at the pediment base, belfry corbelling steps and openings added, invented rear Gothic window removed, piers now on all sides. One-storey 3x3-bay gabled chapel, central double door, full-width five front steps and ridge belfry read correctly; white weatherboard/dark roof plausible, though piers use blue-grey accent rather than brick.

Regression / detail check: No regression versus stage 3 — window shapes now distinguish front casements from side pointed arches, openings stay regular with no overlap, and added cornice/pediment detail is documented rather than invented complexity. Silhouette: belfry-through-ridge with pyramidal cap and front steps correct; no spire/statue confusion.
