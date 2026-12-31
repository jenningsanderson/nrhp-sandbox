---
nrhp_ref: '05001423'
name: House at 215 School Street
state: vermont
county: Addison
city: Shoreham
address: 215 School St.
gers_id: fb8fffb3-7e72-44a0-85ab-7801944cf7e2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Irregular facade
  with offset door, wing entry and double-leaf wagon doors, white shingle/light metal-roof palette now
  read against photos. Remaining: identity remains assumptive (NRHP point error) so footprint fit cannot
  pass; wagon/entry doors are solid blue slabs, gable sash are small regular grids, and corbelled chimney
  reads as a cream stick.'
lon: -73.31513337222222
lat: 43.89027853333333
eave_height_m: 3.9
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001423.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001423.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001423
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Irregular facade
    with offset door, wing entry and double-leaf wagon doors, white shingle/light metal-roof palette now
    read against photos. Remaining: identity remains assumptive (NRHP point error) so footprint fit cannot
    pass; wagon/entry doors are solid blue slabs, gable sash are small regular grids, and corbelled chimney
    reads as a cream stick.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 2
footprint_problem: 'weak match: identity assumptive, flagged for judge; footprint merges main block and
  wing'
sculpt: sculpt.py
anchor:
  lon: -73.31513337222222
  lat: 43.89027853333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000009054956c2b5452c0b56be7a0f0f14540de0b827d2a5452c0c6d6d8caf0f14540f07673a72a5452c060a9d326f3f14540a9caadff295452c0a1986148f3f145403eb896242a5452c0e8e2ca34f5f14540a926d2472a5452c0b7b41a12f7f145405023884e2a5452c0c3482f6af7f14540e4e25e4f2a5452c0cf801f7af7f14540376854852b5452c058daf346f7f14540c69569ea2b5452c04ca20337f7f14540a837a3e62b5452c082fd7c00f7f145408ad9dce22b5452c034d6fecef6f14540258799c72b5452c00b8b9b64f5f14540550b36bf2b5452c08f835cf3f4f14540379666a92b5452c01296c2cdf3f145407f5cd19c2b5452c0362a2625f3f14540854ab7802b5452c0ea6404aff1f14540a8ad6c7a2b5452c07390c657f1f145409054956c2b5452c0b56be7a0f0f14540
  bbox:
  - -73.3151804
  - 43.8901559
  - -73.3150634
  - 43.8903649
publishable: false
---

# 05001423 — House at 215 School Street

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- c.1795 Federal house: timber 1.5-story 5x2-bay eaves-front main block, historic 1-story 2x1-bay wing from south gable, irregular five-bay facade, door in second bay (Sec.7).
- White wood shingles, standing-seam metal roof, dry-laid fieldstone foundation, off-centre corbelled brick chimney, 2/2 sash, 9/6 and 12/12 gable sash.
- Wing entry door + double-leaf wagon door front, fixed four-light gable window.

## Match decision

assumptive-reassigned: NRHP point 253m north (point error); chosen fb8fffb3 long house+wing plan south on School St, size/shape converge. Chosen fb8fffb3-7e72-44a0-85ab-7801944cf7e2 score 0.0, dist 253.3m,
area 151.1m2, Overture height 7.2, name None,
evidence []. Anchor = footprint ring vertex-mean
(-73.31513337222222, 43.89027853333333), never the NRHP point [-73.31478131299997, 43.89263440800005].
Footprint problem: weak match: identity assumptive, flagged for judge; footprint merges main block and wing.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.9m/ridge 6.4m from 1.5 stories; Overture height 7.2m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.30/5** (massing_roof 3,
openings_bays 2, features 2, materials_color 2.5,
footprint_fit 2). Largest discrepancy: Assumptive identity (NRHP point error) flagged: irregular five-bay Federal facade with door in second bay is not readable, wing entry/wagon doors are missing, 2/2 and gable sash become irregular black X shapes, and white wood shingles/light standing-seam roof render beige/grey.

Stage-5 changes, addressing that discrepancy first: Assumptive identity retained/flagged. Irregular five-bay facade made readable: door alone in second bay, four sash bays clear of it; wing entry door plus wide double-leaf wagon door added; gable sash kept; white wood-shingle palette, light standing-seam roof, corbelled brick chimney cap, fieldstone foundation bands.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: assumptive-reassigned: NRHP point 253m north (point error); chosen fb8fffb3 long house+wing plan south on School St, size/shape converge; footprint problem: weak match: identity assumptive, flagged for judge; footprint merges main block and wing.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 9a8aee66e4e25a42d2e9b5c51a9f1e8c) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
