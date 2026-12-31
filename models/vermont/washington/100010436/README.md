---
nrhp_ref: '100010436'
name: Northfield Graded School
state: vermont
county: Washington
city: Northfield
address: 168 North Main Street
gers_id: ab2c8bf2-42d9-4f70-8d99-b8879f53a086
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Tall cupola with
  arched lights, pyramidal cap and finial replaces the flat box; entrance canopy enlarged, grey exterior
  and floor bands read. One elevation renders cream against grey, rear brick addition is a dark slab,
  and bay rhythm remains inferred. Nomination PDFs placeholders.
lon: -72.65463856666666
lat: 44.1510712
eave_height_m: 11.4
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010436.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010436.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010436
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Tall cupola with
    arched lights, pyramidal cap and finial replaces the flat box; entrance canopy enlarged, grey exterior
    and floor bands read. One elevation renders cream against grey, rear brick addition is a dark slab,
    and bay rhythm remains inferred. Nomination PDFs placeholders.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3
  - 3.5
footprint_problem: rear brick addition inside footprint rectangle, not separately modelled; fenestration
  rhythm inferred, flagged
sculpt: sculpt.py
anchor:
  lon: -72.65463856666666
  lat: 44.1510712
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000cb283ba2e72952c025404d2d5b1346403cdee4b7e82952c0b22d03ce5213464091eb4bdbe42952c0e26f20c951134640d30b885ae42952c010cea78e5513464062985d41e42952c01becf252561346402036a2c5e32952c055826a285a134640cb283ba2e72952c025404d2d5b134640
  bbox:
  - -72.654829
  - 44.1509334
  - -72.6545271
  - 44.15122
publishable: false
---

# 100010436 — Northfield Graded School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- Nomination PDFs placeholders; substitute VT SHPO nomination form summary via web search 2026-12-30.
- 1876 wood-frame graded school (Gray Building), rectangular plan, primary west facade, small single-story brick rear addition 1927; tall edifice with cupola, tall windows, high ceilings.
- Three tall stories implied by footprint height; grey painted exterior (Gray Building). Bay count inferred from 29m facade, flagged.

## Match decision

confident (point-in-footprint, score 90). Chosen ab2c8bf2-42d9-4f70-8d99-b8879f53a086 score 90.0, dist 0.0m,
area 554.7m2, Overture height 16.3, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.65463856666666, 44.1510712), never the NRHP point [-72.65466999999995, 44.15110000000004].
Footprint problem: rear brick addition inside footprint rectangle, not separately modelled; fenestration rhythm inferred, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 11.4m/ridge 15.2m, cupola to 19.4m; Overture height 16.3m corroborates tall mass.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 2.6 (massing/roof 3, openings/bays 2.5, features 2, materials/color 2, footprint fit 3.5). Largest discrepancy: Tall rectangular school mass reads, but cupola is a flat-roofed box instead of a tall cupola, tall windows are bowtie/X shapes in an inferred rhythm, entrance canopy is tiny, and single-story brick rear addition is not distinguished. Beige replaces grey painted exterior. Nomination PDFs are placeholders, judged on substitute summary.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Rebuilt the flat-roofed box as a tall cupola with arched lights on all sides, cornice, pyramidal cap and finial, enlarged the entrance canopy on brackets, added the distinguished single-story brick rear addition, widened the tall windows, added floor bands, and corrected the grey painted exterior. Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
