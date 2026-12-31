---
nrhp_ref: '71000075'
name: Old Constitution House
state: vermont
county: Windsor
city: Windsor
address: 16 N. Main St.
gers_id: 315eabb5-de32-41df-b8f2-167ff93fd742
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Stage-5 fix verified:
  full-width front porch with deck, six columns and rails, side ell added, entrance surround with pilasters/entablature/transom.
  Still held: roof oversized/steep, porch roof a dark slab, form taken from photos with thin nomination
  description; mean below pass bar.'
lon: -72.3856264
lat: 43.48422945
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000075.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000075.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000075
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Stage-5 fix verified:
    full-width front porch with deck, six columns and rails, side ell added, entrance surround with pilasters/entablature/transom.
    Still held: roof oversized/steep, porch roof a dark slab, form taken from photos with thin nomination
    description; mean below pass bar.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 3.5
footprint_problem: nomination OCR description thin; form from photos+footprint, flagged
sculpt: sculpt.py
anchor:
  lon: -72.3856264
  lat: 43.48422945
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f5899702ad1852c04feb36a8fdbd454047681547af1852c0c6353e93fdbd4540beb21c32af1852c04597dccdf8bd45406cd49eedac1852c0ce4cd5e2f8bd4540f5899702ad1852c04feb36a8fdbd4540
  bbox:
  - -72.3856981
  - 43.4841554
  - -72.3855547
  - 43.4843035
publishable: false
---

# 71000075 — Old Constitution House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Old Constitution House, 16 N Main St Windsor, state-owned museum (Section 7 form; description sparse in OCR).
- Two-story clapboard gable-roof house form from photos, five-bay front, central entrance porch, twin chimneys.
- Photos viewed; bays/colours from photos, flagged for judge.

## Match decision

confident (named, point-in-footprint, score 115). Chosen 315eabb5-de32-41df-b8f2-167ff93fd742 score 115.0, dist 0.0m,
area 181.3m2, Overture height 8.2, name 'Old Constitution House',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Old Constitution House'"]. Anchor = footprint ring vertex-mean
(-72.3856264, 43.48422945), never the NRHP point [-72.38561182799998, 43.48423544800005].
Footprint problem: nomination OCR description thin; form from photos+footprint, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 9.4m; Overture height 8.2m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.60/5** (massing_roof 3, openings_bays 2.5, features 1.5, materials_color 2.5, footprint_fit 3.5).
Largest discrepancy: Five-bay clapboard house and twin chimneys read, but full-width front porch in photo becomes a tiny slab on two sticks, side ell visible in photo absent, windows brown, entrance surround absent.

Stage-5 changes, addressing that discrepancy first: full-width front porch with deck, six columns with capitals and rails; side ell added; entrance surround with pilasters, entablature and transom. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
