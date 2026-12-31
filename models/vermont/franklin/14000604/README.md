---
nrhp_ref: '14000604'
name: U.S. Inspection Station--East Richford, Vermont
state: vermont
county: Franklin
city: Richford
address: 357 Glen Sutton Rd.
gers_id: 33ed0622-ecb7-48db-9bda-4e2510ce8b40
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: side
  gambrel profile now reads, row of five dormers, semicircular-arch garage doors, porte-cochere on poles,
  brick palette. Remaining: dormers tiny with lunettes unreadable, garage wing roofs flat slabs, quoins/keystones
  and jack arches weak, windows sparse. Photos placeholder. No regression.'
lon: -72.58778554
lat: 45.01101132
eave_height_m: 4.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000604.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000604.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000604
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: side
    gambrel profile now reads, row of five dormers, semicircular-arch garage doors, porte-cochere on poles,
    brick palette. Remaining: dormers tiny with lunettes unreadable, garage wing roofs flat slabs, quoins/keystones
    and jack arches weak, windows sparse. Photos placeholder. No regression.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 2.5
footprint_problem: merged main/garage/porte-cochere footprint; gambrel approximated by steep gable + dormers
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.58778554
  lat: 45.01101132
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000007e9b0f19a02552c086048c2e6f8146402405bb06a22552c086c20c326e814640262834ff9e2552c0632b685a62814640098b8a389d2552c003379c436381464062a2410a9e2552c031ddda78668146408caec1b19d2552c0964627a66681464074c817fe9d2552c08fb1c9d067814640ab2c65749b2552c0ca0bfa1c698146407aa52c439c2552c04078a3456c814640262834ff9e2552c0ffea71df6a8146407e9b0f19a02552c086048c2e6f814640
  bbox:
  - -72.5880143
  - 45.010814
  - -72.5876132
  - 45.0112055
publishable: false
---

# 14000604 — U.S. Inspection Station--East Richford, Vermont

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.20); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- Colonial Revival inspection station: rectangular 2-story 5x2-bay brick main block, side gambrel roof, flanking 1-story 4-bay garage wings with hipped gable roofs (Section 7).
- Flat metal porte-cochere over two lanes; 12/12 windows with jack arches/marble keystones, brick quoins.
- Five gabled front dormers with 8/8 sash/lunettes, end chimneys; garage semicircular arches. Photos placeholder, Text photos/log.

## Match decision

defensible weak match: candidate named US Customs 7.6m, plan main + wings matches. Chosen 33ed0622-ecb7-48db-9bda-4e2510ce8b40 score 32.4, dist 7.6m,
area 575.9m2, Overture height 5.340063095092773, name 'US Customs',
evidence ['dist 7.6m']. Anchor = footprint ring vertex-mean
(-72.58778554, 45.01101132), never the NRHP point [-72.58798197499993, 45.01091303800007].
Footprint problem: merged main/garage/porte-cochere footprint; gambrel approximated by steep gable + dormers.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.6m/ridge 8.4m; Overture height 5.3m under-reads.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): Side gambrel roof is a steep plain gable with the five gabled dormers absent/unreadable; flanking garage wings are hipped slabs with semicircular arches barely visible, flat porte-cochere is a thin slab on sticks, 12/12 windows with jack arches/marble keystones and brick quoins are sparse X openings, and brick renders beige.

Fix applied: true side gambrel profile, five lunette dormers with pilasters, solid semicircular-arch garage doors, porte-cochere poles, quoins/keystones. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
