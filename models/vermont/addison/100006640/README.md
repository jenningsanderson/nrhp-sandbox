---
nrhp_ref: '100006640'
name: Vergennes Station House
state: vermont
county: Addison
city: Ferrisburgh
address: 572 VT 22A
gers_id: 8212a157-3c1f-44e7-aa46-13e5ffa2242c
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Substitute evidence
  only: centre arch entrance with blind outer arches and three-part gable window now read on the front.
  Remaining: wing roofs still read as pyramids, 2-story centre vs 1.5-story wings is indistinct from side/rear,
  Italianate bracketing is invisible at render scale, and side arched windows are solid blue slabs unverified
  against a nomination.'
lon: -73.24887955
lat: 44.1809077375
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006640.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006640.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006640
  substitute: 'VTrans/VT SHPO eligibility report + Wikipedia architecture summary (NPS not digitized):
    https://en.wikipedia.org/wiki/Ferrisburgh%E2%80%93Vergennes_station'
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Substitute evidence
    only: centre arch entrance with blind outer arches and three-part gable window now read on the front.
    Remaining: wing roofs still read as pyramids, 2-story centre vs 1.5-story wings is indistinct from
    side/rear, Italianate bracketing is invisible at render scale, and side arched windows are solid blue
    slabs unverified against a nomination.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3
  - 3
footprint_problem: none; footprint centre bump is main block, wings either side
sculpt: sculpt.py
anchor:
  lon: -73.24887955
  lat: 44.1809077375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000edd808c4eb4f52c06f62484e261746405d46fb69ed4f52c03dfa15212b1746405cfba7c0ee4f52c0613255302a174640b06fcc57ee4f52c0038c78fc28174640b0b4e78dee4f52c0d9deb8d62817464021fd9bbced4f52c04611ad7026174640e6fbf37eed4f52c0ec3b759b261746404591ff13ed4f52c07c58b96125174640edd808c4eb4f52c06f62484e26174640
  bbox:
  - -73.2489473
  - 44.1808283
  - -73.248765
  - 44.1810037
publishable: false
---

# 100006640 — Vergennes Station House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

Materials gap/substitute: VTrans/VT SHPO eligibility report + Wikipedia architecture summary (NPS not digitized): https://en.wikipedia.org/wiki/Ferrisburgh%E2%80%93Vergennes_station

## Evidence (Section 7 / nomination materials)

- c.1851 Italianate Vergennes Station House, moved 2001 to Ferrisburgh park-and-ride: 2-story frame centre with gabled roof and 1.5-story gabled side wings (substitute).
- Front dominated by three arches, outer blind/clapboarded, centre main entrance; smaller three-part windows centred in gables.
- Standing-seam metal roof, reproduced Italianate bracketing at eaves/gable edges, poured concrete foundation, restored historic sash.

## Match decision

confident (point-in-footprint, named Vergennes Station House, score 115). Chosen 8212a157-3c1f-44e7-aa46-13e5ffa2242c score 115.0, dist 0.0m,
area 142.3m2, Overture height 9.6, name 'Vergennes Station House',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Vergennes Station House'"]. Anchor = footprint ring vertex-mean
(-73.24887955, 44.1809077375), never the NRHP point [-73.24888999999996, 44.180990000000065].
Footprint problem: none; footprint centre bump is main block, wings either side.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 9.2m from 2 stories; Overture height 9.6m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.40/5** (massing_roof 2.5,
openings_bays 2, features 2, materials_color 2.5,
footprint_fit 3). Largest discrepancy: Substitute summary only: three front arches (outer blind, centre entrance) become ordinary arched windows, 2-story centre vs 1.5-story wings is indistinct with pyramid-like wing roofs, Italianate bracketing at eaves/gables is absent, and three-part gable windows are slits.

Stage-5 changes, addressing that discrepancy first: Substitute evidence flagged. Front three arches made dominant/full-height: outer blind clapboarded (wall-mat infill inside arch trim), centre arch with entrance door; three-part gable window added; wing/centre eave entablatures + denser Italianate bracketing separate 2-story centre from 1.5-story wings; concrete foundation band.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: confident (point-in-footprint, named Vergennes Station House, score 115); footprint problem: none; footprint centre bump is main block, wings either side.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 c1a812edf3259647ae452859212bbf17) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
