---
nrhp_ref: '100005433'
name: Reynolds House
state: vermont
county: Washington
city: Barre
address: 102 South Main St.
gers_id: 3af99d33-8c97-4cdb-8f46-ad3c465eeeb7
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Mansard frustum
  with dormers, porch balustrade, rounded bay and carriage-barn doors added, dark glass replaces red slots.
  Mansard still reads as a steep plain hip, corner turret is weak, and colours remain inferred from substitute
  summary (nomination PDFs placeholders).
lon: -72.49907470000001
lat: 44.191520233333335
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005433.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005433.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005433
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 3
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Mansard frustum
    with dormers, porch balustrade, rounded bay and carriage-barn doors added, dark glass replaces red
    slots. Mansard still reads as a steep plain hip, corner turret is weak, and colours remain inferred
    from substitute summary (nomination PDFs placeholders).
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3
  - 3
footprint_problem: footprint merges house, ell and carriage barn; modelled as main mansard block + ell/barn
  block; colours inferred, flagged
sculpt: sculpt.py
anchor:
  lon: -72.49907470000001
  lat: 44.191520233333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d92d5d1cf01f52c0e710829f8218464096044df0f21f52c0313ac54f881846404145d5aff41f52c0565e978686184640f06c8fdef01f52c0fb7376d77e184640039fd5b8ed1f52c05299620e8218464098a02bb6ee1f52c0635a400d84184640d92d5d1cf01f52c0e710829f82184640
  bbox:
  - -72.4993095
  - 44.1913709
  - -72.4988844
  - 44.1916599
publishable: false
---

# 100005433 — Reynolds House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- Nomination Text/Photos PDFs are placeholders (not digitized); substitute: VT SHPO nomination summary via web search 2026-12-30.
- 1898 2.5-story 5x3-bay Late Victorian/Second Empire house, shingled mansard roof, weatherboard/shingle walls, granite foundation, attached gable-roofed carriage barn via ell.
- Round turret at northwest corner, single-story porch with turned balustrade across main facade and ell, rounded projecting bay.

## Match decision

confident (point-in-footprint, named 'Reynolds House Bed & Breakfast', score 106.7). Chosen 3af99d33-8c97-4cdb-8f46-ad3c465eeeb7 score 106.7, dist 0.0m,
area 404.9m2, Overture height 6.345042705535889, name 'Reynolds House Bed & Breakfast',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.67 'Reynolds House Bed & Breakfast'"]. Anchor = footprint ring vertex-mean
(-72.49907470000001, 44.191520233333335), never the NRHP point [-72.49908199999999, 44.19148400000006].
Footprint problem: footprint merges house, ell and carriage barn; modelled as main mansard block + ell/barn block; colours inferred, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/mansard top 9.8m from 2.5 stories; turret cone to 12m; Overture height 6.3m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 2.8 (massing/roof 3, openings/bays 2.5, features 3, materials/color 2.5, footprint fit 3). Largest discrepancy: Mansard block, corner turret, dormers and porch are present, but mansard reads as a steep plain roof, porch balustrade and rounded projecting bay are absent, windows are sparse red slots, and carriage-barn block is an oversized plain gable mass. Colours inferred; nomination PDFs are placeholders, judged on substitute summary in README.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Replaced the steep plain hip with a true mansard frustum and flat cap (dormers enlarged on its front slope), added the porch deck and turned balustrade, a rounded projecting bay with windows on both floors, and carriage-barn doors, hay-loft window and an ell/barn division; windows are dark glass instead of red slots. Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
