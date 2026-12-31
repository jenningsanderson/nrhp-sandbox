---
nrhp_ref: '100010824'
name: Trow & Holden Stone Tool Manufacturing Complex
state: vermont
county: Washington
city: Barre City
address: 45 South Main Street
gers_id: 6d52f2ef-6049-4101-b28d-ea176c777cf7
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Brick palette, central
  tower, forge chimney/second stack, monitor clerestory and regular industrial sash give the complex its
  factory character. Sections remain low plain masses with cream-rendering elevations and the partition
  inside the severely merged 108m footprint is inferred.
lon: -72.50122605499999
lat: 44.1942046
eave_height_m: 8.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010824.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010824.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010824
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Brick palette,
    central tower, forge chimney/second stack, monitor clerestory and regular industrial sash give the
    complex its factory character. Sections remain low plain masses with cream-rendering elevations and
    the partition inside the severely merged 108m footprint is inferred.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2.5
footprint_problem: severely merged complex footprint; section partition inferred from plan breaks, flagged
sculpt: sculpt.py
anchor:
  lon: -72.50122605499999
  lat: 44.1942046
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000002a04cd42162052c0ec59c63ce11846403cce7eee152052c06f0ad05be11846406650c829152052c030eb6a97db1846401efaee56162052c01f526749db184640190fa5ac152052c0450ce0d2d618464090172d9b142052c0d4c6c7ddd6184640fc8ba031132052c05da79196ca1846401c8645fb0e2052c0215b96afcb18464063320ba30f2052c0c5a1c8a4d018464021263cfc102052c072474959d01846400f70f728122052c0ea8c94d2d818464021544e20112052c0d2a6ea1ed91846409e2d7b6d112052c0b9162d40db184640d9147e5f122052c08a366c00db184640afd74f5a132052c0e668441fe2184640ae47e17a142052c09813b4c9e1184640bf95911f162052c0f509455fe6184640894e852e172052c0112bed1eea1846402f7315e6182052c08f94884be91846404d7853db172052c0552c239ae51846402a04cd42162052c0ec59c63ce1184640
  bbox:
  - -72.5015197
  - 44.1936825
  - -72.5009144
  - 44.1946448
publishable: false
---

# 100010824 — Trow & Holden Stone Tool Manufacturing Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- Nomination PDFs placeholders; substitute VT SHPO minutes + trade press via web search 2026-12-30.
- Stone-tool manufacturing complex at 45 South Main St, period 1877-1974, rambling century-old brick factory on Winooski River; forge, warehouse and machine-shop sections accreted over time.
- Footprint is a long merged industrial complex (108m bounding); modelled as three brick gabled sections of decreasing height with central tower/chimney mass. Fenestration regular industrial sash, inferred and flagged.

## Match decision

confident (point-in-footprint, named 'Trow & Holden Co', score 90). Chosen 6d52f2ef-6049-4101-b28d-ea176c777cf7 score 90.0, dist 0.0m,
area 1552.5m2, Overture height 8.9, name 'Trow & Holden Co',
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.50122605499999, 44.1942046), never the NRHP point [-72.50109999999995, 44.19401000000005].
Footprint problem: severely merged complex footprint; section partition inferred from plan breaks, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Main eave 8.6m/ridge 11.4m from 2-3 story mill mass; Overture height 8.9m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 2.3 (massing/roof 2.5, openings/bays 2.5, features 2, materials/color 2, footprint fit 2.5). Largest discrepancy: Rambling complex is three low beige sections with tiny sparse windows; brick forge/warehouse/machine-shop character, central tower/chimney mass (a small roof box) and industrial sash rhythm are weak, and section partition inside the severely merged 108m footprint is inferred. Nomination PDFs are placeholders, judged on substitute summary.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Gave the complex its central tower (cornice and arched lights) with a tall forge chimney, a monitor clerestory over the middle section, a second tall stack, vertical section divisions and eave bands, and widened the industrial sash and loading doors; brick palette deepened with dark glass. Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
