---
nrhp_ref: '75000136'
name: Old Stone Blacksmith Shop
state: vermont
county: Addison
city: Cornwall
address: N of Cornwall on VT 30
gers_id: 6f510b26-90b9-4cb1-bb59-098419dc5e55
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Low 6.5ft eaves,
  simple gable massing, stone palette/texture and narrow horizontal windows now match the photo better.
  Remaining: strap-hinged gable door renders as stacked blue slits, gable openings are tiny regular grids,
  irregular limestone random coursing is flat in render, and roof still reads long/heavy vs the 30x19ft
  documented plan.'
lon: -73.20516599999999
lat: 43.9774234
eave_height_m: 2.6
total_height_m: 3.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000136.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000136.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000136
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Low 6.5ft eaves,
    simple gable massing, stone palette/texture and narrow horizontal windows now match the photo better.
    Remaining: strap-hinged gable door renders as stacked blue slits, gable openings are tiny regular
    grids, irregular limestone random coursing is flat in render, and roof still reads long/heavy vs the
    30x19ft documented plan.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3.5
footprint_problem: none for chosen footprint; nearest tiny footprint rejected
sculpt: sculpt.py
anchor:
  lon: -73.20516599999999
  lat: 43.9774234
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000aeeefdb2204d52c0c70e2a711dfd45408912e3eb214d52c0cd6f3daf1dfd45407731282e224d52c0934957fa1afd45409c0d43f5204d52c08de843bc1afd4540aeeefdb2204d52c0c70e2a711dfd4540
  bbox:
  - -73.2052112
  - 43.9773784
  - -73.2051208
  - 43.9774684
publishable: false
---

# 75000136 — Old Stone Blacksmith Shop

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Old Stone Blacksmith Shop: rectangular 30x19ft, 1-story, 6.5ft eaves, gable roof ridge parallel to road, irregular limestone blocks random coursing (Sec.7).
- Gable-end openings, narrow horizontal windows, strap-hinged door, wood casement; sashes removed at nomination.

## Match decision

reassigned: top candidate dce323b2 10.8m2 is a shed; chosen 6f510b26 56m2 11m matches documented 30x19ft. Chosen 6f510b26-90b9-4cb1-bb59-098419dc5e55 score 29.0, dist 11.0m,
area 56.0m2, Overture height 2.852095603942871, name None,
evidence ['dist 11.0m']. Anchor = footprint ring vertex-mean
(-73.20516599999999, 43.9774234), never the NRHP point [-73.20533762299993, 43.977446616000066].
Footprint problem: none for chosen footprint; nearest tiny footprint rejected.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 2.6m (documented 6.5ft walls + foundation)/ridge 4.6m; Overture height 2.85m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.80/5** (massing_roof 3.5,
openings_bays 2.5, features 2.5, materials_color 2,
footprint_fit 3.5). Largest discrepancy: Simple 30x19ft gable massing and reassigned footprint fit well, but irregular limestone random coursing renders smooth beige, narrow horizontal/gable openings and strap-hinged door become irregular X shapes, and eave height/roof read heavier than the photo.

Stage-5 changes, addressing that discrepancy first: Documented 6.5-ft eaves restored (2.1 m, ridge 3.9 m — roof no longer heavy); irregular limestone random-coursing stone texture/palette; narrow horizontal side windows; strap-hinged gable door with strap bands and small gable openings; generic all-side sash removed.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: reassigned: top candidate dce323b2 10.8m2 is a shed; chosen 6f510b26 56m2 11m matches documented 30x19ft; footprint problem: none for chosen footprint; nearest tiny footprint rejected.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 cfa274f114d97f775f46a1790bbcff82) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
