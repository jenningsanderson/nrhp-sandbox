---
nrhp_ref: '100003415'
name: Quincy Hotel
state: vermont
county: Franklin
city: Enosburgh
address: 57 Depot St.
gers_id: 36918aef-f4c8-4e8a-9749-e50603ca8112
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Fix lands: nine
  symmetrical bays, eight-bay porch and porte-cochere with deck, centred second-story porch. Remaining:
  wood-shingle third story not distinguished from white clapboard, rear additions blank merged masses,
  flat roof reads as heavy slab, Tuscan columns thin. Photos placeholder. No regression.'
lon: -72.80329980833334
lat: 44.90852295833333
eave_height_m: 10.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003415.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003415.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003415
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Fix lands: nine
    symmetrical bays, eight-bay porch and porte-cochere with deck, centred second-story porch. Remaining:
    wood-shingle third story not distinguished from white clapboard, rear additions blank merged masses,
    flat roof reads as heavy slab, Tuscan columns thin. Photos placeholder. No regression.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3
  - 3
  - 3
footprint_problem: merged main block + additions/porch zone; modelled as main, west addition and east
  one-story addition
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.80329980833334
  lat: 44.90852295833333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000004dd070146a3352c07e9c7aee4e7446408253c48e6b3352c066b6d03a4f74464087cbe0de6b3352c02601c5234c7446405ea857256c3352c009ba07324c744640c872b7906c3352c0940bdf0c487446403c293861673352c0f3d198ff467446406cadd458673352c05969f7504774464084ad2358663352c04d03f51c4774464084680822663352c010f97832497446407858f2c2673352c0c98e328749744640a7ae7c96673352c06eb3c23e4b744640e70764656a3352c02daa8fd14b7446404dd070146a3352c07e9c7aee4e744640
  bbox:
  - -72.8035013
  - 44.9084167
  - -72.8031087
  - 44.9086679
publishable: false
---

# 100003415 — Quincy Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.60); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- Three-story south-facing hotel main block, nine symmetrical bays each story, white clapboard lower floors and wood-shingle third story, flat roof/entablature (Section 7).
- Colonial Revival eight-bay porch + porte-cochere on Tuscan columns, centred single-bay second-story porch, 2/2 windows.
- Late-19th-century east/west rear additions, west three-story lower roofline; Photos PDF placeholder, photos in Text PDF.

## Match decision

confident: point-in footprint. Chosen 36918aef-f4c8-4e8a-9749-e50603ca8112 score 90.0, dist 0.0m,
area 450.4m2, Overture height 11.1, name 'Somerset Inn',
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.80329980833334, 44.90852295833333), never the NRHP point [-72.80337199999997, 44.90851900000007].
Footprint problem: merged main block + additions/porch zone; modelled as main, west addition and east one-story addition.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 10.6m/flat 11.1m; Overture height 11.1m agrees.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): Eight-bay Colonial Revival porch and porte-cochere are a thin slab on stick columns with no centred second-story porch; nine symmetrical bays reduce to about six X windows, white clapboard and wood-shingle third story both render beige, and rear additions are blank merged masses.

Fix applied: eight-bay porch and porte-cochere on Tuscan columns with deck/entablature, centred second-story porch, nine bays, shingle third story band. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
