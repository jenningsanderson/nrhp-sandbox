---
nrhp_ref: '100007219'
name: Luce Farm
state: vermont
county: Windsor
city: Stockbridge
address: 170 Luce Rd.
gers_id: 20f37187-5690-4431-817f-7e548769c1b3
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Stage-5 fix verified
  (substitute sources): c.1790 ell added, tall narrow upper windows restore the 2-story rhythm, porch
  deck/columns/rails and entrance surround. Still held: roof is oversized/steep, ell junction crude, identity
  within the farm polygon unverified.'
lon: -72.73050094999999
lat: 43.804633175
eave_height_m: 4.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007219.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007219.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007219
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Stage-5 fix verified
    (substitute sources): c.1790 ell added, tall narrow upper windows restore the 2-story rhythm, porch
    deck/columns/rails and entrance surround. Still held: roof is oversized/steep, ell junction crude,
    identity within the farm polygon unverified.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 2.5
  - 3
  - 2
footprint_problem: assumptive within farm polygon, substitute sources; ell not separable in footprint,
  flagged
sculpt: sculpt.py
anchor:
  lon: -72.73050094999999
  lat: 43.804633175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001b0e4b03bf2e52c0b9af5ea0ffe645407422669bc02e52c0c457e0d000e745401aebd10ac22e52c0e496a0d0fce64540c1d6b672c02e52c0442f489ffbe645401b0e4b03bf2e52c0b9af5ea0ffe64540
  bbox:
  - -72.7305934
  - 43.8045539
  - -72.7304085
  - 43.8047124
publishable: false
---

# 100007219 — Luce Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Nomination PDFs placeholders; substitute: Wikipedia/Edible Vermont 2026-12-30.
- Farmhouse main block c.1839 (1820s in one source), oldest ell c.1790; white clapboard farmhouse with cluster of barns (corn crib, horse/dairy/hops barns red).
- Farmstead south side Music Mountain Road atop low rise; outbuildings separate, not modelled.

## Match decision

weak polygon-assumptive: 20f37187 (134m2, 15.2x8.8m rect) southernmost farmhouse-sized footprint; larger northern candidates are barns, rejected. Chosen 20f37187-5690-4431-817f-7e548769c1b3 score 30.0, dist 315.0m,
area 134.7m2, Overture height None, name None,
evidence ['polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-72.73050094999999, 43.804633175), never the NRHP point [-72.73187096962461, 43.80189900567806].
Footprint problem: assumptive within farm polygon, substitute sources; ell not separable in footprint, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.8m/ridge 7.6m inferred 1.5-2 story farmhouse; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.10/5** (massing_roof 2.5, openings_bays 2, features 1.5, materials_color 2.5, footprint_fit 2).
Largest discrepancy: Substitute-source assumptive farmhouse: single rectangular block with no c.1790 ell, upper windows are squat horizontal units breaking the 2-story rhythm, porch slab on sticks, windows/door brown; identity within farm polygon unverified.

Stage-5 changes, addressing that discrepancy first: c.1790 ell added with gable roof, windows and eave band; upper windows made tall/narrow for the 2-story rhythm; porch deck, stout columns with capitals, rails and entrance surround. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
