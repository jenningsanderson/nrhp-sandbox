---
nrhp_ref: '04000443'
name: Richford Primary School
state: vermont
county: Franklin
city: Richford
address: 140 Intervale Ave.
gers_id: 5ec8e97e-3928-442c-aaf9-726082138614
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Fix lands: brick
  school distinct from white clapboard 2002 east wing with shed porch, hip entry porch, rubblestone foundation
  band. Remaining: segmental lintel hoods and sawtooth frieze barely read, central chimney small, wing
  porch shallow. No regression.'
lon: -72.6752474
lat: 44.9962454875
eave_height_m: 7.0
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000443.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000443.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000443
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Fix lands: brick
    school distinct from white clapboard 2002 east wing with shed porch, hip entry porch, rubblestone
    foundation band. Remaining: segmental lintel hoods and sawtooth frieze barely read, central chimney
    small, wing porch shallow. No regression.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3
footprint_problem: merged main + 2002 wing in one footprint; modelled as two masses
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.6752474
  lat: 44.9962454875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000219f0e8352b52c0cd04c3b9867f4640cbc80f4b392b52c01fe340fe887f464077ad73c23a2b52c0f8d15f9e847f4640aefd5360372b52c011340b59827f46402b082f0b372b52c03af53757837f4640c19c8f21362b52c082035aba827f4640dfe6e84c352b52c009c78734857f464049528836362b52c0c1b865d1857f46400219f0e8352b52c0cd04c3b9867f4640
  bbox:
  - -72.6754614
  - 44.9961654
  - -72.6751282
  - 44.9963682
publishable: false
---

# 04000443 — Richford Primary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.50); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1903 vernacular Italianate brick school, square plan, eaves-front gable, 2.5 stories, standing-seam roof, central chimney (Section 7).
- Front left-bay entrance with hip porch, segmental lintel hoods, sawtooth frieze, raised rubblestone foundation.
- 2002 two-story clapboard east wing with side gable and full shed porch; Section 7 primary, photos mostly context.

## Match decision

confident: point-in footprint with east wing bump. Chosen 5ec8e97e-3928-442c-aaf9-726082138614 score 90.0, dist 0.0m,
area 341.2m2, Overture height 6.8222222328186035, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.6752474, 44.9962454875), never the NRHP point [-72.67532999999997, 44.996350000000064].
Footprint problem: merged main + 2002 wing in one footprint; modelled as two masses.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/ridge 10.4m; Overture height 6.8m is eave scale.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): Brick school and 2002 clapboard east wing both render beige; wing's full shed porch is absent (only a small entry slab on sticks), segmental lintel hoods, sawtooth frieze and rubblestone foundation are unreadable, and the central chimney is tiny.

Fix applied: white clapboard 2002 east wing with full shed porch, segmental lintel hoods, sawtooth frieze, rubblestone foundation, larger chimney. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
