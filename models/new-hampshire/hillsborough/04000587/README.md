---
nrhp_ref: 04000587
name: Dunlap Building
state: new-hampshire
county: hillsborough
city: Manchester
address: 967 Elm St.
gers_id: 82da02fe-ef0f-45b0-9752-a724584232e8
overture_version: 1
status: finished
lon: -71.46267982222223
lat: 42.991927077777774
eave_height_m: 17.0
total_height_m: 17.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000587.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000587.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000587
sculpt: sculpt.py
anchor:
  lon: -71.46267982222223
  lat: 42.991927077777774
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000001d4aa3b899dd51c0a67d737ff57e4540e7a90eb999dd51c0ce4cd5e2f87e45404a4c06369ddd51c0a4cd27e1f87e454015ac71369ddd51c0bcf55091f97e45408a77dbe09fdd51c09276a38ff97e4540fcea05fa9fdd51c09276a38ff97e4540070cedf79fdd51c0dc4eb6dcf47e45402338899c99dd51c0ee8b95e2f47e4540ed97f49c99dd51c0a67d737ff57e45401d4aa3b899dd51c0a67d737ff57e4540
  bbox:
  - -71.4628892
  - 42.9918476
  - -71.4625007
  - 42.9919912
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000587 — Dunlap Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF photo 1 viewed)

1879/1908 Dunlap Block, NE corner Elm/Amherst, 5-story brick commercial ~50x100 ft, storefronts wrapping Elm + Amherst (3 bays deep), Elm facade 3 bays between brick pilasters, 2nd-floor large plate/Chicago windows, 3rd segmental-arch 1/1, 4th/5th rectangular 1/1 with granite sills/flat-arch lintels, brick bands/frieze, projecting metal modillion cornice, DUNLAP stone; Amherst south elevation 6 bays; 1-2 story rear NE addition. Photo 1 viewed (Elm streetscape, Dunlap at left). Evidence quality: text+photos. Mapillary not used — NPS
text/photos sufficient. Heights eave 17.0 m / total 17.8 m
estimated from story count and photo proportion (no Overture height relied on).

## Match decision

Chosen GERS `82da02fe-ef0f-45b0-9752-a724584232e8` v1, score 90.0, dist 0.0 m,
area 447.6 m², sources OpenStreetMap. confident: point-in-footprint score 90, footprint 31.6x15.9m vs nomination 100x50 ft, rear NE notch = documented addition. Abutting blocks south/north rejected.
Anchor = footprint ring vertex-mean (-71.4626798, 42.9919271), never the NRHP point
(-71.46285521799996, 42.99184906800008).

## Model / stages

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 0.1°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photo.
3. Refinement: bands/cornices, chimneys, porch/steps/bays as documented;
   lettering not modelled. Unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 04000587 Dunlap Building
Judge agent: separate judge
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Model projecting modillion cornice profile and separate Elm storefront door from center storefront window.
footprintProblem: none
Five-story brick block at Elm/Amherst corner with low rear addition matches ~50x100 ft nomination massing and streetscape photo.
Elm 3 bays and Amherst 6 bays with correct floor-by-floor change: storefront, large Chicago windows, segmental-arch third floor, rectangular upper floors; center Elm door overlaps storefront glazing.
Pilasters, brick bands/frieze and DUNLAP stone box present (lettering correctly not required); modillion cornice reduced to a band.
Red brick texture, granite/pale accent and dark roof correct.
Point-in-footprint match, rear notch equals documented addition; footprintProblem none.
