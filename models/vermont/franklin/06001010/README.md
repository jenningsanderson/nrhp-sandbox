---
nrhp_ref: '06001010'
name: Giroux Furniture Company Building
state: vermont
county: Franklin
city: St. Albans
address: 10-18 Catherine St.
gers_id: 2cf3dcb7-b301-42aa-b2aa-901e615cdcdb
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: brick
  veneer palette, glazed 1955 storefront wrap with mullions, turbine vents, corbelled cornice line. Remaining:
  triangular two-half plan still a mushy wedge, shallow-gable/hipped halves unreadable, splayed lintels
  absent. Photos placeholder, judged on Section 7. No regression.'
lon: -73.0857132
lat: 44.81252213333334
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001010.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001010.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001010
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: brick
    veneer palette, glazed 1955 storefront wrap with mullions, turbine vents, corbelled cornice line.
    Remaining: triangular two-half plan still a mushy wedge, shallow-gable/hipped halves unreadable, splayed
    lintels absent. Photos placeholder, judged on Section 7. No regression.'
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
footprint_problem: 'duplicate/complex: triangular footprint merges two halves + storefront; prism massing
  approximates wedge'
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.0857132
  lat: 44.81252213333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ec34d252794552c034d93f4f0368464007c60b337e4552c0e663d23a05684640603c83867e4552c0241e9ac3ff674640197618937e4552c04884ebf6fe674640026ecca17b4552c0e3ec8ca5fe674640682508b2794552c0ad07dd6ffe674640ec34d252794552c034d93f4f03684640
  bbox:
  - -73.0858505
  - 44.8124523
  - -73.08553
  - 44.8126596
publishable: false
---

# 06001010 — Giroux Furniture Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.20); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- Large two-story brick-veneer wood-frame commercial/warehouse in two halves, c.1896 feed store and 1905 carriage/wagon shop (Section 7).
- Roughly triangular building at Lake/Catherine/Market, east facade 115ft, shallow gable south half and hipped north half with turbine vents.
- 1955 one-story glass storefront wraps north/west with flat overhang; corbelled cornice and splayed lintels. Photos placeholder; Text photo log only.

## Match decision

reassigned within candidates: triangular 2cf3dcb7 chosen over rectangular duplicate for documented triangular plan. Chosen 2cf3dcb7-b301-42aa-b2aa-901e615cdcdb score 24.1, dist 15.9m,
area 452.1m2, Overture height None, name None,
evidence ['dist 15.9m']. Anchor = footprint ring vertex-mean
(-73.0857132, 44.81252213333334), never the NRHP point [-73.08534169199999, 44.812651009000035].
Footprint problem: duplicate/complex: triangular footprint merges two halves + storefront; prism massing approximates wedge.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.2m/ridge 9.2m two-story commercial; Overture height null for chosen duplicate.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): Triangular two-half plan is a mushy wedge prism; shallow-gable/hipped halves and turbine vents are unreadable, 1955 glass storefront wrap is a blank slab with no glazing, corbelled cornice/splayed lintels are absent, and brick veneer renders beige. Photos PDF is an NPS placeholder, judged on Section 7.

Fix applied: glazed 1955 storefront wrap with mullions and recessed entries, two turbine vents, corbelled cornice, splayed lintels, diagonal wedge wall. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
