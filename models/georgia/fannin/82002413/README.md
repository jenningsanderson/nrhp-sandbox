---
nrhp_ref: '82002413'
name: Blue Ridge Depot
state: georgia
county: fannin
city: Blue Ridge
address: Depot St.
gers_id: 09341951-2438-4212-8d54-af2eebecdfc9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -84.32473754
lat: 34.86555366
eave_height_m: 3.8
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002413.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002413.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002413
sculpt: sculpt.py
anchor:
  lon: -84.32473754
  lat: 34.86555366
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000c4f473f9c51455c0145fed28ce6e4140a05d7468c71455c042af3f89cf6e4140b78201dfc81455c0863aac70cb6e4140abd4473bc91455c0278e97c9cb6e4140100de60aca1455c0d4af1985c96e41401cd2a8c0c91455c0fed2a23ec96e4140dac87553ca1455c01d2098a3c76e414005094092c81455c0b3b794f3c56e4140534dff48c71455c0a52b7d8dc96e41404d8d2b89c71455c016cdb9cac96e4140c4f473f9c51455c0145fed28ce6e4140
  bbox:
  - -84.324849
  - 34.865416
  - -84.3245834
  - 34.8657085
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002413 — Blue Ridge Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 candidate; independent j-ga10 judged stage-3, same-agent re-judge 3.4 HELD (not independent); awaiting independent re-judge. See JUDGE.md.

## Evidence

1906 one-story wood-frame weatherboard depot, wide overhanging eaves on diagonal brackets at beaded corner boards, central chimney, two small weatherboarded roof gables, three siding bands (vertical/horizontal/vertical), 1/1 large-pane windows, doors with large transoms, two station-name signs, loading platform at northeast freight end, four sliding freight doors. Photo 1 viewed (street side, hip roof, cross gable, brackets).

## Match decision

Chosen GERS `09341951-2438-4212-8d54-af2eebecdfc9` v2, score 104.6, dist 0.0 m,
area 334.7 m², sources OpenStreetMap, Microsoft ML Buildings. score 104.6 point-in-footprint, name Blue Ridge Scenic Railway, margin 73.1; footprint main block plus narrower NE freight extension matches plan.
Anchor = footprint ring vertex-mean (-84.32473754, 34.86555366), never the NRHP point
(-84.32463023099996, 34.86562065500004). Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 59°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

Heights eave 3.8 m / total 6.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.78, 0.74, 0.66, 1], ROOF [0.32, 0.3, 0.29, 1],
ACCENT [0.3, 0.38, 0.34, 1], texture wood. Gaps/inference flagged in evidence
and match decision; unseen elevations follow the documented rhythm. Mapillary
panorama searches (250 m) returned 0 for the text-only/ambiguous sites checked
and were not used — NPS text/photos were the evidence (text-only where the
Photos PDF is a not-digitized placeholder, noted above).

## Stage 5 fix (f-ga10, local only)

Judge j-ga10 largest discrepancy addressed: cross-gables enlarged to silhouette scale (5.6 m wide), larger 1/1 windows, four sliding freight doors, denser brackets, two station signs. Saved `rounds/stage-5.gltf` (= candidate). Same-agent re-judge (not independent): 4/3/3/3/4 = 3.4, HELD. Remaining largest discrepancy: siding bands still do not read; cross-gable truss not modelled. footprintProblem: none. See JUDGE.md.

## Judge reviews

# Judge — 82002413 Blue Ridge Depot

Independent judge j-ga10 (separate from sculptor), local only. Evidence: nomination
Section 7 text and Photos from cache-ga10 (text-only where the Photos PDF is a
not-digitized placeholder, noted in critique); candidate.gltf rendered with
pipeline/render_gltf_png.py plus a reverse-azimuth render, compared against evidence.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 3/3/2/3/4 = 3.0
Verdict: HELD
Largest discrepancy: documented cross-gables, exposed eave brackets and station signs are reduced to two small roof dormers with no legible brackets or signs
footprintProblem: none

Long one-story weatherboard massing, hip roof, chimney and narrower freight extension match the footprint and Photo 1 in outline. Openings are sparse and small against the large 1/1 windows, transomed doors and four sliding freight doors in Section 7; the three siding bands do not read. Regression/detail: windows stay regular and no invented ornament, but the front cross-gable with its open truss — the building's silhouette feature — is effectively missing.

## Stage-5 re-judge — f-ga10 (same agent as fixer, NOT independent)

Fix applied: cross-gables enlarged to silhouette scale (5.6 m wide), larger 1/1 windows, four sliding freight doors, denser brackets, two station signs. Rendered candidate.gltf (= rounds/stage-5.gltf) with pipeline/render_gltf_png.py and compared against cache-ga10 evidence / prior j-ga10 critique. Regression/detail: no new floating elements seen in render; regular windows stay regular.

Scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: siding bands still do not read; cross-gable truss not modelled
footprintProblem: none

## Independent re-judge — rj-ga10 (separate from sculptor and fixer, local only)

Evidence: cache-ga10 nomination Section 7 text + Photos (text-only where Photos PDF is not-digitized placeholder, noted below); candidate.gltf verified identical to rounds/stage-5.gltf, rendered with pipeline/render_gltf_png.py plus reverse-azimuth render, compared vs evidence and rounds/stage-3.gltf for regression. Rubric: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean >= 3.5, none < 3, footprint >= 3.

Final scores: 3/3/3/2/4 = 3.0
Verdict: HELD
Largest discrepancy: cross-gable reads as oversized dormer without open truss; weatherboard siding bands/signs/brackets not legible
footprintProblem: none

Long one-story massing, hip roof, chimney, freight extension and footprint fit Photo 1; stage-5 enlarged cross-gables, windows and four freight doors vs stage-3. Still openings sparse/small and green against large 1/1 windows/transomed doors, siding bands absent, station signs and eave brackets illegible, walls tan. Regression/detail: windows regular, no invented ornament; silhouette improved but truss detail missing.
