---
nrhp_ref: '00000063'
name: District No. 2 School
state: vermont
county: Franklin
city: Georgia
address: 2442 Polly Hubbard Rd.
gers_id: ec7652bc-3815-4846-851b-47b383713718
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: ashlar-tan
  stone school now distinct from white clapboard ell, gabled entrance hood, bank of four sash on ell,
  dark glazing. Remaining: stone/clapboard textures flat with no ashlar jointing, ell side faces sparse,
  chimney renders beige not brick, and two blocks still read inside one simplified merged rectangle. No
  regression.'
lon: -73.1564809
lat: 44.756097
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000063
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: ashlar-tan
    stone school now distinct from white clapboard ell, gabled entrance hood, bank of four sash on ell,
    dark glazing. Remaining: stone/clapboard textures flat with no ashlar jointing, ell side faces sparse,
    chimney renders beige not brick, and two blocks still read inside one simplified merged rectangle.
    No regression.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3
  - 2.5
footprint_problem: 'merged/simplified rectangle: stone school and ell modelled as two blocks inside one
  footprint'
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.1564809
  lat: 44.756097
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000094cd0b66024a52c077853e58c660464094cd0b66024a52c01615713ac9604640da2be22a054a52c01615713ac9604640da2be22a054a52c077853e58c660464094cd0b66024a52c077853e58c6604640
  bbox:
  - -73.1565654
  - 44.756053
  - -73.1563964
  - 44.756141
publishable: false
---

# 00000063 — District No. 2 School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.50); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1-story 1843 vernacular Greek Revival stone school, rectangular 2x2-bay gable-front block, dolomite limestone ashlar, asphalt gable roof, centred south entrance with gabled hood (Section 7).
- 1931 wood-frame clapboard ell east with perpendicular gable, brick chimney at junction, banks of four sash on east/north.
- Photos show stone gable-front block beside white clapboard ell and window banks.

## Match decision

defensible weak match: nearest footprint 20.4m, rectangle contains stone block + ell. Chosen ec7652bc-3815-4846-851b-47b383713718 score 19.6, dist 20.4m,
area 130.8m2, Overture height 6.0, name None,
evidence ['dist 20.4m']. Anchor = footprint ring vertex-mean
(-73.1564809, 44.756097), never the NRHP point [-73.15627273499996, 44.756302368000036].
Footprint problem: merged/simplified rectangle: stone school and ell modelled as two blocks inside one footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.6m/ridge 6.0m, 1 story + steep gable; Overture height 6.0m agrees.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): Stone school and white clapboard ell both render uniform beige with no ashlar/clapboard distinction; ell's banks of four sash collapse to sparse X windows, entrance hood is a flat slab, and the two gabled blocks read as one merged mass inside the simplified rectangle.

Fix applied: white clapboard ell distinguished from ashlar stone school, gabled entrance hood, duplicate ell sash removed, dark glazing, wall baseColorFactor. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
