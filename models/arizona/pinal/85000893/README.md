---
nrhp_ref: '85000893'
name: Shonessy Building/Don Chun Wo Store
state: arizona
county: pinal
city: Casa Grande
address: 121 W. Main Ave.
gers_id: 707085e6-8c48-427f-98b8-461fe7196247
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.7560248
lat: 32.87548605
eave_height_m: 6.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000893.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000893.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000893
sculpt: sculpt.py
anchor:
  lon: -111.7560248
  lat: 32.87548605
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c866a26362f05bc031e47dc113704040de9f9cb264f05bc0a0c6bdf90d704040bb140d0863f05bc07df612190c704040a5db12b960f05bc00f14d3e011704040c866a26362f05bc031e47dc113704040
  bbox:
  - -111.7561461
  - 32.8753692
  - -111.7559035
  - 32.8756029
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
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

# 85000893 — Shonessy Building/Don Chun Wo Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix round (judge scores in JUDGE.md).

## Evidence

Inventory form in Photos PDF (Text not digitized), photo viewed: two-story rectangular cast-in-place concrete commercial building, flat roof, parapet front+rear, central double-door entry flanked by two rectangular windows, two second-story windows directly above, front canopy over first-floor entry, wood stairs east side to second-story door, west first-story door, rear central double door with windows as front, east/west discretely placed double-hung windows, pressed-tin ceilings.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

DUPLICATE GERS with 85000894 Shonessy House: same point-in-footprint score 90.0 footprint 268.8m2 23.6x11.4m contains both buildings (merged). Store segment modelled u -5.2..3.4 around its NRHP point, house segment u -11.8..-5.2 in its own script; remaining NE length is merged neighbour not modelled. identity_held merged/shared.

Chosen GERS `707085e6-8c48-427f-98b8-461fe7196247` v4, score 90.0,
dist 0.0 m, area 268.8 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.7560248, 32.87548605), never the NRHP point
(-111.75605639999998, 32.87549331200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 56.0°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.74, 0.72, 0.68, 1] texture `ashlar` (documented material,
not generic tan), roof [0.45, 0.44, 0.42, 1], accent [0.18, 0.2, 0.22, 1].
Heights eave 6.8 m / total 7.4 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Stage 5 fix (az4-2)

Addressed JUDGE.md largest discrepancy: flat roof/parapets/canopy panelled strips (no sloped slab/skew), central double door flanked by windows with pair above legible. Walls/openings panelized
(1.5m) and large slabs/roofs segmented so openings on modelled walls read
without shard intersections; regression vs stage-3: no undocumented
features added, documented openings/features retained. Verified no-arg
`uv run python sculpt.py` writes candidate.gltf = rounds/stage-5.gltf.
Awaiting re-judge.

## Judge reviews

# Independent judge — 85000893 (az4-2 Pinal)

Judge did not sculpt this model. Evidence: nomination inventory form / Section 7 text and photo in cache-az4-2, render of candidate.gltf, README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: front facade does not show the documented central double door flanked by two windows with two second-storey windows above — only one offset window per floor reads, under a sloped (not flat) roof
footprintProblem: merged

## Critique
Two-storey concrete mass, parapet strips and front canopy are present and colours are plausible, but the canopy is skewed, the east wood stair and west/rear doors are not legible, and the flat roof behind parapets renders as a large sloped plane. Duplicate GERS with 85000894: 268.8m2 merged footprint containing both buildings, segment modelled, identity_held.

## Regression / detail check
Stage 3 = candidate. Openings stage failed the regular front bay rhythm (regular windows became a single offset pair); canopy skew is a regression in cleanliness.

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3/3/2 = 2.90
Verdict: HELD
Largest discrepancy: merged footprint shared with 85000894, segment modelled identity_held; front windows render as bowtie shards
footprintProblem: merged

### Critique
Two-storey cast-concrete flat-roof building with front/rear parapets, panelled canopy, central double door flanked by two windows with pair directly above now legible, plus east wood stair to second-storey door, west/rear doors and discretely placed side double-hungs. Concrete/ashlar palette plausible. Identity/footprint cap is decisive: duplicate GERS merged segment cannot pass on fit.

### Regression / detail check
Regression vs stage-3: sloped roof/skewed canopy fixed and regular front rhythm restored; panel grid/bowtie front windows are cleanliness regression. Detail check: no signage/chimney invented, stair legible.
