---
nrhp_ref: '73000252'
name: Cavendish Universalist Church
state: vermont
county: Windsor
city: Cavendish
address: VT 131
gers_id: 97e81633-1327-47e3-94cd-150b48ff0c19
status: held
held_reason: 'below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Stage-5 fix verified:
  steeple restaged with solid base, open arched belfry and pyramid cap/finial, diamond date stone, darker
  stone walls, tall Gothic side windows. Still held: footprint far larger than documented 25x40ft inflates
  proportions, snecked-ashlar texture absent (flat taupe), steeple small vs photo.'
lon: -72.60548675
lat: 43.3841847
eave_height_m: 5.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000252.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000252.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000252
quality:
  verdict: HELD
  score: 2.5
  footprint_fit: 1.5
  held_reason: 'below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Stage-5 fix verified:
    steeple restaged with solid base, open arched belfry and pyramid cap/finial, diamond date stone, darker
    stone walls, tall Gothic side windows. Still held: footprint far larger than documented 25x40ft inflates
    proportions, snecked-ashlar texture absent (flat taupe), steeple small vs photo.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 3
  - 2.5
  - 1.5
footprint_problem: assumptive-flagged; footprint 17.6x13.6m far larger than documented 12.2x7.6m (merged/oversize),
  modelled inside footprint, flagged
sculpt: sculpt.py
anchor:
  lon: -72.60548675
  lat: 43.3841847
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000430bbf8ac22652c042b115342db145409ebbb8e8bf2652c026ec91bc29b1454063a93f0cbe2652c0606e9cb92cb1454009f945aec02652c07c33203130b14540430bbf8ac22652c042b115342db14540
  bbox:
  - -72.6056239
  - 43.3840862
  - -72.6053496
  - 43.3842832
publishable: false
---

# 73000252 — Cavendish Universalist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1844 Greek Revival church, rectangular c.25x40ft documented, gable end front (east), massive snecked-ashlar stone walls alternating large blocks/flat slabs (Section 7).
- Slate roof, diamond date stone 1844 near front gable apex, tall windows.
- Photos viewed; tower/steeple form from photos.

## Match decision

weak reassigned by exact name: 97e81633 'Cavendish Universalist Church' 57m; nearer unnamed footprint rejected. Chosen 97e81633-1327-47e3-94cd-150b48ff0c19 score 25.0, dist 57.3m,
area 240.2m2, Overture height 18.0, name 'Cavendish Universalist Church',
evidence ["name-sim 1.00 'Cavendish Universalist Church'"]. Anchor = footprint ring vertex-mean
(-72.60548675, 43.3841847), never the NRHP point [-72.60566089899999, 43.38478725300007].
Footprint problem: assumptive-flagged; footprint 17.6x13.6m far larger than documented 12.2x7.6m (merged/oversize), modelled inside footprint, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.4m/ridge 9.2m, tower 15.4m; Overture height 18.0m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 1.90/5** (massing_roof 2.5, openings_bays 2, features 1.5, materials_color 2, footprint_fit 1.5).
Largest discrepancy: Staged open belfry (photo) becomes a solid stub tower with cone cap; snecked-ashlar stone walls render flat taupe, diamond date stone absent, model inside footprint far larger than documented 25x40ft so proportions inflated.

Stage-5 changes, addressing that discrepancy first: steeple restaged with solid base, open arched belfry stage and pyramid cap with finial; diamond date stone at the front gable; darker snecked-ashlar walls and tall Gothic side windows. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
