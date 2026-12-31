---
nrhp_ref: '01001363'
name: Lampson School
state: vermont
county: Addison
city: New Haven
address: 44 Summer Rd.
gers_id: b7d9f011-d692-47a5-9007-6551d0fc431f
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Tri-gabled massing,
  round-topped windows both floors, flanking-door rhythm and smaller flared belltower with arches now
  read against photos. Remaining: mottled purple slate is still a saturated flat purple, hood mouldings/door
  entablatures are barely visible, belltower scalloped flare reads as stacked pyramids, and chimneys are
  cream sticks not stepped brick.'
lon: -73.109417125
lat: 44.09177115
eave_height_m: 6.8
total_height_m: 15.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001363.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001363.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001363
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Tri-gabled massing,
    round-topped windows both floors, flanking-door rhythm and smaller flared belltower with arches now
    read against photos. Remaining: mottled purple slate is still a saturated flat purple, hood mouldings/door
    entablatures are barely visible, belltower scalloped flare reads as stacked pyramids, and chimneys
    are cream sticks not stepped brick.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3
  - 3.5
footprint_problem: none; T footprint is main block + cross gable
sculpt: sculpt.py
anchor:
  lon: -73.109417125
  lat: 44.09177115
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003bea9e2b004752c0af963b33c10b4640ffc8192f024752c07997e6b1c10b46404c63c5ba024752c0c9a2fa18bd0b4640173f32c2004752c052a0aa9dbc0b4640dc549396004752c0cee9680bbe0b464042374591ff4652c00a4ad1cabd0b4640efdcc545ff4652c07acb3049c00b4640fa3f2c40004752c0eb6c6d86c00b46403bea9e2b004752c0af963b33c10b4640
  bbox:
  - -73.1095416
  - 44.0916936
  - -73.1093306
  - 44.0918486
publishable: false
---

# 01001363 — Lampson School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- c.1868 Italianate 2-story wood school, tri-gabled ell: main block with cross gable projecting east, 12/12 slate gable roofs, clapboard, stone foundation (Sec.7).
- Round-topped 6/6 windows with hood moulding; doors flanking cross gable with windows above; gable-end windows.
- Mottled purple slate roof, two stepped brick chimneys at cross-gable intersection, 17ft rooftop belltower rebuilt 1997 with flared hip scalloped-slate roof.

## Match decision

matched (score 34.2, 5.8m, T-plan footprint matches tri-gabled ell). Chosen b7d9f011-d692-47a5-9007-6551d0fc431f score 34.2, dist 5.8m,
area 198.4m2, Overture height 13.9, name None,
evidence ['dist 5.8m']. Anchor = footprint ring vertex-mean
(-73.109417125, 44.09177115), never the NRHP point [-73.10932519799996, 44.09168035600004].
Footprint problem: none; T footprint is main block + cross gable.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 10.4m/belltower 15.6m; Overture height 13.9m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.80/5** (massing_roof 3,
openings_bays 2.5, features 2.5, materials_color 2.5,
footprint_fit 3.5). Largest discrepancy: Tri-gabled massing reads but mottled purple slate is over-saturated, 17ft belltower is an oversize plain pyramid without flared scalloped roof, round-topped 6/6 windows with hood moulding become irregular black pointed slits, flanking doors are barely readable, and chimneys are oversize black stacks on beige rather than white clapboard.

Stage-5 changes, addressing that discrepancy first: Mottled purple slate desaturated; round-topped windows both floors, wider with hood-mould trim read; flanking doors given entablature caps; 17-ft belltower rebuilt smaller with arches on four faces and two-stage flared scalloped-slate pyramid+finial; stepped brick chimneys smaller; white clapboard.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: matched (score 34.2, 5.8m, T-plan footprint matches tri-gabled ell); footprint problem: none; T footprint is main block + cross gable.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 f46cc6a627b68af17b4d26b02d61d3e1) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
