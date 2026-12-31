---
nrhp_ref: '85000891'
name: Prettyman's Meat Market and Grocery/Brigg's Jeweler
state: arizona
county: pinal
city: Casa Grande
address: 114 W. Main St.
gers_id: d05e3a95-1ce1-40fc-ada7-19967447f349
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.75509775
lat: 32.87620724
eave_height_m: 4.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000891.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000891.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000891
sculpt: sculpt.py
anchor:
  lon: -111.75509775
  lat: 32.87620724
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000073ddefab4df05bc0b636e8a6287040404c31ac8754f05bc01197d2e92f70404080b163c856f05bc0f69507e92970404016bf29ac54f05bc009f3c3ad27704040f8ea991455f05bc0047e439726704040040f1d4c54f05bc0ed2708c325704040930e208d54f05bc0ff7e8c142570404018891a9650f05bc03dd7f7e12070404073ddefab4df05bc0b636e8a628704040
  bbox:
  - -111.7552968
  - 32.8760035
  - -111.7547407
  - 32.8764622
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000891 — Prettyman's Meat Market and Grocery/Brigg's Jeweler

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix round (judge scores in JUDGE.md).

## Evidence

Inventory form in Photos PDF (Text not digitized), photo looking north viewed: one-story rectangular stuccoed-adobe commercial, gabled metal roof behind curved parapet, two-bay parapet defined by three pilasters, flat canopy cantilevered at parapet midheight, two contemporary storefront bays (T entry east, glass door+sidelight+fixed square window west), shed-gable rear addition, east wall bell-curved base/infilled opening.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

Point-in-footprint score 90.0 but area 1318.6m2 merged commercial block 46.3x31.0m, margin 69.7; modelled only the two-bay segment around NRHP point (u -8..4, v 2..14) inside merged footprint, identity_held merged.

Chosen GERS `d05e3a95-1ce1-40fc-ada7-19967447f349` v2, score 90.0,
dist 0.0 m, area 1318.6 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.75509775, 32.87620724), never the NRHP point
(-111.75504745599994, 32.87626616500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at -32.0°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.94, 0.88, 0.76, 1] texture `stucco` (documented material,
not generic tan), roof [0.58, 0.6, 0.62, 1], accent [0.16, 0.22, 0.26, 1].
Heights eave 4.2 m / total 5.6 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Stage 5 fix (az4-2)

Addressed JUDGE.md largest discrepancy: curved two-bay Mission parapet in 24 cosine segments with following cap, low gable set back, distinct west/east storefronts no overlap. Walls/openings panelized
(1.5m) and large slabs/roofs segmented so openings on modelled walls read
without shard intersections; regression vs stage-3: no undocumented
features added, documented openings/features retained. Verified no-arg
`uv run python sculpt.py` writes candidate.gltf = rounds/stage-5.gltf.
Awaiting re-judge.

## Judge reviews

# Independent judge — 85000891 (az4-2 Pinal)

Judge did not sculpt this model. Evidence: nomination inventory form / Section 7 text and photo in cache-az4-2, render of candidate.gltf, README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: curved two-bay parapet is rendered as stepped flat panels under an oversized hip-like metal roof, losing the Mission-style curved silhouette
footprintProblem: merged

## Critique
Three pilasters, cantilevered canopy and a glazed storefront bay are present, but the east T-entry / west glass-door+sidelight+square-window distinction is not readable — the right bay is largely blank with a triangular glass shard. Stucco colour is plausible. Footprint is a 1318.6m2 merged commercial block; only a segment around the NRHP point is modelled, identity_held.

## Regression / detail check
Stage 3 = candidate. Canopy/pilasters added identity, but storefront openings became irregular triangular shards; parapet curve (the key silhouette detail) was simplified away.

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3.5/3/2 = 2.90
Verdict: HELD
Largest discrepancy: merged 1318.6 m2 commercial footprint, only a segment modelled (identity_held); gabled metal roof still oversizes the curved parapet
footprintProblem: merged

### Critique
Curved two-bay Mission parapet in cosine segments with following cap, three pilasters, cantilevered flat canopy and distinct west/east storefronts (T entry east, glass door+sidelight+square window west) now read. Stucco/metal palette plausible. Storefront glass has bowtie shards, rear shed addition/east bell-curved base are weak, and roof mass sits high behind parapet.

### Regression / detail check
Regression vs stage-3: parapet curve restored, storefront overlap removed, no evidenced feature deleted; panel grid/bowtie glass remain. Detail check: curved silhouette fixed, no signage invented.
