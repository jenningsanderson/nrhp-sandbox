---
nrhp_ref: '100005061'
name: Meeting House Farm
state: vermont
county: Windsor
city: Norwich
address: 128 Union Village Rd.
gers_id: f1fadd79-759d-4fa3-8f8f-d25b34d8b892
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Stage-5 fix verified
  (substitute sources): Doric pilasters, multilight transom, pedimented entablature porch on stout columns
  with rails, corner pilasters. Still held: generic Georgian box unverifiable against the not-digitized
  nomination, assumptive polygon identity, bays/colours inferred.'
lon: -72.3086836
lat: 43.72816505
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005061.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005061.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005061
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Stage-5 fix verified
    (substitute sources): Doric pilasters, multilight transom, pedimented entablature porch on stout columns
    with rails, corner pilasters. Still held: generic Georgian box unverifiable against the not-digitized
    nomination, assumptive polygon identity, bays/colours inferred.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3
  - 2
footprint_problem: assumptive within farm polygon, substitute sources only; colours/bays inferred Georgian,
  flagged
sculpt: sculpt.py
anchor:
  lon: -72.3086836
  lat: 43.72816505
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c709b88cc01352c08d6ac7c331dd4540b59ec662c01352c0de3cd52137dd45401a5eff64c21352c08a6c8c4237dd45402bc9f08ec21352c03a9a7ee431dd4540c709b88cc01352c08d6ac7c331dd4540
  bbox:
  - -72.3087499
  - 43.7280812
  - -72.3086173
  - 43.7282489
publishable: false
---

# 100005061 — Meeting House Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Nomination Text/Photos PDFs placeholders (not digitized); substitute web sources 2026-12-30: Wikipedia/VT SHPO summary.
- c.1788 Georgian farmhouse, two stories, timber frame, hipped roof, two interior chimneys, symmetrical front with center entrance, Doric pilasters + multilight transom.
- Early 19th-century barn and later farm complex separate, not modelled.

## Match decision

weak polygon reassigned: f1fadd79 (180m2, 18.2x9.8m rect) is Georgian farmhouse; 602m2 candidate is barn complex, rejected. Chosen f1fadd79-759d-4fa3-8f8f-d25b34d8b892 score 30.0, dist 337.2m,
area 180.2m2, Overture height 6.1, name None,
evidence ['polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-72.3086836, 43.72816505), never the NRHP point [-72.30651233234444, 43.73086770894682].
Footprint problem: assumptive within farm polygon, substitute sources only; colours/bays inferred Georgian, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.0m/hip top 8.8m from 2 stories; Overture height 6.1m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.40/5** (massing_roof 3, openings_bays 2.5, features 2, materials_color 2.5, footprint_fit 2).
Largest discrepancy: Substitute-source generic Georgian box: hipped roof, 2 chimneys and 5-bay front plausible but unverifiable (nomination not digitized, assumptive polygon match), Doric pilasters/transom absent, porch is a slab on sticks, windows brown; no photo check possible.

Stage-5 changes, addressing that discrepancy first: Doric pilasters and multilight transom at the centre entrance, pedimented entablature porch on stout columns with rails, corner pilasters and steps. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
